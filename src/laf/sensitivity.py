"""Sensitivity analyses of prereg v2 section 6, reported in one table whatever their result.

Each row repeats a tested model's non-inferiority test against the official forecast on a
variant of its cells: the margin, the clean rule, the prompt, the invalid-answer rule, the
settling rule, a subset of cells, or one elapsed-time stratum. Scoring variants (other clips of
the probability, its Brier score, the count score through nine quantiles and its own variants)
and the outcome variants (region radius, the forward-excluded candidates) follow.
"""

from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from laf import confirmatory as C

NON_OVERLAP = {"day": None, "week": ("first", "7d", "14d", "28d"), "month": ("first",)}
AB_MODELS = ("gpt-5.1-2025-11-13", "claude-opus-5-5")  # v3B runs for the A and B models only


def non_overlapping(cells: pd.DataFrame, slots: dict[str, str] | None = None) -> pd.Series:
    """One window per issue time, as `analysis.non_overlapping` (prereg v1): every day window,
    week windows of the first, 7, 14 and 28 day issues, the month window of the first issue.
    A batch issue is named by its target; `slots` names the live ones (`matched_slots`)."""
    names = slots or {}
    target = cells["issue_id"].map(lambda i: names.get(str(i), str(i).split("@")[1]))
    keep = pd.Series(False, index=cells.index)
    for win, targets in NON_OVERLAP.items():
        sel = cells["window"] == win
        keep |= sel if targets is None else sel & target.apply(
            lambda t, ts=targets: any(x in t.split("+") for x in ts))  # fmt: skip
    return keep


def exact_match(tables: dict[str, pd.DataFrame]) -> set[str]:
    """Issue times whose as-of catalog (`issue_catalogs`, what the forecasters saw) reproduces the
    official product's own M>=5 observation count, counted as the V0 check counts
    (`asof.check_observations`): events other than the mainshock, after its origin, in the
    circle before the cutoff, at M >= 5 - 0.01. (`comcat_m5_at_cutoff` counts the revised
    catalog instead.)"""
    it, cats = tables["issue_times"], tables["issue_catalogs"]
    seq = cats["issue_id"].map(dict(zip(it["issue_id"], it["sequence_id"], strict=True)))
    origin = seq.map(tables["sequences"].set_index("sequence_id")["origin_ms"])
    after = cats[(cats["id"] != seq) & (cats["time_ms"] > origin) & (cats["mag"] >= 5.0 - 0.01)]
    asof = it["issue_id"].map(after.groupby("issue_id").size()).fillna(0)
    return set(it.loc[it["oaf_obs_m5"] == asof, "issue_id"])


DEPTH_KM = 70.0  # shallow against intermediate-depth and deep mainshocks
REGIONS = (("Alaska", "Alaska"), ("Marianas region", "Guam|Mariana|Micronesia"))


def depth_class(depth_km: float) -> str:
    return "depth 70 km or more" if depth_km >= DEPTH_KM else "depth under 70 km"


def region(place: str) -> str:
    """The mainshock's region from its ComCat place name (no outcome): the two regions that
    hold most of the primary set, or "other regions"."""
    import re

    for name, pattern in REGIONS:
        if re.search(pattern, place or "", flags=re.IGNORECASE):
            return name
    return "other regions"


