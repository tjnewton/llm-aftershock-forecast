"""Scores of the released live records (prereg v2 sections 5 and 6): the prospective inputs to
test B, S2 and S5.

The `live` branch (its worktree) holds every issue as `<sequence>/<OAF update ms>/`: the seals,
the push receipt and, once its windows closed, the items, answers and baselines with a NOTICE.
Each released issue is scored on the outcome snapshot: counts of M>=5 events in the item's own
circle and windows. Matched items are scored against the official version they were built from;
strict items have no official forecast, so their scores are taken relative to 0 and only the
contrasts with the pipeline's baselines (S5) use them. A matched item counts for test B and S2
only if GitHub's receipt for its answers seal precedes its first window. Rows match
`laf.d2.analyze`'s per-sample table, so `laf.confirmatory` builds cells from them unchanged.
"""

import json
from pathlib import Path

import numpy as np
import pandas as pd
from pydantic import ValidationError

from laf.catalog import count_in_window
from laf.d2 import BASELINES, CONTROL_P, scorer
from laf.forecast import CellForecast
from laf.items import Item
from laf.oaf import Circle, Forecast, parse_forecast_lenient
from laf.schemas import QKEYS, fields, stated_p5, validate
from laf.scoring import LEVELS, P_CLIP, brier, log_score_binary
from laf.splits import require_outcomes
from laf.usgs import read_raw


def _jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(x) for x in path.read_text(encoding="utf-8").split("\n") if x.strip()]


def released(live: Path) -> list[Path]:
    """Issue folders whose records are released (a NOTICE beside the seals)."""
    return sorted(p.parent for p in live.glob("*/*/NOTICE.txt"))


def live_start_ms(live: Path) -> int | None:
    """L: the paid detector's start, which it records in `start.json` at the root of the branch
    before its first poll (prereg v2 section 5; `live_watch.run`), or None before that."""
    from laf.live_watch import start_ms

    return start_ms(live)


def _delivered(call: dict) -> bool:
    """The provider returned an answer, valid or not; a call with an error, without a reported
    model, or whose OpenAI response has the status `failed` (reading 2.6, docs/deviations.md
    2026-12-23T00:31Z) is a pipeline or transport failure."""
    return (not call.get("error") and call.get("model_reported") is not None
            and call.get("status") != "failed")  # fmt: skip


def included_ids(live: Path) -> set[str]:
    """Every ID of the sequences with an inclusion record (folder and tracking key): they belong
    to the prospective part and to no other (reading 2.5, docs/deviations.md 2026-12-23T00:31Z)."""
    out: set[str] = set()
    for p in live.glob("*/inclusion.json"):
        inc = json.loads(p.read_text(encoding="utf-8"))
        if inc.get("tier"):
            out |= {p.parent.name, inc.get("key") or p.parent.name}
    return out


def model_changes(live: Path) -> dict[str, int]:
    """Per live model, the answers seal time of the first issue where it answered as another
    model (prereg v2 section 3): its accrual stops at that issue; earlier answers stand."""
    out: dict[str, int] = {}
    for seal_path in live.glob("*/*/answers.seal.json"):
        sealed = json.loads(seal_path.read_text(encoding="utf-8"))["sealed_ms"]
        for c in _jsonl(seal_path.parent / "calls.jsonl"):
            m = c["model_requested"]
            if _delivered(c) and c["model_reported"] != m:
                out[m] = min(out.get(m, sealed), sealed)
    return out


def _after_change(call: dict, sealed_ms: int, changes: dict[str, int]) -> bool:
    stop = changes.get(call.get("model_requested", ""))
    return stop is not None and sealed_ms >= stop


