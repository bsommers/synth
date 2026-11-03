"""Uncertainty quantification for Synth benchmark metrics. Pure standard library.

Proposed as `tools/stats.py`. Every metric this repo publishes (Precision, Recall, F1,
per-shape recall, flow-fidelity rate) is a binomial proportion estimated from a small
denominator. This module supplies the interval and test machinery so those numbers can
be reported with the uncertainty they actually carry.

Formulas (stated once, used everywhere):

  Wilson score interval for k successes in n trials at two-sided level 1-alpha
  (z = Phi^-1(1 - alpha/2)):

      centre = (k + z^2/2) / (n + z^2)
      half   = z / (n + z^2) * sqrt( k*(n-k)/n + z^2/4 )
      CI     = centre -/+ half

  Clopper-Pearson ("exact") interval, the inversion of the binomial test:

      lower = BetaInv(alpha/2;   k,   n-k+1)      (0 when k = 0)
      upper = BetaInv(1-alpha/2; k+1, n-k  )      (1 when k = n)

  Newcombe method 10 (square-and-add) for the difference of two INDEPENDENT proportions
  p1 - p2, using each arm's Wilson limits (l1,u1) and (l2,u2):

      lower = (p1 - p2) - sqrt( (p1-l1)^2 + (u2-p2)^2 )
      upper = (p1 - p2) + sqrt( (u1-p1)^2 + (p2-l2)^2 )

  Paired (same items) variant adds the observed correlation phi via Newcombe's
  correction term 2*phi*sqrt(...)*sqrt(...).

  Exact McNemar test for two scanners scored on the SAME gold findings, with b = items
  A caught and B missed, c = items B caught and A missed:

      p = 2 * P( X >= max(b,c) ),  X ~ Binomial(b+c, 1/2),  clipped to 1.

  Fisher's exact test for a 2x2 table of independent counts (hypergeometric tail sum).
"""
from __future__ import annotations

import math
from statistics import NormalDist

__all__ = [
    "z_for",
    "wilson_interval",
    "clopper_pearson_interval",
    "proportion_interval",
    "newcombe_diff_interval",
    "mcnemar_exact",
    "fisher_exact",
    "min_attainable_p_fisher",
    "min_attainable_p_mcnemar",
    "f1_interval_bootstrap",
    "firth_penalized_mle",
]

_ND = NormalDist()


def z_for(alpha: float = 0.05) -> float:
    """Two-sided normal quantile: z_for(0.05) == 1.959963..."""
    if not 0.0 < alpha < 1.0:
        raise ValueError("alpha must be in (0,1)")
    return _ND.inv_cdf(1.0 - alpha / 2.0)


# --------------------------------------------------------------------------- intervals
def wilson_interval(k: int, n: int, z: float | None = None, alpha: float = 0.05):
    """Wilson score interval. Returns (point, lower, upper).

    Preferred default: it has good coverage down to small n, never leaves [0,1], and
    unlike the normal (Wald) interval it is not degenerate at k=0 or k=n -- which is
    exactly where this corpus lives (0/1, 2/2, 4/4).
    """
    if n <= 0:
        raise ValueError("n must be positive")
    if not 0 <= k <= n:
        raise ValueError("need 0 <= k <= n")
    if z is None:
        z = z_for(alpha)
    p = k / n
    denom = n + z * z
    centre = (k + z * z / 2.0) / denom
    half = z / denom * math.sqrt(k * (n - k) / n + z * z / 4.0)
    lower = 0.0 if k == 0 else max(0.0, centre - half)
    upper = 1.0 if k == n else min(1.0, centre + half)
    return p, lower, upper


def _betacf(a: float, b: float, x: float) -> float:
    """Continued fraction for the incomplete beta function (Lentz's algorithm)."""
    tiny = 1e-300
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < tiny:
        d = tiny
    d = 1.0 / d
    h = d
    for m in range(1, 300):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < tiny:
            d = tiny
        c = 1.0 + aa / c
        if abs(c) < tiny:
            c = tiny
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < tiny:
            d = tiny
        c = 1.0 + aa / c
        if abs(c) < tiny:
            c = tiny
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-15:
            break
    return h


def betainc(a: float, b: float, x: float) -> float:
    """Regularized incomplete beta I_x(a,b)."""
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    lbeta = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
    front = math.exp(lbeta + a * math.log(x) + b * math.log1p(-x))
    if x < (a + 1.0) / (a + b + 2.0):
        return front * _betacf(a, b, x) / a
    return 1.0 - math.exp(lbeta + b * math.log1p(-x) + a * math.log(x)) * _betacf(b, a, 1.0 - x) / b


