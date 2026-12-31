"""Confirmatory tests of ADR 0018: non-inferiority to the official forecast with a sequence
block bootstrap (one primary hypothesis since 2026-10-31, ADR 0018 decision 15; Holm across
the primary models when there are several). Pure functions on
per-cell score differences (dS = S(model) - S(official), primary score, ADR 0015); loading and
the snooping guard stay with the callers (laf.splits, ADR 0013).
"""

from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

# The margin, in nats per cell of the probability score (Tyler, 2026-11-11). If the official
# probability were the truth, a forecaster at half or double it would lose 0.006 to 0.012 on
# test A's cells and one constant probability for every cell at least 0.031: 0.02 lets the
# first through and keeps the second out. 0.05 and 0.10 are the registered sensitivity margins.
DELTA = 0.02
SENSITIVITY_MARGINS = (0.05, 0.10)
B = 10_000
SEED = 20261031


def sequence_effects(cells: pd.DataFrame) -> pd.Series:
    """Mean dS per sequence: every cell of a sequence counts once, sequences equally."""
    return cells.groupby("sequence_id")["d"].mean()


def noninferiority(
    effects: np.ndarray, delta: float = DELTA, alpha: float = 0.05, b: int = B, seed: int = SEED,
    method: str = "student", strata: np.ndarray | None = None,
    clusters: np.ndarray | None = None,
) -> dict:  # fmt: skip
    """H0: mean dS >= delta against H1: mean dS < delta (the model is not worse by delta or
    more), with resampled sequences.

    `method="student"` (registered, ADR 0018 decision 8): bootstrap-t. T* = (mean* - mean) /
    se*, the upper bound is mean - q_alpha(T*) se, and the p-value is the share of T* at or below
    (mean - delta) / se. `method="percentile"`: the (1 - alpha) quantile of the bootstrap means,
    and the share of them at or above delta. Either way p <= alpha and upper < delta agree, and
    `p_sup` tests H0: mean dS >= 0. Superiority: the upper bound is below 0.

    `strata` (one label per sequence; test B's retrospective and prospective parts) resamples
    each stratum separately at its own size, with the stratified standard error
    sqrt(sum_h (n_h/n)^2 s_h^2 / n_h). Strata with fewer than two sequences cannot give a
    spread, so then all sequences are resampled together.

    `clusters` (one label per sequence; `sequence_clusters`) resamples whole clusters of
    neighboring sequences instead of single sequences, a sensitivity analysis for dependence
    between sequences (prereg v2 section 6). The estimand is unchanged."""
    x = np.asarray(effects, dtype=float)
    n = len(x)
    if clusters is not None and len(np.unique(clusters)) < n:
        if method != "student" or strata is not None:
            raise ValueError("clusters take the registered bootstrap-t, without strata")
        return _clustered(x, np.asarray(clusters), delta, alpha, b, seed)
    if strata is not None:
        labels = np.asarray(strata)
        levels = np.unique(labels)
        if len(levels) > 1 and all(int(np.sum(labels == h)) >= 2 for h in levels):
            if method != "student":  # the registered bound; no stratified percentile variant
                raise ValueError("strata take the registered bootstrap-t (method='student')")
            return _stratified(x, labels, levels, delta, alpha, b, seed)
    if n < 2:  # no spread to estimate from one sequence (or none): no claim
        return {"sequences": n, "mean": float(x.mean()) if n else float("nan"),
                "upper": float("inf"), "p": 1.0, "p_sup": 1.0,
                "noninferior": False, "superior": False}  # fmt: skip
    mean = float(x.mean())
    rng = np.random.default_rng(seed)
    draws = x[rng.integers(0, n, size=(b, n))]
    boot = draws.mean(axis=1)
    if method == "percentile":
        p = (1 + int(np.sum(boot >= delta))) / (b + 1)
        p_sup = (1 + int(np.sum(boot >= 0.0))) / (b + 1)
        upper = float(np.quantile(boot, 1 - alpha))
    elif method == "student":
        se = float(x.std(ddof=1)) / np.sqrt(n)
        se_b = draws.std(axis=1, ddof=1) / np.sqrt(n)
        diff = boot - mean
        # a resample with no spread keeps the direction of its difference: T* = +-inf (0 if none)
        degenerate = np.where(diff > 0, np.inf, np.where(diff < 0, -np.inf, 0.0))
        t = np.where(se_b > 0, diff / np.where(se_b > 0, se_b, 1.0), degenerate)
        if not np.isfinite(se) or se == 0:  # no spread to estimate: no claim
            upper, p, p_sup = float("inf"), 1.0, 1.0
        else:
            # an order statistic (no interpolation), so infinite T* stay infinite
            upper = float(mean - np.quantile(t, alpha, method="inverted_cdf") * se)
            p = (1 + int(np.sum(t <= (mean - delta) / se))) / (b + 1)
            p_sup = (1 + int(np.sum(t <= mean / se))) / (b + 1)
    else:
        raise ValueError(f"unknown method {method!r}")
    return {
        "sequences": n, "mean": mean, "upper": upper, "p": p, "p_sup": p_sup,
        "noninferior": upper < delta, "superior": upper < 0,
    }  # fmt: skip