def _status(call: dict, window: str) -> tuple[str, float | None, str]:
    """A live answer's status, its stated probability of at least one M>=5 earthquake for one
    window, and its warnings (comma-joined), as the batch answers are read (`laf.d2.samples`).
    The probability is usable whatever else is wrong with the answer (prereg v2 section 7); a
    delivered answer cut off at the cap or refused, even without text, has none and is
    penalized; only an undelivered call is a transport error. Answers from a model change on
    never get here (`model_changes`)."""
    if not _delivered(call):
        return "transport_error", None, ""  # a pipeline or transport failure: listed, left out
    text, stop = call.get("text"), call.get("stop_reason")
    status, _, warn = validate("direct", text, stop, *fields(call.get("paraphrase")))
    return status, stated_p5(text, stop)[window], ",".join(warn)


def _quantiles(call: dict, window: str) -> list[float] | None:
    """The answer's nine M>=5 count quantiles for one window; None unless the whole answer is
    valid, the rule of the count score (prereg v2 section 7)."""
    targets, probs = fields(call.get("paraphrase"))
    status, parsed, _ = validate(
        "direct", call.get("text"), call.get("stop_reason"), targets, probs
    )
    if status != "ok" or not parsed:
        return None
    return [parsed[window]["m5_count_quantiles"][k] for k in QKEYS]


def _sp(p: float | None, event: bool, score: str = "probability", clip: float = P_CLIP) -> float:
    """The score of a probability (the primary one: its clipped log score); NaN without one."""
    if p is None or p != p:
        return float("nan")
    return brier(float(p), event) if score == "brier" else log_score_binary(float(p), event, clip)


def _version(item: Item, data_dir: Path, update_ms: int) -> Forecast | None:
    """The official version a matched item was built from, read from its own product; None if
    that cannot be read."""
    try:
        raw = read_raw(data_dir, f"raw/oaf/{item.sequence_id}/{update_ms}.json")
        f, _ = parse_forecast_lenient(raw)
    except (FileNotFoundError, ValidationError):
        return None
    return f if f.info_cutoff_ms == item.issue_ms else None


def _official_counts(f: Forecast | None, window: str) -> CellForecast | None:
    """The version's published M>=5 count forecast: its nine levels and its whole fractile grid,
    as `forecast.official_forecast` takes them from the tables."""
    values = next((b.fractileValues for w in (f.forecast if f else []) if w.label == window
                   for b in w.bins if b.magnitude == 5.0), None)  # fmt: skip
    if f is None or not values:
        return None
    grid = tuple(f.fractileProbabilities)
    m5 = tuple(float(values[int(np.flatnonzero(np.isclose(grid, t))[0])]) for t in LEVELS)
    return CellForecast(m5, None, None, fractiles_m5=(grid, tuple(float(v) for v in values)))


def _p_official(bins: pd.DataFrame, item: Item, window: str, data_dir: Path, update_ms: int):
    """The matched official version's published probability of at least one M>=5 earthquake.
    The event check was applied when the issue was built (reading 2.2, docs/deviations.md
    2026-12-23T00:31Z): a version it rejects later, so absent from `bins`, is read from its own
    product in the fresh fetch. None if that cannot be read."""
    b = bins[(bins["sequence_id"] == item.sequence_id) & (bins["info_cutoff_ms"] == item.issue_ms)
             & (bins["window"] == window) & (bins["magnitude"] == 5.0)]  # fmt: skip
    if len(b):
        return float(b["probability"].iloc[0])
    f = _version(item, data_dir, update_ms)
    if f is None:
        return None
    return next((b.probability for w in f.forecast if w.label == window
                 for b in w.bins if b.magnitude == 5.0), None)  # fmt: skip


def _items(d: Path) -> list[Item]:
    lines = (d / "items.jsonl").read_text(encoding="utf-8").split("\n")
    return [Item.model_validate_json(x) for x in lines if x.strip()]