def betaincinv(a: float, b: float, y: float) -> float:
    """Inverse of betainc in x, by bisection. 60 iterations => ~1e-18 absolute."""
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2.0
        if betainc(a, b, mid) < y:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


def clopper_pearson_interval(k: int, n: int, alpha: float = 0.05):
    """Exact (conservative) binomial interval. Returns (point, lower, upper).

    Use when n < 10, where Wilson's coverage can dip below nominal; the two agree
    closely above that and Wilson is tighter.
    """
    if n <= 0:
        raise ValueError("n must be positive")
    if not 0 <= k <= n:
        raise ValueError("need 0 <= k <= n")
    lower = 0.0 if k == 0 else betaincinv(k, n - k + 1, alpha / 2.0)
    upper = 1.0 if k == n else betaincinv(k + 1, n - k, 1.0 - alpha / 2.0)
    return k / n, lower, upper


def proportion_interval(k: int, n: int, alpha: float = 0.05):
    """Repo policy: Clopper-Pearson below n=10, Wilson at or above it."""
    if n < 10:
        return clopper_pearson_interval(k, n, alpha) + ("clopper-pearson",)
    return wilson_interval(k, n, alpha=alpha) + ("wilson",)


def newcombe_diff_interval(k1, n1, k2, n2, alpha: float = 0.05, paired_phi: float | None = None):
    """95% interval for p1 - p2 (Newcombe method 10, square-and-add).

    paired_phi: when the two arms are the SAME items scored by two scanners, pass the
    observed phi (tetrachoric-style 2x2 correlation); the correction narrows the
    interval by the amount the pairing buys. Leave None for independent arms
    (e.g. one scanner's single_function vs its cross_file samples -- different findings).
    """
    p1, l1, u1 = wilson_interval(k1, n1, alpha=alpha)
    p2, l2, u2 = wilson_interval(k2, n2, alpha=alpha)
    d = p1 - p2
    a2 = (p1 - l1) ** 2 + (u2 - p2) ** 2
    b2 = (u1 - p1) ** 2 + (p2 - l2) ** 2
    if paired_phi is not None:
        a2 -= 2.0 * paired_phi * (p1 - l1) * (u2 - p2)
        b2 -= 2.0 * paired_phi * (u1 - p1) * (p2 - l2)
        a2, b2 = max(a2, 0.0), max(b2, 0.0)
    return d, max(-1.0, d - math.sqrt(a2)), min(1.0, d + math.sqrt(b2))


# ------------------------------------------------------------------------------- tests
def _binom_sf(k: int, n: int, p: float = 0.5) -> float:
    """P(X >= k) for X ~ Bin(n, p)."""
    if k <= 0:
        return 1.0
    if k > n:
        return 0.0
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))


def mcnemar_exact(b: int, c: int):
    """Exact McNemar test for paired binary outcomes on the same items.

    b = caught by A, missed by B.  c = caught by B, missed A.  Concordant items carry
    no information and are (correctly) ignored -- which is why the effective sample
    size of a paired scanner comparison is b+c, NOT the size of the gold set.

    Returns (p_value, n_discordant, min_attainable_p).
    """
    n = b + c
    if n == 0:
        return 1.0, 0, 1.0
    p = min(1.0, 2.0 * _binom_sf(max(b, c), n, 0.5))
    return p, n, min(1.0, 2.0 * 0.5 ** n)


def min_attainable_p_mcnemar(n_discordant: int) -> float:
    """Smallest two-sided p any McNemar result with this many discordant pairs can give."""
    if n_discordant <= 0:
        return 1.0
    return min(1.0, 2.0 * 0.5 ** n_discordant)


def fisher_exact(a: int, b: int, c: int, d: int) -> float:
    """Two-sided Fisher exact p for the 2x2 table [[a,b],[c,d]] of INDEPENDENT counts.

    Two-sided by the standard 'sum of tables no more probable than observed' rule.
    """
    n = a + b + c + d
    r1, c1 = a + b, a + c
    def prob(x):
        return (math.comb(r1, x) * math.comb(n - r1, c1 - x)) / math.comb(n, c1)
    lo, hi = max(0, c1 - (n - r1)), min(r1, c1)
    p_obs = prob(a)
    tol = p_obs * (1 + 1e-9)
    return min(1.0, sum(prob(x) for x in range(lo, hi + 1) if prob(x) <= tol))


