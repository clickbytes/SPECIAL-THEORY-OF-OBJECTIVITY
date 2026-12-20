"""Re-materialize MG5 pilot E2/E3 from immutable scheduler state and verified local artifacts."""
import argparse
from collections import Counter
import json
import os
from pathlib import Path
import subprocess
import tempfile
from unittest.mock import patch

import campaign
import e2_e3_readout as reader
from e2_identity_partial_readout import analyze_file
from e3_h3_readout_review import summarize_readout

HERE = Path(__file__).resolve().parent


def materialize(revision):
    # Avoid reading partial observations created after the indexed checkpoint.
    with tempfile.TemporaryDirectory() as temporary:
        temp = Path(temporary)
        if revision:
            prefix = subprocess.check_output(['git', 'rev-parse', '--show-prefix'], cwd=HERE, text=True).strip()
            tree = f'{revision}:{prefix}state'
            subprocess.run(['git', 'archive', '--output', str(temp / 'states.tar'), tree], cwd=HERE.parents[2], check=True)
            states = temp / 'state'
            states.mkdir()
            subprocess.run(['tar', 'xf', str(temp / 'states.tar'), '-C', str(states)], check=True)
        else:
            states = HERE / 'state'
        for name in ('PILOT-RELEASE.json', 'tasks.jsonl', 'tasks-addendum.jsonl'):
            (temp / name).symlink_to(HERE / name)
        (temp / 'data').mkdir()
        for state in states.glob('*.json'):
            record = json.loads(state.read_text())
            if (record['status'] == 'COMPUTED' and record['id'].startswith('grow:')
                    and set(record['task']['experiments']) & {'E2', 'E3'}):
                key = record['id'].removeprefix('grow:')
                (temp / 'data' / key).symlink_to(HERE / 'data' / key)
        old_cwd, old_state = Path.cwd(), campaign.STATE
        try:
            os.chdir(temp)
            result = reader.build_readout(Path('tasks.jsonl'), Path('data'), states, Path('PILOT-RELEASE.json'))
        finally:
            os.chdir(old_cwd)
            campaign.STATE = old_state
        result['state_dir'] = 'state'
        result['state_revision'] = revision or 'completed E2/E3 task state hashes in bundle'
        return result


def dump(path, result):
    path.write_text(json.dumps(result, sort_keys=True, indent=2, allow_nan=False) + '\n')
    print(path, reader.sha(path), flush=True)


def update_complete(path):
    """Reuse only generation rows covered by unchanged manifests and identical scheduler records."""
    partial = json.loads(path.read_bytes())
    if partial['release_manifest_sha256'] != reader.sha(HERE / 'PILOT-RELEASE.json'):
        raise ValueError('release changed')
    tasks = {item['id']: item for item in partial['tasks']}
    previous = {(row['task_id'], row['generation']): row for row in partial['rows']}
    original = reader.row_readout
    reused = set()

    def checked(task_id, generation, task, row_path, meta_path):
        old = tasks[task_id]
        if old['scheduler_status'] != 'COMPUTED':
            return original(task_id, generation, task, row_path, meta_path)
        # build_readout calls campaign.state before this callback, including fresh
        # validation of all output paths and content against the stored manifest.
        if old['scheduler_state_sha256'] != reader.sha(campaign.state_path(old)):
            raise ValueError(f'changed state for {task_id}')
        row = previous[task_id, generation]
        if (row['metadata_verification_status'] != 'VERIFIED'
                or row['row_sha256'] != reader.sha(row_path)
                or row['metadata_sha256'] != reader.sha(meta_path)
                or row['metadata_payload_sha256'] != reader.sha(meta_path.with_suffix('.npz'))):
            raise ValueError(f'changed input for {task_id}')
        reused.add(task_id)
        return row.copy()

    with patch.object(reader, 'row_readout', checked):
        bundle = materialize(None)
    if len(reused) != 614:
        raise ValueError('incomplete prior snapshot')
    bundle.update(reused_verified_tasks=len(reused), previous_bundle_sha256=reader.sha(path))
    return bundle


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage', choices=['839', 'complete'])
    parser.add_argument('--output', type=Path, default=HERE / 'e2-e3-readout')
    args = parser.parse_args()
    partial = args.stage == '839'
    revision = 'a04867892a6ebadeddc9cfc38e8493800ab18d9a' if partial else None
    bundle = materialize(revision) if partial else update_complete(args.output / 'partial-checkpoint-839.json')
    expected = 614 if partial else 656
    counts = Counter(t['scheduler_status'] for t in bundle['tasks'])
    print(counts, bundle['counts'], flush=True)
    if counts != Counter(COMPUTED=expected, PENDING=656-expected):
        raise ValueError('wrong state coverage')
    if set(bundle['counts']) - {'COMPUTED', 'NOT_PLANNED', 'PENDING'}:
        raise ValueError('invalid generation status')
    args.output.mkdir(exist_ok=True, parents=True)
    label = 'partial-checkpoint-839' if partial else 'complete-pilot-656'
    path = args.output / f'{label}.json'
    dump(path, bundle)
    dump(args.output / f'e2-identity-{label}.json', analyze_file(path))
    h3 = summarize_readout(bundle, bootstrap_replicates=10_000, seed=920)
    h3.update(source_sha256=reader.sha(path), source_counts=bundle['counts'])
    dump(args.output / f'e3-h3-{label}.json', h3)


if __name__ == '__main__':
    main()