def extra_issues(live: Path) -> dict[str, str]:
    """Released issues made only because a magnitude revision made earlier versions invalid,
    with the reason (docs/deviations.md 2026-12-30T11:18Z): the ADR 0004 schedule over the
    sequence's own issues does not pick them, and an earlier issue had another magnitude. They
    are listed and left out of test B, S2 to S4 and S5. Reads no answer and no outcome."""
    from laf.tables import select_issue_times

    groups: dict[str, list[tuple[int, float, str]]] = {}
    for d in released(live):
        inclusion = d.parent / "inclusion.json"
        inc = json.loads(inclusion.read_text(encoding="utf-8")) if inclusion.exists() else {}
        for it in _items(d):
            if it.item_id.endswith("@live-matched"):
                # from the issue's own origin time, which a later revision may shift
                row = (it.issue_ms - it.mainshock.origin_ms, it.mainshock.mag,
                       d.relative_to(live).as_posix())  # fmt: skip
                groups.setdefault(inc.get("key") or d.parent.name, []).append(row)
    out = {}
    for issues in groups.values():
        issues.sort()
        picked = {p.issue_ms for p in select_issue_times(0, [t for t, _, _ in issues])}
        for i, (t, mag, rel) in enumerate(issues):
            other = next((m for _, m, _ in issues[:i] if m != mag), None)
            if t not in picked and other is not None:
                out[rel] = f"extra: mainshock revised from M{other:g} to M{mag:g}"
    return out


COLUMNS = ("item_id", "window", "sequence_id", "table_sequence_id", "kind", "on_time", "extra",
           "part", "origin_ms", "mag", "tier", "elapsed_days", "worst_base_d5", "worst_case_d5",
           "m5_event", *(f"base_d5_{b}" for b in (*BASELINES, "constant")), "model", "effort",
           "variant", "sample", "status", "warnings", "valid5", "d5")  # fmt: skip


