# Collider acceptance pilot results

Exploratory controlled simulation. [Design](collider-protocol.md) was committed at bfe82d266 before execution. [Code](collider.py), [JSON](collider-results.json), run with Python NumPy/SciPy.

| Injected lifetime change high/low | Naive mean contrast | Corrected mean contrast | Corrected replicate SD | Convergence |
|---|---:|---:|---:|---:|
| 0% | -70.562% | +0.073% | 2.306% | 200/200 |
| +5% | -70.429% | +4.980% | 2.552% | 200/200 |

Both frozen recovery criteria passed. The dramatic bias is from a deliberately severe geometry window and does not estimate bias in any real detector. In the toy, even after dividing length by the exact boost variable, accepted lifetimes do not follow the original exponential. A conditionally normalized likelihood recovers injected contrasts but sacrifices precision. Known selection and perfect measurements were assumed, no backgrounds, calibration errors or state changes. A real sample needs the full selection/response likelihood and independent validation. The 2026 LHCb ntupling service is the highest-priority public procurement route identified in this screen. No empirical contrast or data download is claimed.
