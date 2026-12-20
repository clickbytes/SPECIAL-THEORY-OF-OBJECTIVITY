"""C3. Fully specified transfer design only. C4 requires a separate Q3 release."""
from handoff import run


def main():
    plan = dict(
        stage='DESIGN_ONLY',version='NEXT-96 hour1 C3.1',
        estimand='Does one time dilation map local passive responses to far passive responses at fixed g6?',
        comparison='far(t) vs local(alpha*t) on paired g6 arms and matching vertex IDs. Alpha>1 denotes faster far evolution.',
        controls='C1 graphs only after Q3. Generate matching factors 1 and 1.5 for all processes and a mismatched wave at 0.5 with heat and walk at 1.5. Exact eigensolutions form target returns. Solver predicts them.',
        release='C4 after Q3. C5 requires C4, A5 and Q4. Lock the history split and all forecast hashes before viewing any g6 probe scores. No C7 blind inputs.',
        histories='Use Q-approved ordered fresh histories, first 32 whole pairs training, next at least 32 disjoint scoring, both roots. If unavailable mark transfer blocked. No blind pool substitution. Need separate power review for confirmation.',
        time=dict(growth='fixed g6, no insertions during probes',score_ticks=[2,4,6,8],
                  reference_horizon=16,clock_grid='alpha=j/40 for j=20,...,80',
                  position='unit field at source, zero initial velocity',
                  normalized='L=I-D^(-1/2) A D^(-1/2), undirected unweighted connected graph without isolated nodes',
                  walk='k integer lazy steps with I-L/2. For x=k+f mix states k and k+1 with weights 1-f and f, then compute observables.',
                  heat='exp(-tL) applied to field by sparse exponential action',
                  mapping='One lazy tick has low-frequency heat time 1/2, but (1-lambda/2)^k differs from exp(-k*lambda/2). Compare each process only with its own local response. Heat and walk share the generator. Wave is the main cross-process challenge.',
                  wave='u_ddot=-kappa L u. Primary kappa=1, sensitivities 0.5 and 2. Velocity Verlet with same-time velocities, dt=1/80 and dt=1/160. Score finer solution. Compare to sparse first-order block exponential action on C4.',
                  conservation='Weight walk and heat by sqrt(d_i/d_source). Wave energy by squared velocity plus kappa/2 times incident sum of squared normalized endpoint field differences per vertex. Normalize by total energy.',
                  guard='At every output require relative mass drift <=1e-10, relative energy drift <=0.001 and step-halving L2 field difference <=0.005. Include residuals and failures. Block if breached.'),
        sources=dict(calibration='All vertices separately on the C1 fixtures.',
                     transfer='For each history use PCG64 SeedSequence([0x4e393643,0x53524333,h]), h is one-based ordered position in Q input. Select 8 uniform vertices without replacement. Share positions across roots and arms. Average the eight returns before fitting.',
                     sensitivity='In untreated g6 rank the eight sources by average hop distance to all vertices. Pick minimum and maximum, tie lowest ID. Reuse IDs in both arms. Report these separately.'),
        distance=dict(primary='Unweighted BFS from source on each arm.',
                      secondary='Birth genealogy tree from the shared slot trace, independent of edge paths. Initial vertices 0 and 1 belong to dummy node 0. Event i (1-based) is a child of the event that created the selected slot. Update slot ancestry with swap-delete and six appended children. Vertex IDs 4i-2 through 4i+1 belong to event i. Use tree distance of owner events, zero within an event. Missing trace blocks this check.'),
        diagnostics=dict(radii='Minimum integer distance containing 50%, 90% or 99% of mass or energy. Report both distances separately.',
                         arrivals='First tick j/4, j=0..32, with total mass or energy outside radii 1,2,4,8 >= threshold 0.0001, 0.001, 0.01. Report interval since preceding tick and right-censor after 8. Also report outside fraction at 0.25, 0.5 and 1.',
                         slow='Report normalized gap ratio and sqrt(gap ratio) as separate long-mode time factors. A gap ratio is not a fitted clock.',
                         returns='Source probability for walk and heat. Signed source displacement for wave. Use uncentered returns including stationary mode. No per-curve amplitude fit.'),
        fitting=dict(training='Choose one alpha minimizing RMS of far heat minus time-scaled local heat, equally weighted across histories, roots and four score ticks, divided by RMS of far heat. Ties within 1e-12 choose closest to one then smaller alpha.',
                     alternatives='Fit each process separately by identical training loss and also evaluate fixed alpha=1. Freeze all fitted factors before scoring.',
                     identifiability='If far RMS <1e-8, optimum on grid edge or any factor >=0.2 away from optimum within 0.005 of minimum training loss, mark its calibration unresolved. Withhold common-clock support if heat unresolved.',
                     scoring='For each process compute same normalized RMSE on held-out histories with fixed factors. Save signed residuals per history, root and tick. Report excess versus separate and versus unity.'),
        decisions=dict(calibration='Per fixture recover matching factors within 0.025 with all losses <=0.01, require mismatch wave loss >0.10, and satisfy numerical guards. Else withhold transfer.',
                       inference='20,000 shared paired bootstrap rows of whole scoring histories using PCG64 [0x4e393643,0x434933], retaining both roots, all processes and ticks together. Report 95% marginal percentile intervals and Bonferroni central 99.444444% percentile intervals over 3 losses and 6 differences. Conditional on locked training factors.',
                       boundaries='Require all simultaneous upper loss bounds <0.10 and all upper excess bounds vs separate <0.02. Lower bound above either limit contradicts this transfer model. Otherwise unresolved. Claim improvement over unity only for upper difference bounds <0. No new null p tests. Any missing pair blocks the decision.',
                       scope='Exploratory finite-range transfer only. Separate confirmation requires Q-approved power, joint testing and disjoint blind pool. No physical, asymptotic or quantum inference.'))
    return plan,dict(seed='deterministic design, proposed namespaces in artifact, no draws',
        observed=dict(processes=3,scales=61,score_ticks=4,calibrations_run=0),
        tests=['C2 output and code hashes verified','design only'],
        uncertainty='Calibration and transfer not run',limitations='Q3 and Q4 releases pending',
        next='Q3 lock sources, controls, tolerances and training inputs before C4')


if __name__=='__main__':
    run('C3',main)