def live_samples(
    live: Path, tables: dict[str, pd.DataFrame], data_dir: Path = Path("data"),
    score: str = "probability", clip: float = P_CLIP, radius: float = 1.0,
    settle_days: int | None = None, floor: float | None = None,
) -> pd.DataFrame:  # fmt: skip
    """One row per released live answer and window, on the outcome snapshot `tables` (the
    columns are kept when nothing is released yet). Item IDs repeat across a sequence's issues
    (`<sequence>@live-matched`), so each row's `item_id` adds the issue's OAF update time.
    `tier` is the sequence's first-detection decision (`<sequence>/inclusion.json`, prereg v2
    section 4) and `origin_ms` the origin published with it (reading 2.5); `extra` marks an
    issue of `extra_issues`. An issue without a baselines record keeps its matched item, with
    no baseline scores, and not its strict one (reading 2.1). A window counts only once it
    closed at least 21 days before its sequence's catalog end in the snapshot, the
    batch rule (`analysis.PRIMARY_SETTLING_DAYS`).

    `score`, `clip`, `floor`, `radius` (the circle's scale) and `settle_days` are the sensitivity
    variants of prereg v2 section 6, as `laf.d2.analyze` has them. Above 1, `radius` keeps only
    issues whose catalog query is known to cover it (`issue_times`). Under the count scores
    (`d2.SCORES`) an answer is valid only as a whole, the ETAS refit always goes through its nine
    sealed quantiles, and an issue without its baselines record has no rows: the penalty of an
    invalid answer is the worst baseline's score."""
    from laf.analysis import PRIMARY_SETTLING_DAYS

    def sp(p: float | None, event: bool) -> float:
        return _sp(p, event, score, clip)

    prob = score in ("probability", "brier")
    count = scorer("registered" if prob else score, floor)
    worst_p = float("nan") if not prob else 1.0 if score == "brier" else -np.log(clip)
    covered: set[tuple] = set()
    if radius > 1.0:
        its = tables["issue_times"][tables["issue_times"]["query_covers_x1_5"].astype(bool)]
        covered = set(zip(its["sequence_id"], its["issue_ms"], strict=True))

    cat, bins = tables["catalog"], tables["forecast_bins"]
    catalog_end = tables["sequences"].set_index("sequence_id")["catalog_end_ms"]
    settle_ms = (PRIMARY_SETTLING_DAYS if settle_days is None else settle_days) * 86_400_000
    rows = []
    changes, extras = model_changes(live), extra_issues(live)
    for d in released(live):
        items = _items(d)
        require_outcomes({i.sequence_id for i in items})  # the second gate (laf.splits)
        seal = json.loads((d / "answers.seal.json").read_text(encoding="utf-8"))
        receipt = d / "receipt.json"
        receipt_ms = json.loads(receipt.read_text(encoding="utf-8"))["receipt_ms"] if (
            receipt.exists()) else None  # fmt: skip
        # each baseline's sealed probability (records sealed before prompt v3 have none), or its
        # sealed quantiles for the count scores
        base = {(b["forecaster"], b["item_id"], b["window"]): b.get("p_m5" if prob else "m5")
                for b in _jsonl(d / "baselines.jsonl")}  # fmt: skip
        if not prob and not base:
            continue  # listed by `live_items`
        # a model's answers from its first model change on are left out and listed
        sealed = seal["sealed_ms"]
        calls = [c for c in _jsonl(d / "calls.jsonl")
                 if not c.get("missed") and not _after_change(c, sealed, changes)]  # fmt: skip
        inclusion = d.parent / "inclusion.json"
        inc = json.loads(inclusion.read_text(encoding="utf-8")) if inclusion.exists() else {}
        tier = inc.get("tier")
        for it in items:
            if it.sequence_id not in catalog_end.index:
                raise SystemExit(f"outcome snapshot lacks live sequence {it.sequence_id}")
            kind = "matched" if it.item_id.endswith("@live-matched") else "strict"
            first = seal["items"][it.item_id]["first_window_ms"]
            on_time = receipt_ms is not None and receipt_ms < first
            if radius > 1.0 and (it.sequence_id, it.issue_ms) not in covered:
                continue
            version = None if prob or kind == "strict" else _version(it, data_dir, int(d.name))
            circle = Circle(it.region.lat, it.region.lon, it.region.radius_km * radius)
            own = cat[cat["sequence_id"] == it.sequence_id]  # overlapping catalogs share events
            for w in it.windows:
                if w.end_ms + settle_ms > catalog_end[it.sequence_id]:
                    continue  # not settled in this snapshot
                y = count_in_window(own, circle, w.start_ms, w.end_ms, 5.0)
                event = y >= 1
                sealed_fc = {b: base.get((b, it.item_id, w.label)) for b in BASELINES}
                if prob:
                    ls = {b: sp(p, event) for b, p in sealed_fc.items()}
                else:
                    ls = {b: count(q, y, None, b) for b, q in sealed_fc.items()}
                if kind == "matched" and not prob:
                    fc = _official_counts(version, w.label)
                    if fc is None:
                        continue
                    ls["official"] = off = count(fc.m5, y, fc, "official")
                elif kind == "matched":
                    p_off = _p_official(bins, it, w.label, data_dir, int(d.name))
                    if p_off is None:
                        continue  # no published probability: listed by `live_items`
                    ls["official"] = off = sp(p_off, event)
                else:  # strict windows: no official forecast, scores relative to 0, so an
                    off = 0.0  # invalid answer scores log 2 itself, a probability of one half
                scored = [v for v in ls.values() if not np.isnan(v)]
                if not scored:  # strict, and its baselines record is missing: nothing to score
                    continue
                worst = max(scored)
                cell = {
                    # grouped under the frozen key: a changed preferred ID is one sequence
                    "item_id": f"{it.item_id}#{d.name}", "window": w.key,
                    "sequence_id": inc.get("key") or it.sequence_id,
                    "table_sequence_id": it.sequence_id,  # the ID in the outcome tables
                    "kind": kind, "on_time": on_time, "part": "prospective",
                    "extra": d.relative_to(live).as_posix() in extras,
                    "origin_ms": inc.get("time_ms", it.mainshock.origin_ms),
                    "mag": it.mainshock.mag, "tier": tier,
                    "elapsed_days": it.elapsed_days, "worst_base_d5": worst - off,
                    "worst_case_d5": worst_p - off, "m5_event": event,
                    **{f"base_d5_{b}": ls[b] - off for b in BASELINES},
                    "base_d5_constant": sp(CONTROL_P, event) - off if prob else float("nan"),
                }  # fmt: skip
                for c in calls:
                    if c["item_id"] != it.item_id:
                        continue
                    status, p5, warn = _status(c, w.key)
                    if prob:
                        valid, s = p5 is not None, sp(p5, event)
                    else:
                        q = _quantiles(c, w.key) if status == "ok" else None
                        valid, s = q is not None, count(q, y)
                    rows.append({
                        **cell, "model": c["model_requested"], "effort": c.get("effort"),
                        "variant": c.get("paraphrase"), "sample": c["sample"], "status": status,
                        "warnings": warn,
                        "valid5": valid, "d5": s - off,
                    })  # fmt: skip
    return pd.DataFrame(rows, columns=list(COLUMNS))