def _clustered(x, labels, delta, alpha, b, seed) -> dict:
    """The bootstrap-t of `noninferiority` with whole clusters resampled. The mean over
    sequences is a ratio of cluster totals, sum(s_g) / sum(m_g), and its standard error is the
    linearized one, sqrt(G / (G - 1) * sum((s_g - mean * m_g)^2)) / sum(m_g), in the sample
    and in every resample."""
    _, inverse = np.unique(labels, return_inverse=True)
    s = np.bincount(inverse, weights=x)  # cluster totals
    m = np.bincount(inverse).astype(float)  # cluster sizes
    g, n = len(s), len(x)
    mean = float(x.mean())
    if g < 2:  # one cluster: no spread between clusters, no claim
        return {"sequences": n, "mean": mean, "upper": float("inf"), "p": 1.0, "p_sup": 1.0,
                "noninferior": False, "superior": False, "clusters": g}  # fmt: skip

    def se_of(tot, size, centre):
        r = tot - centre * size
        return np.sqrt(g / (g - 1) * np.sum(r * r, axis=-1)) / np.sum(size, axis=-1)

    se = float(se_of(s, m, mean))
    idx = np.random.default_rng(seed).integers(0, g, size=(b, g))
    sb, mb = s[idx], m[idx]
    boot = sb.sum(axis=1) / mb.sum(axis=1)
    se_b = se_of(sb, mb, boot[:, None])
    diff = boot - mean
    degenerate = np.where(diff > 0, np.inf, np.where(diff < 0, -np.inf, 0.0))
    t = np.where(se_b > 0, diff / np.where(se_b > 0, se_b, 1.0), degenerate)
    if not np.isfinite(se) or se == 0:
        upper, p, p_sup = float("inf"), 1.0, 1.0
    else:
        upper = float(mean - np.quantile(t, alpha, method="inverted_cdf") * se)
        p = (1 + int(np.sum(t <= (mean - delta) / se))) / (b + 1)
        p_sup = (1 + int(np.sum(t <= mean / se))) / (b + 1)
    return {
        "sequences": n, "mean": mean, "upper": upper, "p": p, "p_sup": p_sup,
        "noninferior": upper < delta, "superior": upper < 0, "clusters": g,
    }  # fmt: skip


CLUSTER_KM, CLUSTER_DAYS = 100.0, 30.0


def sequence_clusters(
    sequences: pd.DataFrame, km: float = CLUSTER_KM, days: float = CLUSTER_DAYS
) -> dict[str, int]:
    """Sequence ID -> cluster label: mainshocks within `km` and `days` of each other are
    joined, and so are their neighbors' neighbors (single linkage). The rule uses mainshock
    locations and times only, no outcome (prereg v2 section 6)."""
    from laf.catalog import haversine_km

    s = sequences.reset_index(drop=True)
    parent = list(range(len(s)))

    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    lat, lon, t = s["lat"].to_numpy(), s["lon"].to_numpy(), s["origin_ms"].to_numpy()
    for i in range(len(s)):
        near = (haversine_km(lat[i], lon[i], lat[i + 1:], lon[i + 1:]) <= km) & (
            np.abs(t[i + 1:] - t[i]) <= days * 86_400_000)  # fmt: skip
        for j in np.flatnonzero(near) + i + 1:
            parent[find(int(j))] = find(i)
    return {sid: find(i) for i, sid in enumerate(s["sequence_id"])}


def _stratified(x, labels, levels, delta, alpha, b, seed) -> dict:
    """The bootstrap-t of `noninferiority` with stratified resampling."""
    groups = [x[labels == h] for h in levels]
    n = len(x)
    rng = np.random.default_rng(seed)
    draws = [g[rng.integers(0, len(g), size=(b, len(g)))] for g in groups]
    mean = float(x.mean())
    boot = np.concatenate(draws, axis=1).mean(axis=1)

    def se_of(parts, axis=None):
        return np.sqrt(sum((len(g) / n) ** 2 * np.var(d, axis=axis, ddof=1) / len(g)
                           for g, d in zip(groups, parts, strict=True)))  # fmt: skip

    se = float(se_of(groups))
    se_b = se_of(draws, axis=1)
    diff = boot - mean
    degenerate = np.where(diff > 0, np.inf, np.where(diff < 0, -np.inf, 0.0))
    t = np.where(se_b > 0, diff / np.where(se_b > 0, se_b, 1.0), degenerate)
    if not np.isfinite(se) or se == 0:
        upper, p, p_sup = float("inf"), 1.0, 1.0
    else:
        upper = float(mean - np.quantile(t, alpha, method="inverted_cdf") * se)
        p = (1 + int(np.sum(t <= (mean - delta) / se))) / (b + 1)
        p_sup = (1 + int(np.sum(t <= mean / se))) / (b + 1)
    return {
        "sequences": n, "mean": mean, "upper": upper, "p": p, "p_sup": p_sup,
        "noninferior": upper < delta, "superior": upper < 0, "strata": len(levels),
    }  # fmt: skip


def size(
    effects: np.ndarray, n: int, delta: float = DELTA, alpha: float = 0.025, sims: int = 2000,
    b: int = 2000, seed: int = SEED, method: str = "student", truth: float | None = None,
) -> float:  # fmt: skip
    """Simulated size of the test: draw `n` sequence effects with replacement from `effects`
    shifted so their mean is exactly delta (H0 true at its boundary), apply the test, and
    return the share of false non-inferiority claims. Before the freeze, a level is calibrated
    wherever this exceeds 0.03 (ADR 0018 decision 8).

    `truth` shifts the mean there instead: at the effects' own mean the share of claims is the
    power at the development estimate (prereg v2 section 2)."""
    x = np.asarray(effects, dtype=float)
    x = x - x.mean() + (delta if truth is None else truth)
    rng = np.random.default_rng(seed)
    hits = 0
    for i in range(sims):
        sample = x[rng.integers(0, len(x), size=n)]
        r = noninferiority(sample, delta, alpha, b, seed + 1 + i, method)
        hits += r["noninferior"]
    return hits / sims


def holm_levels(p_values: dict[str, float], alpha: float = 0.05) -> dict[str, float]:
    """The level at which Holm tests each hypothesis: alpha / (m - k) for the k-th smallest
    p-value (k from 0)."""
    m = len(p_values)
    ranked = sorted(p_values.items(), key=lambda kv: kv[1])
    return {name: alpha / (m - k) for k, (name, _) in enumerate(ranked)}


def holm(p_values: dict[str, float], alpha: float = 0.05) -> dict[str, bool]:
    """Holm's step-down rejections: the k-th smallest p-value is tested at alpha / (m - k + 1),
    and testing stops at the first non-rejection."""
    m, out, go = len(p_values), {}, True
    for k, (name, p) in enumerate(sorted(p_values.items(), key=lambda kv: kv[1])):
        go = go and p <= alpha / (m - k)
        out[name] = go
    return out


