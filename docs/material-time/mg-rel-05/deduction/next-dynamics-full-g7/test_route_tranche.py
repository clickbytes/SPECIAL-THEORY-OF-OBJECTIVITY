"""Metadata-only tests: no executor, source copy, or native state writes."""
import json
from pathlib import Path
from types import SimpleNamespace
import tempfile
import unittest
from unittest.mock import patch

from revision_routing import routing
from route_tranche import (ClosedArchive, approved_domains, apply_domain_pair_cap, census, digest_bytes, engine_contract, encoded, growth_metadata, g7_gate,
                           materialize, partition, state_path)


def pair(generation, growth):
    return [dict(generation=generation,native_growth_id=growth,tag=tag,
                 native_probe_id=f"probe:{growth}:g{generation}:{tag}",
                 grammar="TD",schedule="uniform_edge",initial_graph="single_edge") for tag in ("base","10")]


class ArchiveFixture:
    def __init__(self, blobs):
        self.blobs = blobs
        self.paths = set(blobs)
        self.commit = "a"*40

    def blob(self,path):
        return self.blobs[path]


class RoutingTest(unittest.TestCase):
    def test_partition_order_cap_pair_and_disjoint(self):
        rows = pair(6,"a") + pair(3,"b") + pair(3,"a") + pair(4,"a")
        selected = partition(rows,2,2)
        self.assertEqual(selected,partition(list(reversed(rows)),2,2))
        self.assertEqual(selected,[[r["native_probe_id"] for r in sorted(pair(3,"a"),key=lambda r:r["tag"])],
                                   [r["native_probe_id"] for r in sorted(pair(3,"b"),key=lambda r:r["tag"])]])
        self.assertEqual(len(set(sum(selected,[]))),4)
        self.assertEqual([len(x) for x in partition(rows,3,4)],[4,4])
        for invalid in [(0,2),(4,2),(1,3)]:
            with self.assertRaises(ValueError):
                partition(rows,*invalid)
        with self.assertRaises(ValueError):
            partition(rows[:-1],3,128)

    def test_growth_state_is_commit_only(self):
        known = {"a":dict(dependencies=[]), "b":dict(dependencies=["a"])}
        def state(identifier,status="COMPUTED"):
            return encoded(dict(id=identifier,task=known[identifier],status=status,code_sha256="c"*64,
                                output_manifest=[dict(path="data/"+identifier,size=3,sha256="d"*64)]))
        blobs = {state_path("a"):state("a"),state_path("b"):state("b"),"data/a":b"abc","data/b":b"abc"}
        arch = ArchiveFixture(blobs)
        self.assertEqual(growth_metadata(arch,"b",known,"c"*64,{})["status"],"COMPUTED")
        for malformed in (state("a","RUNNING"), b'{"id":"wrong"}'):
            bad = ArchiveFixture(dict(blobs,**{state_path("a"):malformed}))
            self.assertEqual(growth_metadata(bad,"b",known,"c"*64,{})["status"],"INCOMPLETE_SOURCE_METADATA")
        arch.paths.remove("data/a")
        self.assertEqual(growth_metadata(arch,"a",known,"c"*64,{})["status"],"INCOMPLETE_SOURCE_METADATA")
        arch.paths.remove(state_path("a"))
        self.assertEqual(growth_metadata(arch,"a",known,"c"*64,{})["status"],"ABSENT")

    def test_receipt_authenticates_closed_state_denominator(self):
        audit = dict(checked=1,errors=[])
        status = dict(counts={"COMPUTED":1},pilot_tasks=17680,confirm="NOT_RELEASED",blind="NOT_RELEASED")
        blobs = {"campaign-audit.json":encoded(audit),"campaign-status.json":encoded(status),
                 "PILOT-RELEASE.json":b"frozen",state_path("a"):b"{}"}
        release = digest_bytes(blobs["PILOT-RELEASE.json"])
        name = "window-evidence/pilot-1.json"
        receipt = dict(lane="pilot",stage="probe",manager=dict(stop_before_probe=True),release_sha256=release,
                       summaries={"campaign-audit.json":audit,"campaign-status.json":status},
                       hashes={k:digest_bytes(blobs[k]) for k in ("campaign-audit.json","campaign-status.json")})
        blobs[name] = encoded(receipt)
        archive = ArchiveFixture(blobs)
        self.assertEqual(ClosedArchive.receipt(archive,name,release)["checked"],1)
        archive.paths.add(state_path("b"))
        with self.assertRaises(ValueError):
            ClosedArchive.receipt(archive,name,release)
        archive.paths.remove(state_path("b"))
        archive.blobs["campaign-status.json"] = b"{}"
        with self.assertRaises(ValueError):
            ClosedArchive.receipt(archive,name,release)

    def test_g7_requires_exact_reviewed_pair_and_domain(self):
        archive = ArchiveFixture({})
        proposals = pair(7,"a") + pair(6,"a")
        ids = [r["native_probe_id"] for r in pair(7,"a")]
        row = dict(schema="MG5-R3-reviewed-g7-allowlist-v1",commit=archive.commit,
                   release_sha256="b"*64,review_reference="fixture",
                   validated_domains={"TD/uniform_edge/single_edge":"fixture evidence"},probe_ids=ids)
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)/"gate.json"
            path.write_bytes(encoded(row))
            self.assertEqual(g7_gate(path,archive,"b"*64,proposals)[0],set(ids))
            for change in (dict(probe_ids=ids[:1]),dict(validated_domains={}),dict(commit="wrong"),dict(probe_ids=[proposals[-1]["native_probe_id"]])):
                path.write_bytes(encoded(dict(row,**change)))
                with self.assertRaises(ValueError):
                    g7_gate(path,archive,"b"*64,proposals)
        self.assertEqual(g7_gate(None,archive,"b"*64,proposals),(set(),None))

    def test_domain_filter_is_explicit_and_exact(self):
        rows = pair(3,"a") + pair(7,"a")
        for row in pair(3,"b"):
            row["initial_graph"]="path_2";rows.append(row)
        self.assertEqual(approved_domains(["TD/uniform_edge/path_2/g3"],rows),["TD/uniform_edge/path_2/g3"])
        with self.assertRaises(ValueError):
            approved_domains(["TD/uniform_edge/path_2/g6"],rows)

    def test_general_census_7680_variant_gate_and_lower_priority(self):
        proposals=[];known={}
        for i in range(768):
            growth=f"growth-{i:03d}"
            known[growth]=dict(dependencies=[])
            for g in range(3,8):
                for row in pair(g,growth):
                    row.update(grammar="TD" if i%2 else "B",initial_graph="path_2" if i>=100 else "single_edge",expected_graphs=[])
                    proposals.append(row)
        archive=SimpleNamespace(repo=Path("/fixture"),commit="a"*40,paths=set(),receipt=lambda *_:{"checked":1})
        def growth(_archive,identifier,_known,_code,cache):
            cache[identifier]=dict(status="COMPUTED",paths={})
            return cache[identifier]
        with patch("route_tranche.ClosedArchive",return_value=archive),patch("route_tranche.projection",return_value=(proposals,{"code_sha256":"x"},"z",known)),patch("route_tranche.growth_metadata",side_effect=growth),patch("route_tranche.routing",return_value={"routes":{},"manifests":[]}):
            default=census("fixture","a","receipt",[],0,1,3,4)
            self.assertEqual(default["total"],7680)
            self.assertEqual([len(x) for x in default["selected_batches"]],[4,4,4])
            self.assertTrue(all(":g3:" in identifier for batch in default["selected_batches"] for identifier in batch))
            variant=census("fixture","a","receipt",[],0,1,1,2,domains=["TD/uniform_edge/path_2/g3"])
            self.assertEqual(len(variant["selected_batches"]),1)
            self.assertEqual(variant["selected_batches"][0],["probe:growth-101:g3:10","probe:growth-101:g3:base"])
            gate={r["native_probe_id"] for r in proposals if r["generation"]==7 and r["initial_graph"]=="path_2" and r["grammar"]=="TD"}
            with patch("route_tranche.g7_gate",return_value=(gate,{"fixture":True})):
                deferred=census("fixture","a","receipt",[],0,1,1,2,domains=["TD/uniform_edge/path_2/g7"])
                self.assertEqual(deferred["selected_batches"],[])
                self.assertEqual(deferred["status_counts"]["DEFERRED_LOWER_PRIORITY"],668)

    def test_cumulative_pair_cap_is_per_exact_domain(self):
        rows=[]
        for g in (3,4):
            for i in range(4):
                for row in pair(g,f"growth-{i}"):
                    row["status"]="PRIOR_OR_RESERVED" if i==0 else "ELIGIBLE_METADATA"
                    rows.append(row)
        apply_domain_pair_cap(rows,2)
        selected=[r for r in rows if r["status"]=="ELIGIBLE_METADATA"]
        self.assertEqual(len(selected),4)
        self.assertEqual({r["native_growth_id"] for r in selected},{"growth-1"})

    def test_cross_revision_prior_routes_and_explicit_engine_pin(self):
        from native import canonical,digest,sha
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            engine=root/"fast_executor.py"
            engine.write_text('SCHEMA="mgrel05.full-probe.R4-fast-first-v1"\nPREFIX="MG5-PROBE-R4-"\ndef code_manifest(): return {"schema":SCHEMA,"files":{}}\n')
            pinned=engine_contract(engine)
            self.assertEqual(pinned["schema"],"mgrel05.full-probe.R4-fast-first-v1")
            self.assertEqual(pinned["entrypoint_sha256"],sha(engine))
            engine.write_text(engine.read_text()+"# altered\n")
            self.assertNotEqual(pinned,engine_contract(engine))
            def fixture(name,schema,prefix,probe):
                ws=root/name;ws.mkdir();code={"schema":schema}
                identity=dict(native_probe_id=probe,native_release_sha256="release",release_code_sha256=digest(code))
                identifier=prefix+digest(identity)
                (ws/"tasks.jsonl").write_bytes(canonical(dict(id=identifier,identity=identity))+b"\n")
                (ws/"coverage.jsonl").write_bytes(canonical(dict(status="READY",final_id=identifier,native_probe_id=probe))+b"\n")
                header=dict(schema=schema,code=code,code_sha256=digest(code),native_release_sha256="release",ready=1,requested=1,coverage_counts={"READY":1},tasks_sha256=sha(ws/"tasks.jsonl"),coverage_sha256=sha(ws/"coverage.jsonl"))
                (ws/"manifest.json").write_bytes(encoded(header));(ws/"manifest.sha256").write_text(sha(ws/"manifest.json")+"\n")
                return ws
            r3=fixture("r3","mgrel05.full-probe.R3-executor-v1","MG5-PROBE-R3-","probe-x")
            r4=fixture("r4","mgrel05.full-probe.R4-fast-first-v1","MG5-PROBE-R4-","probe-y")
            collision=fixture("collision","mgrel05.full-probe.R4-fast-first-v1","MG5-PROBE-R4-","probe-x")
            self.assertEqual(routing([r3,r4])["assigned"],2)
            with self.assertRaises(ValueError):
                routing([r3,collision])

    def test_resource_guard_precedes_any_destination_write(self):
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp)/"candidate"
            report=dict(repo=str(Path(temp)/"repo"),selected_batches=[["a","b"]],selected_artifact_bytes=0)
            with patch("route_tranche.atomic.enforce_worker_limits"),patch("route_tranche.atomic.resources",return_value={"ok":False}),patch("route_tranche.extract") as extract:
                with self.assertRaises(RuntimeError):
                    materialize(report,path)
                self.assertFalse(path.exists())
                extract.assert_not_called()


if __name__ == "__main__":
    unittest.main()