def live_counts(
    live: Path, tables: dict[str, pd.DataFrame], pro: pd.DataFrame, data_dir: Path = Path("data")
) -> tuple[dict[str, list], dict[tuple, int]]:  # fmt: skip
    """The M>=5 count quantiles behind the cells `pro` (`confirmatory.b_parts`: on-time matched
    items of the primary sequences, settled, no extra issue) and the count observed in each.
    A model's forecasts are its wholly valid answers on its own cells. The official forecast and
    the sealed baselines count once per cell of any model; an issue without its baselines record
    has no baseline forecasts."""
    own = set(zip(pro["model"], pro["issue_id"], pro["window"], strict=True))
    cells = {k[1:] for k in own}
    by: dict[str, list] = {}
    y5: dict[tuple, int] = {}
    changes, cat = model_changes(live), tables["catalog"]
    for d in released(live):
        items = [i for i in _items(d) if any((f"{i.item_id}#{d.name}", w.key) in cells
                                             for w in i.windows)]  # fmt: skip
        if not items:
            continue
        require_outcomes({i.sequence_id for i in items})  # the second gate (laf.splits)
        sealed = json.loads((d / "answers.seal.json").read_text(encoding="utf-8"))["sealed_ms"]
        calls = [c for c in _jsonl(d / "calls.jsonl")
                 if not c.get("missed") and not _after_change(c, sealed, changes)]  # fmt: skip
        base = {(b["forecaster"], b["item_id"], b["window"]): b["m5"]
                for b in _jsonl(d / "baselines.jsonl")}  # fmt: skip
        for it in items:
            version = _version(it, data_dir, int(d.name))
            events = cat[cat["sequence_id"] == it.sequence_id]
            circle = Circle(it.region.lat, it.region.lon, it.region.radius_km)
            for w in it.windows:
                cell = (f"{it.item_id}#{d.name}", w.key)
                if cell not in cells:
                    continue
                y5[cell] = count_in_window(events, circle, w.start_ms, w.end_ms, 5.0)
                official = _official_counts(version, w.label)
                fcs = [("official", official.m5 if official else None)]
                fcs += [(b, base.get((b, it.item_id, w.label))) for b in BASELINES]
                fcs += [(c["model_requested"], _quantiles(c, w.key)) for c in calls
                        if c["item_id"] == it.item_id and _delivered(c)
                        and (c["model_requested"], *cell) in own]  # fmt: skip
                for name, q in fcs:
                    if q:
                        by.setdefault(name, []).append((cell, q))
    return by, y5


def live_informative(live: Path, threshold: float) -> set[str]:
    """The prospective sequences of the informative-sequence estimand (prereg v2 section 2):
    generic RJ's sealed probability of at least one M>=5 earthquake is at least `threshold`
    in the month window of the sequence's first released issue that has one (its matched
    item). Read from the sealed baselines records alone: no outcome is read. Sequences are
    named as `live_samples` names them (the frozen inclusion key, else the item's ID)."""
    first: dict[str, tuple[int, float]] = {}
    for d in released(live):
        if not (d / "baselines.jsonl").exists():
            continue
        inclusion = d.parent / "inclusion.json"
        inc = json.loads(inclusion.read_text(encoding="utf-8")) if inclusion.exists() else {}
        for b in _jsonl(d / "baselines.jsonl"):
            month = b["forecaster"] == "generic_rj" and b["window"] == "1 Month"
            if month and b["item_id"].endswith("@live-matched") and b.get("p_m5") is not None:
                key, at = inc.get("key") or b["item_id"].split("@")[0], int(d.name)
                if key not in first or at < first[key][0]:
                    first[key] = (at, float(b["p_m5"]))
    return {k for k, (_, p) in first.items() if p >= threshold}


