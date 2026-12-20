# The event ledger fixes active composition when transition counts are fixed

For original root bit r, let y_t be the birth D bit and A_t the selected parent bit. The event parent is p_t=t−age_t; A_t=r when p_t=0, and otherwise y_{p_t}. Every replacement removes one parent edge and appends six edges with the same birth tag. Therefore active D count satisfies

    C_t = C_{t−1} + 6 y_t − A_t,
    C_0 = r.

For a chronological block, block transition counts N_ab count parent a and birth b. The signed active count increment is

    ΔC = 6(N_01+N_11) − (N_10+N_11).

Exact parent→birth transition counts per block therefore fix both birth D count and removed D-parent count. Requiring those counts to match the source fixes active D count at every chronological checkpoint by induction, for both initial root tags. Exact birth-count shuffling alone fixes only the first term. Age-stratified shuffling also fixes birth counts conditional on parent age; it need not fix removed parent-type counts. This distinction motivates the proposed constrained control.

The [composition audit](composition.py) checks C_t in range at every event and exact equality to stored active/birth counts at every available g3–g7 endpoint, both roots and all arms. It then reports per-rule ordinary/age-shuffle active-share signed and absolute differences, exact active-count match frequencies, and pointwise whole-history intervals using fixed seed words. This is exploratory data-only analysis, frozen before independent validation outcome access; no change to the primary margin.
