# Preregistration v2 against the code: audit summary

The preregistration (`docs/preregistration-v2.md`, tag `prereg-v2`, commit ba1eced2) was read
sentence by sentence against the code at that commit by six auditors, one per scope. Their
reports hold every row and every quote:

| Scope | Report | Rows |
|---|---|---|
| Sections 1-2: estimand, score, decision rule | `prereg-v2-audit-1-hypotheses.md` | 80 |
| Sections 6-7: analysis, invalid answers | `prereg-v2-audit-2-analysis.md` | 83 |
| Sections 3, 8: models, requests, budget | `prereg-v2-audit-3-models.md` | 61 |
| Sections 4, 11: data, cells, freeze | `prereg-v2-audit-4-data.md` | 47 |
| Section 5: prospective protocol | `prereg-v2-audit-5-prospective.md` | 46 |
| Baselines and the official comparator | `prereg-v2-audit-6-baselines.md` | 40 |

Nothing was run, and nothing under `runs/` or `data/` was opened, except two metadata reads by
the lead that hold no answer (section 4). This file lists what the lead re-read in both texts.
A finding marked "not re-read" is the auditor's alone; its quotes are in the report named.

## 1. What matches

The primary path of test A matches the text, row by row: the log score, the clip
[0.001, 0.999] applied to every forecaster by one function, the mean of the three answers'
scores, the mean over sequences of per-sequence means, the bootstrap-t bound (B = 10,000, seed
20261031), the level 0.05, the margin 0.02, the five labels, the controls C1 and C2, the log 2
penalty and the rule for a usable M>=5 probability, the retry rule, and the gate (no output
before it). The request path matches too: model IDs, clean dates, effort settings, k = 3, the
32,000 output cap, the schema and the prompt hashes. On the live side, no path was found that
counts a late matched item as on time.

`docs/deviations.md` (v2 part) holds three entries, all on budget or batch order. None of the
findings below is in it.

## 2. Mismatches with the text, re-read by the lead in both texts

The reading the analysis uses for each of 2.1 to 2.6, 2.8 and 2.9 is fixed in the entry of
2026-12-23 in `docs/deviations.md`; where that entry and a "Reading" line below differ, the
entry governs.

Each one is a failure path or an edge, not the main path. None has moved a number yet. They are
listed for the author because the remedy, if one is wanted, is a deviation that is better
written before any outcome is seen.

### 2.1 A released live issue without a baselines record is skipped whole

- Text, `preregistration-v2.md:449-450`: "A delivered invalid answer, even one without text, is
  scored under section 7, never excluded." And `:647`: "Every released issue is scored on the
  outcome snapshot".
- Code, `src/laf/live_scores.py:122-123`: `if not (d / "baselines.jsonl").exists():` /
  `continue  # a pipeline failure: no registered penalty pool; listed by `live_items``.
- What differs: the matched item's score needs only the model's answer and the official
  probability, but the whole issue is dropped, on-time matched item included.
- State today: 26 issues are on the `live` branch and all 26 have a baselines seal, so this
  has not happened.
- Reading: a mismatch that binds only if a baselines step ever fails after the answers seal
  is pushed. To bring to the author: decide now whether such an issue's matched item is scored.

### 2.2 A matched live cell without a published probability in the outcome snapshot is dropped and not listed

- Text, `preregistration-v2.md:444`: "Late, missed and failed items are listed with reasons and
  never backfilled."
- Code, `src/laf/live_scores.py:152-154`: `p_off = _p_official(bins, it.sequence_id,
  it.issue_ms, w.label)` / `if p_off is None:` / `continue  # no published probability to
  score against`. The official probability is read from the outcome snapshot, which keeps only
  versions that pass the event check on that day, `src/laf/oaf.py:207-208`:
  `if isinstance(mag_main, float | int) and abs(mag_main - mag) > 0.25:` /
  `return f"magMain {mag_main} vs event magnitude {mag}"`.
- What differs: if a mainshock's magnitude is revised by more than 0.25 after an issue, the
  matched cells of the versions issued before the revision vanish from test B, and no list
  names them. The selection is on a magnitude revision, not on the outcome.
- Reading: an unregistered exclusion. To bring to the author: at least list these cells, and
  say which event check governs (at issue time, or at S + 90 days).

### 2.3 "Never backfilled" has a failure path

- Text, `preregistration-v2.md:444` (as above).
- Code, `src/laf/live.py:53`: `newest = ov[ov["valid"] & ~ov["duplicate"].astype(bool)]
  .sort_values("info_cutoff_ms").iloc[-1]`, with the only guards at
  `src/laf/prospective.py:334-337` (`if issued(f"{seq.id}/{update_ms}"):` ... `out.mkdir(
  parents=True, exist_ok=False)`).
- What differs: if a scheduled version's first try failed before its folder was made, and the
  next new version is a duplicate or invalid, the old version is built and issued then. Its
  matched item is still judged by its real push time, so it would be late in nearly every case.
- State today: the `live` branch holds 26 issues and the detector's log holds 26 published
  detections, so no issue exists without its detection.
