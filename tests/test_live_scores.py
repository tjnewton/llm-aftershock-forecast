import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from laf import confirmatory as C
from laf import live_scores as L
from laf import prospective as P
from laf.analysis import load_tables
from laf.cli import snapshot_ms
from laf.d2 import BASELINES
from laf.registry import load_sequences
from laf.schemas import QKEYS, WINDOWS

PANAMA = next(s for s in load_sequences(Path("config/sequences.toml")) if s.id == "us6000u18k")
SNAP = "20261021T1027Z"  # Panama is development: its outcomes may be scored
NOW = snapshot_ms(SNAP) - 3_600_000


def _answer(m5: int) -> str:
    q = {k: m5 + (i >= 6) for i, k in enumerate(QKEYS)}  # non-decreasing integer quantiles
    win = {"m5_count_quantiles": q, "m4_count_quantiles": q, "m3_count_quantiles": q,
           "p_m3_at_least_one": 0.9, "p_m4_at_least_one": 0.5, "p_m5_at_least_one": 0.3,
           "p_m6_at_least_one": 0.01}  # fmt: skip
    return json.dumps({**{w: win for w in WINDOWS}, "notes": "Synthetic."})


@pytest.fixture(scope="module")
def live(tmp_path_factory):
    """One released Panama issue on a synthetic `live` worktree: seal, receipt, answers from
    both live models (one answer reports another model), baselines, notice."""
    _, items, update_ms = P.issue(Path("data"), SNAP, PANAMA, NOW)
    root = tmp_path_factory.mktemp("live")
    d = root / PANAMA.id / str(update_ms)
    d.mkdir(parents=True)
    (d / "items.jsonl").write_text("".join(i.model_dump_json() + "\n" for i in items))
    first = {i.item_id: min(w.start_ms for w in i.windows) for i in items}
    seal = {"sealed_ms": 1, "items": {k: {"first_window_ms": v, "on_time": True}
                                      for k, v in first.items()}}  # fmt: skip
    (d / "answers.seal.json").write_text(json.dumps(seal))
    matched = next(k for k in first if k.endswith("@live-matched"))
    (d / "receipt.json").write_text(json.dumps({"receipt_ms": first[matched] - 1000}))
    calls = []
    for it in items:
        for m in ("claude-opus-5-5", "gpt-6.1-sol"):
            calls.append({"item_id": it.item_id, "model_requested": m, "model_reported": m,
                          "sample": 0, "effort": "high", "paraphrase": "v3A",
                          "text": _answer(0), "stop_reason": "end_turn"})  # fmt: skip
        calls.append({**calls[-1], "sample": 1, "model_reported": "gpt-other"})  # model change
        # delivered but cut off at the cap while thinking: no text, invalid, never dropped
        calls.append({**calls[-3], "sample": 1, "text": None, "stop_reason": "max_tokens"})
        calls.append({"item_id": it.item_id, "model_requested": "gpt-6.1-sol", "sample": 2,
                      "missed": "budget"})  # fmt: skip
    calls[0]["text"] = calls[0]["text"].replace("Synthetic.", "Line\u2028separator.")
    # as `prospective._jsonl` writes them: raw non-ASCII, so U+2028 stays inside a string
    calls_body = "".join(json.dumps(c, ensure_ascii=False) + "\n" for c in calls)
    (d / "calls.jsonl").write_text(calls_body, encoding="utf-8")
    base = [{"forecaster": b, "item_id": it.item_id, "window": w.label,
             "m5": [0, 0, 0, 0, 0, 1, 1, 2, 2], "p_m5": 0.25}
            for b in BASELINES for it in items for w in it.windows]  # fmt: skip
    (d / "baselines.jsonl").write_text("".join(json.dumps(b) + "\n" for b in base))
    (d / "NOTICE.txt").write_text("not official forecasts\n")
    (root / PANAMA.id / "inclusion.json").write_text(json.dumps({"tier": "primary"}))
    (root / "start.json").write_text(json.dumps({"start_ms": 1, "commit": "abc"}))  # L
    return root, items


def _mature(tables):
    """The outcome snapshot as if fetched long after every window closed."""
    return {**tables, "sequences": tables["sequences"].assign(catalog_end_ms=10**14)}