def robust(
    effects: np.ndarray, b: int = B, seed: int = SEED, strata: np.ndarray | None = None
) -> dict:
    """Reported beside the mean (ADR 0018): the 10% trimmed mean and the median, each with a
    95% sequence-bootstrap interval. `strata` (test B's two parts) resamples each part at its
    own size, with `noninferiority`'s rule: all together if a part has fewer than two."""
    x = np.asarray(effects, dtype=float)
    order = np.argsort(x, kind="stable")
    x, groups = x[order], [np.arange(len(x))]
    if strata is not None:
        labels = np.asarray(strata)[order]
        parts = [np.flatnonzero(labels == h) for h in np.unique(labels)]
        groups = parts if all(len(p) >= 2 for p in parts) else groups
    rng = np.random.default_rng(seed)
    picks = [g[rng.integers(0, len(g), size=(b, len(g)))] for g in groups]
    draws = np.sort(x[np.concatenate(picks, axis=1)], axis=1)
    k = int(0.1 * len(x))

    def trim(a: np.ndarray) -> np.ndarray:
        return a[..., k : a.shape[-1] - k].mean(axis=-1)

    t, med = trim(draws), np.median(draws, axis=1)
    return {
        "trimmed_mean": float(trim(x)), "trimmed_lo": float(np.quantile(t, 0.025)),
        "trimmed_hi": float(np.quantile(t, 0.975)), "median": float(np.median(x)),
        "median_lo": float(np.quantile(med, 0.025)), "median_hi": float(np.quantile(med, 0.975)),
    }  # fmt: skip


def decide(
    effects: np.ndarray, delta: float = DELTA, alpha: float = 0.05,
    strata: np.ndarray | None = None,
) -> dict:  # fmt: skip
    """The registered decision rule (prereg v2 section 2, decision 25): `supported` if the upper
    bound is below delta, `inferior` if the lower bound is above it, `inconclusive` otherwise.
    The lower bound is at the same one-sided level: the upper bound of the negated effects, on
    the same resamples."""
    x = np.asarray(effects, dtype=float)
    t = noninferiority(x, delta, alpha=alpha, strata=strata)
    lower = -noninferiority(-x, -delta, alpha=alpha, strata=strata)["upper"]
    if len(x) >= 2 and np.ptp(x) == 0:
        # identical effects give no spread, so no bound: they never support non-inferiority
        # (ties), but a constant deficit above the margin, as when every answer is invalid, is
        # inferior
        lower = float(x[0]) if x[0] > delta else lower
    return t | {"lower": lower, "status": _status(t["noninferior"], lower, delta)}


WORSE_INSIDE = "supported, worse inside the margin"
WORSE_UNBOUNDED = "inconclusive, worse than the official forecast"


def _status(supported: bool, lower: float, delta: float) -> str:
    """Section 2's labels. A row whose lower bound is above 0 says so on either side of the
    margin: the model is measurably worse than the official forecast, and the study either
    bounds that deficit inside the margin or cannot."""
    if supported:
        return WORSE_INSIDE if lower > 0 else "supported"
    if lower > delta:
        return "inferior"
    return WORSE_UNBOUNDED if lower > 0 else "inconclusive"


TEST_COLUMNS = ("upper", "lower", "status", "p", "p_sup", "noninferior", "superior")
# what a row without a verdict leaves empty: it keeps its estimate and its bounds
VERDICT_COLUMNS = ("status", "p", "p_sup", "noninferior", "superior")


def report(
    cells: pd.DataFrame, primary: tuple[str, ...], delta: float = DELTA,
    descriptive: tuple[str, ...] = (), unlabeled: tuple[str, ...] = (),
) -> pd.DataFrame:  # fmt: skip
    """One row per model: the non-inferiority test and the robust summaries. `unlabeled` models
    keep their estimate and bounds and get no verdict (status, noninferior, superior).

    The co-primary models (`primary`) are Holm-corrected, and their bound (`upper`) is reported
    at the level Holm tests them at (0.025 or 0.05). Superiority over the official forecast is a
    separate Holm family across the co-primary models, each tested only after its
    non-inferiority is supported. Other models are tested at 0.05 alone.

    The registered design has one primary model (prereg v2 section 2), for which Holm's level
    is the nominal 0.05: nothing is corrected."""
    effects = {m: sequence_effects(g).to_numpy() for m, g in cells.groupby("model")}
    rows = {m: decide(e, delta) | robust(e) for m, e in effects.items()}
    missing = [m for m in primary if m not in rows]
    if missing:  # a smaller Holm family would test the rest at a looser level
        raise ValueError(f"primary results missing: {missing}")
    p_ni = {m: rows[m]["p"] for m in primary}
    levels, rej = holm_levels(p_ni), holm(p_ni)
    sup = holm({m: rows[m]["p_sup"] for m in primary})
    for m in primary:  # the bound at the model's Holm level
        at = decide(effects[m], delta, alpha=levels[m])
        rows[m] |= {"holm_level": levels[m], "upper": at["upper"], "lower": at["lower"],
                    "status": _status(rej[m], at["lower"], delta)}  # fmt: skip
        rows[m]["noninferior"] = rej[m]
        rows[m]["superior"] = bool(rej[m] and sup[m])
    for m in rows:
        if m not in primary:
            rows[m]["superior"] = bool(rows[m]["noninferior"] and rows[m]["superior"])
        if m in descriptive:  # no test for descriptive models (prereg v2 section 2)
            rows[m] |= dict.fromkeys(TEST_COLUMNS)
        elif m in unlabeled:  # an estimate with its interval: the test's size is not controlled
            rows[m] |= dict.fromkeys(VERDICT_COLUMNS)
    out = pd.DataFrame.from_dict(rows, orient="index")
    out["co_primary"] = out.index.isin(primary)
    out["holm_noninferior"] = [rej.get(m) for m in out.index]
    return out.rename_axis("model").reset_index()


