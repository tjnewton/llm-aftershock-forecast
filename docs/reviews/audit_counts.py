"""Four metadata counts on the collected confirmatory batches (prereg-v2-code-audit.md,
section 5). No answer text, no token usage and no outcome is kept or printed.

    python -I docs/reviews/audit_counts.py RUNS_DIR [SNAPSHOT_DIR ...]
    python -I docs/reviews/audit_counts.py --self-test

RUNS_DIR is `runs/confirmatory`; a SNAPSHOT_DIR is `data/processed/<snapshot>` (count 4 only;
without one, count 4 is not made and nothing under `data/` is opened). Run it with plain
`python`, not under pytest or IPython, whose tracebacks can print a line being parsed.

What it opens, and the only fields it keeps (the constants below are the whole list):
  RUNS_DIR/*/requests.jsonl   LEDGER
  RUNS_DIR/*/results.jsonl    RESULT (each line is parsed; every other value, the answer's
                              `text` and `usage` among them, is dropped while parsing)
  RUNS_DIR/*/batch.json       BATCH
  SNAPSHOT_DIR/<table>        TABLES (only these columns are read from the file)

Output, tab-separated, printed as each section is made:
  1a  folder, ledger rows, result rows, n_requests, snapshot, ledger-only ids,
      result-only ids, repeated result ids
  1b  request ids in more than one folder (a retry folder repeats ids by design); of those,
      ids with a succeeded row in more than one folder (a request answered twice)
  1c  model, block, paraphrase, effort, arm, info, items, "succeeded rows per item: items"
      (3 expected), requests with no succeeded row, requests with more than one
  1d  model, requests with more than one succeeded row under the key the analysis pools on
      (model, item, effort, paraphrase, sample), whatever their ids, folders or blocks
  2   model, result, stop reason, status, rows. Succeeded rows with an expected stop reason
      (EXPECTED) are one line, so the split between complete, cut-off and refused answers is
      not shown; any other stop reason is shown with its status
  3   folder, model asked, model reported, succeeded rows; then, per model asked, the
      succeeded rows whose reported name differs from it
  4   snapshot, table, statistic, value. Covers the snapshots named only: the live arm's
      sealed ETAS baselines are not read

Not covered: an item that was never sent has no ledger row. Compare 1c's `items` with the
expected set sizes by hand.
"""

import json
import re
import sys
from collections import Counter, defaultdict
from collections.abc import Iterator
from pathlib import Path

LEDGER = ("custom_id", "item_id", "arm", "info", "paraphrase", "sample", "block", "model", "effort")
RESULT = ("custom_id", "result", "model_reported", "stop_reason", "status")
BATCH = ("n_requests", "snapshot")
TABLES = {
    "oaf_versions.parquet": ("valid", "error"),
    "etas_forecasts.parquet": ("min_mag", "min_mag_source"),
}
GROUP = ("model", "block", "paraphrase", "effort", "arm", "info")
KEY = ("model", "item_id", "effort", "paraphrase", "sample")  # d2._attempt_key less the window
EXPECTED = ("end_turn", "completed", "max_tokens", "refusal")


def _load(text: str, keep: tuple[str, ...]) -> dict:
    return json.loads(text, object_pairs_hook=lambda kv: {k: v for k, v in kv if k in keep})


def _rows(path: Path, keep: tuple[str, ...]) -> list[dict]:
    out = []
    with path.open(encoding="utf-8") as f:
        for n, x in enumerate(f, 1):
            if x.strip():
                try:
                    out.append(_load(x, keep))
                except ValueError:  # the message names the place, never the line's content
                    where = f"{path.parent.name}/{path.name}"
                    raise SystemExit(f"{where}: line {n} is not JSON") from None
    return out