def live_items(
    live: Path, tables: dict[str, pd.DataFrame], data_dir: Path = Path("data")
) -> pd.DataFrame:
    """Every published live item with its on-time status and its answers: delivered (valid or
    invalid), failed (transport), missed (budget) and, of the delivered, those left out after a
    model change, as the prereg lists late, missed and failed items. `reason` says why an item
    is left out of the tests although it was answered: an extra issue (`extra_issues`), a
    matched item with windows whose published probability cannot be read, or, for the tests
    against the baselines and the count scores only, an issue without its baselines record."""
    rows = []
    changes, extras = model_changes(live), extra_issues(live)
    for seal_path in sorted(live.glob("*/*/answers.seal.json")):
        d = seal_path.parent
        seal = json.loads(seal_path.read_text(encoding="utf-8"))
        receipt = d / "receipt.json"
        receipt_ms = json.loads(receipt.read_text(encoding="utf-8"))["receipt_ms"] if (
            receipt.exists()) else None  # fmt: skip
        calls = _jsonl(d / "calls.jsonl")  # empty until released
        rel = d.relative_to(live).as_posix()
        has_base = (d / "baselines.jsonl").exists() or not (d / "NOTICE.txt").exists()
        lost = {
            it.item_id: [w.label for w in it.windows if _p_official(
                tables["forecast_bins"], it, w.label, data_dir, int(d.name)) is None]
            for it in (_items(d) if (d / "NOTICE.txt").exists() else [])
            if it.item_id.endswith("@live-matched")
        }  # fmt: skip
        for item_id, v in seal["items"].items():
            mine = [c for c in calls if c["item_id"] == item_id]
            rows.append({
                "issue": rel, "item_id": item_id,
                "first_window_ms": v["first_window_ms"], "receipt_ms": receipt_ms,
                "on_time": receipt_ms is not None and receipt_ms < v["first_window_ms"],
                "released": (d / "NOTICE.txt").exists(),
                "baselines": has_base,
                "missed_budget": sum(bool(c.get("missed")) for c in mine),
                "failed": sum(not c.get("missed") and not _delivered(c) for c in mine),
                "answers": sum(_delivered(c) for c in mine),
                "after_model_change": sum(
                    _delivered(c) and _after_change(c, seal["sealed_ms"], changes) for c in mine
                ),
                "reason": "; ".join(filter(None, [
                    extras.get(rel, ""),
                    "no published probability: " + ", ".join(lost[item_id])
                    if lost.get(item_id) else "",
                    "" if has_base else "no baselines record: not in " + (
                        "S3, S4 and the count scores" if item_id.endswith("@live-matched")
                        else "S5"),
                ])),
            })  # fmt: skip
    return pd.DataFrame(rows)


