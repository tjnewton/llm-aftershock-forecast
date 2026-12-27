# Referee round: text fixes checked against the code

The items that `referee-round-ranked.md` (sections F to H) left unchecked: referee 2's fixes 4,
6, 7, 10 and 11, referee 3's T10 and the one row of its section 5.2 that section G does not
cover, and the six rows of referee 1's section 4 that section G does not cover (5, 6, 11, 12,
13, 14). Manuscript line numbers are those of `docs/manuscript/manuscript.md` on this branch
after the edits below. `git diff --stat prereg-v2 -- src prompts docs/preregistration-v2.md
config/sequences_confirmatory.toml` is empty on this branch, so the code, prompts and protocol
quoted here are the frozen ones.

Verdicts over the 12 rows: 8 referee right, each with an edit to the manuscript (two of them
partly: the framing clause or the statement about a cited paper was left out); 3 framing, not
a fact; 1 where the manuscript already matches the code. No referee was wrong about the code.
The supplement was not changed.

## Table

| Item | Manuscript location | Verdict | Deciding lines | Change made |
|---|---|---|---|---|
| R2 fix 4: events revised below M3.0 or relocated outside the catalog query are not rebuilt either | Section 2.4, `manuscript.md:267-269` | referee right | `asof.py:77-81`: the event list of the rebuild is today's catalog file ("`cat = read_comcat_csv(...catalog/{seq_id}.csv)`", "current magnitude"); `usgs.py:51`: "`"minmagnitude": f"{mag:.1f}"`"; `usgs.py:165`: "`QUERY_RADIUS_FACTOR = 1.5`"; `usgs.py:211-214`: radius is the largest circle radius plus its offset from the epicenter, times 1.5; `config/sequences_confirmatory.toml:16` and every other entry of the confirmatory, supplementary and forward-excluded configs: "`catalog_min_mag = 3.0`"; `asof.py:98-100`: deleted events are not fetched | "later deleted cannot be rebuilt." -> "later deleted cannot be rebuilt, and neither can events that have since been revised below M3.0 or relocated outside the catalog query, which reaches at least 1.5 times the circle's radius." ("at least" because the query also covers a circle that is not centered on the epicenter.) Still one of the six gaps. |
| R2 fix 6: "None of them is fitted to the events below M5 ..." | Section 2.6, `manuscript.md:364` | framing, not a fact | The parts hold: `analysis.py:115` (rule of thumb counts "`ev["mag"] >= 5.0 - 1e-6`"); `forecast.py:17` ("`MC_FIT = 4.95`"), `:118`; `forecast.py:87-99` (generic RJ reads no event); `etas.py:657` ("`mc = float(it_row["oaf_mc"]) if has_oaf else MC_DEFAULT`"), `:333` ("`keep = m >= mc - 1e-6`"), `:671-674` (events at or above the simulation's minimum magnitude seed the simulated catalogs). But the opening sentence is a summary for emphasis, each baseline's inputs are already stated at `manuscript.md:366-384`, and "none below M5" is not true as written: the ETAS refit takes the official product's completeness magnitude where that is an ETAS product (`etas.py:657`), and the RJ refit's threshold is 4.95 | none |
| R2 fix 7: the rule of thumb counts events in the circle since the mainshock, the mainshock not counted | Section 2.6, `manuscript.md:366-367` | referee right | `analysis.py:113-116`: "`ev = ev[(ev["t_days"] > 0) & (ev["id"] != c["sequence_id"])]`", "`n5 = int((ev["mag"] >= 5.0 - 1e-6).sum())`", "`naive_forecast(n5, item.elapsed_days, t1, t2)`"; `tables.py:327-334`: the rows are those inside the scoring circle before the cutoff | "The number of M≥5 events so far, extended" -> "The number of M≥5 events in the circle since the mainshock, the mainshock itself not counted, extended" |
| R2 fix 10: the information gain per earthquake is against the official forecast and counts an earthquake once in each cell | Section 2.10, `manuscript.md:657-659` | referee right on the code; the comparison with the cited paper is not checked | `sensitivity.py:341-343`: "`gain.setdefault(k, []).append(ls_off[k] - log_score(cdf, y)[0])`", "`quakes = sum(y5[k] for k in gain)`"; `:349`: "`"ig_per_quake": (sum(np.mean(v) for v in gain.values()) / quakes)`"; `docs/adr/0015-seismologist-scoring.md:66-68` | "and the information gain per earthquake [@Rhoades_2011]." -> "and the information gain per earthquake over the official forecast [@Rhoades_2011], in which an earthquake that falls in several cells is counted once in each." Not taken: "it differs from theirs", which is a statement about the cited paper, and "rebuilt from nine quantiles", which Section 2.7 already says of every count score. |
| R2 fix 11: the number test is a share of cells, each tested alone | Section 2.10, `manuscript.md:653-656` | referee right | `sensitivity.py:338-339`: "`d1, d2 = n_test(cdf, y)`", "`fails += min(d1, d2) < 0.025`"; `:347`: "`"n_test_fail": fails / len(fcs)`"; `countdist.py:142-144`; `docs/adr/0015-seismologist-scoring.md:70-73`: "Report the share of cells with delta1 or delta2 below 0.025"; `preregistration-v2.md:616`: "CSEP-style N-test" | "the number test of the Collaboratory for the Study of Earthquake Predictability (CSEP) [@Zechar_2010; @Savran_2022]," -> the same words followed by "applied cell by cell, reported as the share of forecasts whose observed count falls in either 2.5% tail of the count distribution," ("forecasts", not "cells": a model's three answers are counted separately, `sensitivity.py:325`, `:347`.) |
| R3 T10: the paraphrase keeps the structure, the order of the numbers and the schema | Section 4.1, "Wording", `manuscript.md:812-816` | referee right on the facts; the clause "so it tests the wording and nothing else" is framing | `prompts/v3/system_A.txt:6-15` and `prompts/v3/system_B.txt:6-13`: the same five rules in the same order; `prompts/v3/task_direct_A.txt:3-10` and `prompts/v3/task_direct_B.txt:3-8`: M5, M4, M3 quantiles, then the probabilities at M3, M4, M5, M6, in both; `prompts.py:134-136`: one schema file for both ("`PROMPT_DIR / paraphrase[:2] / "schema_direct.json"`"); `prompts.py:105-120`: the same user context and catalog | "The paraphrase check runs for two models only." -> "The paraphrase check runs for two models only, and the paraphrase keeps the structure, the order of the requested numbers and the answer schema of the registered prompt." The clause "so it tests the wording and nothing else" was left out. |
| R3 5.2 row 4 and R1 row 6: "chatbot" in the protocol against "not a conversation in a consumer chatbot" | Section 2.5, `manuscript.md:312-316` | already right in the manuscript; whether to note the protocol's word is framing | `preregistration-v2.md:83`: "**Unit of answer:** a single chatbot answer to a fixed prompt."; `preregistration-v2.md:281-284`, `:312` describe API calls, batch or live, as the code makes them | none |
| R1 row 5: "nothing in either direction" against "measurably worse" for an inconclusive result | Abstract note `manuscript.md:59-61`; Section 2.8, `:466-469` | framing, not a fact | The manuscript repeats the protocol in both places: `preregistration-v2.md:126` ("inconclusive (either label) ... Nothing in either direction.") and `:105-106`; the code has the label: `confirmatory.py:273` ("`WORSE_UNBOUNDED = "inconclusive, worse than the official forecast"`"), `:284`. Resolving it changes what the abstract may say (R1's fix 4) | none |
| R1 row 11: the stopping rule lacks the order and the meaning of "eligible" | Section 2.9, `manuscript.md:615-617` | referee right | `preregistration-v2.md:470-472`: "the first 26 eligible prospective M>=5 sequences in order of first detection); eligible means included as primary at its first detection"; `live_status.py:19-20` ("`ELIGIBLE_N = 26`", "`WINDOW_MS = 182 * 86_400_000`"), `:30`, `:36` | "the first 26 eligible M≥5 sequences, or" -> "the first 26 eligible M≥5 sequences in order of first detection (eligible: included as a primary sequence at its first detection), or" |
| R1 row 12: the count score's penalty for an invalid answer is not described | Section 2.5, `manuscript.md:351-353` | referee right | `sensitivity.py:240-241`: "The count score keeps its own rule for an invalid answer (the worst of the five baselines)", "`_COUNT: dict[str, Any] = {"invalid": "worst_baseline"}`"; `confirmatory.py:505-507`; `d2.py:243-246`, `:295-298`; `preregistration-v2.md:728-731`: "the worst score in the cell among the five baselines (official, generic RJ, RJ-MLE, the rule of thumb, the legacy-ETAS refit) ... is kept for the count score" | After "For every other target the whole answer must be valid." added: "In the count-score analyses an invalid answer takes the worst score in its cell among the official forecast and the four baselines." |
| R1 row 13: the count score's floor is not given | Section 2.7, `manuscript.md:420-422` | referee right | `countdist.py:25`: "`LOG_FLOOR = 1e-6  # p(n) floor before the log (ADR 0015)`"; `countdist.py:136-139`; `preregistration-v2.md:78-79`: "latent-PCHIP reconstruction, power-law upper tail, floor 1e-6" | After "rebuilt the same way." added: "The probability that the rebuilt distribution gives to the observed count is floored at $10^{-6}$ before the logarithm is taken." |
| R1 row 14: "the power available is the reason" | Section 2.8, `manuscript.md:465` | framing, not a fact | `preregistration-v2.md:534-535`: "the power available justifies it". The manuscript repeats the protocol; whether the simulation still supports that reason is a judgment (R1's fix 8) | none |

## Needs a count or citation

Referee 2's fixes 1, 2, 5, 9 and 13. No count was computed and nothing under `data/` was opened.

- **Fix 1** (`manuscript.md:82-83`, what is updated as a sequence unfolds). Needs a checked
  citation: that the operational RJ forecast updates productivity from the aftershocks above the
  completeness magnitude while the other parameters stay generic, read in Page et al. (2016)
  (`references.bib:390`) and Hardebeck et al. (2019) (`references.bib:198`), not in a summary.
  The word "usually" would also need a count: at how many of the primary set's 472 issue times
  the official product's `p` and `c` equal the generic values, from the columns `oaf_p`, `oaf_c`
  of `issue_times.parquet` against `generic_p`, `generic_c_days` of `sequences.parquet` in
  `data/processed/20261029T2000Z/` (`tables.py:287-290`, `forecast.py:97-98`).
- **Fix 2** (`manuscript.md:234`, the circle). Needs a citation for the rule by which USGS sets
  the forecast circle; referee 2 marks it "not verified" and no entry of `references.bib` has
  been checked for it. The count in the proposed text, a radius of 10 km at 448 of 472 issue
  times, is already in the manuscript (`manuscript.md:796`) but no referee traced it to a
  tracked file: it is the column `region_radius_km` of `issue_times.parquet` in the same folder
  (`tables.py:279`), over the primary set.
- **Fix 5** (`manuscript.md:274-277`, completeness). Needs two counts on the primary set: the
  number of sequences and the number of cells whose official product states a completeness
  magnitude below 3.0, and the same above 3.0. Source: the column `oaf_mc` of
  `issue_times.parquet` (`tables.py:287-290`), or `mc` of `oaf_versions.parquet`
  (`d2.py:247-255`), restricted to the 89 sequences of `confirmatory.eligible`, with three
  windows per issue for the cells. The regional values already in the text (3.5, 4.6, 3.0) are
  `magcomp_mcat` of `sequences.parquet`.
- **Fix 9** (`manuscript.md:404`, doublet or foreshock). Needs a citation: Jones (1985) is not
  in `references.bib` (the only Jones entries are `Reasenberg_1989` at `:432` and
  `Reasenberg_1994` at `:443`), so its full reference has to be found and read, and
  `Reasenberg_1989` has to be checked for the foreshock reading before it is cited here.
- **Fix 13** (`manuscript.md:90-91`, "mostly in preprints"). Needs a citation check, no count:
  `Xiong_2026` (`references.bib:613`) and `Zhu_2026` (`references.bib:642`) are both entered as
  arXiv preprints; whether either has since appeared in a journal has to be looked up, and
  "mostly" implies a report that is not a preprint, which would need its own reference.

## Code against preregistration

No case where the frozen code computes something other than what the protocol registers. Three
places where the protocol's wording is looser than the code, all already reflected in the
manuscript and none edited anywhere:

- `preregistration-v2.md:30` lists "events since deleted from ComCat" as the gap of the rebuilt
  catalog. By `asof.py:77-81` and `usgs.py:51`, `:165` the rebuild also misses events that today
  are below M3.0 or outside the query circle. The protocol's list of known gaps does not name
  them.
- `preregistration-v2.md:27`: "The prompt lists at most 800 events, with daily counts beyond
  that." The code lists the most recent ones and gives daily counts for the whole period
  (`prompts.py:50-51`).
- `preregistration-v2.md:83`: "a single chatbot answer". The calls are API requests, as the
  protocol itself says at `:281-284` and `:312`.

## What I did not check

- Nothing under `runs/` or `data/` was opened, and nothing was run: no test, no command of the
  package, no count. Every number in the edits was read in the code, the configs or the
  protocol.
- No cited paper was read. The edits on the number test and the information gain describe what
  the code computes; they say nothing about how the cited papers define those quantities.
- Referee 2's fix 6: the claim that smaller events enter the ETAS refit "only as parents" was
  read in `etas.py:657-674` only; `simulate_legacy` was not traced line by line.
- The 448 and 472 of fix 2, the 463 of 472 and every other count already in the manuscript are
  taken as written.
- The rows of referee 1's table that section G covers (1 to 4, 7 to 10), referee 3's rows 1 to 3
  and its fixes T1 to T9, and referee 2's fixes 3, 8 and 12 were not rechecked.
- Referee 3's remark that prompt B calls the mainshock "a large earthquake"
  (`prompts/v3/system_B.txt:1-2`) is true of the file; it is not among the text fixes and
  nothing was changed for it.
- The live detector's deployed code (the service worktree) was not read; the stopping rule was
  read in `live_status.py` on this branch and in the protocol.
- The supplement was read in full and needed no change for these items.