def run_counts(runs: Path) -> Iterator[tuple]:
    folders_of: dict[str, set[str]] = defaultdict(set)  # request id -> folders asked in
    won_in: dict[str, set[str]] = defaultdict(set)  # request id -> folders it succeeded in
    by_group: dict[tuple, Counter] = defaultdict(Counter)  # group -> (item, key) -> succeeded
    pooled: Counter = Counter()  # analysis key -> succeeded rows
    c2: Counter = Counter()
    c3: Counter = Counter()
    differs: Counter = Counter()
    # the folders `laf confirmatory` pools (src/laf/cli.py:805)
    for d in sorted(p for p in runs.iterdir() if (p / "results.jsonl").exists()):
        ledger = {r["custom_id"]: r for r in _rows(d / "requests.jsonl", LEDGER)}
        res = _rows(d / "results.jsonl", RESULT)
        b = d / "batch.json"
        batch = _load(b.read_text(encoding="utf-8"), BATCH) if b.exists() else {}
        ids = Counter(r["custom_id"] for r in res)
        yield (
            "1a", d.name, len(ledger), len(res), batch.get("n_requests"), batch.get("snapshot"),
            len(set(ledger) - set(ids)), len(set(ids) - set(ledger)),
            sum(n > 1 for n in ids.values()),
        )  # fmt: skip
        for cid, m in ledger.items():
            folders_of[cid].add(d.name)
            key = tuple(m.get(k) for k in KEY)
            by_group[tuple(m.get(k) for k in GROUP)][(m.get("item_id"), key)] += 0
            pooled[key] += 0
        for r in res:
            m = ledger.get(r["custom_id"], {})
            model, ok = m.get("model"), r.get("result") == "succeeded"
            if ok:
                key = tuple(m.get(k) for k in KEY)
                won_in[r["custom_id"]].add(d.name)
                by_group[tuple(m.get(k) for k in GROUP)][(m.get("item_id"), key)] += 1
                pooled[key] += 1
                c3[(d.name, model, r.get("model_reported"))] += 1
                differs[model] += r.get("model_reported") != model
            if ok and r.get("stop_reason") in EXPECTED:
                c2[(model, "succeeded", "expected stop reason", "")] += 1
            else:
                c2[(model, r.get("result"), r.get("stop_reason") or "", r.get("status") or "")] += 1
    twice = sum(len(v) > 1 for v in won_in.values())
    yield ("1b", sum(len(v) > 1 for v in folders_of.values()), twice)
    for g in sorted(by_group, key=str):
        per_item: Counter = Counter()
        for (item, _), n in by_group[g].items():
            per_item[item] += n
        shape = " ".join(f"{k}:{v}" for k, v in sorted(Counter(per_item.values()).items()))
        won = by_group[g].values()
        yield ("1c", *g, len(per_item), shape, sum(n == 0 for n in won), sum(n > 1 for n in won))
    many: Counter = Counter()
    for key, n in pooled.items():
        many[key[0]] += n > 1
    yield from (("1d", k, n) for k, n in sorted(many.items(), key=str))
    yield from (("2", *k, n) for k, n in sorted(c2.items(), key=str))
    yield from (("3", *k, n) for k, n in sorted(c3.items(), key=str))
    yield from (("3", "differs", k, n) for k, n in sorted(differs.items(), key=str))


def _reason(error: str) -> str:
    """A rejection reason without its values: the first three lines, each cut before pydantic's
    `[type=..., input_value=...]`, with every number masked."""
    lines = [x.split(" [type=")[0].strip() for x in error.splitlines()[:3]]
    text = re.sub(r"-?\d+(\.\d+)?", "#", " | ".join(lines))
    return re.sub(r"errors? for", "error(s) for", text)[:120]


def table_counts(snapshot: Path) -> Iterator[tuple]:
    import pyarrow.parquet as pq

    for name, cols in TABLES.items():
        if not (snapshot / name).exists():
            yield ("4", snapshot.name, name, "missing", "")
            continue
        t = pq.read_table(snapshot / name, columns=list(cols)).to_pydict()
        if name == "oaf_versions.parquet":
            yield ("4", snapshot.name, name, "rows", len(t["valid"]))
            yield ("4", snapshot.name, name, "valid", sum(t["valid"]))
            why = Counter(_reason(e) for e in t["error"] if e)
            yield from (("4", snapshot.name, name, k, n) for k, n in sorted(why.items()))
        else:
            m = [x for x in t["min_mag"] if x is not None]
            yield ("4", snapshot.name, name, "rows", len(m))
            yield ("4", snapshot.name, name, "largest min_mag", max(m, default=""))
            yield ("4", snapshot.name, name, "rows with min_mag above 5", sum(x > 5 for x in m))
            src = sorted(Counter(t["min_mag_source"]).items(), key=str)
            yield from (("4", snapshot.name, name, f"source {k}", n) for k, n in src)


def main(argv: list[str]) -> Iterator[tuple]:
    runs, snapshots = Path(argv[0]), [Path(s) for s in argv[1:]]
    if snapshots:  # fail before anything is read, not after the run counts
        import pyarrow.parquet  # noqa: F401
    for p in (runs, *snapshots):
        if not p.is_dir():
            raise SystemExit(f"not a directory: {p}")
    yield from run_counts(runs)
    for s in snapshots:
        yield from table_counts(s)


