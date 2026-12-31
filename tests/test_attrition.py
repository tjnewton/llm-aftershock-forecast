import json
from types import SimpleNamespace

import pandas as pd

from laf import analysis, attrition
from laf import confirmatory as C
from laf import live_scores as L

A, S2 = "gpt-5.1-2025-11-13", C.S2_MODEL


def _samples(rows):
    cols = ["item_id", "window", "status"]
    return pd.DataFrame(rows, columns=cols).assign(
        model=A, variant=C.PRIMARY_PROMPT, effort=C.study_effort(A))  # fmt: skip


def test_every_lost_cell_and_sequence_has_a_reason(monkeypatch):
    cells = pd.DataFrame({
        "issue_id": ["s1@1", "s1@1", "s1@1", "s2@1", "s2@1", "live@1"],
        "sequence_id": ["s1", "s1", "s1", "s2", "s2", "live"],
        "window": ["1 Day", "1 Week", "1 Month", "1 Day", "1 Week", "1 Day"],
        "issue_ms": 5, "primary": [True, True, False, True, True, True], "oaf_cell": True,
    })  # fmt: skip
    monkeypatch.setattr(analysis, "cells", lambda t: cells)
    bins = pd.DataFrame({"sequence_id": ["s1", "s1", "s1", "s2"], "info_cutoff_ms": 5,
                         "window": ["1 Day", "1 Week", "1 Month", "1 Day"],
                         "magnitude": 5.0, "probability": 0.1})  # fmt: skip
    seqs = pd.DataFrame({"sequence_id": ["s1", "s2", "s3", "live"],
                         "n_oaf_versions": [2, 1, 0, 1]})  # fmt: skip
    tables = {"forecast_bins": bins, "sequences": seqs}
    s = _samples([("s1@1", "day", "ok"), ("s1@1", "day", "refusal"),
                  ("s1@1", "day", "transport_error"),
                  ("s1@1", "week", "transport_error")])  # fmt: skip
    r = attrition.retrospective(s, tables, (A,), {A: {"s1", "s2", "s3", "live"}}, {"live"})
    got = {(x["issue_id"] or x["sequence_id"], x["window"]): (x["answers"], x["reason"])
           for x in r.fillna({"issue_id": "", "window": ""}).to_dict("records")}  # fmt: skip
    assert got == {
        ("s1@1", "1 Day"): (2, ""),  # an invalid answer is delivered
        ("s1@1", "1 Week"): (0, "every answer failed"),
        ("s1@1", "1 Month"): (0, "window not settled"),
        ("s2@1", "1 Day"): (0, "no answer collected"),
        ("s2@1", "1 Week"): (0, "no published probability"),
        ("s3", ""): (0, "no valid official version"),
    }
    t = attrition.summary(r).set_index("what")
    assert (t["expected"]["sequences"], t["scored"]["sequences"]) == (3, 1)
    assert (t["expected"]["cells"], t["scored"]["cells"]) == (5, 1)
    assert t["expected"]["sequences lost: no valid official version"] == 1


def test_the_live_arm_lists_its_lost_cells(tmp_path, monkeypatch):
    def issue(folder, name, receipt):
        d = tmp_path / folder / name
        d.mkdir(parents=True)
        (d / "NOTICE.txt").write_text("x")
        seal = {"items": {f"{folder}@live-matched": {"first_window_ms": 100}}}
        (d / "answers.seal.json").write_text(json.dumps(seal))
        (d / "receipt.json").write_text(json.dumps({"receipt_ms": receipt}))

    for f, tier, at in (("a", "primary", 20), ("none", "primary", 20), ("sec", "secondary", 20),
                        ("old", "primary", 5)):  # before L  # fmt: skip
        (tmp_path / f).mkdir()
        (tmp_path / f / "inclusion.json").write_text(json.dumps({"tier": tier, "time_ms": at}))
    issue("a", "1", 50)
    issue("a", "2", 100)  # late
    issue("a", "3", 50)  # extra
    issue("sec", "4", 50)
    issue("a", "5", 50)  # settled, and no call of either model is left: no row in `samples`
    end = {"day": 0, "week": 1, "month": 0}  # the week window is not settled
    windows = [SimpleNamespace(key=k, label=v, end_ms=end[k]) for k, v in attrition.WINDOW.items()]
    tables = {"forecast_bins": pd.DataFrame(), "sequences": pd.DataFrame(
        {"sequence_id": ["a"], "catalog_end_ms": [21 * 86_400_000]})}  # fmt: skip
    monkeypatch.setattr(L, "_items", lambda d: [
        SimpleNamespace(item_id=f"{d.parent.name}@live-matched", sequence_id=d.parent.name,
                        windows=windows)])  # fmt: skip
    monkeypatch.setattr(L, "extra_issues", lambda root: {"a/3": "extra"})
    monkeypatch.setattr(L, "_p_official", lambda b, it, w, *a: None if w == "1 Month" else 0.1)
    s = pd.DataFrame({"kind": "matched", "item_id": "a@live-matched#1", "window": "day",
                      "model": [C.B_MODEL, C.B_MODEL, S2],
                      "status": ["ok", "ok", "transport_error"]})  # fmt: skip
    r = attrition.live(tmp_path, s, tables, tmp_path, 10, None)
    assert set(r["sequence_id"]) == {"a", "none"}
    b = r[r["model"] == C.B_MODEL]
    first = b[b["issue_id"] == "a@live-matched#1"].set_index("window")
    assert first["reason"].to_dict() == {
        "1 Day": "",
        "1 Week": "window not settled",
        "1 Month": "no published probability",
    }
    assert first["answers"]["1 Day"] == 2
    assert b["reason"].value_counts()[["not on time", "extra forecast"]].tolist() == [3, 3]
    assert b.loc[b["sequence_id"] == "none", "reason"].tolist() == ["no released forecast"]
    s2 = r[(r["model"] == S2) & (r["issue_id"] == "a@live-matched#1")].set_index("window")
    assert s2["reason"]["1 Day"] == "no answer delivered"
    empty = r[r["issue_id"] == "a@live-matched#5"].groupby("window")["reason"].unique()
    assert empty["1 Day"].tolist() == ["no answer delivered"]
    assert empty["1 Week"].tolist() == ["window not settled"]