# Robustness check (ADR 0018 decision 6): a hierarchical model with sequence and issue random
# effects, window and elapsed-time stratum as fixed effects (sum coding, so the intercept is the
# mean over their levels). Normal random effects misfit heavy tails; the bootstrap stays primary.
STRATA = ((1.0, "under 1 day"), (7.0, "1 to 7 days"), (float("inf"), "7 days or more"))


def stratum(elapsed_days: float) -> str:
    return next(name for upper, name in STRATA if elapsed_days < upper)


def hierarchical(cells: pd.DataFrame, delta: float = DELTA, alpha: float = 0.05) -> dict:
    """dS_ijk = mu + u_i + v_ij + e_ijk (sequence i, issue j, window k), REML. `cells` needs
    sequence_id, issue_id, window, stratum and d. Non-inferior when mu's one-sided (1 - alpha)
    Wald bound is below delta. A fit that fails (a singular design on a small set, say) is
    reported in `hier_error` with no estimate, never fatal (prereg v2 section 6)."""
    import warnings

    import statsmodels.formula.api as smf
    from scipy import stats

    fixed = [f"C({c}, Sum)" for c in ("window", "stratum") if cells[c].nunique() > 1]
    formula = " + ".join(["d ~ 1", *fixed])
    try:
        model = smf.mixedlm(
            formula, cells, groups=cells["sequence_id"], re_formula="1",
            vc_formula={"issue": "0 + C(issue_id)"},
        )  # fmt: skip
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            fit = model.fit(reml=True, method=["lbfgs"])
        mu, se = float(fit.fe_params["Intercept"]), float(fit.bse_fe["Intercept"])
        upper = mu + float(stats.norm.ppf(1 - alpha)) * se
        return {
            "hier_mu": mu, "hier_se": se, "hier_upper": upper, "hier_noninferior": upper < delta,
            "hier_sd_sequence": float(np.sqrt(fit.cov_re.iloc[0, 0])),
            "hier_sd_issue": float(np.sqrt(fit.vcomp[0])),
            "hier_sd_cell": float(np.sqrt(fit.scale)),
            "hier_converged": bool(fit.converged), "hier_warnings": len(caught),
            "hier_error": None,
        }  # fmt: skip
    except Exception as e:
        nan = float("nan")
        return {
            "hier_mu": nan, "hier_se": nan, "hier_upper": nan, "hier_noninferior": False,
            "hier_sd_sequence": nan, "hier_sd_issue": nan, "hier_sd_cell": nan,
            "hier_converged": False, "hier_warnings": 0,
            "hier_error": f"{type(e).__name__}: {e}"[:200],
        }  # fmt: skip


# Clean periods (ADR 0014 decision 3: training cutoff plus a 3-month buffer) and the
# primary model (ADR 0018 decision 15: test A, gpt-5.1; test B, Opus 5.5, is secondary).
CLEAN_FROM = {
    "gpt-5.1-2025-11-13": "2025-01-01",
    "claude-opus-4-6": "2025-12-01",
    "claude-sonnet-4-6": "2026-05-01",
    "gpt-6.1-sol": "2026-08-01",
    "claude-opus-5-5": "2026-10-01",
    "claude-sonnet-5-5": "2026-10-01",
    "claude-haiku-5-5": "2026-10-01",
}
# Release dates (Models API creation dates, checked 2026-11-01) for the release-date clean rule
# (prereg v2 section 6): a model cannot have seen anything after its release.
RELEASED = {
    "gpt-5.1-2025-11-13": "2025-11-10",
    "claude-opus-4-6": "2026-02-04",
    "claude-sonnet-4-6": "2026-02-17",
    "gpt-6.1-sol": "2026-09-27",
    "claude-opus-5-5": "2026-09-21",
}
PRIMARY = ("gpt-5.1-2025-11-13",)
# B and S1 on retrospective sets; S2 (gpt-6.1-sol) is prospective only (`live_report`), so its
# retrospective run is descriptive (decision 24), as are the other models
SECONDARY = ("claude-opus-5-5", "claude-opus-4-6")
# Prompt v3 (Tyler, 2026-11-11): v3A is scored, v3B is the robustness prompt of the A and B models
PRIMARY_PROMPT, ROBUSTNESS_PROMPT = "v3A", "v3B"
# The primary score: the log score of the probability of at least one M>=5 earthquake
# (`d2.analyze`); the count score through nine quantiles ("registered") is secondary
PRIMARY_SCORE = "probability"
INVALID = "log2"  # an invalid answer counts a fixed dS of log 2; the worst case is a sensitivity
# ADR 0014 decisions 6 and 7
OPENAI_EFFORT = {"gpt-5.1-2025-11-13": "medium", "gpt-6.1-sol": "high"}


def study_effort(model: str) -> str:
    """The effort a model's confirmatory answers must have (ADR 0014 decisions 5 and 6)."""
    from laf.providers import study_effort as claude_effort

    return OPENAI_EFFORT.get(model) or claude_effort(model)


def clean_from(model: str, rule: str = "buffered") -> pd.Timestamp:
    """Start of a model's clean period: `buffered` (registered: training cutoff plus 3 months),
    `unbuffered` (the cutoff itself) or `release` (the model's release date); the last two are
    sensitivity analyses (prereg v2 section 6)."""
    start = pd.Timestamp(CLEAN_FROM[model], tz="UTC")
    if rule == "unbuffered":
        return start - pd.DateOffset(months=3)
    if rule == "release":
        return pd.Timestamp(RELEASED[model], tz="UTC")
    if rule != "buffered":
        raise ValueError(f"unknown clean rule {rule!r}")
    return start


FORWARD_EXCLUDED = Path("config/sequences_forward_excluded.toml")


