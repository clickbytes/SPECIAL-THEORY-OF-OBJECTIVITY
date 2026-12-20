# N03-R2 exact index certificates on all eight native snapshots

20 December 2026. **All eight native g6/g7 snapshots in the original
D01-R2/N02 fixture set now have exact rational inertia brackets for
their first positive normalized Laplacian level.** This includes both
roots and base/10% degree-preserving disturbance of family50 h201
TD/candidate. All 16 exact dyadic endpoints certified at the first
registered relative half-width of 1e-4. This is finite-graph
mathematical index evidence on a narrow development set.

The [extension protocol](CERT-R2-PROTOCOL.md) was committed at
`7c445c9110` before the six remaining fixtures were executed. Its
[wrapper implementation](certificate_extension.py) was committed at
`d1238a4b15`. It reuses the unchanged
[exact-residual certificate](certificate.py) and the original
[proof and two certificates](CERT-READOUT.md). The geometry agent
independently reviewed the congruence permutation, exact residual
row reconstruction, CSC transpose and CSR forward comparison
recurrences, rational upward conversion, dyadic scaling and
symmetric norm/Weyl/Sylvester argument. The reviewer found no
conceptual blocker. This review is of the proof and implementation,
not a separate numerical replication of all large fixtures.

## Complete extension

The 50 exact small control queries were repeated against independent
Fraction inertia. Twenty-seven regular queries certified correctly,
18 were held for factor or representation checks, and five were held
with finite bounds >=1. All 17 singular queries were withheld. Zero
certified outcomes were wrong. These are regressions of the original
small controls.

The six additional native graphs were verified against the same
source snapshot and growth-state hashes as N02. All twelve
additional endpoints certified. Lower negative count was one and
upper count was two in every case. The exact dyadic thresholds and
rational bounds are in [complete raw results](certificate-r2-large.json);
decimal bound magnitudes are reproduced here for inspection.

| g | root | disturbance | Lower certificate b | Upper certificate b |
|---|---:|---|---:|---:|
| 6 | 0 | 10% | 1.84435e-6 | 2.15420e-6 |
| 6 | 1 | 10% | 5.61777e-7 | 9.16341e-7 |
| 6 | 1 | base | 1.34622e-6 | 6.78357e-7 |
| 7 | 0 | 10% | .00433558 | .00429387 |
| 7 | 1 | 10% | 1.05008e-5 | 1.46753e-5 |
| 7 | 1 | base | 1.14907e-5 | 8.94142e-6 |

Every exact upper bound b is strictly below one, the sufficient
sign-preservation criterion. The largest of all 16 endpoint bounds
was .0043355823. The extension's maximum exact residual row sum was
1.976e-15. All brackets certify a relative half-width of .01% around
the independently estimated scalar gap. The numerical estimates'
much smaller solver disagreement is distinct from this rigorous
index bracket.

The extension captures the actual sparse factor witness hash at
each factorization call, without altering the returned factor
object. Canonical arrays comprise the verified row and column
permutations, CSC unit-lower factor shape, indices, indptr and
binary64 data, plus binary64 U diagonal in little-endian form.
All 12 combined witness SHA256 values are distinct. Each exact
endpoint receipt has its own canonical SHA256 and is indexed in
[certificate-r2-index.json](certificate-r2-index.json).
The original four endpoint receipts and their hashes remain in
[certificate-index.json](certificate-index.json).

**Witness portability.** The large finite factor arrays themselves
are *not* stored. The witness hashes identify the precise arrays
used by the extension on this machine, and the certificate receipts
store the exact dyadic thresholds, rational upper bounds and
integer graph/source identities. To verify the original numerical
witness arrays independently, a verifier must regenerate the
factorization from the immutable snapshot and code and compare the
hashes. The stronger verification reruns exact sparse residual
reconstruction and directed comparison recurrences on the
regenerated factors and checks b<1 and sign count. A different valid
factorization on another platform can produce different hashes and
still provide a new exact certificate at the same rational threshold.
This archive is reproducible certificate evidence, not a standalone
factor payload for offline proof checking without the source graph.

