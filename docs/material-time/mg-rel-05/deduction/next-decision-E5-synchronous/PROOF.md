# A/B synchronous global geometry separates at fixed degree sequence and type word

This extends the [TD proof](../grammar/PROOF.md) to the second motif in training grammar B. It concerns a fixed homogeneous synchronous type word, with every current edge receiving the same motif in each round. The pure type-1 word is realized at the synchronous q=1, D-root boundary. No blind grammar C is constructed and no statement about independently evolving asynchronous rules is assumed.

## Exact terminals

The shared T motif has a path of length 2 between terminals and a pendant triangle at constant potential under unit terminal injection, hence terminal hop distance L_T=2 and resistance R_T=2. A's D motif has two unit terminal leads and two length-2 paths in parallel between their internal vertices, hence L_DA=4 and R_DA=3. B's type-1 motif has terminal leads to the two degree-three vertices, connected by one edge in parallel with a length-3 path. Thus L_DB=3 and R_DB=2+(1∥3)=11/4. Both motifs are terminal-exchange symmetric.

All three motifs have six edges, four fresh interior vertices, terminal degree one, and internal degree multiset (2,2,3,3). Along any synchronous word of g rounds, M=6^g and N=2+4(M−1)/5. Their degree histograms are identical because each substitution preserves old degrees and adds two degree-two and two degree-three vertices. Under a common type word, terminal hop length and resistance multiply round by round. This holds by replacing every outer edge by an identical remaining tail word, then applying series/parallel electrical reduction and shortest-path contraction. If the word has t T rounds and d type-1 rounds, g=t+d,

\[
L_A=2^t4^d,\quad L_B=2^t3^d,\qquad
R_A=2^t3^d,\quad R_B=2^t(11/4)^d.
\]

## Uniform global diameter bounds

For either training grammar let U be the maximum distance from a vertex to either prescribed terminal of the word. The tail word has U', L'. Any vertex can reach a terminal of its own tail copy in at most U', then reach an outer terminal along a simple outer path of at most five edges, each a complete tail copy of length L'. Hence U≤U'+5L'. Since outer motif distance is at least 2, induction from the single-edge base U'=L'=1 gives U≤5L. The diameter D satisfies L≤D≤2U≤10L. These constants do not depend on word length, grammar or type fraction.

## Uniform normalized gap bounds

Let E(f)=sum of squared edge differences and V(f)=min_c sum_v d_v(f(v)−c)^2. The normalized gap is the minimum E/V over nonconstant f. The minimum edge energy at unit terminal voltage drop is 1/R by the Dirichlet principle. Any tail copy therefore obeys squared terminal potential difference ≤R' times its edge energy.

For any vertex x and prescribed terminal z, induction yields |f(x)−f(z)|≤6 sqrt(R E). The base unit edge satisfies it. Route first within x's tail copy to an endpoint using the induction bound 6 sqrt(R' E), then to the outer terminal along at most five simple outer edges. Cauchy–Schwarz and disjoint outer tail copies bound this second part by sqrt(5 R' E). Each motif has R/R'≥2, and 6+sqrt(5)≤6 sqrt(2), closing the induction. Choosing c=f(z) in the weighted variance gives V≤72 M R E, hence λ2≥1/(72 M R).

For the converse use the harmonic unit terminal potential, energy 1/R. The terminal leads of all three outer motifs carry the whole injected current in series, so their voltage fraction is 1/R_m≤1/2. Following the lead adjacent to each of the two outer terminals through two levels produces two vertex-disjoint descendant tail copies with M/36 edges each. By maximum principle and the two lead voltage fractions, one copy lies within 1/4 of the first prescribed voltage and the other within 1/4 of the second. The copies' degree masses are at least 2M/36, and their weighted mean values differ by at least 1/2. For every scalar c their combined weighted variance is at least (M/18)*(1/2)^2/2=M/144. Thus λ2≤144/(M R) for g≥2.

Therefore the same constants as TD remain valid for either A/B uniform word:

\[
\frac{1}{72MR}\leq\lambda_2\leq\frac{144}{MR},\qquad L\leq D\leq10L.
\]

No spectral solver approximation is used in this proof. The code merely verifies exact small motifs and finite graph controls.

## Consequence for matched words

If d/g→p, the inverse-gap exponent with respect to M is
1+[(1−p)log2+p log3]/log6 for A and
1+[(1−p)log2+p log(11/4)]/log6 for B.
The exponent difference A−B is p log(12/11)/log6. The diameter exponents are
[(1−p)log2+p log4]/log6 and [(1−p)log2+p log3]/log6; their difference is p log(4/3)/log6. For every p>0, these exact asymptotic global exponents differ even though every level shares N, M, degree histogram and the entire type word, and both rules meet the same local motif constraints. Pure type1 has p=1, an explicit fixed-composition boundary counterexample.

This excludes a universal global diameter-and-gap asymptotic exponent across the entire A/B homogeneous synchronous subclass. It does not by itself determine registered local dH, ds or dw from their prescribed finite windows, and it does not rule out a narrower asynchronous mixed class. The difference in global gap exponent may be numerically small relative to a 5% tolerance; mathematical equality and empirical tolerance are distinct. A full scientific H4 decision still needs the preregistered independent dimension and curve transfer.
