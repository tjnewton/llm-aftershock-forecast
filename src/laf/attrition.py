"""The attrition of sequences and cells (prereg v2 section 4: "A sequence with no valid official
version or no primary cell drops out, and that attrition is reported").

One row per model and cell of its test set, with the reason the cell is not scored (empty when
it is) and the number of delivered answers; a sequence without any cell has one row without an
issue. `summary` counts them. Nothing here changes what is scored."""

import json
from pathlib import Path

import pandas as pd

from laf import confirmatory as C

COLUMNS = ("arm", "model", "sequence_id", "issue_id", "window", "answers", "reason")
WINDOW = {"day": "1 Day", "week": "1 Week", "month": "1 Month"}


def _published(tables: dict[str, pd.DataFrame]) -> set[tuple]:
    """(sequence, information cutoff, window) with a published probability at M>=5."""
    b = tables["forecast_bins"]
    b = b[(b["magnitude"] == 5.0) & b["probability"].notna()]
    return set(zip(b["sequence_id"], b["info_cutoff_ms"], b["window"], strict=True))


def retrospective(
    samples: pd.DataFrame, tables: dict[str, pd.DataFrame], models: tuple[str, ...],
    sets: dict[str, set[str]] | None = None, prospective: set[str] | frozenset[str] = frozenset(),
) -> pd.DataFrame:  # fmt: skip
    """The batches: every official cell of each model's clean M>=5 set. `samples` is
    `laf.d2.analyze`'s table; `prospective` are the live arm's sequences, counted in `live`."""
    from laf import analysis as A

    cells = A.cells(tables)  # refuses sealed outcomes
    cells = cells[cells["oaf_cell"]]
    published = _published(tables)
    versions = tables["sequences"].set_index("sequence_id")["n_oaf_versions"]
    s = samples[samples["variant"] == C.PRIMARY_PROMPT]
    rows = []
    for m in models:
        ids = (sets[m] if sets else C.eligible(tables["sequences"], m)) - prospective
        mine = s[(s["model"] == m) & (s["effort"] == C.study_effort(m))]
        key = [mine["item_id"], mine["window"].map(WINDOW)]
        delivered = mine["status"].ne("transport_error").groupby(key).sum().to_dict()
        own = cells[cells["sequence_id"].isin(ids)]
        for c in own.to_dict("records"):
            k = (c["issue_id"], c["window"])
            if not c["primary"]:
                reason = "window not settled"
            elif (c["sequence_id"], c["issue_ms"], c["window"]) not in published:
                reason = "no published probability"
            elif k not in delivered:
                reason = "no answer collected"
            else:
                reason = "" if delivered[k] else "every answer failed"
            rows.append(
                ("retrospective", m, c["sequence_id"], *k, int(delivered.get(k, 0)), reason)
            )
        for sid in sorted(ids - set(own["sequence_id"])):
            reason = "no official issue" if versions[sid] else "no valid official version"
            rows.append(("retrospective", m, sid, None, None, 0, reason))
    return pd.DataFrame(rows, columns=list(COLUMNS))


def live(
    root: Path, samples: pd.DataFrame, tables: dict[str, pd.DataFrame], data_dir: Path,
    live_start_ms: int, stop_ms: int | None,
) -> pd.DataFrame:  # fmt: skip
    """The live arm: every matched cell of the sequences included as primary with origin in
    [L, S], for B's and S2's model. `samples` is `live_scores.live_samples`' table, which has
    no row for a cell without a retained call, so settling is read from `tables`. The
    scheduled versions never issued are in `live_scores.unissued`."""
    from laf import live_scores as L
    from laf.analysis import PRIMARY_SETTLING_DAYS

    catalog_end = tables["sequences"].set_index("sequence_id")["catalog_end_ms"]
    s = samples[samples["kind"] == "matched"]
    given = s[s["status"] != "transport_error"].groupby(["model", "item_id", "window"]).size()
    extras, end = L.extra_issues(root), float("inf") if stop_ms is None else stop_ms
    issues = L.released(root)
    folders: dict[str, list[Path]] = {}
    for p in sorted(root.glob("*/inclusion.json")):
        inc = json.loads(p.read_text(encoding="utf-8"))
        if inc.get("tier") == "primary" and live_start_ms <= inc["time_ms"] <= end:
            folders.setdefault(inc.get("key") or p.parent.name, []).append(p.parent)
    rows = []
    for sid, dirs in folders.items():
        mine = [d for d in issues if d.parent in dirs]
        for m in (C.B_MODEL, C.S2_MODEL):
            for d in mine:
                seal = json.loads((d / "answers.seal.json").read_text(encoding="utf-8"))["items"]
                receipt = d / "receipt.json"
                at = json.loads(receipt.read_text(encoding="utf-8"))["receipt_ms"] if (
                    receipt.exists()) else None  # fmt: skip
                for it in L._items(d):
                    if not it.item_id.endswith("@live-matched"):
                        continue
                    iid = f"{it.item_id}#{d.name}"
                    late = at is None or at >= seal[it.item_id]["first_window_ms"]
                    for w in it.windows:
                        n = int(given.get((m, iid, w.key), 0))
                        if d.relative_to(root).as_posix() in extras:
                            reason = "extra forecast"
                        elif late:
                            reason = "not on time"
                        elif n:
                            reason = ""
                        elif L._p_official(
                            tables["forecast_bins"], it, w.label, data_dir, int(d.name)
                        ) is None:  # fmt: skip
                            reason = "no published probability"
                        elif (w.end_ms + PRIMARY_SETTLING_DAYS * 86_400_000
                              > catalog_end[it.sequence_id]):  # fmt: skip
                            reason = "window not settled"
                        else:
                            reason = "no answer delivered"
                        rows.append(("prospective", m, sid, iid, w.label, n, reason))
            if not mine:
                rows.append(("prospective", m, sid, None, None, 0, "no released forecast"))
    return pd.DataFrame(rows, columns=list(COLUMNS))


def summary(rows: pd.DataFrame) -> pd.DataFrame:
    """Per arm and model: the sequences and cells of the test set, how many are scored, the
    delivered answers per scored cell, and the cells (or whole sequences) lost per reason."""
    out = []
    for (arm, m), g in rows.groupby(["arm", "model"], sort=True):
        scored, cells = g[g["reason"] == ""], g[g["issue_id"].notna()]
        head = {"arm": arm, "model": m}
        out.append(head | {"what": "sequences", "expected": g["sequence_id"].nunique(),
                           "scored": scored["sequence_id"].nunique()})  # fmt: skip
        out.append(head | {"what": "cells", "expected": len(cells), "scored": len(scored),
                           "answers_min": scored["answers"].min(),
                           "answers_max": scored["answers"].max()})  # fmt: skip
        for reason, x in g[g["reason"] != ""].groupby("reason"):
            what = "cells" if x["issue_id"].notna().all() else "sequences"
            out.append(head | {"what": f"{what} lost: {reason}", "expected": len(x), "scored": 0})
    return pd.DataFrame(out)