def unissued(live: Path, tables: dict[str, pd.DataFrame], start_ms: int | None) -> pd.DataFrame:
    """Missed issues (prereg v2 section 5: missed items are listed, never backfilled): for each
    sequence included at first detection (`<sequence>/inclusion.json` with a tier) with origin
    at L or later, the versions the ADR 0004 schedule picks among the outcome snapshot's valid
    versions (the rule of `prospective.scheduled_slot`) that have no issue on the branch under
    any of its IDs (a changed preferred ID adds a folder with the same inclusion key)."""
    from laf.tables import select_issue_times

    cols = ["sequence_id", "table_sequence_id", "slot", "info_cutoff_ms", "update_ms", "reason"]
    ov = tables["oaf_versions"]
    valid = ov[ov["valid"] & ~ov["duplicate"].fillna(False).astype(bool)]
    origin = tables["sequences"].set_index("sequence_id")["origin_ms"]
    groups: dict[str, tuple[list[str], dict]] = {}
    for p in sorted(live.glob("*/inclusion.json")):
        inc = json.loads(p.read_text(encoding="utf-8"))
        if inc.get("tier"):
            groups.setdefault(inc.get("key") or p.parent.name, ([], inc))[0].append(p.parent.name)
    rows = []
    for key, (folders, inc) in groups.items():
        sid = next((f for f in (key, *folders) if f in origin.index), None)
        o = int(origin[sid]) if sid else inc.get("time_ms")
        if start_ms is None or o is None or inc.get("time_ms", o) < start_ms:
            continue  # not prospective, by the origin at first detection (reading 2.5)
        if sid is None:  # fetch every included sequence (`laf outcome-config`)
            lost = {"sequence_id": key, "reason": "not in the outcome snapshot"}
            rows.append(dict.fromkeys(cols) | lost)
            continue
        issued = {int(d.name) for f in folders for d in (live / f).iterdir() if d.name.isdigit()}
        v = valid[valid["sequence_id"] == sid]
        for pick in select_issue_times(o, [int(c) for c in v["info_cutoff_ms"]]):
            ups = {int(u) for u in v.loc[v["info_cutoff_ms"] == pick.issue_ms, "update_ms"]}
            if not ups & issued:  # any version with the picked cutoff fills the slot
                rows.append({"sequence_id": key, "table_sequence_id": sid, "slot": pick.target,
                             "info_cutoff_ms": pick.issue_ms, "update_ms": min(ups),
                             "reason": "not issued"})  # fmt: skip
    return pd.DataFrame(rows, columns=cols)


def timeliness(live: Path, tables: dict[str, pd.DataFrame]) -> pd.DataFrame:
    """On-time against late matched items on outcome-blind covariates (prereg v2 section 5):
    magnitude, network (the event ID's prefix), time since the mainshock and the official
    model type of the matched version (`oaf_versions.model` at the issue's update time)."""
    import re

    ov = tables["oaf_versions"].drop_duplicates(["sequence_id", "update_ms"])
    model = ov.set_index(["sequence_id", "update_ms"])["model"]
    rows = []
    for d in released(live):
        receipt = d / "receipt.json"
        receipt_ms = json.loads(receipt.read_text(encoding="utf-8"))["receipt_ms"] if (
            receipt.exists()) else None  # fmt: skip
        seal = json.loads((d / "answers.seal.json").read_text(encoding="utf-8"))
        for x in (d / "items.jsonl").read_text(encoding="utf-8").split("\n"):
            it = Item.model_validate_json(x) if x.strip() else None
            if it is None or not it.item_id.endswith("@live-matched"):
                continue
            first = seal["items"][it.item_id]["first_window_ms"]
            net = re.match(r"[a-z]+", it.sequence_id)
            rows.append({"on_time": receipt_ms is not None and receipt_ms < first,
                         "mag": it.mainshock.mag, "network": net.group(0) if net else "",
                         "elapsed_days": it.elapsed_days,
                         "model": model.get((it.sequence_id, int(d.name)))})  # fmt: skip
    df = pd.DataFrame(rows, columns=["on_time", "mag", "network", "elapsed_days", "model"])

    def counts(x: pd.Series) -> str:
        return ", ".join(f"{k} {v}" for k, v in x.fillna("unknown").value_counts().items())

    return df.groupby("on_time").agg(
        items=("mag", "size"), mag_median=("mag", "median"),
        elapsed_days_median=("elapsed_days", "median"),
        networks=("network", counts), official_models=("model", counts),
    ).reset_index()  # fmt: skip