def forward_excluded() -> frozenset[str]:
    """The 3 candidates excluded only by a later, larger event (prereg v2 section 4): never in a
    main analysis, only in the sensitivity analysis that includes them."""
    import tomllib

    seqs = tomllib.loads(FORWARD_EXCLUDED.read_text(encoding="utf-8"))["sequence"]
    return frozenset(s["id"] for s in seqs)


def eligible(
    sequences: pd.DataFrame, model: str, min_mag: float = 5.0, rule: str = "buffered",
    include_forward: bool = False,
) -> set[str]:  # fmt: skip
    """Sequences whose mainshock is in the model's clean period and at least `min_mag` (the
    M>=5 primary set; 0 gives every clean candidate, test A's sensitivity analysis). The
    forward-excluded candidates count only with `include_forward`."""
    from laf.splits import development_ids

    clean_ms = clean_from(model, rule).value // 1_000_000
    s = sequences[(sequences["origin_ms"] >= clean_ms) & (sequences["mag"] >= min_mag - 1e-9)]
    out = set(s["sequence_id"]) - development_ids()  # development data is never confirmatory
    return out if include_forward else out - forward_excluded()


def confirmatory_cells(
    samples: pd.DataFrame,
    sequences: pd.DataFrame,
    elapsed: dict[str, float],
    min_mag: dict[str, float] | None = None,
    reference: str = "official",
    sets: dict[str, set[str]] | None = None,
    variant: str = PRIMARY_PROMPT,
    rule: str = "buffered",
    include_forward: bool = False,
    invalid: str = INVALID,
    whole_answer: bool = False,
) -> pd.DataFrame:
    """Per (model, cell) mean dS over the model's primary-prompt samples at its study effort,
    kept only on its eligible sequences, with the issue, window and stratum the hierarchical
    model needs. `samples` is `laf.d2.analyze`'s per-sample table (with `worst_base_d5`).
    `min_mag` lowers the M>=5 threshold for named models only (test A's sensitivity run widens
    gpt-5.1 alone; test B stays on M>=5).

    An invalid answer counts a fixed dS of log 2 (`invalid`, below), so the penalty does not
    depend on k, on the cell or on which other runs are loaded; transport errors are left out.
    An answer is invalid for this score when it gives no usable M>=5 probability (`valid5`,
    from `d2.analyze`); `whole_answer` applies the stricter rule, the whole answer valid, a
    sensitivity analysis. Samples without `valid5` (the count scores) use the whole answer.

    `reference` is the forecast dS is taken against: the official one, or a pipeline baseline
    (`laf.d2.BASELINES`) for the contrasts S3-S5; cells without that baseline drop out. `sets`
    replaces the clean eligible sets (the development dry run uses every sequence). `variant`
    and `rule` select the prompt and the clean rule for the sensitivity analyses.

    `invalid` is the rule for an invalid answer (prereg v2 section 7): `log2`, the registered
    one; `worst_case`, the clipped probability on the wrong side (`worst_case_d5`, with the
    probability score only), a sensitivity analysis; `worst_baseline`, the worst score in the
    cell among the five baselines (ADR 0018 decision 12), used with the count score."""
    s = samples[samples["status"] != "transport_error"]
    key = ["item_id", "window"]
    if invalid == "log2":
        penalty = np.full(len(s), np.log(2.0))
    elif invalid == "worst_case":
        penalty = s["worst_case_d5"].to_numpy()
    elif invalid == "worst_baseline":  # the five baselines only (ADR 0018 decision 12)
        worst = s.groupby(key)["worst_base_d5"].max()
        penalty = worst.reindex(pd.MultiIndex.from_frame(s[key])).to_numpy()
    else:
        raise ValueError(f"unknown rule for invalid answers {invalid!r}")
    valid = s["status"] == "ok"
    if "valid5" in s and not whole_answer:
        valid = s["valid5"].astype(bool)
    d = np.where(valid, s["d5"], penalty)
    if reference != "official":  # LS(model) - LS(baseline) = dS - (LS(baseline) - LS(official))
        d = d - s[f"base_d5_{reference}"].to_numpy()
    s = s.assign(d=d)
    mags = min_mag or {}
    ok = {
        m: (
            study_effort(m),
            sets[m] if sets else eligible(sequences, m, mags.get(m, 5.0), rule, include_forward),
        )
        # the release rule covers models with a recorded release date only
        for m in set(s["model"]) & set(sets or (RELEASED if rule == "release" else CLEAN_FROM))
    }
    cols = zip(s["model"], s["effort"], s["variant"], s["sequence_id"], strict=True)
    keep = [m in ok and e == ok[m][0] and v == variant and sid in ok[m][1] for m, e, v, sid in cols]
    cells = (
        s[np.asarray(keep, dtype=bool)]
        .groupby(["model", "sequence_id", "item_id", "window"])["d"]
        .mean()
    )
    cells = cells.dropna().reset_index().rename(columns={"item_id": "issue_id"})
    return cells.assign(stratum=[stratum(elapsed[i]) for i in cells["issue_id"]])


def _two_sided(
    effects: np.ndarray, alpha: float = 0.05, strata: np.ndarray | None = None
) -> tuple[float, float]:
    """The bootstrap-t interval at 1 - alpha: each bound one-sided at alpha / 2, the lower one
    as the upper bound of the negated effects (same resamples)."""
    up = noninferiority(effects, 0.0, alpha=alpha / 2, strata=strata)["upper"]
    neg = -np.asarray(effects, dtype=float)
    lo = -noninferiority(neg, 0.0, alpha=alpha / 2, strata=strata)["upper"]
    return lo, up


# S3 and S4 (prereg v2 section 2): superiority at 0.05 over the rule of thumb and generic RJ;
# against the legacy-ETAS refit an estimate and 95% interval only
CONTRASTS = (("S3", "naive", "superiority"), ("S4", "generic_rj", "superiority"),
             ("S4", "etas", "estimate"))  # fmt: skip