- Reading: a known failure path to record; harmless for the on-time rule.

### 2.4 Exclusion decisions do not survive a lost local state

- Text, `preregistration-v2.md:348-349`: "Mainshock magnitudes are those of the frozen snapshot
  (retrospective) or at first detection (prospective)."
- Code, `src/laf/live_watch.py:373`: `if tier and seq_dir and not (seq_dir /
  "inclusion.json").exists():`. Only an inclusion is published to the branch; an exclusion
  (magnitude, aftershock, before the start) lives in `state.json` alone.
- What differs: after a lost or restored state, an excluded event's next version is decided
  again on the values ComCat shows then.
- State today: `ops/deploys.md` shows no restore. Reading: nothing to do unless a restore
  happens; then the window from the backup's time to the loss is checked by hand.

### 2.5 "Origin in [L, S]" is tested on two origin values

- Text, `preregistration-v2.md:474-475`: "Prospective sequences have origin in [L, S]
  (decisions 23 and 27)."
- Code: the detector and S use the origin at first detection (`src/laf/live_watch.py:141-142`);
  the analysis uses the origin in the first scored item, `src/laf/confirmatory.py:687-688`:
  `if live_start_ms <= r["origin_ms"] <= end and r["tier"] == "primary"`.
- What differs: the sequence that defines S has origin equal to S. If its first scored issue is
  not the one at first detection and ComCat moved the origin later meanwhile, it drops out.
- Reading: a wording ambiguity with a real edge. The author should say which origin governs.

### 2.6 An OpenAI response with HTTP 200 and a failed body counts as a delivered answer

- Text, `preregistration-v2.md:699-701`: "A delivered answer without text (cut off while
  reasoning, or a refusal with no text) is invalid too, batch or live; only a failure to
  deliver an answer is a transport error."
- Code, `src/laf/openai_runner.py:350-351`: `if resp.get("status_code") == 200 and not
  x.get("error"):` / `row |= {"result": "succeeded", **_record(resp["body"])}`. Such a row is
  never resent (`src/laf/runner.py:357`).
- What differs: a body whose own status is `failed` would get the log 2 penalty where a second
  reading of "failure to deliver" would retry it. Whether the API ever returns one is not
  verified.
- Reading: an ambiguity that one metadata count settles (section 5, check 2).

### 2.7 The size simulation uses 2,000 resamples per simulated study

- Text, `preregistration-v2.md:228`: "**Power, with the registered bootstrap-t:**"; the
  registered test uses B = 10,000.
- Code, `src/laf/confirmatory.py:194-196`: `def size(effects: np.ndarray, n: int, delta: float
  = DELTA, alpha: float = 0.025, sims: int = 2000, b: int = 2000, ...`; `src/laf/cli.py:965`
  passes no `b`.
- Reading: wording, not a deviation: "registered bootstrap-t" names the method. No
  confirmatory number depends on it. The manuscript now states the 2,000 (local branch).

### 2.8 Live ETAS refit: the official version's revealed minimum magnitude is not used

- Text, `docs/adr/0010-etas-refit.md:61-63`: "Where the matched official version's fractiles
  reveal its own minMag ... that value is used".
- Code: the live issue rows carry `oaf_mc`, `oaf_b` and the other parameters but no
  `oaf_sim_min_mag` (`src/laf/live.py:66-80`), so `src/laf/etas.py:606` finds none and the live
  refit always takes the date rule.
- Reading: a mismatch with the ADR on the live ETAS baseline only (contrasts S4 and S5, not
  tests A or B). The sealed live baselines cannot be recomputed without a deviation. Disclose.

### 2.9 Settling is measured to the catalog's end, which stops 90 days after the mainshock

- Text, `preregistration-v2.md:379-380`: "A cell is primary once its window closed at least 21
  days before the outcome snapshot; 2 days is a sensitivity analysis."
- Code, `src/laf/usgs.py:215`: `t0, t1 = origin_ms - CATALOG_BEFORE_MS, min(now_ms, origin_ms +
  CATALOG_AFTER_MS)` with `CATALOG_AFTER_MS = 90 * DAY_MS` (`:164`), and
  `src/laf/outcome.py:179-181`: `oc_end = oc["sequence_id"].map(end)` / `oc["closed"] =
  oc["time_end_ms"] <= oc_end` / `oc["days_since_close"] = (oc_end - oc["time_end_ms"]) /
  DAY_MS`, where `end` is the sequence's `catalog_end_ms` (`:152`).
- What differs: the text counts the 21 days back from the outcome snapshot; the code counts
  them back from the catalog's end, 90 days after the mainshock. The rule in force is "the
  window ends at most 69 days after the mainshock". The five scheduled slots fit. A "first"
  version issued late loses its month cell (window start after about day 38), then its week
  cell (day 62) and its day cell (day 68). How many cells this touches needs the frozen issue
  table (no outcome); not counted.
- Reading: a mismatch on which cells are primary, fixed by the data and blind to outcomes. To
  bring to the author: state the rule as built, or log it.