def release_contrast(cells: pd.DataFrame, sequences: pd.DataFrame, model: str) -> dict | None:
    """Mean dS on the model's sequences before its release minus that on the sequences after
    it, with a 90% bootstrap-t interval (the two groups resampled separately): a check on
    contamination, since only the earlier group can have been in training data published
    before the release. None without two sequences on each side."""
    if model not in C.RELEASED:
        return None
    e = C.sequence_effects(cells[cells["model"] == model])
    origin = sequences.set_index("sequence_id")["origin_ms"].reindex(e.index)
    before = (origin < pd.Timestamp(C.RELEASED[model], tz="UTC").value // 1_000_000).to_numpy()
    x, y = e.to_numpy()[before], e.to_numpy()[~before]
    if min(len(x), len(y)) < 2:
        return None
    # mean(x) - mean(y) is the stratified mean of n * (x / n_x, -y / n_y) over both groups
    n = len(x) + len(y)
    z = np.concatenate([x * n / len(x), -y * n / len(y)])
    lo, up = C._two_sided(z, alpha=0.10, strata=np.r_[np.zeros(len(x)), np.ones(len(y))])
    return {"analysis": "before minus after the model's release", "model": model,
            "sequences": n, "mean": float(x.mean() - y.mean()), "lower": lo, "upper": up,
            "noninferior": None}  # fmt: skip


def _row(
    analysis: str, cells: pd.DataFrame, models: tuple[str, ...], delta: float = C.DELTA,
    verdict: bool = True, alpha: float = 0.05, cluster_in: pd.DataFrame | None = None,
) -> list[dict]:  # fmt: skip
    """`cluster_in` (the sequences table) resamples clusters of neighboring mainshocks, formed
    among the model's own sequences, instead of single sequences."""
    rows = []
    for m, g in cells[cells["model"].isin(models)].groupby("model"):
        e = C.sequence_effects(g)
        cl = None
        if cluster_in is not None:
            own = cluster_in[cluster_in["sequence_id"].isin(e.index)]
            cl = e.index.map(C.sequence_clusters(own)).to_numpy()
        t = C.noninferiority(e.to_numpy(), delta, alpha=alpha, clusters=cl)
        if m not in C.PRIMARY or not verdict:  # an estimate and bound, no verdict
            t["noninferior"] = None
        row = {"analysis": analysis, "model": m}
        row |= {k: t[k] for k in ("sequences", "mean", "upper", "noninferior")}
        if cl is not None:  # one cluster per sequence when no two are neighbors
            row["clusters"] = t.get("clusters", t["sequences"])
        rows.append(row)
    return rows


def sensitivity(
    samples: pd.DataFrame, tables: dict[str, pd.DataFrame], elapsed: dict[str, float],
    models: tuple[str, ...], samples_2d: pd.DataFrame | None = None,
    sets: dict[str, set[str]] | None = None,
) -> pd.DataFrame:  # fmt: skip
    """The table. `samples_2d` is `laf.d2.analyze(..., settle="settled_2d")` for the 2-day
    settling rule; `sets` (the development rehearsal) replaces the clean sets, and then the
    clean-rule variants are left out."""
    seqs = tables["sequences"]

    def cells(s=samples, **kw):
        return C.confirmatory_cells(s, seqs, elapsed, sets=sets, **kw)

    main = cells()
    rows = _row("main", main, models)
    for delta in C.SENSITIVITY_MARGINS:  # the same estimate and bound, read at another margin
        rows += _row(f"margin {delta:g}", main, models, delta)
    if sets is None:
        wide = {C.PRIMARY[0]: 0.0}
        rows += _row("test A on all clean candidates",
                     C.confirmatory_cells(samples, seqs, elapsed, wide), C.PRIMARY)  # fmt: skip
        for rule in ("unbuffered", "release"):
            rows += _row(f"{rule} clean rule", cells(rule=rule), models)
        # tests A, B and S1 with the 3 forward-excluded candidates (prereg v2 section 4)
        abs1 = tuple(m for m in models if m in (*C.PRIMARY, "claude-opus-5-5", "claude-opus-4-6"))
        rows += _row("with the 3 forward-excluded candidates", cells(include_forward=True), abs1)
    rows += _row("non-overlapping subset", main[non_overlapping(main)], models)
    rows += _row(C.ROBUSTNESS_PROMPT, cells(variant=C.ROBUSTNESS_PROMPT),
                 tuple(m for m in models if m in AB_MODELS))  # fmt: skip
    ok = samples["valid5"].astype(bool) if "valid5" in samples else samples["status"] == "ok"
    rows += _row("valid answers only", cells(s=samples[ok]), models)
    if "valid5" in samples:  # the stricter rule: the whole answer valid, not only its M>=5 part
        rows += _row("invalid by the whole answer", cells(whole_answer=True), models)
    if "worst_case_d5" in samples and samples["worst_case_d5"].notna().any():
        rows += _row("invalid answers at the worst case", cells(invalid="worst_case"), models)
    exact = exact_match(tables)
    rows += _row("as-of catalog matches the official count", main[main["issue_id"].isin(exact)],
                 models)  # fmt: skip
    if samples_2d is not None:
        rows += _row("2-day settling rule", cells(s=samples_2d), models)
    for _, name in C.STRATA:  # the margin is defined over all strata: estimates only
        rows += _row(f"stratum: {name}", main[main["stratum"] == name], models, verdict=False)
    # the usual one-sided level for non-inferiority, beside the registered 0.05
    rows += _row("one-sided 0.025", main, models, alpha=0.025)
    # dependence between sequences: neighboring mainshocks resampled as one block
    rows += _row("cluster-block bootstrap", main, models, cluster_in=seqs)
    # who the sequences are (mainshock depth and region, no outcome): estimates only
    by_seq = seqs.set_index("sequence_id")
    labels = {
        "depth": by_seq["depth_km"].map(depth_class),
        "region": by_seq["place"].map(region),
    }
    for kind, names in (("depth", ("depth under 70 km", "depth 70 km or more")),
                        ("region", (*(n for n, _ in REGIONS), "other regions"))):  # fmt: skip
        of = main["sequence_id"].map(labels[kind])
        for name in names:
            rows += _row(f"stratum: {name}", main[of == name], models, verdict=False)
    for m in models:
        contrast = release_contrast(main, seqs, m)
        if contrast:
            rows.append(contrast)
    return pd.DataFrame(rows)


PROBABILITY_WARNINGS = ("incoherent_probabilities", "probability_outside_quantiles")


def invalid_rates(samples: pd.DataFrame, live: pd.DataFrame | None = None) -> pd.DataFrame:
    """Invalid answers per arm (the retrospective batches; with `live`, the prospective
    answers of `live_scores.live_samples`), model, effort and prompt, by status; transport
    errors apart (they are retried and left out, not penalized). The two probability warnings
    of prereg v2 section 7 are rates over the valid answers, the only ones checked for them."""
    arms = [samples.assign(arm="retrospective")]
    if live is not None and len(live):
        arms.append(live.assign(arm="prospective"))
    s = pd.concat(arms).drop_duplicates(["arm", "model", "effort", "variant", "item_id", "sample"])
    g = s.groupby(["arm", "model", "effort", "variant"], dropna=False)["status"]
    out = g.value_counts().unstack(fill_value=0)
    scored = out.drop(columns=["transport_error"], errors="ignore").sum(axis=1)
    out["invalid_rate"] = 1 - out.get("ok", 0) / scored.where(scored > 0)
    if "warnings" in s:
        ok = s[s["status"] == "ok"]
        by = [ok[k] for k in ("arm", "model", "effort", "variant")]
        for w in PROBABILITY_WARNINGS:
            has = ok["warnings"].fillna("").str.split(",").map(lambda x, w=w: w in x)
            out[f"{w}_rate"] = has.astype(float).groupby(by, dropna=False).mean()
    return out.reset_index()


def invalid_by_cell(samples: pd.DataFrame, cells: pd.DataFrame) -> pd.DataFrame:
    """Invalid answers of one arm by elapsed-time stratum and by whether an
    M>=5 earthquake occurred in the cell (prereg v2 section 7): a fixed penalty is mild where
    a valid answer would have lost more, so a concentration in hard cells must be visible.
    One row per model, stratum and event, counted over the tests' cells (`cells`)."""
    if "m5_event" not in samples or not len(cells):
        return pd.DataFrame()
    stratum = dict(zip(cells["issue_id"], cells["stratum"], strict=True))
    s = samples[samples["status"].ne("transport_error") & samples["item_id"].isin(stratum)]
    s = s[s["model"].isin(set(cells["model"])) & (s["variant"] == C.PRIMARY_PROMPT)]
    bad = ~s["valid5"].astype(bool) if "valid5" in s else s["status"].ne("ok")
    s = s.assign(stratum=s["item_id"].map(stratum), invalid=bad, whole=s["status"].ne("ok"))
    g = s.groupby(["model", "stratum", "m5_event"])
    out = g["invalid"].agg(answers="size", invalid="sum", invalid_rate="mean")
    return out.join(g["whole"].sum().rename("invalid_whole_answer")).reset_index()


def failures(samples: pd.DataFrame) -> pd.DataFrame:
    """The persistent transport failures, one row per answer: left out and listed (prereg v2
    section 7). Failures a retry answered are already gone (`d2.samples`)."""
    keys = ["model", "effort", "variant", "item_id", "sample", "sequence_id"]
    bad = samples[samples["status"] == "transport_error"]
    return bad.drop_duplicates(keys[:-1])[keys].reset_index(drop=True)


def extras(
    samples: pd.DataFrame, cells: pd.DataFrame, live: pd.DataFrame | None = None,
    b_parts: dict | None = None, timeliness: pd.DataFrame | None = None,
) -> dict[str, pd.DataFrame]:  # fmt: skip
    """The registered outputs beside the tests: persistent failures, invalid rates by arm and
    by stratum and event, and the leave-one-sequence-out influence on A and on B (both parts
    given `b_parts`, else its retrospective part), and on-time against late items when given."""
    inf = []
    for label, model in (("A", C.PRIMARY[0]), ("B retrospective part", C.B_MODEL)):
        g = cells[cells["model"] == model]
        if len(g) and not (b_parts and model == C.B_MODEL):
            inf.append(C.influence(g).assign(hypothesis=label, model=model))
    if b_parts and len(b_parts["both"]):
        b = C.influence(b_parts["both"], b_parts["parts"])
        inf.append(b.assign(hypothesis="B", model=C.B_MODEL))
    by_cell = [invalid_by_cell(samples, cells).assign(arm="retrospective")]
    if live is not None and b_parts:  # the prospective cells of B and S2
        by_cell.append(invalid_by_cell(live, b_parts["pro"]).assign(arm="prospective"))
    out = {"failures": failures(samples), "invalid": invalid_rates(samples, live),
           "invalid_cells": pd.concat(by_cell, ignore_index=True),
           "influence": pd.concat(inf, ignore_index=True) if inf else pd.DataFrame()}  # fmt: skip
    if timeliness is not None:
        out["timeliness"] = timeliness
    return out


# scoring and outcome variants (prereg v2 section 6): (label, `laf.d2.analyze` arguments)
# The count score keeps its own rule for an invalid answer (the worst of the five baselines)
_COUNT: dict[str, Any] = {"invalid": "worst_baseline"}
SCORE_VARIANTS: tuple[tuple[str, dict[str, Any]], ...] = (
    ("probability clipped at 0.0001", {"score": "probability", "clip": 1e-4}),
    ("probability clipped at 0.01", {"score": "probability", "clip": 1e-2}),
    ("Brier score of the probability", {"score": "brier", "invalid": "worst_case"}),
    ("count score (nine quantiles)", {"score": "registered", **_COUNT}),
    ("count score, log floor 1e-4", {"floor": 1e-4, **_COUNT}),
    ("count score, log floor 1e-8", {"floor": 1e-8, **_COUNT}),
    ("count score, negative-binomial tail", {"score": "nb_tail", **_COUNT}),
    ("count score, full distributions (official, ETAS)", {"score": "full", **_COUNT}),
    ("log-scale quantile score", {"score": "log_qs", **_COUNT}),
    ("region radius x0.5", {"score": "probability", "radius": 0.5}),
    ("region radius x1.5", {"score": "probability", "radius": 1.5}),
)


def scoring_variants(
    proc, run_dirs, tables: dict[str, pd.DataFrame], elapsed: dict[str, float],
    models: tuple[str, ...], sets: dict[str, set[str]] | None = None,
    roles: tuple[str, ...] = ("test-post",), scored: dict[str, pd.DataFrame] | None = None,
) -> pd.DataFrame:  # fmt: skip
    """The non-inferiority rows again under each scoring variant (`scored` collects each one's
    samples, for `prospective`). The margin is defined for the
    probability's log score, so only its variants (clips, region radius) carry a verdict: the
    Brier score, the count score and the quantile score give the estimate and bound only."""
    from laf.d2 import analyze

    rows = []
    for label, variant in SCORE_VARIANTS:
        kw = dict(variant)
        invalid = kw.pop("invalid", C.INVALID)
        s, _ = analyze(proc, run_dirs, roles=roles, **kw)
        if scored is not None:
            scored[label] = s
        if s.empty:  # no cell can be scored under this variant: reported as such
            rows += [{"analysis": label, "model": m, "sequences": 0} for m in models]
            continue
        cells = C.confirmatory_cells(s, tables["sequences"], elapsed, sets=sets, invalid=invalid)
        # the margin belongs to the registered score and clip: other scores and clips give
        # the estimate and bound only
        same = kw.get("score") == C.PRIMARY_SCORE and "clip" not in kw
        rows += _row(label, cells, models, verdict=same)
    return pd.DataFrame(rows)


def _two_part(
    analysis: str, both: pd.DataFrame, s2: pd.DataFrame, alpha: float = 0.05,
    cluster_in: pd.DataFrame | None = None,
) -> list[dict]:  # fmt: skip
    """Test B on its two parts, resampled separately, and S2: an estimate and bound, no verdict.
    With `cluster_in` (the sequences table under the cells' own IDs) clusters of neighboring
    mainshocks, formed over the whole set, are resampled instead, and the parts are not."""
    rows = []
    for name, model, cells in (("B", C.B_MODEL, both), ("S2", C.S2_MODEL, s2)):
        e = C.sequence_effects(cells)
        part = cells.groupby("sequence_id")["part"].first().reindex(e.index)
        how: dict[str, Any] = {"strata": part.to_numpy()}
        if cluster_in is not None:
            own = cluster_in[cluster_in["sequence_id"].isin(e.index)]
            how = {"clusters": e.index.map(C.sequence_clusters(own)).to_numpy()}
        t = C.noninferiority(e.to_numpy(), alpha=alpha, **how)
        row = {"analysis": analysis, "hypothesis": name, "model": model,
               "sequences": t["sequences"], "prospective": int((part == "prospective").sum()),
               "mean": t["mean"], "upper": t["upper"]}  # fmt: skip
        if cluster_in is not None:  # one cluster per sequence when no two are neighbors
            row["clusters"] = t.get("clusters", t["sequences"])
        rows.append(row)
    return rows


def prospective(
    samples: pd.DataFrame, samples_2d: pd.DataFrame, scored: dict[str, pd.DataFrame],
    live: Path, tables: dict[str, pd.DataFrame], data_dir: Path, elapsed: dict[str, float],
    start_ms: int, stop_ms: int | None,
) -> pd.DataFrame:  # fmt: skip
    """The sensitivity and scoring rows with the prospective answers: test B's two-part set and
    S2, where `sensitivity` and `scoring_variants` hold the batches alone. `scored` is what
    `scoring_variants` collected. A margin other than 0.02 changes only a verdict, which these
    rows do not carry."""
    from laf.analysis import SENSITIVITY_SETTLING_DAYS
    from laf.live_scores import count_matches, live_samples, matched_slots

    seqs = tables["sequences"]

    def cells(s=samples, lv=None, **rules) -> tuple[pd.DataFrame, pd.DataFrame]:
        x = C.b_parts(s, ls if lv is None else lv, seqs, elapsed, start_ms, stop_ms, **rules)
        s2 = x["pro"][x["pro"]["model"] == C.S2_MODEL]
        return x["both"], s2.assign(part="prospective")

    def valid(s: pd.DataFrame) -> pd.DataFrame:
        return s[s["valid5"].astype(bool)]

    ls = live_samples(live, tables, data_dir)
    main = cells()
    rows = _two_part("main", *main)
    for rule in ("unbuffered", "release"):  # the rule changes B's retrospective part only
        rows += _two_part(f"{rule} clean rule", *cells(rule=rule))
    rows += _two_part("with the 3 forward-excluded candidates", *cells(include_forward=True))
    rows += _two_part("valid answers only", *cells(valid(samples), valid(ls)))
    rows += _two_part("invalid by the whole answer", *cells(whole_answer=True))
    rows += _two_part("invalid answers at the worst case", *cells(invalid="worst_case"))
    rows += _two_part(
        "2-day settling rule",
        *cells(
            samples_2d, live_samples(live, tables, data_dir, settle_days=SENSITIVITY_SETTLING_DAYS)
        ),
    )
    rows += _two_part("one-sided 0.025", *main, alpha=0.025)
    named = matched_slots(live, tables)
    slots = dict(zip(named["item_id"], named["slot"], strict=True))
    both, s2 = (c[non_overlapping(c, slots)] for c in main)
    rows += _two_part("non-overlapping subset", both, s2)
    exact = exact_match(tables) | count_matches(live, data_dir)
    both, s2 = (c[c["issue_id"].isin(exact)] for c in main)
    rows += _two_part("as-of catalog matches the official count", both, s2)
    # live rows carry the frozen inclusion key; the tables use the item's own ID
    own = dict(zip(ls["sequence_id"], ls["table_sequence_id"], strict=True))
    keys = {v: k for k, v in own.items()}
    keyed = seqs.assign(sequence_id=seqs["sequence_id"].map(lambda i: keys.get(i, i)))
    rows += _two_part("cluster-block bootstrap", *main, cluster_in=keyed)
    by_seq = seqs.set_index("sequence_id")
    kinds = {"depth": by_seq["depth_km"].map(depth_class), "region": by_seq["place"].map(region)}
    for name in (*(n for _, n in C.STRATA), "depth under 70 km", "depth 70 km or more",
                 *(n for n, _ in REGIONS), "other regions"):  # fmt: skip
        of = []
        for c in main:
            sid = c["sequence_id"].map(lambda i: own.get(i, i))
            of.append(c[(c["stratum"] == name) | (sid.map(kinds["depth"]) == name)
                        | (sid.map(kinds["region"]) == name)])  # fmt: skip
        rows += _two_part(f"stratum: {name}", *of)
    for label, variant in SCORE_VARIANTS:
        kw = {"score": "registered", **variant}  # a log floor alone is the count score's
        invalid = kw.pop("invalid", C.INVALID)
        s = scored[label] if len(scored[label]) else samples.iloc[:0]
        rows += _two_part(label, *cells(s, live_samples(live, tables, data_dir, **kw),
                                        invalid=invalid))  # fmt: skip
    return pd.DataFrame(rows)


FLOORS = (1e-6, 1e-4, 1e-8)


def diagnostics(
    proc, run_dirs, models: tuple[str, ...], sets: dict[str, set[str]] | None = None,
    roles: tuple[str, ...] = ("test-post",),
) -> pd.DataFrame:  # fmt: skip
    """Per forecaster's count quantiles at M>=5 on the scored cells (prereg v2 section 6, ADR
    0015): how often each log floor binds, the cells above its 97.5% quantile, CSEP N-test
    failures (either quantile below 0.025), the KS distance of its randomized PIT from
    uniform, and the
    information gain per earthquake against the official forecast (official log score minus
    its own, summed over cells, over the earthquakes counted). Each model counts on its own
    eligible sequences (its test set), the baselines on those of any tested model; `sets`
    replaces them (the development rehearsal)."""
    from laf import analysis as A
    from laf.d2 import BASELINES, samples

    tables, items = A.load_tables(proc), A.load_items(proc)
    cells = A.cells(tables)  # refuses sealed outcomes
    cells = cells[cells["primary"] & cells["oaf_cell"] & cells["role"].isin(roles)]
    base = A.baselines(tables, items, cells)
    sets = sets or {m: C.eligible(tables["sequences"], m) for m in models}
    union = set().union(*sets.values())
    cells = cells[cells["sequence_id"].isin(union)]
    seq_of = dict(zip(zip(cells["issue_id"], cells["window"], strict=True), cells["sequence_id"],
                      strict=True))  # fmt: skip
    y5 = {(c["issue_id"], c["window"]): int(c["y5"]) for c in cells.to_dict("records")}
    label = {"day": "1 Day", "week": "1 Week", "month": "1 Month"}
    by: dict[str, list] = {}
    for (name, iid, win), fc in base.items():
        if (iid, win) in y5 and (name == "official" or name in BASELINES) and fc.m5:
            by.setdefault(name, []).append(((iid, win), fc.m5))
    for r in samples(run_dirs):
        key = (r["item_id"], label[r["window"]])
        if (r["model"] in models and r["status"] == "ok" and r["paraphrase"] == C.PRIMARY_PROMPT
                and r["effort"] == C.study_effort(r["model"]) and key in y5
                and seq_of[key] in sets.get(r["model"], set())):  # fmt: skip
            by.setdefault(r["model"], []).append((key, r["m5_count_quantiles"]))
    return _diagnose(by, y5)


def live_diagnostics(
    live: Path, tables: dict[str, pd.DataFrame], pro: pd.DataFrame, data_dir: Path = Path("data")
) -> pd.DataFrame:  # fmt: skip
    """`diagnostics` for the live forecasts, on the prospective cells of test B and S2 (`pro`,
    from `confirmatory.b_parts`), in a table apart from the batches'."""
    from laf.live_scores import live_counts

    return _diagnose(*live_counts(live, tables, pro, data_dir))


def _diagnose(by: dict[str, list], y5: dict[tuple, int]) -> pd.DataFrame:
    """The rows of `diagnostics`: `by` holds each forecaster's (cell, nine quantiles), `y5` the
    count observed in each cell."""
    from scipy import stats

    from laf.analysis import PIT_SEED
    from laf.countdist import from_quantiles, log_score, n_test, pit

    rng = np.random.default_rng(PIT_SEED)
    ls_off = {k: log_score(from_quantiles(q).cdf, y5[k])[0] for k, q in by.get("official", [])}
    rows = []
    for name, fcs in sorted(by.items()):
        bound = {f: 0 for f in FLOORS}
        above = fails = 0
        pits, gain = [], {}
        for k, q in fcs:
            y, cdf = y5[k], from_quantiles(q).cdf
            for f in FLOORS:
                bound[f] += log_score(cdf, y, f)[1]
            above += y > q[-1]
            d1, d2 = n_test(cdf, y)
            fails += min(d1, d2) < 0.025
            pits.append(pit(cdf, y, rng))
            if k in ls_off:
                gain.setdefault(k, []).append(ls_off[k] - log_score(cdf, y)[0])
        quakes = sum(y5[k] for k in gain)
        rows.append({
            "forecaster": name, "answers": len(fcs),
            **{f"floor_{f:g}_binds": bound[f] / len(fcs) for f in FLOORS},
            "above_q975": above, "n_test_fail": fails / len(fcs),
            "pit_ks": float(stats.kstest(pits, "uniform").statistic),
            "ig_per_quake": (sum(np.mean(v) for v in gain.values()) / quakes) if quakes else None,
        })  # fmt: skip
    return pd.DataFrame(rows)