def contrasts(
    samples: pd.DataFrame, sequences: pd.DataFrame, elapsed: dict[str, float],
    models: tuple[str, ...], sets: dict[str, set[str]] | None = None,
    min_mag: dict[str, float] | None = None,
) -> pd.DataFrame:  # fmt: skip
    """One row per tested model and baseline: mean LS(model) - LS(baseline) over its test's
    sequences (its A, B, S1 or S2 set), with the superiority test or the 95% interval."""
    rows = []
    for hyp, ref, kind in CONTRASTS:
        cells = confirmatory_cells(samples, sequences, elapsed, min_mag, reference=ref, sets=sets)
        for m, g in cells[cells["model"].isin(models)].groupby("model"):
            e = sequence_effects(g).to_numpy()
            row = {"hypothesis": hyp, "model": m, "reference": ref, "kind": kind}
            if kind == "superiority":
                t = noninferiority(e, 0.0)
                row |= {k: t[k] for k in ("sequences", "mean", "upper", "p_sup", "superior")}
            else:
                lo, up = _two_sided(e)
                row |= {"sequences": len(e), "mean": float(e.mean()), "lower95": lo,
                        "upper95": up}  # fmt: skip
            rows.append(row)
    return pd.DataFrame(rows)


def assay(
    samples: pd.DataFrame, cells: pd.DataFrame, delta: float = DELTA,
    parts: dict[str, str] | None = None, baseline: str = "generic_rj",
) -> pd.DataFrame:  # fmt: skip
    """Assay sensitivity (prereg v2 section 2): the non-inferiority test for generic RJ against
    the official forecast on each model's own test cells, read with the prereg's decision rule:
    `noninferior` (upper bound below delta: that model's test cannot separate it from the
    generic default), `inferior` (lower bound above delta: the cells do separate) or
    `inconclusive`. With `baseline` "naive" it is the negative control: the rule of thumb
    tested as if it were a model, which the test should not pass. Columns carry the baseline's
    name."""
    rj = samples.groupby(["item_id", "window"])[f"base_d5_{baseline}"].first()
    rows = []
    for m, g in cells.groupby("model"):
        d = rj.reindex(pd.MultiIndex.from_frame(g[["issue_id", "window"]])).to_numpy()
        gc = g.assign(d=d).dropna(subset=["d"])
        se = sequence_effects(gc)
        st = se.index.map(parts).to_numpy() if parts else None  # test B's two parts
        e = se.to_numpy()
        t = noninferiority(e, delta, strata=st)
        lower = -noninferiority(-e, -delta, strata=st)["upper"]
        if m not in PRIMARY:  # on a secondary model's cells: the estimate and bounds only
            status = None
        elif baseline in CONTROLS:  # the controls are labelled as A is (section 2)
            status = _status(t["noninferior"], lower, delta)
        else:
            status = "noninferior" if t["noninferior"] else "inferior" if lower > delta else (
                "inconclusive")  # fmt: skip
        row = {"model": m, f"{baseline}_mean": t["mean"], f"{baseline}_lower": lower,
               f"{baseline}_upper": t["upper"], f"{baseline}_status": status}  # fmt: skip
        if baseline == "constant" and m in PRIMARY:
            # the reference's own effect on these cells (prereg v2 section 2): the official
            # forecast is shown to beat one constant probability when the lower bound of
            # constant minus official is above 0
            row["official_beats_constant"] = bool(lower > 0)
        rows.append(row)
    return pd.DataFrame(rows)


INFORMATIVE_P = 0.10  # generic RJ's probability of at least one M>=5 in a month window
# The negative controls, tested as if they were models (prereg v2 section 2): the rule of thumb
# and one constant probability for every cell (`d2.CONTROL_P`). Predicted: not supported.
CONTROLS = ("naive", "constant")


def informative(tables: dict[str, pd.DataFrame], items: dict) -> set[str]:
    """Sequences for the informative-sequence estimand (prereg v2 section 2), outcome-blind and
    blind to both contestants: generic RJ's probability of at least one M>=5 earthquake is at
    least 0.10 in the month window of the sequence's first issue that has one (a first issue
    can publish the day and week windows only). `items` maps item ids to the frozen items."""
    from laf import analysis as A
    from laf.freeze import window_cells

    c = window_cells(tables)  # the windows alone: no count is read
    c = c[c["window"] == "1 Month"].sort_values("issue_ms").drop_duplicates("sequence_id")
    base = A.baselines(tables, items, c)
    out = set()
    for sid, iid in zip(c["sequence_id"], c["issue_id"], strict=True):
        fc = base.get(("generic_rj", iid, "1 Month"))
        if fc is not None and fc.cdf_m5 is not None and 1.0 - fc.cdf_m5[0] >= INFORMATIVE_P:
            out.add(sid)
    return out


def secondary(
    samples: pd.DataFrame, tables: dict[str, pd.DataFrame], elapsed: dict[str, float],
    cells: pd.DataFrame, models: tuple[str, ...], sets: dict[str, set[str]] | None = None,
    min_mag: dict[str, float] | None = None, keep: set[str] | None = None,
) -> pd.DataFrame:  # fmt: skip
    """The secondary table beside the tests against the official forecast: the contrasts S3
    and S4, the assay-sensitivity test, the negative control (the rule of thumb tested as a
    model) and the informative-sequence estimand (non-inferiority on each model's informative
    sequences, `keep`: `informative(tables, items)`), for the tested `models` on their `cells`."""
    tested = cells[cells["model"].isin(models)]
    keep = keep or set()
    rows = [
        {"hypothesis": "informative", "model": m}
        | {k: t[k] for k in ("sequences", "mean", "upper")}
        | {"noninferior": t["noninferior"] if m in PRIMARY else None}  # no verdict for B, S1
        for m, g in tested[tested["sequence_id"].isin(keep)].groupby("model")
        for t in [noninferiority(sequence_effects(g).to_numpy())]
    ]
    return pd.concat(
        [contrasts(samples, tables["sequences"], elapsed, models, sets, min_mag),
         assay(samples, tested).assign(hypothesis="assay"),
         *(assay(samples, tested, baseline=b).assign(hypothesis="control")
           for b in CONTROLS if f"base_d5_{b}" in samples),
         pd.DataFrame(rows)],
        ignore_index=True,
    )  # fmt: skip