def min_attainable_p_fisher(n1: int, n2: int) -> float:
    """Smallest attainable two-sided Fisher p for arm sizes n1, n2 (perfect separation).

    This is the floor on what ANY 2x2 comparison of these sizes can report. For the
    per-(class, shape) cells in this corpus (n <= 3) the floor is above 0.05, so no
    such comparison can ever be declared significant at alpha = 0.05.
    """
    return fisher_exact(n1, 0, 0, n2)


def firth_penalized_mle(k: int, n: int, penalty: float = 0.5) -> float:
    """Computes Firth-penalized log-odds estimate for binomial proportions.

    Firth's penalization (equivalent to Jeffreys prior Beta(1/2, 1/2) for binomial)
    adds a half-observation pseudo-count: (k + penalty) / (n + 2*penalty), preventing divergence
    at boundary counts k=0 or k=n.

    Returns logit(p_adj) = log(p_adj / (1.0 - p_adj)).
    """
    if n <= 0:
        raise ValueError("n must be positive")
    if not 0 <= k <= n:
        raise ValueError("need 0 <= k <= n")
    p_adj = (k + penalty) / (n + 2.0 * penalty)
    return math.log(p_adj / (1.0 - p_adj))


def f1_interval_bootstrap(tp, fp, fn, alpha=0.05, iters=20000, seed=0):
    """Percentile bootstrap interval for F1.

    F1 is a ratio of two dependent binomials, so it has no closed-form interval.
    Resample the TP/FP alert stream and the TP/FN gold stream independently.
    """
    import random
    rng = random.Random(seed)
    alerts, gold = tp + fp, tp + fn
    if alerts == 0 or gold == 0:
        return 0.0, 0.0, 0.0
    prec, rec = tp / alerts, tp / gold
    f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0.0
    draws = []
    for _ in range(iters):
        tp_a = sum(1 for _ in range(alerts) if rng.random() < prec)
        tp_g = sum(1 for _ in range(gold) if rng.random() < rec)
        p, r = tp_a / alerts, tp_g / gold
        draws.append(2 * p * r / (p + r) if p + r else 0.0)
    draws.sort()
    lo = draws[int((alpha / 2) * iters)]
    hi = draws[min(iters - 1, int((1 - alpha / 2) * iters))]
    return f1, lo, hi


def mcc(tp: int, fp: int, fn: int, tn: int) -> float:
    """Matthews Correlation Coefficient: (TP*TN - FP*FN) / sqrt((TP+FP)(TP+FN)(TN+FP)(TN+FN))."""
    num = tp * tn - fp * fn
    prod = (tp + fp) * (tp + fn) * (tn + fp) * (tn + fn)
    if prod <= 0:
        return 0.0
    den = math.sqrt(prod)
    return num / den


def mcc_cluster_bootstrap(clusters, alpha=0.05, iters=2000, seed=0):
    """Percentile cluster-bootstrap interval for MCC.

    MCC combines all four confusion cells, so it has no closed-form interval. Each cluster
    (one weakness class: its vulnerable and negative variants share structure) is one
    resampling unit, so correlated variants are not counted as independent evidence.

    `clusters` is a sequence of (tp, fp, fn, tn) tuples, one per class. Draws whose MCC is
    undefined (an empty marginal) score 0.0, the same convention as `mcc`, and are counted
    in `degenerate_draws`.
    """
    import random
    clusters = [tuple(c) for c in clusters]
    tp, fp, fn, tn = (sum(c[i] for c in clusters) for i in range(4))
    out = {
        "estimate": round(mcc(tp, fp, fn, tn), 4),
        "method": "cluster percentile bootstrap",
        "n_clusters": len(clusters),
        "iters": iters,
        "seed": seed,
    }
    if len(clusters) < 2:
        out.update(ci_low=None, ci_high=None, note="fewer than 2 clusters; interval undefined")
        return out
    rng = random.Random(seed)
    draws, degenerate = [], 0
    for _ in range(iters):
        t = [0, 0, 0, 0]
        for _ in clusters:
            c = clusters[rng.randrange(len(clusters))]
            for i in range(4):
                t[i] += c[i]
        if (t[0] + t[1]) * (t[0] + t[2]) * (t[3] + t[1]) * (t[3] + t[2]) <= 0:
            degenerate += 1
        draws.append(mcc(*t))
    draws.sort()
    out.update(
        ci_low=round(draws[int((alpha / 2) * iters)], 4),
        ci_high=round(draws[min(iters - 1, int((1 - alpha / 2) * iters))], 4),
        degenerate_draws=degenerate,
    )
    return out