def self_test() -> None:
    import tempfile

    import pyarrow as pa
    import pyarrow.parquet as pq

    def write(path: Path, rows: list[dict]) -> None:
        with path.open("w", encoding="utf-8") as f:
            for r in rows:
                print(json.dumps(r), file=f)

    def req(item: str, s: int, cid: str | None = None) -> dict:
        return {
            "custom_id": cid or f"{item}-{s}", "item_id": item, "sample": s, "model": "m",
            "block": "confirmatory", "paraphrase": "v3A", "effort": "high", "arm": "direct",
            "info": "full", "params_sha256": "x",
        }  # fmt: skip

    def ok(cid: str, stop: str = "end_turn") -> dict:
        return {
            "custom_id": cid, "result": "succeeded", "model_reported": "m-1", "status": stop,
            "stop_reason": stop, "text": "SECRET-ANSWER", "usage": {"status": "SECRET"},
        }  # fmt: skip

    with tempfile.TemporaryDirectory() as tmp:
        a, b, snap = Path(tmp) / "runs" / "a", Path(tmp) / "runs" / "b", Path(tmp) / "snap"
        for d in (a, b, snap):
            d.mkdir(parents=True)
        write(a / "requests.jsonl", [req(i, s) for i in ("i1", "i2") for s in range(3)])
        failed = {"custom_id": "i2-2", "result": "errored", "error": {"status": "SECRET"}}
        write(a / "results.jsonl", [ok(f"i1-{s}") for s in range(3)])
        write(b / "results.jsonl", [ok("i2-2"), ok("i1-0"), ok("x9", "failed")])
        with (a / "results.jsonl").open("a", encoding="utf-8") as f:
            for r in (ok("i2-0"), ok("i2-1"), failed):
                print(json.dumps(r), file=f)
        # b: a retry, the same request answered again, and the same cell under another id;
        # it has no batch.json, like a local-model folder
        write(b / "requests.jsonl", [req("i2", 2), req("i1", 0), req("i1", 1, "x9")])
        meta = {"n_requests": 6, "snapshot": "S", "x": "SECRET"}
        (a / "batch.json").write_text(json.dumps(meta), encoding="utf-8")
        errors = [None, "magMain 5.1 vs event magnitude 5.6", "1 validation error for Forecast"]
        cols = {"valid": [True, False, False], "error": errors, "observed": ["SECRET"] * 3}
        pq.write_table(pa.table(cols), snap / "oaf_versions.parquet")
        cols = {"min_mag": [4.5, 5.5], "min_mag_source": ["rule", "rule"]}
        pq.write_table(pa.table(cols), snap / "etas_forecasts.parquet")
        out = list(main([str(Path(tmp) / "runs"), str(snap)]))
        (b / "results.jsonl").write_text("{SECRET", encoding="utf-8")
        try:
            list(main([str(Path(tmp) / "runs")]))
            raise AssertionError("a bad line must stop the run")
        except SystemExit as e:
            assert str(e) == "b/results.jsonl: line 1 is not JSON", e
    group = ("m", "confirmatory", "v3A", "high", "direct", "full")
    assert "SECRET" not in repr(out), out
    assert ("1a", "a", 6, 6, 6, "S", 0, 0, 0) in out, out
    assert ("1a", "b", 3, 3, None, None, 0, 0, 0) in out, out
    assert ("1b", 2, 1) in out and ("1d", "m", 2) in out, out
    assert ("1c", *group, 2, "3:1 5:1", 0, 2) in out, out
    assert ("2", "m", "succeeded", "expected stop reason", "", 7) in out, out
    assert ("2", "m", "succeeded", "failed", "failed", 1) in out, out
    assert ("2", "m", "errored", "", "", 1) in out, out
    assert ("3", "b", "m", "m-1", 3) in out and ("3", "differs", "m", 8) in out, out
    assert ("4", "snap", "oaf_versions.parquet", "rows", 3) in out, out
    assert ("4", "snap", "oaf_versions.parquet", "magMain # vs event magnitude #", 1) in out, out
    assert ("4", "snap", "oaf_versions.parquet", "# validation error(s) for Forecast", 1) in out
    assert ("4", "snap", "etas_forecasts.parquet", "rows with min_mag above 5", 1) in out, out
    print("self-test ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        self_test()
    elif len(sys.argv) < 2:
        raise SystemExit(__doc__)
    else:
        for row in main(sys.argv[1:]):
            print(*row, sep="\t", flush=True)