B_MODEL, S2_MODEL = "claude-opus-5-5", "gpt-6.1-sol"


def b_parts(
    samples: pd.DataFrame, live: pd.DataFrame, sequences: pd.DataFrame,
    elapsed: dict[str, float], live_start_ms: int, stop_ms: int | None,
    with_extra: bool = False, **rules: Any,
) -> dict:  # fmt: skip
    """Test B's cells: the retrospective part (Opus 5.5's clean M>=5 sequences with origin before
    L), the prospective part (included as primary at first detection, origin in [L, S], on-time
    matched items), joined in `both` with each sequence's `parts` label; and the live inputs S2
    and the contrasts reuse. An extra issue (`live_scores.extra_issues`) is left out unless
    `with_extra`. `rules` go to `confirmatory_cells` (the sensitivity analyses)."""
    origin = sequences.set_index("sequence_id")["origin_ms"]
    retro = confirmatory_cells(samples, sequences, elapsed, **rules)
    retro = retro[(retro["model"] == B_MODEL)
                  & (retro["sequence_id"].map(origin) < live_start_ms)]  # fmt: skip
    first = live.sort_values("elapsed_days").drop_duplicates("sequence_id").set_index("sequence_id")
    end = stop_ms if stop_ms is not None else np.inf
    pro_ids = {str(sid) for sid, r in first.iterrows()
               if live_start_ms <= r["origin_ms"] <= end and r["tier"] == "primary"}  # fmt: skip
    live_elapsed = dict(zip(live["item_id"], live["elapsed_days"], strict=True))
    sets = {m: pro_ids for m in (B_MODEL, S2_MODEL)}
    matched = live[(live["kind"] == "matched") & live["on_time"]
                   & (with_extra | ~live["extra"].astype(bool))]  # fmt: skip
    pro = confirmatory_cells(matched, sequences, live_elapsed, sets=sets, **rules) if (
        len(matched)) else retro.iloc[:0]  # fmt: skip
    both = pd.concat([retro.assign(part="retrospective"),
                      pro[pro["model"] == B_MODEL].assign(part="prospective")])  # fmt: skip
    parts = both.groupby("sequence_id")["part"].first()
    return {"retro": retro, "pro": pro, "matched": matched, "live_elapsed": live_elapsed,
            "sets": sets, "both": both, "parts": parts}  # fmt: skip


def influence(
    cells: pd.DataFrame, parts: pd.Series | None = None, delta: float = DELTA
) -> pd.DataFrame:
    """Leave-one-sequence-out influence (prereg v2 section 6): for each sequence, its effect
    and the test's mean and bound without it, beside the full set's (`parts`: test B's strata)."""
    e = sequence_effects(cells)
    x = e.to_numpy()
    st = parts.reindex(e.index).to_numpy() if parts is not None else None
    full = noninferiority(x, delta, strata=st)
    rows = []
    for i, sid in enumerate(e.index):
        keep = np.arange(len(x)) != i
        t = noninferiority(x[keep], delta, strata=None if st is None else st[keep])
        rows.append({"sequence_id": sid, "effect": float(x[i]), "mean_without": t["mean"],
                     "upper_without": t["upper"],
                     "noninferior_without": t["noninferior"]})  # fmt: skip
    cols = ["sequence_id", "effect", "mean_without", "upper_without", "noninferior_without"]
    return pd.DataFrame(rows, columns=cols).assign(mean=full["mean"], upper=full["upper"])