def matched_slots(live: Path, tables: dict[str, pd.DataFrame]) -> pd.DataFrame:
    """The scheduled slot of every released matched item, by its scoring ID (`live_samples`).
    The slot is the ADR 0004 target the issue fills among the sequence's valid versions in the
    outcome snapshot and its own issues (a version rejected later keeps its slot); "extra" for
    an extra issue (`extra_issues`), "other" if it fills none. Reads no answer and no outcome."""
    from laf.tables import select_issue_times

    ov, extras = tables["oaf_versions"], extra_issues(live)
    valid = ov[ov["valid"] & ~ov["duplicate"].fillna(False).astype(bool)]
    issues = []
    for d in released(live):
        inclusion = d.parent / "inclusion.json"
        inc = json.loads(inclusion.read_text(encoding="utf-8")) if inclusion.exists() else {}
        seal = json.loads((d / "answers.seal.json").read_text(encoding="utf-8"))
        receipt = d / "receipt.json"
        at = json.loads(receipt.read_text(encoding="utf-8"))["receipt_ms"] if (
            receipt.exists()) else None  # fmt: skip
        for it in _items(d):
            if it.item_id.endswith("@live-matched"):
                issues.append({
                    "id": f"{it.item_id}#{d.name}",
                    "key": inc.get("key") or d.parent.name, "tier": inc.get("tier"), "item": it,
                    "extra": d.relative_to(live).as_posix() in extras,
                    "on_time": at is not None and at < seal["items"][it.item_id]["first_window_ms"],
                })  # fmt: skip
    rows = []
    for x in issues:
        own = [y["item"] for y in issues if y["key"] == x["key"]]
        cuts = {i.issue_ms for i in own} | {
            int(c) for c in valid.loc[valid["sequence_id"].isin({i.sequence_id for i in own}),
                                      "info_cutoff_ms"]}  # fmt: skip
        picks = select_issue_times(x["item"].mainshock.origin_ms, list(cuts))
        slot = next((p.target for p in picks if p.issue_ms == x["item"].issue_ms), "other")
        rows.append({"item_id": x["id"], "slot": "extra" if x["extra"] else slot,
                     "on_time": x["on_time"], "primary": x["tier"] == "primary"})  # fmt: skip
    return pd.DataFrame(rows, columns=["item_id", "slot", "on_time", "primary"])


def count_matches(live: Path, data_dir: Path = Path("data")) -> set[str]:
    """The released matched items (scoring IDs) whose shown catalog holds as many M>=5
    aftershocks as the official version counted, the live form of `sensitivity.exact_match`:
    after the mainshock, before the cutoff, at M >= 5 - 0.01. Reads no answer and no outcome."""
    out = set()
    for d in released(live):
        for it in _items(d):
            f = (
                _version(it, data_dir, int(d.name))
                if it.item_id.endswith("@live-matched")
                else None
            )
            if f is None:
                continue
            official = next(
                (o.count for o in f.observations if abs(o.magnitude - 5.0) < 1e-9), None
            )
            # ponytail: a catalog cut to its last 800 rows adds only its 20 largest events, so a
            # count above 20 could be low there; use `daily_counts` if that ever happens
            shown = {(r.utc_time, r.mag, r.dist_km) for r in (*it.catalog, *(it.largest or []))
                     if r.t_days > 0 and r.mag >= 5.0 - 0.01}  # fmt: skip
            if official == len(shown):
                out.add(f"{it.item_id}#{d.name}")
    return out


def on_time_by_slot(live: Path, tables: dict[str, pd.DataFrame]) -> pd.DataFrame:
    """The on-time share of the released matched items by scheduled slot (`matched_slots`; prereg
    v2 section 5): of the sequences included as primary, and beside it of all sequences (ADR
    0019 reading 13); an extra issue has a row of its own."""
    df = matched_slots(live, tables)
    out = {}
    for name, g in (("primary", df[df["primary"].astype(bool)]), ("all", df)):
        t = g["on_time"].astype(float).groupby(g["slot"])
        out |= {f"{name}_items": t.size(), f"{name}_on_time": t.sum(), f"{name}_share": t.mean()}
    counts = {f"{n}_{k}": 0 for n in ("primary", "all") for k in ("items", "on_time")}
    return pd.DataFrame(out).fillna(counts).rename_axis("slot").reset_index()
