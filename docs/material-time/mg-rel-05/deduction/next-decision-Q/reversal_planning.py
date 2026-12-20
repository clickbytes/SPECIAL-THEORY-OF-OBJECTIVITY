"""Exploratory occurrence planning for adverse long-link outcomes."""
import json
from pathlib import Path

from scipy.stats import beta, binom

SOURCE = Path(__file__).resolve().parents[1] / "size-transfer" / "comparison.json"


def minimum_histories(probability, count, target=0.9):
    lower, upper = count - 1, count
    while binom.sf(count - 1, upper, probability) < target:
        upper *= 2
    while upper - lower > 1:
        middle = (upper + lower) // 2
        if binom.sf(count - 1, middle, probability) >= target:
            upper = middle
        else:
            lower = middle
    return upper


def main():
    source = json.loads(SOURCE.read_text())
    n = source["histories"]
    reversal = source["far_below_short"]
    k = reversal["both"] + len(reversal["g6_only"])
    probabilities = {
        "lower95": beta.ppf(0.025, k, n - k + 1),
        "observed": k / n,
        "upper95": beta.ppf(0.975, k + 1, n - k),
    }
    scenarios = {}
    for label, p in probabilities.items():
        scenarios[label] = {
            "p": float(p),
            "probability_zero_n32": float(binom.pmf(0, 32, p)),
            "probability_at_least_five_n32": float(binom.sf(4, 32, p)),
            "histories_for_90pct_occurrence": {
                str(count): minimum_histories(p, count) for count in (1, 5, 10)
            },
        }
    print(json.dumps({"observed_reversals": k, "histories": n,
                      "scenarios": scenarios}, indent=2))


if __name__ == "__main__":
    main()