def live_report(
    samples: pd.DataFrame, live: pd.DataFrame, sequences: pd.DataFrame,
    elapsed: dict[str, float], live_start_ms: int, stop_ms: int | None,
    informative_ids: set[str] | None = None,
) -> pd.DataFrame:  # fmt: skip
    """Test B in its two parts, S2 and S5 (prereg v2 sections 2, 5 and 6).

    `samples` are the batch answers (`laf.d2.analyze`), `live` the released live answers
    (`laf.live_scores.live_samples`). L (`live_start_ms`) splits the parts: B's retrospective
    part is Opus 5.5's clean M>=5 sequences with origin before L; its prospective part, the
    sequences included as primary at first detection (`tier`) with origin in [L, S], on-time
    matched items only.
    Test B resamples the parts separately and is also reported for each part alone. S2:
    gpt-6.1-sol on the prospective matched items. S5: the strict items of the same sequences
    against each pipeline baseline (superiority over the rule of thumb and generic RJ, an
    interval against ETAS). The assay-sensitivity test and, given `informative_ids`
    (`informative(tables)`), the informative-sequence estimand are computed on the same full
    B and S2 cells."""
    bp = b_parts(samples, live, sequences, elapsed, live_start_ms, stop_ms)
    origin = sequences.set_index("sequence_id")["origin_ms"]
    retro, pro, matched = bp["retro"], bp["pro"], bp["matched"]
    live_elapsed, sets, both, parts = bp["live_elapsed"], bp["sets"], bp["both"], bp["parts"]

    def test(label: str, cells: pd.DataFrame, strata: np.ndarray | None = None) -> dict:
        """B, its parts, S2 and their informative rows: the estimate and its bounds, without a
        verdict (prereg v2 section 2)."""
        e = sequence_effects(cells)
        t = decide(e.to_numpy(), strata=strata)
        row = {"hypothesis": label, "sequences": t["sequences"], "mean": t["mean"]}
        return row | {k: t[k] for k in TEST_COLUMNS} | dict.fromkeys(VERDICT_COLUMNS)

    b_strata = parts.reindex(sequence_effects(both).index).to_numpy()
    b_retro, b_pro = retro, pro[pro["model"] == B_MODEL]
    rows = [
        {"model": B_MODEL}
        | test("B", both, b_strata)
        # the robust summaries on the two-part set, without a verdict (prereg v2 section 6)
        | (
            robust(sequence_effects(both).to_numpy(), strata=b_strata)
            | hierarchical(both)
            | {"hier_noninferior": None}
            if len(both)
            else {}
        ),
        {"model": B_MODEL} | test("B retrospective part", b_retro),
        {"model": B_MODEL} | test("B prospective part", b_pro),
        {"model": S2_MODEL} | test("S2", pro[pro["model"] == S2_MODEL]),
    ]
    if live["extra"].any():  # the one added row (docs/deviations.md 2026-12-30T11:18Z)
        x = b_parts(samples, live, sequences, elapsed, live_start_ms, stop_ms, with_extra=True)
        st = x["parts"].reindex(sequence_effects(x["both"]).index).to_numpy()
        rows.append({"model": B_MODEL} | test("B with extra forecasts", x["both"], st))
    # S3 and S4 on each model's full test set: B's two parts for Opus 5.5, S2's for gpt-6.1-sol
    for hyp, ref, kind in CONTRASTS:
        r = confirmatory_cells(samples, sequences, elapsed, reference=ref)
        r = r[(r["model"] == B_MODEL) & (r["sequence_id"].map(origin) < live_start_ms)]
        p = confirmatory_cells(matched, sequences, live_elapsed, reference=ref, sets=sets) if (
            len(matched)) else r.iloc[:0]  # fmt: skip
        for model, label, retro_part in ((B_MODEL, "B", r), (S2_MODEL, "S2", r.iloc[:0])):
            joined = pd.concat([retro_part.assign(part="retrospective"),
                                p[p["model"] == model].assign(part="prospective")])  # fmt: skip
            e = sequence_effects(joined)
            st = joined.groupby("sequence_id")["part"].first().reindex(e.index).to_numpy()
            mean = float(e.mean()) if len(e) else np.nan
            row = {"hypothesis": hyp, "model": model, "reference": ref, "kind": kind,
                   "set": label, "sequences": len(e), "mean": mean}  # fmt: skip
            if kind == "superiority":
                t = noninferiority(e.to_numpy(), 0.0, strata=st)
                row |= {k: t[k] for k in ("upper", "p_sup", "superior")}
            else:
                row["lower95"], row["upper95"] = _two_sided(e.to_numpy(), strata=st)
            rows.append(row)
    # assay sensitivity and the informative estimand on the same full sets
    full = {B_MODEL: both, S2_MODEL: pro[pro["model"] == S2_MODEL]}
    for model, cells in full.items():
        # B resamples its parts apart
        part_of = {str(k): str(v) for k, v in parts.items()} if model == B_MODEL else None
        if len(cells):
            rj = pd.concat([samples, matched]) if len(matched) else samples
            one = assay(rj, cells.assign(model=model), parts=part_of).iloc[0].to_dict()
            rows.append({"hypothesis": "assay"} | one)
        if informative_ids is not None:
            # live rows are keyed by the frozen inclusion key; the tables use the item's own ID
            keyed = set(live.loc[live["table_sequence_id"].isin(informative_ids), "sequence_id"])
            keep = cells[cells["sequence_id"].isin(set(informative_ids) | keyed)]
            idx = sequence_effects(keep).index
            st = idx.map(part_of).to_numpy() if part_of else None
            rows.append({"model": model} | test("informative", keep, st))
    strict = live[(live["kind"] == "strict") & live["on_time"]  # sealed before its windows
                  & ~live["extra"].astype(bool)]  # fmt: skip
    s5 = contrasts(strict, sequences, live_elapsed, (B_MODEL, S2_MODEL), sets) if len(strict) else (
        pd.DataFrame())  # fmt: skip
    return pd.concat([pd.DataFrame(rows), s5.assign(hypothesis="S5")], ignore_index=True)


V3B_MODELS = (*PRIMARY, "claude-opus-5-5")  # v3B robustness: the A and B models only


def batch_items(
    items: list, sequences: pd.DataFrame, model: str, block: str,
    include_forward: bool = False, chunk: str | None = None,
) -> list:  # fmt: skip
    """The items a confirmatory batch sends (prereg v2 sections 3 and 8), by the rule the
    analysis applies (`eligible`): `confirmatory` and `confirmatory-v3b` the model's clean M>=5
    set, `confirmatory-sens` gpt-5.1's clean candidates below M5 (test A's sensitivity set),
    `confirmatory-unbuffered` gpt-5.1's M>=5 sequences that only the unbuffered clean rule
    admits (its sensitivity row, decision 21).
    `include_forward` takes the forward-excluded candidates (their own snapshot). `chunk` "K/N"
    sends the K-th of N round-robin parts of the sequences, ordered by origin, so a batch fits
    the monthly room (prereg v2 section 8: test A in parts)."""
    if block == "confirmatory-v3b" and model not in V3B_MODELS:
        raise SystemExit(f"v3B runs for {', '.join(V3B_MODELS)} only (prereg v2 section 3)")
    if block in ("confirmatory-sens", "confirmatory-unbuffered") and model not in PRIMARY:
        raise SystemExit(f"{block} is test A's (gpt-5.1) only")
    m5 = eligible(sequences, model, 5.0, include_forward=include_forward)
    if block == "confirmatory-sens":
        keep = eligible(sequences, model, 0.0, include_forward=include_forward) - m5
    elif block == "confirmatory-unbuffered":  # the unbuffered clean rule's extra M>=5 sequences
        keep = eligible(sequences, model, 5.0, "unbuffered", include_forward) - m5
    else:
        keep = m5
    if include_forward:
        keep &= forward_excluded()
    order = sequences[sequences["sequence_id"].isin(keep)].sort_values(["origin_ms", "sequence_id"])
    ids = list(order["sequence_id"])
    if chunk:
        k, n = (int(x) for x in chunk.split("/"))
        if not 1 <= k <= n:
            raise SystemExit(f"--chunk {chunk}: need 1 <= K <= N")
        ids = ids[k - 1 :: n]
    return [i for i in items if i.sequence_id in set(ids)]