def youden_j(tp: int, fp: int, fn: int, tn: int) -> float:
    """Youden's J statistic (Informedness): Sensitivity + Specificity - 1."""
    sens = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    spec = tn / (tn + fp) if (tn + fp) > 0 else 0.0
    return sens + spec - 1.0


def with_uncertainty(metrics: dict, level: float = 0.95, method: str = "auto", min_n: int = 0) -> dict:
    """Wraps TP/FP/FN metrics with precision/recall/F1 confidence intervals."""
    alpha = 1.0 - level
    tp = metrics.get("True_Positives", 0)
    fp = metrics.get("False_Positives", 0)
    fn = metrics.get("False_Negatives", 0)

    def cell(k: int, n: int):
        if n == 0:
            return {"k": k, "n": n, "estimate": None, "note": "empty denominator"}
        if n < min_n:
            return {
                "k": k,
                "n": n,
                "estimate": None,
                "suppressed": True,
                "note": f"n < --min-n ({min_n}); point estimate withheld",
            }
        if method == "wilson" or (method == "auto" and n >= 10):
            p, lo, hi = wilson_interval(k, n, alpha=alpha)
            m = "wilson"
        else:
            p, lo, hi = clopper_pearson_interval(k, n, alpha=alpha)
            m = "clopper-pearson"
        return {
            "k": k,
            "n": n,
            "estimate": round(p, 4),
            "ci_low": round(lo, 4),
            "ci_high": round(hi, 4),
            "ci_half_width": round((hi - lo) / 2.0, 4),
            "method": m,
            "quantum": round(1.0 / n, 4),
        }

    f1, f1lo, f1hi = f1_interval_bootstrap(tp, fp, fn, alpha=alpha, iters=2000)
    return {
        "level": level,
        "Precision": cell(tp, tp + fp),
        "Recall": cell(tp, tp + fn),
        "F1_Score": {
            "estimate": round(f1, 4),
            "ci_low": round(f1lo, 4),
            "ci_high": round(f1hi, 4),
            "method": "percentile bootstrap",
        },
    }


def cluster_effective_n(
    total_n: int = 0,
    cluster_size: float = 2.24,
    icc: float = 0.45,
    n_nominal: int | None = None,
    avg_cluster_size: float | None = None,
) -> dict:
    """Calculates cluster-adjusted effective sample size (Issue #42).

    Args:
        total_n: Nominal total sample count N
        cluster_size: Average cluster size m (e.g. variants sharing AST structure per class)
        icc: Intra-class correlation coefficient rho (default: 0.45 based on structural template reuse)
    """
    if n_nominal is not None:
        total_n = n_nominal
    if avg_cluster_size is not None:
        cluster_size = avg_cluster_size

    if total_n <= 0:
        return {
            "n_nominal": total_n,
            "nominal_n": total_n,
            "n_effective": 0.0,
            "effective_n": 0.0,
            "design_effect": 1.0,
            "icc": icc,
            "cluster_size": cluster_size,
        }
    design_effect = 1.0 + max(0.0, (cluster_size - 1.0)) * icc
    effective_n = total_n / design_effect
    eff_val = round(effective_n, 1)
    if eff_val.is_integer():
        eff_val = int(eff_val)
    return {
        "n_nominal": total_n,
        "nominal_n": total_n,
        "n_effective": eff_val,
        "effective_n": eff_val,
        "design_effect": round(design_effect, 3),
        "icc": round(icc, 3),
        "cluster_size": round(cluster_size, 2),
    }


def power_two_proportions(
    p1: float,
    p2: float,
    n_per_arm: int = 0,
    alpha: float = 0.05,
    n1: int | None = None,
    n2: int | None = None,
    n: int | None = None,
) -> dict:
    """Calculates statistical power (1 - beta) to detect difference between two proportions (Issue #29)."""
    if n1 is not None:
        n_per_arm = n1
    elif n is not None:
        n_per_arm = n

    if n_per_arm <= 0 or p1 == p2:
        return {
            "p1": p1,
            "p2": p2,
            "n_per_arm": n_per_arm,
            "alpha": alpha,
            "power": 0.0,
            "statistical_power": 0.0,
        }
    z_alpha = z_for(alpha)
    p_bar = (p1 + p2) / 2.0
    q_bar = 1.0 - p_bar
    se_null = math.sqrt(2.0 * p_bar * q_bar / n_per_arm)
    se_alt = math.sqrt((p1 * (1.0 - p1) + p2 * (1.0 - p2)) / n_per_arm)
    if se_alt == 0:
        pwr = 1.0
    else:
        delta = abs(p1 - p2)
        z_beta = (delta - z_alpha * se_null) / se_alt
        pwr = _ND.cdf(z_beta)
    return {
        "p1": p1,
        "p2": p2,
        "n_per_arm": n_per_arm,
        "alpha": alpha,
        "power": round(pwr, 4),
        "statistical_power": round(pwr, 4),
    }


