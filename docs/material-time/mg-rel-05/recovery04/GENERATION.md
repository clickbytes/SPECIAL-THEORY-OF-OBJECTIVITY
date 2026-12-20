# REC04 · Graph construction and replay

The [design](PROTOCOL.md) was committed at ae9e5ac8 before measuring
primary histories. The feasibility screen used only synthetic IDs
10001–10016 on both roots. All 32 root/history combinations admitted
11 switches per arm. The largest one-based accepted rank observed in
that screen was 386 for local and 28 for far. [Tests](test_generate.py)
also exercise identity of replay tags, disjoint slots and explicit
failure when the proposal list is exhausted.

## Selection

[Generation](generate.py) reuses the [REC01 implementation](../recovery01/experiment.py)
within a process-local namespace override. Supply independent seeds
`SeedSequence([0x52564334, h, stream])` for streams 0–3 (uniform active
slot, inheritance, innovation, neighbor), 5 (switch proposals) and 6
(64 common volume sources). Stream 4 is unused. Within history the
roots share stream draws and all arms use the same parent slots.
Only the control determines replay births.

Enumerate the 23,220 slot pairs i < j lexicographically. Permute
the integers 0 through 46,439 once with the stream-5 generator. Label
k selects pair floor(k/2) indexed from zero. Reverse orientation of
the second edge if k is odd. Swap the second endpoints of (a,b) and
(c,d), assigning (a,d) to slot i and (c,b) to j. Local and far use
the same random ordering, each restarting from the untreated graph.
The current arm skips proposals using any previously switched slot.
Both new lengths are measured in the original graph. The original-edge
exclusion follows from the minimum new distance of two, even if an old
edge was removed earlier. Check for duplicate additions and require
connectedness after every accepted switch. Within a proposal all four
vertices are distinct. Separate proposals may touch a common vertex.
Neither slots nor vertex ages are matched between local and far arms.

## Evidence

[Observations](observations.json) use the [REC01 measurement schema](../recovery01/README.md)
with the [verified solver](../engine08/verified.py) replacing the initial
gap helper. Each intervention row repeats its g3 switch record, also for
passive replay. Count these once per history, root and intervention. The
record gives one-based priority ranks, zero-based slots, original edges,
orientation flag, resulting edges and both original distances. [Raw arrays](snapshots.npz)
use keys `h{history}_r{root}_g{generation}_{arm}_{field}` with fields
`edges`, `tags`, `births`, `slots` and `sources`. The [failure list](failures.json)
retains any exceptions and rejected gap estimates. [Replay](replay.py)
regenerates all histories into a temporary directory, comparing the three
archive files byte by byte on the current stack. Numeric results may
differ across platforms.

From this directory on Linux run the following in Bash. Only execute
`python generate.py` in a disposable checkout when replacing the three
raw files intentionally.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python -m pytest -q test_generate.py
python replay.py
```
