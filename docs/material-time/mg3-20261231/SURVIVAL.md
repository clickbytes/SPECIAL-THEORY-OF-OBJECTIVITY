# R02B · Can a shared electronic response explain the spatial survival counts?

[Retrospective plan](SURVIVAL-PLAN.md) · [Calculation](survival.py) · [Output](survival.json)

**A common scalar gain cancels.** To account for these historical muon counts with no slowing of the decay rate in the Earth laboratory, a model with no new source would require a net relative normalization of at least **12.81** between the two sites at the central values. This is a threshold for an alternative model. It does not measure a gain error or eliminate all possible transfer effects.

## Separate process, signal and record

A [sundial](https://aa.usno.navy.mil/faq/eqtime) reads apparent solar position. Light interacts with the dial and detector. Its angle follows the geometry of the Earth and Sun. Likewise, an electron pulse can record a decay without determining when that decay happened. An experiment must specify how the whole chain changes under the proposed alternative. Merely naming the final carrier of information leaves its response unconstrained.

Use D. H. Frisch and J. H. Smith, *American Journal of Physics* 31 (1963), [Table I, p.348](https://web.mit.edu/8.13/8.13c/references-fall/muons/frisch-smith-1963.pdf#page=7) and [final calculation, p.355](https://web.mit.edu/8.13/8.13c/references-fall/muons/frisch-smith-1963.pdf#page=14). The two scanned pages were checked visually. This is a reanalysis of reported counts, with neither raw pulses nor an independent detector calibration. The sites are different samples of a selected flux, not a series of individual particles tracked between two detectors. The selections and the upstream flux must be transferable.

## Reconstruct the rate ratio

Six one-hour mountain runs sum to 3,378. Five one-hour Cambridge runs sum to 2,039. Subtract the paper's backgrounds of 13 and 11 per hour respectively. Unrounded means give 550 and 396.8 counts per hour. Their ratio R is 0.72145. The rounded report gives 397/550 or 0.72182. Keep the introductory one-hour example with 568 and 412 separate from the full estimate.

Use the historical rest lifetime $\tau=2.211$ microseconds, vertical distance $H=1907$ m and $c=299.8$ metres per microsecond. For effective speed v and a constant lifetime multiplier g, a simple spatial model gives

$$
R=G\exp[-H/(v\tau g)]+J.
$$

G is the relative normalization after flux, efficiency, acceptance, exposure and selection. J is a residual extra lower-site count rate in units of the corrected upper rate. An identical linear gain multiplying the two corrected rates divides out. Electronic thresholds, pulse losses, energy selection, different gains and drift can change G or J. A common time unit alone cannot fix any of those.

With G=1 and J=0 the printed equation using c gives g=8.825 for the rounded rates. Propagating the quoted statistical uncertainties of 9 and 10 per hour independently gives 0.787. The text also mentions a mean speed 0.992c. Substituting it gives 8.897. With the unrounded counts those estimates become 8.812 and 8.883. The authors report 8.8 ± 0.8 statistically versus an approximate expectation of 8.4 ± 2 and warn about gain drift and uncertainty beyond the statistical estimate. The effective expression is a historical simplification of an angular and energy distribution.

## Stress the restricted alternative

Assume Earth-lab exponential decay at the stopped rate during flight, speed at most c, path length at least H, the given length and rest-time calibrations, and a matched selected population. Regardless of speed variation along the path the survival is at most $\exp[-H/(c\tau)]=0.05631$. This also bounds a mixture of such trajectories. The spatial bound avoids reconstructing the boost from a momentum law.

* With J=0 the exact-means central ratio requires $G\ge12.8129$ to displayed precision. With G=1 a missing source or other excess has to supply at least 365.83 corrected events per hour, about 92.2% of the lower-site rate.
* Drop one run per site independently. Move the two backgrounds by ±2 per hour and the historical lifetime by ±0.003 microseconds in every combination. Across 240 choices the required minimum G lies between 12.27 and 13.22. Even taking the strongest mountain hour and weakest lower hour with the favorable background and lifetime corners gives 11.65. These are deliberately selected stresses, without a confidence interpretation.
* More generally, with nonnegative extra J at most j and G at most a, the effective multiplier must obey $g\ge-H/[c\tau\log((R-j)/a)]$ for $0<R-j<a$. For illustration only, a=1.2, j=0.05 and the favorable lifetime 2.214 give $g\ge4.94$ at the central rate ratio. Those nuisance bounds are hypothetical. With unrestricted G the data alone cannot identify g.

The restricted fixed-laboratory-rate model is in strong tension with the historical transfer assumptions. A theory with an unobservable parameter that changes all physical processes consistently can reproduce survival as well. This result cannot select a metaphysical time or test biological ageing. A modern test should interchange readout paths, measure live-time and acceptance independently, and monitor the incident spectrum simultaneously. For the distinct ring lifetime observable see [Bailey et al.](https://www.nature.com/articles/268301a0). For polynomial drift and matched carrier limits see the [companion review](https://github.com/clickbytes/time-matters/blob/68b246bff08278ac7532a038fac933e3ab6365bf/reviews/mg3-clock/README.md).