def macro_average_metrics(per_class_metrics: dict[str, dict[str, Any]]) -> dict:
    """Computes unweighted macro-averaged precision, recall, and F1 across CWE classes (Issue #37)."""
    if not per_class_metrics:
        return {
            "macro_precision": 0.0,
            "macro_recall": 0.0,
            "macro_f1": 0.0,
            "class_count": 0,
            "Macro_Precision": 0.0,
            "Macro_Recall": 0.0,
            "Macro_F1_Score": 0.0,
            "num_families": 0,
        }
    
    recalls = []
    precisions = []
    for cls, m in per_class_metrics.items():
        rec = m.get("recall", m.get("Recall", 0.0))
        prec = m.get("precision", m.get("Precision", 0.0))
        recalls.append(rec)
        precisions.append(prec)

    macro_rec = sum(recalls) / len(recalls) if recalls else 0.0
    macro_prec = sum(precisions) / len(precisions) if precisions else 0.0
    macro_f1 = (2 * macro_prec * macro_rec / (macro_prec + macro_rec)) if (macro_prec + macro_rec) > 0 else 0.0

    return {
        "macro_precision": round(macro_prec, 4),
        "macro_recall": round(macro_rec, 4),
        "macro_f1": round(macro_f1, 4),
        "class_count": len(per_class_metrics),
        "Macro_Precision": round(macro_prec, 4),
        "Macro_Recall": round(macro_rec, 4),
        "Macro_F1_Score": round(macro_f1, 4),
        "num_families": len(per_class_metrics),
    }


def main() -> int:
    import argparse
    import json
    import sys

    parser = argparse.ArgumentParser(description="Uncertainty quantification & statistical confidence tools")
    parser.add_argument("--k", type=int, help="Success count")
    parser.add_argument("--n", type=int, help="Sample size")
    parser.add_argument("--alpha", type=float, default=0.05, help="Significance level (default: 0.05 for 95%% CI)")
    parser.add_argument("--mcnemar", nargs=2, type=int, metavar=("B", "C"), help="Compute McNemar exact test for B, C discordant pairs")
    parser.add_argument("--effective-n", nargs="+", type=float, metavar="ARGS", help="Compute cluster-adjusted effective sample size (N [cluster_size] [icc])")
    parser.add_argument("--power", nargs="+", type=float, metavar="ARGS", help="Compute power for p1, p2 with N samples per arm")
    args = parser.parse_args()

    if args.k is not None and args.n is not None:
        p, lo, hi = wilson_interval(args.k, args.n, alpha=args.alpha)
        cp_p, cp_lo, cp_hi = clopper_pearson_interval(args.k, args.n, alpha=args.alpha)
        res = {
            "k": args.k,
            "n": args.n,
            "point_estimate": round(p, 4),
            "wilson_95_ci": [round(lo, 4), round(hi, 4)],
            "clopper_pearson_95_ci": [round(cp_lo, 4), round(cp_hi, 4)],
            "quantum": round(1.0 / args.n, 4),
        }
        print(json.dumps(res, indent=2))
        return 0
    elif args.mcnemar:
        b, c = args.mcnemar
        p_val, n_disc, min_p = mcnemar_exact(b, c)
        res = {
            "b_discordant": b,
            "c_discordant": c,
            "total_discordant": n_disc,
            "two_sided_p_value": round(p_val, 6),
            "min_attainable_p": round(min_p, 6),
        }
        print(json.dumps(res, indent=2))
        return 0
    elif args.effective_n:
        vals = args.effective_n
        total_n = int(vals[0])
        cluster_size = float(vals[1]) if len(vals) > 1 else 2.24
        icc = float(vals[2]) if len(vals) > 2 else 0.45
        res = cluster_effective_n(total_n, cluster_size, icc)
        print(json.dumps(res, indent=2))
        return 0
    elif args.power:
        vals = args.power
        p1 = float(vals[0])
        p2 = float(vals[1])
        n = int(vals[2])
        alpha = args.alpha
        if len(vals) > 3:
            if vals[3] < 1.0:
                alpha = float(vals[3])
            else:
                n = int((int(vals[2]) + int(vals[3])) / 2)
        res = power_two_proportions(p1, p2, n, alpha=alpha)
        print(json.dumps(res, indent=2))
        return 0
    else:
        parser.print_help()
        return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())