def test_live_answers_are_scored_like_batch_answers(live):
    root, _ = live
    tables = load_tables(Path("data/processed") / SNAP)
    assert L.live_samples(root, tables).empty  # windows not settled in this snapshot
    s = L.live_samples(root, _mature(tables))
    assert set(s["tier"]) == {"primary"}  # the first-detection decision
    inc = root / PANAMA.id / "inclusion.json"
    inc.write_text(json.dumps({"tier": "primary", "key": "us7000alias"}))
    try:  # the sequence was first tracked under another associated ID
        aliased = L.live_samples(root, _mature(tables))
    finally:
        inc.write_text(json.dumps({"tier": "primary"}))
    assert set(aliased["sequence_id"]) == {"us7000alias"} and len(aliased) == len(s)
    assert set(s["kind"]) == {"matched", "strict"} and set(s["window"]) == set(WINDOWS)
    # gpt-6.1-sol answered as another model in this issue: its accrual stops here (prereg v2 s3)
    assert set(s["model"]) == {"claude-opus-5-5"}
    assert set(s.loc[s["sample"] == 1, "status"]) == {"max_tokens"}  # penalized, not dropped
    assert not s["sample"].eq(2).any()  # a budget miss is listed, never scored
    ok = s[s["status"] == "ok"]
    assert ok["d5"].notna().all() and bool(ok["on_time"].all())
    # the score is the stated probability's (0.3 here), and a cut-off answer states none
    assert ok["valid5"].all() and not s.loc[s["sample"] == 1, "valid5"].any()
    assert s.loc[s["sample"] == 1, "d5"].isna().all()
    one = ok[ok["kind"] == "strict"].iloc[0]  # strict: relative to 0, so the score itself
    assert one["d5"] == pytest.approx(-np.log(0.3 if one["m5_event"] else 0.7))
    assert one["base_d5_naive"] == pytest.approx(-np.log(0.25 if one["m5_event"] else 0.75))
    strict = ok[ok["kind"] == "strict"]  # no official forecast: scores relative to 0
    assert (strict["worst_base_d5"] >= strict["base_d5_naive"]).all()
    assert L.live_start_ms(root) == 1
    # the informative rule on a prospective sequence: generic RJ's sealed month probability
    # (0.25 here) at its first released issue, with no outcome read
    assert L.live_informative(root, 0.10) == {PANAMA.id} and not L.live_informative(root, 0.3)
    assert all("#" in i for i in s["item_id"])  # one scoring ID per issue
    issue = next(root.glob("*/*/baselines.jsonl"))
    kept = issue.read_text()
    issue.unlink()  # released without its baselines record (the baselines push failed)
    try:
        bare = L.live_samples(root, _mature(tables))
        listed = L.live_items(root, tables)
        assert L.live_samples(root, _mature(tables), score="registered").empty
    finally:
        issue.write_text(kept)
    # reading 2.1: the matched item keeps its primary score, without baseline scores (so no S3 or
    # S4 cell); the strict item is not scored; both are listed
    want = s[s["kind"] == "matched"].reset_index(drop=True)
    cols = ["item_id", "window", "model", "sample", "on_time", "valid5", "d5"]
    pd.testing.assert_frame_equal(bare[cols], want[cols])
    assert bare[[f"base_d5_{b}" for b in BASELINES]].isna().all(axis=None)
    assert not listed["baselines"].any()
    assert set(listed["reason"]) == {"no baselines record: not in S3, S4 and the count scores",
                                     "no baselines record: not in S5"}  # fmt: skip
    seqs = _mature(tables)["sequences"]
    sets = {"claude-opus-5-5": {PANAMA.id}}
    elapsed = dict(zip(bare["item_id"], bare["elapsed_days"], strict=True))
    assert len(C.confirmatory_cells(bare, seqs, elapsed, sets=sets)) == bare["window"].nunique()
    for ref in BASELINES:
        assert C.confirmatory_cells(bare, seqs, elapsed, reference=ref, sets=sets).empty


def test_the_origin_at_first_detection_governs(live):
    root, items = live
    tables = _mature(load_tables(Path("data/processed") / SNAP))
    assert set(L.live_samples(root, tables)["origin_ms"]) == {items[0].mainshock.origin_ms}
    inc = root / PANAMA.id / "inclusion.json"
    kept = inc.read_text()
    inc.write_text(json.dumps({"tier": "primary", "time_ms": 123}))
    try:
        assert set(L.live_samples(root, tables)["origin_ms"]) == {123}
        assert L.unissued(root, tables, 124).empty  # before L at first detection
    finally:
        inc.write_text(kept)


def test_a_version_the_event_check_rejects_later_stays_matched(live, tmp_path):
    root, items = live
    tables = _mature(load_tables(Path("data/processed") / SNAP))
    m = next(i for i in items if i.item_id.endswith("@live-matched"))
    b = tables["forecast_bins"]
    gone = (b["sequence_id"] == m.sequence_id) & (b["info_cutoff_ms"] == m.issue_ms)
    assert gone.any()
    revised = {**tables, "forecast_bins": b[~gone]}  # as after a magnitude revision
    want, got = L.live_samples(root, tables), L.live_samples(root, revised)
    pd.testing.assert_frame_equal(got, want)  # read from the version's own product
    assert not L.live_items(root, revised)["reason"].any()
    lost = L.live_samples(root, revised, tmp_path)  # the product is not in the fetch
    assert set(lost["kind"]) == {"strict"}
    reason = L.live_items(root, revised, tmp_path).set_index("item_id")["reason"]
    assert reason[m.item_id].startswith("no published probability: 1 Day")