### 2.10 Smaller points from the data audit (re-read by the lead)

- "The first valid official version" (`preregistration-v2.md:358`) is in code the valid version
  with the earliest information cutoff, not the first posted (`src/laf/tables.py:57-60`, called
  at `:253` with the keys of `forecasts`, which are information cutoffs, `:155`). A later
  re-post with an earlier window start would become "first" (audit 4, row 23). Wording.
- ADR 0002 (`docs/adr/0002-region-definitions.md:22-23`) says a version is rejected when
  `magMain` differs "by more than 0.3"; the code says 0.25 (`src/laf/oaf.py:207`), as do
  ADR 0013 and the data card. A document slip.
- Not re-read: the prompt catalog is rebuilt at min(creation, window start) while the 99.05%
  check rebuilds at creation (rows 1, 3; referee 2 found the same); the rebuild starts from
  today's M>=3.0 list, so events since revised below 3.0, relocated or merged are missed too,
  where the text names deletion only (6.1); no code writes the candidate list (rows 11, 13).

## 3. Promised and not built (auditors' findings, not re-read line by line by the lead)

Each needs code after the freeze, so each is a deviation to log when built. All can be built
before unsealing, on development data.

| Promise | Text | Report and row |
|---|---|---|
| Attrition of sequences and cells "is reported" | `:351-352` | audit 1, F4 |
| Trimmed mean, median and hierarchical model for test B's two-part set | `:621-622` | audit 2, row 14 |
| Sensitivity and scoring tables for B's prospective answers | section 6 | audit 2, row 62 |
| Invalid rates by stratum and M>=5 event, prospective answers | `:721-722` | audit 2, row 44 |
| Rates of the two probability warnings | `:732-735` | audit 2, row 72 |
| The on-time share by slot | `:439` | audit 5, row 21 |
| The outcome fetch for a sequence whose ComCat ID changed (`usgs.py:192-193` raises) | `:386` | audit 5, row 4 |
| A guard for decision 49 (`laf probe` does not check the split) | section 13 | audit 3, row 61 |

The lead re-read two of these: `:351-352` ("that attrition is reported") and
`src/laf/usgs.py:192-193` (`if event.get("id") != event_id:` / `raise ValueError(...)`).

## 4. Unregistered behavior, and what was checked blind today

- **The confirmatory command pools every run folder it finds** (`src/laf/cli.py:805`:
  `runs = sorted(d for d in a.runs.iterdir() if (d / "results.jsonl").exists())`). It does not
  check k = 3, duplicates or a missing chunk. Re-read by the lead.
- **Test A's set is not pinned to the candidate snapshot** (`src/laf/confirmatory.py:459-462`).
  Checked today from folder names only: the two supplementary batches are both
  `claude-opus-5-5`, so the primary model has no answers on supplementary sequences.
- **Templates are not hashed when a batch is sent**; the evidence is the batch record's commit
  and clean flag. Checked today from `batch.json` (no answers in it): all 11 confirmatory batch
  records have `git_dirty` false, at commits 0d7d4422, d6ba7db3 and fa7388d1, and
  `git diff prereg-v2 <commit> -- src prompts` is empty for all three.
- **ETAS refit on Reasenberg-Jones products.** `src/laf/tables.py:287-290` reads the key `Mc`
  only, and `src/laf/etas.py:656-658` falls back to Mc 4.95 and b 1.0 without it. The auditor
  and referee 2 report that RJ products carry `Mcat`, not `Mc` (463 of 472 issue times); the
  lead re-read the code, not the products. The ADR's "where one exists" allows it; neither the
  preregistration nor the manuscript says it. A text fix.
- **The catalog floor (M3.0) sits above the ETAS simulation's minimum magnitude** (audit 6,
  U1; not re-read). It lowers the ETAS probability; ETAS contrasts only.
- Smaller choices the text leaves open (bootstrap order statistics, 95% percentile intervals
  beside the mean, the zero-spread rules, a verdict flag on the informative row, `--live`
  optional, the primary table written before later steps): audit 1, F6-F10; audit 2, U2-U15.

## 5. Checks to run once the machine is free (none needs an answer's text or an outcome)

Each reads only ledger and metadata fields of the collected batches. They still open files
under `runs/`, so they wait for the author's word. They are made by `audit_counts.py` in this
folder, whose header lists every field it keeps.

1. Every eligible item has exactly three answered ledger rows per model, block and prompt,
   and none has more (closes the pooling finding and audit 1, F4-F6).
2. OpenAI rows with `result` "succeeded" and a `stop_reason` outside `completed`,
   `max_tokens`, `refusal`: the count (closes 2.6).
3. Rows by `model_reported` per run: one name per model (audit 3, U12).
4. `oaf_versions.error` by reason, and the largest `min_mag` in the frozen ETAS forecasts
   (audit 6, rows 10 and 30). These are frozen input tables, not answers.

## 6. Not covered

Vendor API behavior. The
installed packages. Whether any failure path above occurs in the collected batches.