The proof uses exact Fraction arithmetic for residual rows and
positive comparison accumulation. Every conversion to a finite
positive binary64 upper bound is checked again by an exact Fraction
comparison; subnormal positive bounds, overflow and any unverified
conversion are held. Valid permutation, finite nonzero pivots and
unit triangular structure are independently checked. The combination
of symmetry, row-sum perturbation bound, Weyl and congruence proves
the inertia signs without assuming a small matrix-factorization
error. The binary64 thresholds belong to exact finite graph pencils.
No claim follows for different thresholds, untested graphs or
physical dynamics.

## Resource evidence and proposed E6 triage

R2 required 202.107 s total endpoint computation, with g6 endpoints
4.37–4.97 s and g7 endpoints 27.88–29.70 s. Combined original and
extension exact-certificate work was approximately 266.797 s. Peak
process RSS across all endpoints was 341,000 KiB. One worker,
one BLAS thread, 3 GiB VM, nice 10. No large dense allocation,
timeouts or withheld large endpoint; no g8 attempted.

From the same eight source snapshots:

| Measured engineering check | g6 range | g7 range |
|---|---:|---:|
| N02 four scalar solves plus four numerical endpoint counts | 1.46–1.52 s | 15.22–23.73 s |
| N03/N03-R2 two exact endpoint certificates | 9.13–9.87 s | 54.82–59.10 s |

These are measured compute times only on h201 TD/candidate
base/10 graphs, excluding native verification and launch/load
overheads. They are useful for a staged E6 audit; no full-queue
throughput multiplication follows from one history.

A bounded next operational design is:

1. Reuse the native gap screen and immutable probe IDs to identify
   missing null modes, unavailable or nonfinite gaps and weak
   residuals. Preserve E5/E7 results independently. A passing
   metadata screen is a useful diagnostic, not an index certificate.
2. Select a prospectively balanced pilot across released training
   grammars, initial graphs, schedules and base/10 controls, with
   independent histories and explicit source validation. First use
   N02 scalar and numerical index checks. Start with one admitted
   worker and measured per-fixture resource/time receipts; don't
   assume the h201 timings transfer.
3. For index-critical or numerically suspect instances, or for a
   preregistered calibration subset, use the N03 exact endpoint
   certificate with the fixed width ladder and explicit holds.
   The observed g6/g7 combined compute cost of N02 plus N03 is
   about 11 s / 70–83 s on this set, before input verification.
   Allow extra verification and resource headroom. Benchmark
   new topology domains rather than reserving capacity using a
   speculative global rate.
4. Only after independent broader parity, resource and calibration
   receipts should a coordinator propose a versioned E6 supplement
   keyed to the original graph/source identity. Keep native state
   and code hash unchanged. A certified finite bracket can validate
   a numerical relaxation gap without rerunning the shared E5/E7
   observables. A held bracket leaves the index question open.

E6 pilot release, H6 scale inference and H4/H7 universality remain
separate decisions. The current evidence validates a narrow finite
numerical domain and offers a reproducible route for auditing
incorrect gap indices.

## Replay

From this directory:

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c CERT-R2-EVIDENCE.sha256
python verify-certificate-r2.py
nice -n 10 python certificate_extension.py --native-root /path/to/verified/native/mg-rel-05 --gap gap-large.json --output /disk/path/new-certificate-r2.json --minutes 7.5
python verify-certificate-r2.py /disk/path/new-certificate-r2.json
```

The replay verifies native identities, exact thresholds, both signs,
factor witness receipt integrity and mathematical bound success.
Factor hashes and timing can differ across platforms. Any held or
failed replay remains a separate outcome, with no overwrite of
this evidence or original N03 results.