def test_an_extra_first_forecast_after_a_magnitude_revision(live, tmp_path):
    day = 86_400_000
    m = next(i for i in live[1] if i.item_id.endswith("@live-matched"))

    def issue(folder: str, days: float, mag: float) -> str:
        shock = m.mainshock.model_copy(update={"mag": mag})
        cut = shock.origin_ms + int(days * day)
        d = tmp_path / folder / str(cut)
        d.mkdir(parents=True)
        it = m.model_copy(update={"mainshock": shock, "issue_ms": cut})
        (d / "items.jsonl").write_text(it.model_dump_json() + "\n")
        (d / "NOTICE.txt").write_text("x")
        return f"{folder}/{cut}"

    for t in (0.01, 1.0, 3.0, 7.0):
        issue("a", t, 5.6)
    extra = issue("a", 10.0, 5.3)
    issue("a", 14.0, 5.3)  # a target day after the revision counts
    issue("b", 10.0, 5.3)  # a first version that came late is no extra
    issue("c", 0.01, 5.6)
    issue("c", 3.2, 5.3)  # restarted, but it fills day 3's empty slot
    assert L.extra_issues(tmp_path) == {extra: "extra: mainshock revised from M5.6 to M5.3"}


def test_the_on_time_share_by_slot(live, tmp_path):
    day = 86_400_000
    m = next(i for i in live[1] if i.item_id.endswith("@live-matched"))
    o = m.mainshock.origin_ms

    def issue(folder: str, days: float, on_time: bool, mag: float = 5.6) -> None:
        cut = o + int(days * day)
        d = tmp_path / folder / str(cut)
        d.mkdir(parents=True)
        shock = m.mainshock.model_copy(update={"mag": mag})
        it = m.model_copy(update={"mainshock": shock, "issue_ms": cut, "sequence_id": folder})
        (d / "items.jsonl").write_text(it.model_dump_json() + "\n")
        (d / "NOTICE.txt").write_text("x")
        seal = {"items": {it.item_id: {"first_window_ms": cut + 100}}}
        (d / "answers.seal.json").write_text(json.dumps(seal))
        (d / "receipt.json").write_text(json.dumps({"receipt_ms": cut + (50 if on_time else 100)}))

    for folder, tier in (("a", "primary"), ("b", "secondary")):
        (tmp_path / folder).mkdir()
        (tmp_path / folder / "inclusion.json").write_text(json.dumps({"tier": tier}))
    issue("a", 0.01, False)
    issue("a", 1.0, False)
    issue("a", 3.0, True)
    issue("a", 7.0, True)
    issue("a", 10.0, True, 5.3)  # after a magnitude revision: an extra issue
    issue("b", 3.0, False)  # its first version was missed: this is its day 3, not its first
    ov = pd.DataFrame({"sequence_id": ["b"], "info_cutoff_ms": [o + day // 2], "valid": [True],
                       "duplicate": [False]})  # fmt: skip
    t = L.on_time_by_slot(tmp_path, {"oaf_versions": ov}).set_index("slot")
    assert t["primary_share"].to_dict() == {"first": 0, "1d": 0, "3d": 1, "7d": 1, "extra": 1}
    assert [t[c]["3d"] for c in ("primary_items", "all_items", "all_share")] == [1, 2, 0.5]
    empty = L.on_time_by_slot(tmp_path / "none", {"oaf_versions": ov})
    assert empty.empty and "primary_share" in empty


def test_nothing_released_yet_keeps_the_report_running(tmp_path, monkeypatch):
    from laf import splits

    monkeypatch.setattr(splits, "development_ids", lambda: frozenset())
    empty = L.live_samples(tmp_path, load_tables(Path("data/processed") / SNAP))
    assert empty.empty and "elapsed_days" in empty.columns
    retro = pd.DataFrame([_rows("claude-opus-5-5", f"r{i}", "batch") for i in range(3)])
    clean = pd.Timestamp("2026-10-15", tz="UTC").value // 1_000_000  # Opus 5.5's clean period
    seqs = pd.DataFrame({"sequence_id": [f"r{i}" for i in range(3)], "origin_ms": clean,
                         "mag": 5.5})  # fmt: skip
    recs = C.live_report(retro, empty, seqs, {i: 2.0 for i in retro["item_id"]}, 10**13, None)
    t = {r["hypothesis"]: r for r in recs.to_dict("records")}
    assert t["B retrospective part"]["sequences"] == 3 and t["B prospective part"]["sequences"] == 0


def test_every_live_item_is_listed_with_its_status(live):
    root, _ = live
    rows = {
        r["item_id"]: r
        for r in L.live_items(root, load_tables(Path("data/processed") / SNAP)).to_dict("records")
    }
    m = next(r for i, r in rows.items() if i.endswith("@live-matched"))
    assert m["on_time"] and m["released"] and m["missed_budget"] == 1 and m["answers"] == 4
    assert m["failed"] == 0 and m["after_model_change"] == 2  # gpt-6.1-sol's two answers


def test_only_undelivered_calls_are_transport_errors():
    from laf.openai_runner import _record

    ok = {"model_requested": "m", "model_reported": "m", "error": None}
    claude_cap = ok | {"text": None, "stop_reason": "max_tokens"}  # cap hit while thinking
    claude_refusal = ok | {"text": None, "stop_reason": "refusal"}

    def openai(body: dict) -> dict:
        return ok | _record({"model": "m", "status": body.get("status", "completed"), **body})

    openai_cap = openai({"status": "incomplete", "output": [{"type": "reasoning"}],
                         "incomplete_details": {"reason": "max_output_tokens"}})  # fmt: skip
    openai_refusal = openai({"output": [{"type": "message", "content": [
        {"type": "refusal", "refusal": "no"}]}]})  # fmt: skip
    assert openai_cap["text"] is None and openai_refusal["text"] is None
    for call, want in ((claude_cap, "max_tokens"), (claude_refusal, "refusal"),
                       (openai_cap, "max_tokens"), (openai_refusal, "refusal")):  # fmt: skip
        assert L._status(call, "day") == (want, None, "")
    failed = {"model_requested": "m", "error": "APIConnectionError: down"}  # no model reported
    assert L._status(failed, "day") == ("transport_error", None, "")
    assert L._status(ok | {"error": "x", "text": None}, "day")[0] == "transport_error"
    assert L._status(openai({"status": "failed"}), "day")[0] == "transport_error"


def test_a_model_change_stops_accrual_from_its_issue_on(tmp_path):
    def issue(rel: str, sealed: int, reported: str) -> None:
        d = tmp_path / rel
        d.mkdir(parents=True)
        (d / "answers.seal.json").write_text(json.dumps({"sealed_ms": sealed, "items": {}}))
        calls = [{"model_requested": "m", "model_reported": reported, "error": None},
                 {"model_requested": "o", "model_reported": "o", "error": None},
                 {"model_requested": "m", "missed": "budget"}]  # fmt: skip
        (d / "calls.jsonl").write_text("".join(json.dumps(c) + "\n" for c in calls))

    issue("a/1", 10, "m")
    issue("b/2", 30, "m-new")
    issue("a/3", 20, "m-new")  # the first change, by seal time
    changes = L.model_changes(tmp_path)
    assert changes == {"m": 20}
    assert not L._after_change({"model_requested": "m"}, 10, changes)  # earlier answers stand
    assert L._after_change({"model_requested": "m"}, 30, changes)
    assert not L._after_change({"model_requested": "o"}, 30, changes)
    assert L.live_start_ms(tmp_path) is None  # no start.json before the paid detector starts


def test_scheduled_versions_never_issued_are_listed(tmp_path):
    day = 86_400_000
    origin = 10 * day
    sid = "us7000new"
    cut = [origin + day // 2, origin + day + 3_600_000, origin + 3 * day + 1, origin + 5 * day]
    ov = pd.DataFrame({"sequence_id": sid, "update_ms": [c + 60_000 for c in cut],
                       "info_cutoff_ms": cut, "valid": True, "duplicate": False})  # fmt: skip
    seqs = pd.DataFrame({"sequence_id": [sid, "us7000old"], "origin_ms": [origin, 0]})
    tables = {"oaf_versions": ov, "sequences": seqs}
    for f, inc in ((sid, {"key": sid, "tier": "primary"}),
                   ("us7000alias", {"key": sid, "tier": "primary"}),  # a new preferred ID
                   ("us7000old", {"key": "us7000old", "tier": "primary"}),  # origin before L
                   ("us6000m4", {"key": "us6000m4", "tier": None}),  # not included
                   ("us7000gone", {"key": "us7000gone", "tier": "primary",
                                   "time_ms": origin})):  # not fetched  # fmt: skip
        (tmp_path / f).mkdir()
        (tmp_path / f / "inclusion.json").write_text(json.dumps(inc))
    (tmp_path / sid / str(cut[0] + 60_000)).mkdir()  # "first" issued
    (tmp_path / "us7000alias" / str(cut[2] + 60_000)).mkdir()  # 3d issued under the new ID
    t = L.unissued(tmp_path, tables, origin - day)
    assert t[t["sequence_id"] == sid]["slot"].tolist() == ["1d"]  # day 5 is no scheduled slot
    assert t.loc[t["sequence_id"] == "us7000gone", "reason"].tolist() == [
        "not in the outcome snapshot"
    ]
    assert set(t["sequence_id"]) == {sid, "us7000gone"}
    assert L.unissued(tmp_path, tables, None).empty  # no L yet: nothing is prospective


def _rows(model, sid, kind="matched", on_time=True, origin=10, d=-0.1, mag=5.5):
    return {"model": model, "effort": "high", "variant": "v3A", "status": "ok", "sample": 0,
            "sequence_id": sid, "item_id": f"{sid}@{kind}", "window": "day", "kind": kind,
            "on_time": on_time, "extra": False, "origin_ms": origin, "mag": mag,
            "elapsed_days": 2.0, "d5": d,
            "tier": "primary" if mag >= 5 else "secondary", "table_sequence_id": sid,
            "worst_base_d5": 1.0, **{f"base_d5_{b}": 0.5 for b in BASELINES}}  # fmt: skip


def test_test_b_joins_its_two_parts_and_s2_s5_use_the_live_items(monkeypatch):
    from laf import splits

    monkeypatch.setattr(splits, "development_ids", lambda: frozenset())
    rng = np.random.default_rng(0)
    effects = rng.normal(-0.1, 0.05, 6)
    retro = pd.DataFrame([_rows("claude-opus-5-5", f"r{i}", "batch", d=float(e))
                          for i, e in enumerate(effects)])  # fmt: skip
    start = pd.Timestamp("2026-11-15", tz="UTC").value // 1_000_000
    seqs = pd.DataFrame({"sequence_id": [f"r{i}" for i in range(6)] + [f"p{i}" for i in range(8)],
                         "origin_ms": [start - 10**9] * 6 + [start + 10**6] * 8,
                         "mag": 5.5})  # fmt: skip
    live = pd.DataFrame(
        [_rows(m, f"p{i}", origin=start + 10**6, d=float(rng.normal(-0.2, 0.05)))
         for m in ("claude-opus-5-5", "gpt-6.1-sol") for i in range(6)]
        + [_rows("claude-opus-5-5", "p6", on_time=False, origin=start + 10**6)]  # late: out
        + [_rows("claude-opus-5-5", "p7", origin=start + 10**6, mag=4.6)]  # secondary: out
        + [_rows(m, f"p{i}", "strict", origin=start + 10**6, d=float(rng.normal(-0.2, 0.05)))
           for m in ("claude-opus-5-5", "gpt-6.1-sol") for i in range(6)]
    )  # fmt: skip
    elapsed = {i: 2.0 for i in retro["item_id"]}
    keep = {"r0", "r1", "p0", "p1", "p2"}
    recs = C.live_report(retro, live, seqs, elapsed, start, None, keep).to_dict("records")
    t = {r["hypothesis"]: r for r in recs if r["hypothesis"] not in ("S5", "assay", "informative")}
    assay = {r["model"]: r for r in recs if r["hypothesis"] == "assay"}
    assert set(assay) == {"claude-opus-5-5", "gpt-6.1-sol"}  # on the full B and S2 cells
    info = {r["model"]: r["sequences"] for r in recs if r["hypothesis"] == "informative"}
    assert info == {"claude-opus-5-5": 5, "gpt-6.1-sol": 3}
    # p0 tracked under a frozen key while the tables know it by its new preferred ID
    new_ids = live["table_sequence_id"].replace("p0", "pnew")
    aliased = live.assign(sequence_id=live["sequence_id"].replace("p0", "pkey"),
                          table_sequence_id=new_ids)  # fmt: skip
    seqs2 = pd.concat([seqs, pd.DataFrame({"sequence_id": ["pkey"], "origin_ms": [start + 10**6],
                                           "mag": [5.5]})])  # fmt: skip
    keep2 = (keep - {"p0"}) | {"pnew"}
    recs = C.live_report(retro, aliased, seqs2, elapsed, start, None, keep2).to_dict("records")
    info = {r["model"]: r["sequences"] for r in recs if r["hypothesis"] == "informative"}
    assert info == {"claude-opus-5-5": 5, "gpt-6.1-sol": 3}
    e = pd.Series(
        np.r_[effects, live.iloc[:6]["d5"]],
        [f"r{i}" for i in range(6)] + [f"p{i}" for i in range(6)],
    ).sort_index()
    robust = C.robust(e.to_numpy(), strata=e.index.str[0].to_numpy())  # each part by itself
    assert robust["trimmed_lo"] != C.robust(e.to_numpy())["trimmed_lo"]
    for k, v in robust.items():
        assert t["B"][k] == pytest.approx(v)
    assert np.isfinite(t["B"]["trimmed_mean"]) and pd.isna(t["B"]["hier_noninferior"])
    assert t["B"]["sequences"] == 12  # 6 retrospective + 6 prospective; late and M4.6 out
    assert t["B retrospective part"]["sequences"] == t["B prospective part"]["sequences"] == 6
    assert t["S2"]["sequences"] == 6 and t["S2"]["noninferior"]
    s34 = {(r["hypothesis"], r["model"], r["reference"]): r for r in recs
           if r["hypothesis"] in ("S3", "S4")}  # fmt: skip
    assert s34[("S3", "claude-opus-5-5", "naive")]["sequences"] == 12  # B's full set
    assert s34[("S4", "gpt-6.1-sol", "generic_rj")]["sequences"] == 6  # S2's set
    assert "lower95" in s34[("S4", "claude-opus-5-5", "etas")]
    s5 = [r for r in recs if r["hypothesis"] == "S5"]
    assert {r["model"] for r in s5} == {"claude-opus-5-5", "gpt-6.1-sol"} and len(s5) == 6
    assert {r["sequences"] for r in s5} == {6}
    assert "B with extra forecasts" not in t  # no such forecast, no added row
    more = live[(live["sequence_id"] == "p0")].assign(extra=True, d5=9.0)
    more["item_id"] += "#extra"
    recs2 = C.live_report(retro, pd.concat([live, more]), seqs, elapsed, start, None, keep)
    x = {r["hypothesis"]: r for r in recs2.to_dict("records")}
    assert x["B with extra forecasts"]["mean"] > x["B"]["mean"] == t["B"]["mean"]
    s5x = [r["mean"] for r in recs2.to_dict("records") if r["hypothesis"] == "S5"]
    assert s5x == pytest.approx([r["mean"] for r in s5])
    late = live.assign(on_time=live["kind"] == "matched")  # every strict answer sealed late
    recs = C.live_report(retro, late, seqs, elapsed, start, None).to_dict("records")
    assert not [r for r in recs if r["hypothesis"] == "S5"]
    # the window is [L, S]: a sequence with origin at S is in it (decision 23), one after is out
    at_s = C.live_report(retro, live, seqs, elapsed, start, start + 10**6).to_dict("records")
    assert {r["hypothesis"]: r for r in at_s}["B"]["sequences"] == 12
    before = C.live_report(retro, live, seqs, elapsed, start, start + 10**6 - 1).to_dict("records")
    assert {r["hypothesis"]: r for r in before}["B"]["sequences"] == 6
    # B, its parts and S2 keep the estimate and bounds and carry no verdict
    for h in ("B", "B retrospective part", "B prospective part", "S2"):
        assert np.isfinite(t[h]["lower"]) and t[h]["lower"] < t[h]["mean"] < t[h]["upper"]
        assert all(pd.isna(t[h][c]) for c in C.VERDICT_COLUMNS)
    failed = live.assign(status="transport_error")  # every live call failed
    recs = C.live_report(retro, failed, seqs, elapsed, start, None).to_dict("records")
    t = {r["hypothesis"]: r for r in recs}
    assert t["B prospective part"]["sequences"] == 0 and t["B"]["sequences"] == 6


def test_on_time_and_late_items_are_compared_on_outcome_blind_covariates(live):
    root, _ = live
    d = next(p.parent for p in root.glob("*/*/answers.seal.json"))
    ov = {"sequence_id": [d.parent.name], "update_ms": [int(d.name)], "model": ["ETAS"]}
    tables = {"oaf_versions": pd.DataFrame(ov)}
    t = L.timeliness(root, tables)
    row = t[t["on_time"]].iloc[0].to_dict()
    assert row["items"] == 1 and row["official_models"] == "ETAS 1" and row["mag_median"] > 5


def test_the_sensitivity_variants_of_the_live_scores(live):
    root, items = live
    tables = _mature(load_tables(Path("data/processed") / SNAP))
    key = ["item_id", "window", "model", "sample"]
    main = L.live_samples(root, tables).set_index(key)
    ok = (main["kind"] == "strict") & main["valid5"]  # relative to 0: the score itself
    p = np.where(main.loc[ok, "m5_event"], 0.3, 0.7)  # the probability given to what happened
    got = L.live_samples(root, tables, score="brier").set_index(key)
    assert got.loc[ok, "d5"].to_numpy() == pytest.approx((1 - p) ** 2)
    assert (got.loc[ok, "worst_case_d5"] == 1.0).all()
    tight = L.live_samples(root, tables, clip=0.4).set_index(key)
    assert tight.loc[ok, "d5"].to_numpy() == pytest.approx(-np.log(np.clip(p, 0.4, 0.6)))
    # a tiny circle holds no aftershock; the wider one needs a query known to cover it
    assert not L.live_samples(root, tables, radius=1e-6)["m5_event"].any()
    m = next(i for i in items if i.item_id.endswith("@live-matched"))
    its = pd.DataFrame({"sequence_id": [m.sequence_id], "issue_ms": [m.issue_ms]})
    for covers in (True, False):
        t = {**tables, "issue_times": its.assign(query_covers_x1_5=covers)}
        assert ("matched" in set(L.live_samples(root, t, radius=1.5)["kind"])) == covers
    # three days after the last window: settled by the 2-day rule only
    end = max(w.end_ms for i in items for w in i.windows) + 3 * 86_400_000
    seqs = tables["sequences"].assign(catalog_end_ms=end)
    young = {**tables, "sequences": seqs}
    assert set(L.live_samples(root, young, settle_days=2)["window"]) == set(WINDOWS)
    assert "month" not in set(L.live_samples(root, young)["window"])


def test_the_count_scores_of_the_live_answers(live):
    from laf.d2 import scorer
    from laf.forecast import official_forecast

    root, items = live
    tables = _mature(load_tables(Path("data/processed") / SNAP))
    m = next(i for i in items if i.item_id.endswith("@live-matched"))
    cat = tables["catalog"][tables["catalog"]["sequence_id"] == m.sequence_id]
    mine = [0, 0, 0, 0, 0, 0, 1, 1, 1]  # `_answer(0)`, sorted by level
    sealed = [0, 0, 0, 0, 0, 1, 1, 2, 2]
    for kw in ({}, {"floor": 1e-4}, {"score": "nb_tail"}, {"score": "full"}, {"score": "log_qs"}):
        kw = {"score": "registered", **kw}
        ls = scorer(**kw)
        s = L.live_samples(root, tables, **kw)
        s = s[s["kind"] == "matched"].set_index(["window", "sample"])
        assert not s.loc[(slice(None), 1), "valid5"].any()  # cut off: the whole answer is invalid
        for w in m.windows:
            y = L.count_in_window(cat, m.region, w.start_ms, w.end_ms, 5.0)
            fc = official_forecast(tables["forecast_fractiles"], tables["forecast_bins"],
                                   m.sequence_id, m.issue_ms, w.label)  # fmt: skip
            off = ls(fc.m5, y, fc, "official")
            row = s.loc[(w.key, 0)]
            assert row["valid5"] and row["d5"] == pytest.approx(ls(mine, y) - off)
            # ETAS goes through its nine sealed quantiles, also under "full"
            assert row["base_d5_etas"] == pytest.approx(ls(sealed, y) - off)
            assert row["worst_base_d5"] == pytest.approx(max(ls(sealed, y) - off, 0.0))


def test_the_live_forecasts_get_the_count_diagnostics(live, tmp_path):
    import shutil

    from laf.sensitivity import live_diagnostics

    root, items = live
    tables = _mature(load_tables(Path("data/processed") / SNAP))
    s = L.live_samples(root, tables)
    s = s[(s["kind"] == "matched") & (s["window"] != "month")]  # only the cells it is given
    pro = s.rename(columns={"item_id": "issue_id"})[["model", "issue_id", "window"]]
    pro = pd.concat([pro, pro.assign(model=C.S2_MODEL)])  # its answers must fall to the filters
    # a missed and an undelivered call that hold a readable answer all the same
    root = Path(shutil.copytree(root, tmp_path / "live"))
    path = next(root.glob("*/*/calls.jsonl"))
    calls = L._jsonl(path)
    ok = next(c for c in calls if c["item_id"].endswith("@live-matched") and c.get("text"))
    calls += [{**ok, "sample": 3, "missed": "budget"}, {**ok, "sample": 4, "status": "failed"}]
    path.write_text("".join(json.dumps(c) + "\n" for c in calls))
    by, y5 = L.live_counts(root, tables, pro)
    m = next(i for i in items if i.item_id.endswith("@live-matched"))
    cat = tables["catalog"][tables["catalog"]["sequence_id"] == m.sequence_id]
    assert {w for _, w in y5} == {"day", "week"}
    assert {k[1]: y for k, y in y5.items()} == {
        w.key: L.count_in_window(cat, m.region, w.start_ms, w.end_ms, 5.0)
        for w in m.windows if w.key != "month"}  # fmt: skip
    # one valid answer per cell: the cut-off one, the missed one and the other model's are out
    assert len(by[C.B_MODEL]) == len(by["official"]) == len(by["etas"]) == 2
    assert C.S2_MODEL not in by  # its answers named another model: none count
    t = live_diagnostics(root, tables, pro).set_index("forecaster")
    assert t["ig_per_quake"].dropna().get("official", 0.0) == 0.0  # against itself
    assert t["answers"].eq(2).all() and t["pit_ks"].between(0, 1).all()
    # without the baselines record the model and the official forecast keep their rows
    next(root.glob("*/*/baselines.jsonl")).unlink()
    assert set(live_diagnostics(root, tables, pro)["forecaster"]) == {
        C.B_MODEL, "official"}  # fmt: skip


def test_the_live_issues_get_a_slot_and_a_count_match(live, tmp_path):
    from laf import sensitivity as S

    root, items = live
    m = next(i for i in items if i.item_id.endswith("@live-matched"))
    d = next(root.glob("*/*/NOTICE.txt")).parent
    sid = f"{m.item_id}#{d.name}"
    named = L.matched_slots(root, load_tables(Path("data/processed") / SNAP))
    assert named["item_id"].tolist() == [sid]
    cells = pd.DataFrame({"issue_id": [sid] * 3 + ["b@3d"] * 3, "window": list(WINDOWS) * 2})
    for slot, want in (("first", 3), ("first+1d", 3), ("7d", 2), ("3d", 1), ("extra", 1)):
        assert S.non_overlapping(cells, {sid: slot}).sum() == want + 1
    # the official version's own count, against the catalog the live item shows
    f = L._version(m, Path("data"), int(d.name))
    assert f is not None
    official = next(o.count for o in f.observations if o.magnitude == 5.0)
    row = m.catalog[0].model_copy(update={"mag": 5.0, "t_days": 1.0})
    shown = [row.model_copy(update={"utc_time": str(k)}) for k in range(official)]
    before = row.model_copy(update={"t_days": -1.0})  # a foreshock is no aftershock
    out = tmp_path / d.parent.name / d.name
    out.mkdir(parents=True)
    (out / "NOTICE.txt").write_text("x")
    for catalog, match in (([*shown, before], True), ([*shown, row], False)):
        it = m.model_copy(update={"catalog": catalog, "largest": shown[:1]})
        (out / "items.jsonl").write_text(it.model_dump_json() + "\n")
        assert L.count_matches(tmp_path) == ({sid} if match else set())
    assert L.count_matches(tmp_path, tmp_path) == set()  # the product cannot be read


def test_the_sensitivity_rows_with_the_prospective_answers(monkeypatch):
    from laf import sensitivity as S
    from laf import splits

    monkeypatch.setattr(splits, "development_ids", lambda: frozenset())
    b, s2 = C.B_MODEL, C.S2_MODEL
    start = pd.Timestamp("2026-11-15", tz="UTC").value // 1_000_000
    rng = np.random.default_rng(1)
    extra = {"valid5": True, "worst_case_d5": 5.0}
    retro = pd.DataFrame([_rows(b, f"r{i}", "batch", d=float(d)) | extra
                          for i, d in enumerate(rng.normal(-0.1, 0.05, 6))])  # fmt: skip
    live = pd.DataFrame([_rows(m, f"p{i}", origin=start + 10**6, d=float(rng.normal(0, 0.05)))
                         | extra for m in (b, s2) for i in range(4)])  # fmt: skip
    # p0 is tracked under a frozen key, and one of its answers is invalid
    live.loc[live["sequence_id"] == "p0", "sequence_id"] = "pkey"
    live.loc[0, ["valid5", "status", "d5"]] = [False, "refusal", np.nan]
    ids = [f"r{i}" for i in range(6)] + [f"p{i}" for i in range(4)]
    seqs = pd.DataFrame({"sequence_id": ids, "mag": 5.5, "place": "Guam region",
                         "origin_ms": [start - 10**9] * 6 + [start + 10**6] * 4,
                         # r0 and p0 are neighbors across the two parts, the rest far apart
                         "lat": 0.0, "lon": [0.0, *range(10, 60, 10), 0.1, 70.0, 80.0, 90.0],
                         "depth_km": [10.0] * 6 + [100.0] * 4})  # fmt: skip
    calls = []

    def scored_live(root, tables, data_dir, **kw):
        calls.append(kw)
        return live.assign(d5=live["d5"] + 1.0) if kw.get("clip") == 1e-2 else live

    monkeypatch.setattr(L, "live_samples", scored_live)
    slots = pd.DataFrame({"item_id": live["item_id"].unique(), "slot": "3d"})
    monkeypatch.setattr(L, "matched_slots", lambda *a: slots)
    monkeypatch.setattr(L, "count_matches", lambda *a: {"p1@matched"})
    monkeypatch.setattr(S, "exact_match", lambda *a: {"r1@batch", "r2@batch"})
    labels = [k for k, _ in S.SCORE_VARIANTS]
    scored = {k: retro for k in labels} | {"region radius x1.5": pd.DataFrame()}
    elapsed = {i: 2.0 for i in retro["item_id"]}
    t = S.prospective(retro, retro, scored, Path("x"), {"sequences": seqs}, Path("y"), elapsed,
                      start, None)  # fmt: skip
    got = t.set_index(["analysis", "hypothesis"])
    report = C.live_report(retro, live, seqs, elapsed, start, None).set_index("hypothesis")
    for h in ("B", "S2"):  # the main row is the test's own estimate and bound
        assert got.loc[("main", h), "mean"] == pytest.approx(report.loc[h, "mean"])
        assert got.loc[("main", h), "upper"] == pytest.approx(report.loc[h, "upper"])
    n = got["sequences"]
    assert n["main", "B"] == 10 and got.loc[("main", "B"), "prospective"] == 4
    assert n["main", "S2"] == 4 and n["valid answers only", "B"] == 9
    assert got["mean"]["invalid answers at the worst case", "B"] > got["mean"]["main", "B"]
    assert got["mean"]["probability clipped at 0.01", "S2"] == pytest.approx(
        got["mean"]["main", "S2"] + 1.0)  # fmt: skip
    assert n["region radius x1.5", "B"] == 4  # no batch cell under this variant
    assert n["stratum: depth 70 km or more", "B"] == 4  # the frozen key finds its own row
    assert n["stratum: Marianas region", "B"] == 10 and n["stratum: Alaska", "B"] == 0
    assert set(labels) <= set(t["analysis"]) and "noninferior" not in t
    # every window here is a day window, which the non-overlapping subset keeps for any slot
    assert n["non-overlapping subset", "B"] == 10
    exact = "as-of catalog matches the official count"
    assert n[exact, "B"] == 3 and got["prospective"][exact, "S2"] == 1
    cl = got.loc["cluster-block bootstrap"]  # one cluster holds r0 and p0 (under its frozen key)
    assert cl.loc["B", "clusters"] == 9 and cl.loc["S2", "clusters"] == 4
    assert cl.loc["B", "mean"] == pytest.approx(got["mean"]["main", "B"])
    assert cl["upper"]["B"] < np.inf and cl["upper"]["B"] != got["upper"]["main", "B"]
    # an invalid answer to a count score takes the worst baseline's score, 1.0 here
    assert got["mean"]["count score, log floor 1e-4", "B"] > got["mean"]["main", "B"]
    assert {"score": "registered", "floor": 1e-4} in calls
    assert {"settle_days": 2} in calls and {"score": "probability", "radius": 0.5} in calls
