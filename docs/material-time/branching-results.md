# R03/R06 competing-channel pilot — results and limits

[Protocol committed before execution](branching-protocol.md), commit c6b3386913349c7f266b40663400dbc9721a43d7. See [code](branching.py) and [full results](branching-results.json).

## Same-parent test

For constant hazards from a single state, the expected detected branch counts have ratio a*e_a/(b*e_b). Integration over the observation window multiplies both by the same factor. Changes in common slowing, exposure and competing loss leave this ratio invariant if efficiencies do not change relative to one another.

All six null-size and nine correctly specified coverage checks passed. There were no zero-count cases. The two null cases yield rejection rates ranging from 0.04864 to 0.05072. Detection of a 0.02 log contrast is weak at these sample sizes:

| Parents per setting | Power, physical contrast | False rejection from efficiency mismatch |
|---:|---:|---:|
| 1,000 | 0.05206 | 0.05162 |
| 10,000 | 0.07818 | 0.07556 |
| 100,000 | 0.33794 | 0.33676 |

A relative change in detectability can mimic a physical branch effect. The physical and efficiency cases have identical expected observed log odds, although total observed counts may differ; absolute exposure and known efficiency would supply additional information.

## Constructive counterexample

With two internal-state subpopulations and no altered time factor, the specified survival model gives K = 1.0153266012241076. A naive same-parent contrast could mistake this 1.53% effect for different slowing of the branches. Different observation windows and loss alter the weights of the two states among detected events. Conditioning on the isotope alone is insufficient. Verify charge, state populations, their transitions, and detector response across settings.

## Experimental anchor

EC and positron decay rate measurements already exist for fixed H-like [Pr](https://doi.org/10.1103/PhysRevLett.99.262501) and [Pm](https://doi.org/10.1016/j.physletb.2009.07.019). Another route is bound/continuum beta-minus decay in [bare 207Tl](https://doi.org/10.1103/PhysRevLett.95.052501), whose measured branching ratio is 0.188(18) at injection energy 400.5 MeV/u. The paper has an erratum; verify the corrected full record before using any numbers in a fit. These are one-setting measurements. A second matched speed is needed, and the two-channel contrast is blind to modifications shared by both branches.

## Reproduction and status

```sh
OPENBLAS_NUM_THREADS=1 python docs/material-time/branching.py > /tmp/branching-results.json
```

Local CPython 3.12.16 / NumPy 2.3.5 / SciPy 1.17.0, all assertions pass. 50,000 trials per case/setting. Code SHA256 7d1a399215c7be63167d50c4fcbcdf7e67c01b729c3c60d08a4961114951c6d3; output SHA256 5eb7427633dc6acd0e5614fab456585bec399d47ef749be3fa24449dc3cf88da. Independent reproduction and repository CI remain pending. No empirical claim.
