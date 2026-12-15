"""Settled scores of the 12 registered Panama cells (preregistration v1, section 4: all Panama
cells are scored in a follow-up with a later snapshot and reported separately). No API calls.

    uv run python runs/panama_settled/score.py

Everything but the outcomes comes from the registered snapshot and the October answers, scored
by the frozen `laf.analysis` with the registered notebook's runs, models, seed and bootstrap
size. The outcomes are recounted in the same windows and circles on the settled snapshot.
"""

from pathlib import Path

import numpy as np
import pandas as pd

from laf import analysis as A
from laf.registry import load_sequences
from laf.tables import build_tables

PANAMA = "us6000u18k"
REGISTERED, SETTLED = "20261021T1027Z", "20261215T1737Z"
MODELS = ("claude-haiku-5-5", "claude-sonnet-5-5", "claude-opus-5-5")  # notebooks/analysis.py
B, SEED = 10_000, 20261021
KEY = ["issue_id", "window", "magnitude", "time_start_ms", "time_end_ms"]

processed = Path("data/processed") / REGISTERED
tables = A.load_tables(processed)
items = A.load_items(processed)
seq = next(s for s in load_sequences(Path("config/sequences.toml")) if s.id == PANAMA)
fresh = build_tables(Path("data"), SETTLED, [seq])

old = tables["observed_counts"].query("sequence_id == @PANAMA")
new = fresh["observed_counts"].merge(old[KEY], on=KEY)  # same windows; later issues drop out
assert len(new) == len(old) and new["closed"].all(), "registered windows changed or still open"
where = ["issue_id", "region_lat", "region_lon", "region_radius_km"]
circles = [t["issue_times"].query("issue_id in @old.issue_id")[where] for t in (tables, fresh)]
pd.testing.assert_frame_equal(*(c.reset_index(drop=True) for c in circles))
tables["observed_counts"] = new

cells = A.cells(tables)
assert len(cells) == 12 and cells["primary"].all(), "a window closed less than 21 days before"
runs = sorted(
    p.parent for p in Path("runs").glob("*/results.jsonl") if (p.parent / "requests.jsonl").exists()
)
df = A.score_all(cells, A.baselines(tables, items, cells), A.llm_samples(runs, items))
answers = A.answer_scores(df)
p1 = A.answer_scores(df[(df["paraphrase"] == "p1") | (df["arm"] == "baseline")])  # as for H4

pairs = [
    (f"{f} - official", answers, f, "official")
    for f in sorted(answers["forecaster"].unique())
    if f != "official"
]
pairs += [
    (f"{m}: params - direct", answers, f"{m}|params|I1|high", f"{m}|direct|I1|high")
    for m in MODELS
]
pairs += [
    (f"{m}: I1 - I0 (p1)", p1, f"{m}|direct|I1|high", f"{m}|direct|I0|high") for m in MODELS
]
rows = []
for label, scores, x, ref in pairs:
    d = A.dqs(scores, x, ref)
    if len(d):
        t = A.ci_table(d, np.random.default_rng(SEED), B)  # one sequence: no pooled row
        rows.append(t[t["sequence"] != "pooled"].assign(comparison=label))
table = pd.concat(rows)[["comparison", "cells", "dQS", "lo", "hi"]]

wide = answers.pivot_table(index=["issue_id", "window"], columns="forecaster", values="log_qs")
wide = cells.set_index(["issue_id", "window"])[["y4", "y5", "y6"]].join(wide).reset_index()
wide.to_csv("results/panama_settled_cells.csv", index=False, lineterminator="\n")
table.to_csv("results/panama_settled_dqs.csv", index=False, lineterminator="\n")
print(wide[["issue_id", "window", "y4", "y5", "y6", "official"]].round(3).to_string(index=False))
print(table.round(4).to_string(index=False))
llm = df[df["arm"] != "baseline"]
print(pd.crosstab(llm["forecaster"], llm["status"]).to_string())
