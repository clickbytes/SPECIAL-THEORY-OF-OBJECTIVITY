"""Result-blind statistical primitives for MG-REL-05.

Rows are independent whole-history blocks. Columns are paired measurements,
roots, sizes, and arms; resampling is always over rows as an intact unit.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Sequence

import numpy as np
from scipy.stats import beta, binom, norm

MIN_BOOTSTRAP = 10_000
MIN_CONFIRM = 32
MIN_BLIND = 32


def clopper_pearson_lower(successes: int, trials: int, alpha: float = .05) -> float:
    """Exact one-sided (1-alpha) lower binomial success bound."""
    if not (isinstance(successes, (int, np.integer)) and isinstance(trials, (int, np.integer))):
        raise TypeError("successes and trials must be integers")
    if trials < 1 or successes < 0 or successes > trials or not 0 < alpha < 1:
        raise ValueError("require 0 <= successes <= trials, trials > 0, and 0 < alpha < 1")
    return 0.0 if successes == 0 else float(beta.ppf(alpha, successes, trials - successes + 1))


def _matrix(values: np.ndarray) -> np.ndarray:
    a = np.asarray(values, dtype=float)
    if a.ndim == 1:
        a = a[:, None]
    if a.ndim != 2 or a.shape[0] < 2 or a.shape[1] < 1:
        raise ValueError("values must be a blocks x contrasts array with at least two blocks")
    return a


@dataclass(frozen=True)
class BootstrapResult:
    estimate: np.ndarray
    lower: np.ndarray
    upper: np.ndarray
    simultaneous_critical: float
    complete_blocks: int
    missing_blocks: int
    replicates: int
    method: str = "whole-history max-|t| percentile bootstrap"


def paired_block_bootstrap(values: np.ndarray, *, alpha: float = .05,
                           replicates: int = 10_000, seed: int = 800,
                           statistic: Callable[[np.ndarray], np.ndarray] | None = None) -> BootstrapResult:
    """Simultaneous intervals for paired contrasts, retaining each row intact.

    Any row with one or more missing/censored contrasts is excluded from the
    complete-case continuous estimate and its count is returned explicitly.
    No column-wise resampling or imputation is performed.
    """
    a = _matrix(values)
    if replicates < MIN_BOOTSTRAP:
        raise ValueError(f"replicates must be >= {MIN_BOOTSTRAP}")
    if not 0 < alpha < 1:
        raise ValueError("alpha must be between zero and one")
    complete = np.isfinite(a).all(axis=1)
    x = a[complete]
    if len(x) < 2:
        raise ValueError("fewer than two complete whole-history blocks")
    stat = statistic or (lambda z: np.mean(z, axis=0))
    est = np.atleast_1d(np.asarray(stat(x), dtype=float))
    if est.shape != (a.shape[1],):
        raise ValueError("statistic must return one value per contrast")
    rng = np.random.default_rng(seed)
    boot = np.empty((replicates, a.shape[1]))
    for b in range(replicates):
        boot[b] = np.atleast_1d(stat(x[rng.integers(0, len(x), len(x))]))
    se = np.std(boot, axis=0, ddof=1)
    scale = np.where(se > 0, se, 1.0)
    maxdev = np.max(np.abs((boot - est) / scale), axis=1)
    critical = float(np.quantile(maxdev, 1 - alpha, method="higher"))
    return BootstrapResult(est, est-critical*se, est+critical*se, critical,
                           int(complete.sum()), int((~complete).sum()), replicates)


def holm_adjust(p_values: Sequence[float]) -> np.ndarray:
    """Holm step-down familywise adjusted p-values, in input order."""
    p = np.asarray(p_values, dtype=float)
    if p.ndim != 1 or np.any(~np.isfinite(p)) or np.any((p < 0) | (p > 1)):
        raise ValueError("p-values must be a finite vector in [0,1]")
    m = len(p)
    order = np.argsort(p, kind="stable")
    adj_sorted = np.maximum.accumulate((m - np.arange(m)) * p[order])
    out = np.empty(m)
    out[order] = np.minimum(1, adj_sorted)
    return out


def equivalence_by_containment(lower: float, upper: float, margin: float) -> bool:
    """Return true only when the full simultaneous interval lies in ±margin."""
    if not (np.isfinite(lower) and np.isfinite(upper) and margin > 0 and lower <= upper):
        raise ValueError("finite ordered bounds and positive margin required")
    return bool(lower > -margin and upper < margin)


def equivalence_power(*, n: int, sd: float, margin: float, true_effect: float = 0.0,
                      alpha_family: float = .05, family_size: int = 1,
                      simulations: int = 20_000, seed: int = 802) -> float:
    """Simulated power for interval-containment equivalence across a family.

    Uses a Bonferroni simultaneous normal interval, conservative relative to
    the preregistered Holm family, and requires every family member to pass.
    """
    if n < MIN_CONFIRM or sd <= 0 or margin <= 0 or family_size < 1 or simulations < 1000:
        raise ValueError("invalid equivalence power inputs; n must be >=32")
    crit=norm.ppf(1-alpha_family/(2*family_size)); se=sd/np.sqrt(n)
    rng=np.random.default_rng(seed)
    estimates=rng.normal(true_effect,se,size=(simulations,family_size))
    passed=(estimates-crit*se > -margin)&(estimates+crit*se < margin)
    return float(np.mean(np.all(passed,axis=1)))


def exact_binomial_success_power(*, n: int, success_probability: float,
                                 target_lower_bound: float, alpha: float = .05) -> float:
    """Probability exact CP lower bound reaches target, under declared p."""
    if n < MIN_CONFIRM or not 0 <= success_probability <= 1 or not 0 < target_lower_bound < 1:
        raise ValueError("invalid binomial power inputs; n must be >=32")
    passing=next((k for k in range(n+1) if clopper_pearson_lower(k,n,alpha)>=target_lower_bound),n+1)
    return 0.0 if passing>n else float(binom.sf(passing-1,n,success_probability))


@dataclass(frozen=True)
class FamilyPowerPlan:
    confirm_n: int
    blind_n: int
    rejection_power: float
    equivalence_power: float
    binomial_power: float
    target_family_power: float
    status: str


def combined_family_power_plan(*, pilot_sd: Sequence[float], target_effect: Sequence[float],
                               equivalence_sd: float, equivalence_margin: float,
                               equivalence_effect: float, success_probability: float,
                               success_lower_bound: float, target_power: float = .90,
                               alpha_family: float = .05, min_confirm: int = MIN_CONFIRM,
                               blind_n: int = MIN_BLIND, max_n: int = 4096,
                               simulations: int = 10_000, seed: int = 803) -> FamilyPowerPlan:
    """Size to the hardest declared rejection, equivalence, or G1 family."""
    if min_confirm < MIN_CONFIRM or blind_n < MIN_BLIND: raise ValueError('32+32 minimum required')
    if not 0 < target_power < 1: raise ValueError('target_power must be in (0,1)')
    rng=np.random.default_rng(seed); sd=np.asarray(pilot_sd,float); effects=np.asarray(target_effect,float)
    if sd.shape!=effects.shape or sd.ndim!=1 or not len(sd) or np.any(sd<=0) or not np.isfinite(sd).all() or not np.isfinite(effects).all():
        raise ValueError('finite paired rejection SD and effect vectors required')
    chosen=None; powers=(0.,0.,0.)
    for n in range(min_confirm,max_n+1):
        z=rng.normal(effects/(sd/np.sqrt(n)),1,size=(simulations,len(sd)))
        crit=norm.ppf(1-alpha_family/(2*len(sd)))
        rejection=float(np.mean(np.all(np.abs(z)>crit,axis=1)))
        equiv=equivalence_power(n=n,sd=equivalence_sd,margin=equivalence_margin,
            true_effect=equivalence_effect,alpha_family=alpha_family,family_size=len(sd),
            simulations=simulations,seed=seed+n)
        exact=exact_binomial_success_power(n=n,success_probability=success_probability,
            target_lower_bound=success_lower_bound,alpha=alpha_family)
        powers=(rejection,equiv,exact)
        if min(powers)>=target_power: chosen=n;break
    if chosen is None: chosen=max_n
    status='TARGET_REACHED' if min(powers)>=target_power else 'TARGET_NOT_REACHED_WITHIN_MAX_N'
    return FamilyPowerPlan(chosen,max(blind_n,chosen),*powers,target_power,status)


@dataclass(frozen=True)
class PowerPlan:
    confirm_n: int
    blind_n: int
    estimated_family_power: float | None
    alpha_family: float
    target_family_power: float
    numeric_power_status: str
    simulations: int


def power_sample_size(*, pilot_sd: Sequence[float] | None, target_effect: Sequence[float],
                      pilot_vectors: np.ndarray | None = None,
                      alpha_family: float = .05, target_power: float = .90,
                      min_confirm: int = MIN_CONFIRM, blind_n: int = MIN_BLIND,
                      max_n: int = 4096, simulations: int = 20_000,
                      seed: int = 801) -> PowerPlan:
    """Outcome-blind normal-vector planning interface with Holm family control.

    Inputs must be frozen paired pilot vectors (preferred), or marginal SDs,
    and preregistered effects. Paired vectors preserve empirical covariance.
    ``pilot_sd=None`` reports numeric power unknown; it never invents variance
    or lowers the fixed confirmation/blind minima.
    """
    if min_confirm < MIN_CONFIRM or blind_n < MIN_BLIND:
        raise ValueError("protocol minimums are 32 confirm and 32 blind blocks")
    if not 0 < alpha_family < 1 or not 0 < target_power < 1 or simulations < 1000:
        raise ValueError("invalid alpha/power or too few simulations")
    effects = np.asarray(target_effect, dtype=float)
    if effects.ndim != 1 or len(effects) == 0 or np.any(~np.isfinite(effects)):
        raise ValueError("target_effect must be a finite nonempty vector")
    if pilot_vectors is not None:
        pv = _matrix(pilot_vectors)
        if pv.shape[1] != len(effects) or not np.isfinite(pv).all():
            raise ValueError("pilot_vectors must be complete whole-history rows matching target_effect")
        centered = pv - pv.mean(axis=0)
        sd = np.std(centered, axis=0, ddof=1)
    elif pilot_sd is None:
        return PowerPlan(min_confirm, blind_n, None, alpha_family, target_power,
                         "UNKNOWN_NO_PILOT_VARIANCE", simulations)
    else:
        sd = np.asarray(pilot_sd, dtype=float)
    if sd.shape != effects.shape or np.any(~np.isfinite(sd)) or np.any(sd <= 0):
        raise ValueError("pilot_sd must provide positive finite SD for every contrast")
    rng = np.random.default_rng(seed)
    # Conservative Bonferroni critical value upper-bounds Holm rejection
    # thresholds and therefore supplies a transparent familywise power target.
    m = len(sd)
    crit = norm.ppf(1 - alpha_family / (2*m))
    for n in range(min_confirm, max_n + 1):
        if pilot_vectors is not None:
            ix = rng.integers(0, len(centered), size=(simulations, n))
            means = centered[ix].mean(axis=1) + effects
            ses = sd / np.sqrt(n)
            z = means / ses
        else:
            z = rng.normal(effects / (sd / np.sqrt(n)), 1, size=(simulations, m))
        # Two-sided tests; a rejection in each required primary contrast is
        # family success (joint power), with a conservative Bonferroni cutoff.
        success = np.all(np.abs(z) > crit, axis=1)
        power = float(success.mean())
        if power >= target_power:
            return PowerPlan(n, max(blind_n, n), power, alpha_family, target_power,
                             "SIMULATED_FROM_FROZEN_PAIRED_VECTORS" if pilot_vectors is not None
                             else "SIMULATED_FROM_FROZEN_PILOT_SD", simulations)
    return PowerPlan(max_n, max(blind_n, max_n), power, alpha_family, target_power,
                     "TARGET_NOT_REACHED_WITHIN_MAX_N", simulations)
