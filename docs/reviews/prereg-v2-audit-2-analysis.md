# Audit 2: the analysis procedure and invalid outputs (preregistration v2, sections 6 and 7)

Scope: `docs/preregistration-v2.md` lines 514 to 753 (sections 6 and 7) and the entries of
section 13 that restate them, against `src/laf` in the worktree `laf-review`. `git diff
ba1eced2 HEAD -- src/laf prompts config docs/preregistration-v2.md` shows one added file,
`config/sequences_supplementary.toml`; the code and the preregistration read here are those of
the tag. Nothing was run. Nothing under `runs/` or `data/` was opened. `docs/deviations.md`
(v2 part, lines 155 to 202) holds three entries, all about budgets and batch order: none of
the findings below is recorded there.

Verdicts: MATCH, MISMATCH, NOT BUILT, UNCLEAR. "P" is a line of the preregistration.

## Summary

- The primary path matches: resampling unit, B, seed, bootstrap-t bound, level, the log 2
  penalty, the rule for a usable M>=5 probability, the transport-error rule, the gate.
- One MISMATCH: a released live issue without a baselines record is skipped whole, matched
  items included (row 54).
- Four items NOT BUILT, all beside the primary result: the trimmed mean, median and
  hierarchical model for test B's two-part set (row 14); the sensitivity and scoring tables
  for B's prospective part (row 62); invalid rates by stratum and event for prospective
  answers (row 44); the reported rates of the two probability warnings (row 72).
- Three UNCLEAR: which "invalid" the by-arm rate counts (row 43); "no test row" for
  descriptive models (row 51); the four status labels of section 6 against section 2's five
  (row 49).
- The unregistered behavior most able to move test A's number: `laf confirmatory` pools every
  run folder under `--runs` that has a `results.jsonl`, with no check for duplicate answers,
  for a missing (uncollected) batch, or for k (U1). It can be checked on the ledgers before
  any outcome is read.

## Table of rows

| # | P line(s) | Promise | Code | Verdict |
|---|---|---|---|---|
| 1 | 515 | Sequence block bootstrap over the per-sequence mean dS | `confirmatory.py:23-25`, `:67-70` | MATCH |
| 2 | 515 | B = 10,000 | `confirmatory.py:19` | MATCH |
| 3 | 515 | Fixed seed | `confirmatory.py:20`, `:68` (a new generator from `SEED` in every call) | MATCH |
| 4 | 515-516 | Test B resamples its two parts separately | `confirmatory.py:56-62`, `:164-191`, `:755` | MATCH |
| 5 | 517 | Studentized (bootstrap-t) upper bound | `confirmatory.py:75-88` | MATCH |
| 6 | 525-530 | Size simulated from development effects shifted to delta | `confirmatory.py:194-213`, `cli.py:906-975` | MATCH (U12) |
| 7 | 533 | One-sided 0.05 for A | `confirmatory.py:253-255`, `:311-318` | MATCH |
| 8 | 535-537 | Bound at 0.025 in the row `one-sided 0.025` | `sensitivity.py:155` | MATCH |
| 9 | 538-553 | The simulated sizes quoted | `results/confirmatory_size_d3_20261021T2300Z.csv`, `..._d2_...csv` | MATCH (every number found in the cited files) |
| 10 | 547-549 | B simulated as one sample of 33 | `cli.py:917-919` | MATCH |
| 11 | 555 | 10% trimmed mean and median with bootstrap intervals | `confirmatory.py:234-250`, `:307` | MATCH for A, S1 and B's retrospective part (U5) |
| 12 | 556-557 | Leave-one-sequence-out influence on A and B, B with its two parts | `confirmatory.py:701-718`, `sensitivity.py:223-230` | MATCH |
| 13 | 558-561 | Hierarchical model, sum coding, failure reported in its row | `confirmatory.py:343-380`, `cli.py:819-821` | MATCH (U6) |
| 14 | 621-622 | A, B and S1 "with the trimmed mean, median and hierarchical model" | `confirmatory.py:744-750` (B's row has none) | NOT BUILT for B's two-part set |
| 15 | 562-563 | All sensitivity analyses in one table whatever their result | `sensitivity.py:112-173`, `cli.py:835-851` | MATCH (U9) |
| 16 | 564 | Margins 0.05 and 0.10 | `confirmatory.py:18`, `sensitivity.py:127-128` | MATCH |
| 17 | 565 | Test A on all clean candidates | `sensitivity.py:130-132`, `confirmatory.py:459-462` | MATCH |
| 18 | 566, 681-691 | With the 3 forward-excluded candidates; never in a main analysis | `sensitivity.py:136-137`, `confirmatory.py:438-462` | MATCH |
| 19 | 567-569 | Non-overlapping subset | `sensitivity.py:17`, `:21-30`, `:138` | MATCH |
| 20 | 570 | v3B (A and B models) | `sensitivity.py:18`, `:139-140` | MATCH |
| 21 | 571 | Valid answers only | `sensitivity.py:141-142` | MATCH |
| 22 | 571, 718-720 | Invalid answers at the worst case (6.9 nats) | `sensitivity.py:145-146`, `d2.py:299-301`, `confirmatory.py:503-504` | MATCH |
| 23 | 571-572, 709 | Invalid by the whole answer | `sensitivity.py:143-144`, `confirmatory.py:510-512` | MATCH |
| 24 | 573 (and 65-67) | Clip at 0.0001 and 0.01, without a verdict | `sensitivity.py:243-244`, `:278` | MATCH (the docstring at `sensitivity.py:262-264` says the opposite of the code) |
| 25 | 574-575, 736-737 | Brier score, estimate and bound only; invalid at Brier 1 | `sensitivity.py:245`, `d2.py:220-222`, `:300` | MATCH |
| 26 | 576-577 | Count score through nine quantiles | `sensitivity.py:246` | MATCH |
| 27 | 578 | Log-scale quantile score | `sensitivity.py:251`, `d2.py:105-106` | MATCH |
| 28 | 579 | Full distributions of the official and ETAS forecasts | `sensitivity.py:250`, `d2.py:107-111` | MATCH |
| 29 | 580 | Negative-binomial tail | `sensitivity.py:249`, `d2.py:112-113` | MATCH |
| 30 | 581 | Log floors 1e-4 and 1e-8 | `sensitivity.py:247-248` | MATCH |
| 31 | 581-582 | Floor-binding rate and cells above the 97.5% quantile, per forecaster | `sensitivity.py:283`, `:330-347` | MATCH (U15) |
| 32 | 583-584 | Unbuffered clean rule, own batch for gpt-5.1's 13 | `sensitivity.py:133-134`, `confirmatory.py:429-430`, `:824-825` | MATCH |
| 33 | 585 | Release-date clean rule | `sensitivity.py:133-134`, `confirmatory.py:431-432`, `:396-402` | MATCH |
| 34 | 586 (and 379-380) | 2-day settling rule | `cli.py:837`, `sensitivity.py:150-151`, `analysis.py:70-71` | MATCH (U14: the same cells as the main row on the S + 90 days snapshot) |
| 35 | 587-590 | Exact-match subset, counted as the V0 check counts | `sensitivity.py:33-44`, `:147-149` | MATCH |
| 36 | 591, 663-664 | Region radius x0.5 and x1.5 | `sensitivity.py:252-253`, `d2.py:165-188`, `:263-268` | MATCH |
| 37 | 592-594 | Three strata named in advance | `confirmatory.py:336-340`, `sensitivity.py:152-153` | MATCH |
| 38 | 595-597 | Depth (70 km) and region (Alaska; Guam, Mariana, Micronesia; other), no verdict | `sensitivity.py:47-63`, `:158-168` | MATCH (U8) |
| 39 | 603-610 | `cluster-block bootstrap`: 100 km and 30 days, single linkage, linearized ratio SE | `confirmatory.py:97-161`, `sensitivity.py:157`, `:98-101` | MATCH |
| 40 | 611-615 | `before minus after the model's release` with a 90% interval | `sensitivity.py:66-85`, `:169-172` | MATCH (U9) |
| 41 | 614-615 | No recall probe on confirmatory mainshocks | none in this scope | not verified (a promise about what is not run) |
| 42 | 616 | N-test, PIT, information gain per earthquake | `sensitivity.py:286-351` | MATCH |
| 43 | 617, 752 | Invalid rates by arm, per model | `sensitivity.py:176-188` | UNCLEAR |
| 44 | 617-618, 721-722 | Invalid rates by stratum and by M>=5 event | `sensitivity.py:191-205`, `:232` | MATCH for the batches; NOT BUILT for prospective answers |
| 45 | 619-620 | `laf confirmatory` refuses until both gates are open | `cli.py:802-804`, `splits.py:83-89`, `:98-104`, `:119-123` | MATCH (U2) |
| 46 | 619-620 | No output before the gate | `cli.py:802-824` (first write at 824) | MATCH |
| 47 | 621-622 | Probability score through `d2.analyze(score="probability")` | `cli.py:806-808`, `confirmatory.py:411` | MATCH |
| 48 | 623 | A's decision is its `noninferior` column at 0.05 | `confirmatory.py:311-318` | MATCH |
| 49 | 623-626 | `status` applies section 2's rule | `confirmatory.py:272-284` | UNCLEAR (wording inside the preregistration) |
| 50 | 626 | B and S1 keep estimate and bounds, no status | `confirmatory.py:325-326`, `cli.py:817` | MATCH |
| 51 | 627-628 | Models outside the lists get no test row | `confirmatory.py:323-324`, `cli.py:815-821` | UNCLEAR |
| 52 | 629-635 | Secondary table written beside the tests | `cli.py:827-834` | MATCH (its content belongs to the audit of section 2) |
| 53 | 636-645 | Descriptive table | `descriptive.py:18-52`, `d2.py:338-356`, `cli.py:899-904` | MATCH (U13) |
| 54 | 646-649 | Every released issue is scored | `live_scores.py:118-123` | MISMATCH |
| 55 | 649-652 | Matched against the official probability; strict stands by itself | `live_scores.py:151-157` | MATCH |
| 56 | 652-653 | v2A answers never scored | `confirmatory.py:526-527` (prompt filter `v3A`) | MATCH |
| 57 | 653-658 | B joins both parts, two-part bootstrap, pooled when a part has fewer than two sequences | `confirmatory.py:673-698`, `:755`, `:56-62` | MATCH |
| 58 | 658 | B reported for each part alone | `confirmatory.py:756-757` | MATCH |
| 59 | 658-660 | S2 on the same prospective items; its batch descriptive | `confirmatory.py:758`, `:404-406` | MATCH |
| 60 | 660-661 | S3 and S4 on full sets; S5 on on-time strict items | `confirmatory.py:760-779`, `:796-798` | MATCH |
| 61 | 661-662 | Every live item listed with on-time, failed, missed answers | `live_scores.py:207-235`, `cli.py:887-890` | MATCH |
| 62 | 663-678 | The sensitivity and scoring tables as listed | `cli.py:838`, `:845` (batch answers only) | MATCH for A and S1; NOT BUILT for B's prospective part |
| 63 | 679-680 | Release dates | `confirmatory.py:396-402` | MATCH |
| 64 | 694 | Invalid answer = fixed dS of log 2 | `confirmatory.py:412`, `:501-502`, `:513` | MATCH |
| 65 | 696-699 | Invalid when no usable M>=5 probability: refusal, cut off, unparseable, missing, outside [0, 1] | `schemas.py:89-108`, `d2.py:44-52`, `:331` | MATCH |
| 66 | 698-699 | Batches: mismatched `response.model` invalid | `d2.py:38-39`, `:46-49` | MATCH |
| 67 | 699-701 | Delivered answer without text invalid; only non-delivery is a transport error | `d2.py:36-37`, `runner.py:481-494`, `openai_runner.py:347-358`, `live_scores.py:48-51`, `:79-83` | MATCH (U11) |
| 68 | 701-703 | A defect elsewhere does not invalidate the probability | `schemas.py:104-107`, `d2.py:336-337` | MATCH |
| 69 | 710-712 | Other targets need the whole answer valid | `d2.py:331`, `:338-347`, `descriptive.py:25` | MATCH |
| 70 | 713-714 | Penalty independent of k, cell, other runs; `laf.confirmatory` applies it | `confirmatory.py:501-502` | MATCH |
| 71 | 728-731 | Earlier rule (worst of five baselines) kept for the count score | `sensitivity.py:241`, `confirmatory.py:505-507`, `d2.py:243-246`, `:295-298` | MATCH |
| 72 | 732-735 | The two probability warnings are warnings, with reported rates | `schemas.py:75-85` (warnings); no rate computed | MATCH for "not invalid"; NOT BUILT for "reported rates" |
| 73 | 738-740 | Strict live items: invalid scores log 2 itself | `live_scores.py:156-157`, `:181`, `confirmatory.py:513` | MATCH |
| 74 | 741-742 | RJ-MLE falls back to generic RJ under 10 events | `forecast.py:118-122`, `analysis.py:130-132` | MATCH |
| 75 | 743-744 | M3 below M4 is a warning | `schemas.py:68-74` | MATCH |
| 76 | 745 | Transport errors retried, up to 10 attempts | `runner.py:335`, `:348`, `:361-363` | MATCH |
| 77 | 745-746 | Persistent failures listed and left out | `confirmatory.py:499`, `sensitivity.py:208-213`, `cli.py:895-898` | MATCH |
| 78 | 747-749 | `--retry` resends only errored, expired, cancelled, missing requests, unchanged, ledger hash checked; an answer is never resent | `runner.py:343-370`, `cli.py:734-737`, `:1523-1524` | MATCH |
| 79 | 749-751 | A retried error that a later attempt answered drops out | `d2.py:58-65` | MATCH (U3) |
| 80 | 13: decisions 1, 2, 7, 8, 25, 28, 37, 39, 40, 43, 45, 46, 47, 49 (935-943, 980-981, 990-991, 1015-1023, 1034-1036, 1043-1059) | Decisions restating the rows above | decision 1: row 5; 2: row 7; 7: row 45; 8: row 4; 25: rows 48-49; 28: row 66; 37: rows 64, 22, 44; 39: row 50; 40: rows 37, 49; 43: rows 65, 23; 45: row 8; 46: row 38; 47: row 39; 49: rows 40, 41 | as those rows |
| 81 | 13: 9 (944) | Penalty pool of the five baselines only | `d2.py:243-246` | MATCH (count score only, as decision 37 says) |
| 82 | 13: 13 (948) | k = 3 | the analysis never checks k (`confirmatory.py:528-532`); the sending code was not audited here | not verified at sending; unchecked at scoring (U1) |
| 83 | 13: 21 (971-973) | The unbuffered row has its own batch | `confirmatory.py:812-813`, `:824-825` | MATCH |

## Rows that are not MATCH

### Row 54 (MISMATCH): a released issue without a baselines record is skipped whole

Preregistration, line 647 to 649:

> `laf.live_scores`). Every released issue is scored on the outcome snapshot: whether an
> M>=5 earthquake occurred in the item's own circle and windows, from its own sequence's
> catalog, once settled 21 days. On matched items the answer's stated probability is scored

and, outside my lines but on the same point, line 448 to 450:

> - "Failed" means a pipeline or transport failure: no answer was delivered (an error, or no
>   reported model). A delivered invalid answer, even one without text, is scored under
>   section 7, never excluded.

Code, `src/laf/live_scores.py:122-123`:

```python
        if not (d / "baselines.jsonl").exists():
            continue  # a pipeline failure: no registered penalty pool; listed by `live_items`
```

What differs: when the second record (the baselines) of a released issue is missing, every
answer of that issue is left out of `live_samples`, valid or not, matched or strict. The
matched item needs no baseline for test B or S2: its dS is the answer's score minus the
official one (`live_scores.py:151-155`, `:181`). The comment names the "penalty pool", the
earlier draft's rule; under the registered rule an invalid answer counts log 2 and needs no
pool. The issue is still listed (`live_items`, column `baselines`, `live_scores.py:227`).

Direction: it removes cells, and possibly a whole sequence, from B's prospective part and
from S2. No effect on test A. Whether it happens at all depends on the live branch (I did
not open it): it needs an issue whose answers were sealed and whose baselines never were.

Recorded in `docs/deviations.md`: no.

Reading: a bug to fix before scoring if any released issue lacks `baselines.jsonl`; if none
does, harmless. A fix to frozen code is itself a deviation and needs an entry. The author can
decide it blind: `live_items` already counts such issues without reading an outcome.

### Row 14 (NOT BUILT for B's two-part set): trimmed mean, median, hierarchical model

Preregistration, line 621 to 622:

> - It computes A, B and S1 against the official forecast on the probability score
>   (`d2.analyze(score="probability")`), with the trimmed mean, median and hierarchical model.

Code. The trimmed mean and median are attached only in `report`, `src/laf/confirmatory.py:307`:

```python
    rows = {m: decide(e, delta) | robust(e) for m, e in effects.items()}
```

and the hierarchical model only in `src/laf/cli.py:819-820`:

```python
        hier = {m: hierarchical(g) | ({} if m in PRIMARY else {"hier_noninferior": None})
                for m, g in cells.groupby("model")}  # fmt: skip
```

Both run on `cells`, the batch answers (`cli.py:814`). Test B as registered (both parts) is
computed in `live_report`, whose row is, `src/laf/confirmatory.py:747-750`:

```python
        e = sequence_effects(cells)
        t = decide(e.to_numpy(), strata=strata)
        row = {"hypothesis": label, "sequences": t["sequences"], "mean": t["mean"]}
        return row | {k: t[k] for k in TEST_COLUMNS} | dict.fromkeys(VERDICT_COLUMNS)
```

What differs: the row `claude-opus-5-5` of `confirmatory_<snapshot>.csv` carries the trimmed
mean, median and hierarchical model for Opus 5.5's batch sequences only (B's retrospective
part, and unfiltered by origin before L). The rows `B`, `B prospective part` and `S2` of
`confirmatory_live_<snapshot>.csv` carry the mean and the two bounds and nothing else.

Direction: none on a verdict (B has none). The paper cannot report "beside the mean" for B
as registered without new code.

Recorded: no. Reading: a deviation to bring to the author. Either the paper says these three
are given for B's retrospective part only, or code is added after the freeze (a deviation,
and exploratory if written after unsealing).

### Row 62 (NOT BUILT for B's prospective part): sensitivity and scoring tables

Preregistration, line 677 to 678:

> information gain per earthquake. In every row of these tables a secondary model keeps its
> estimate and bound and carries no verdict.

and line 681: "- Built: tests A, B and S1 with the 3 forward-excluded candidates
(`laf.sensitivity`; they".

Code, `src/laf/cli.py:838` and `:845`:

```python
        sens = sensitivity(samples, tables, elapsed, tested, samples_2d=s2d)
```
```python
        sv = scoring_variants(proc, runs, tables, elapsed, tested)
```

`samples` is the batch table (`cli.py:808`); no live answer reaches either function, with or
without `--live`. `tested = PRIMARY + SECONDARY` (`cli.py:829`), so gpt-6.1-sol (S2) has no
row at all.

What differs: every sensitivity row labelled `claude-opus-5-5` (margins, valid answers only,
worst case, whole answer, strata, cluster bootstrap, clips, Brier, and so on) is computed on
B's retrospective part alone. The prospective answers of B and all of S2 enter no
sensitivity or scoring variant.

Direction: none on a verdict. For B, the registered safeguard "invalid answers at the worst
case" (P 718-720) is not computed where B's new evidence is.

Recorded: no. Reading: a deviation to bring to the author (state the coverage in the paper,
or add code as a logged deviation).

### Row 44 (NOT BUILT for prospective answers): invalid rates by stratum and event

Preregistration, line 721 to 722:

>     - invalid rates are reported by stratum and by whether an M>=5 earthquake occurred in the
>       cell (section 6).

Code, `src/laf/sensitivity.py:191-195` and `:232`:

```python
def invalid_by_cell(samples: pd.DataFrame, cells: pd.DataFrame) -> pd.DataFrame:
    """Invalid answers of the retrospective batches by elapsed-time stratum and by whether an
    M>=5 earthquake occurred in the cell (prereg v2 section 7): a fixed penalty is mild where
    a valid answer would have lost more, so a concentration in hard cells must be visible.
    One row per model, stratum and event, counted over the tests' cells (`cells`)."""
```
```python
           "invalid_cells": invalid_by_cell(samples, cells),
```

What differs: the breakdown covers the batches only. The log 2 penalty also applies to live
answers (`confirmatory.py:692`), and for them the second safeguard of section 7 has no table.

Direction: none on a number; a registered report is missing for B's prospective part and S2.
Recorded: no. Reading: a deviation to bring to the author; small.

### Row 72 (NOT BUILT): the reported rates of the two probability warnings

Preregistration, line 732 to 735:

> - A probability at a larger magnitude above the one at a smaller magnitude, and a probability
>   outside the range the same answer's nine quantiles leave for it, are warnings with reported
>   rates, not invalid: each target is scored on its own numbers. The development rates are in
>   section 3.

Code. The warnings exist, `src/laf/schemas.py:76-77` and `:84-85`:

```python
    if any(d[w][hi] > d[w][lo] for w in WINDOWS for hi, lo in itertools.pairwise(probs)):
        warn.append("incoherent_probabilities")  # P(M>=5) above P(M>=4), and so on
```
```python
    if outside:
        warn.append("probability_outside_quantiles")
```

A search of `src/laf` for both names finds no other use. The only warning rate computed
anywhere is `incoherent_magnitudes`, in the summary of `d2.analyze` (`d2.py:371-374`), and
`laf confirmatory` discards that summary (`cli.py:808`: `samples, _ = analyze(proc, runs,
score=PRIMARY_SCORE)`). No file written by `laf confirmatory` holds the `warnings` column.

What differs: no confirmatory output reports these rates. Live answers do not keep their
warnings at all (`live_scores.py:82`: `status, _, _ = validate(...)`).

Direction: none on a score. Recorded: no. Reading: a reporting gap; the rates can be counted
from the answers without outcomes, but the code that does it would be new (a deviation entry,
harmless).

### Row 43 (UNCLEAR): which "invalid" the by-arm rate counts

Preregistration, line 617 to 618 and line 752:

>   - invalid rates by arm, and by stratum and by whether an M>=5 earthquake occurred in the
>     cell, so that invalid answers concentrated in hard cells are visible (section 7).

> - Invalid rates are reported per model and arm (retrospective batches, prospective answers).

Code, `src/laf/sensitivity.py:183-187`:

```python
    s = pd.concat(arms).drop_duplicates(["arm", "model", "effort", "variant", "item_id", "sample"])
    g = s.groupby(["arm", "model", "effort", "variant"], dropna=False)["status"]
    out = g.value_counts().unstack(fill_value=0)
    scored = out.drop(columns=["transport_error"], errors="ignore").sum(axis=1)
    out["invalid_rate"] = 1 - out.get("ok", 0) / scored.where(scored > 0)
```

Two readings. (a) The rate of answers that get the penalty in the primary score (no usable
M>=5 probability, P 696-699). (b) The rate of answers invalid by the whole answer. The code
takes (b): `status` is `validate`'s whole-answer status, one row per answer. Section 7 itself
says the two differ (P 705-708: three answers invalid by the whole answer, none for the
primary score). The primary-rule rate appears only in `confirmatory_invalid_cells_*.csv`
(column `invalid`, per answer-window, batches only). For prospective answers it appears
nowhere.

Also unregistered in the same function: the rate pools every batch of a model and prompt
under `--runs` (the main batch, the below-M5 sensitivity set, the unbuffered extras, the
forward-excluded candidates), not test A's cells; and `effort` is a grouping key.

Direction: reading (b) overstates the share of answers penalized in the primary score. The
table cannot be used as is for "an invalid rate of 3% alone uses up the margin" (P 723).
Recorded: no. Reading: a wording ambiguity; the paper should name which rate each table
holds.

### Row 51 (UNCLEAR): "no test row" for models outside the lists

Preregistration, line 627 to 628:

>   - Built: the registered bound and its size simulation (`laf confirmatory-size`); models
>     outside the primary and secondary lists (Sonnet 4.6 among them) get no test row.

Code, `src/laf/confirmatory.py:323-324`:

```python
        if m in descriptive:  # no test for descriptive models (prereg v2 section 2)
            rows[m] |= dict.fromkeys(TEST_COLUMNS)
```

with `TEST_COLUMNS = ("upper", "lower", "status", "p", "p_sup", "noninferior", "superior")`
(`confirmatory.py:287`), and the hierarchical columns joined for every model (`cli.py:819-821`).

Two readings. (a) No row. (b) A row without test columns. The code takes (b): Sonnet 4.6 and
the retrospective gpt-6.1-sol get a row with `sequences`, `mean` (the M>=5 mean dS), the
trimmed mean and median with their intervals, and `hier_mu`, `hier_se`, `hier_upper` (a
one-sided Wald bound; only `hier_noninferior` is blanked). The descriptive table registered at
P 636-645 lists M>=4, M>=3 and P(M>=6), not an M>=5 mean for these models.

Direction: none on a registered number. `hier_upper` for a descriptive model is a bound the
registration says these models do not get. Recorded: no. Reading: a wording ambiguity;
harmless if the paper does not read that column as a test.

### Row 49 (UNCLEAR): four status labels in section 6, five in section 2 and in the code

Preregistration, line 623 to 626:

>   - The registered decision for A is its `noninferior` column at 0.05. The `status` column
>     applies section 2's rule to A: supported, supported and worse inside the margin, inferior
>     (the lower bound at the same one-sided level above delta; `confirmatory.decide`, decision
>     25) or inconclusive. B and S1 keep their estimate and bounds, with no status.

Code, `src/laf/confirmatory.py:272-273` and `:280-284`:

```python
WORSE_INSIDE = "supported, worse inside the margin"
WORSE_UNBOUNDED = "inconclusive, worse than the official forecast"
```
```python
    if supported:
        return WORSE_INSIDE if lower > 0 else "supported"
    if lower > delta:
        return "inferior"
    return WORSE_UNBOUNDED if lower > 0 else "inconclusive"
```

The code has the fifth label of section 2 (P 105-106: "**inconclusive, worse than the
official forecast** if the lower bound is above 0 while the upper bound is above delta").
Section 6 omits it. The code follows section 2. Reading: a wording gap inside the
preregistration; harmless.

## Unregistered behavior

Each item can change a confirmatory number or table and is not stated in sections 6 or 7.
None is recorded in `docs/deviations.md`.

### U1. The command pools whatever run folders it finds; no check for duplicates, gaps or k

Preregistration, line 619: "- **Software:** `laf confirmatory --snapshot S --runs DIR` refuses
to run until both gates are" and line 84: "mean over its k samples."

Code, `src/laf/cli.py:805`:

```python
        runs = sorted(d for d in a.runs.iterdir() if (d / "results.jsonl").exists())
```

and `src/laf/confirmatory.py:528-532`:

```python
    cells = (
        s[np.asarray(keep, dtype=bool)]
        .groupby(["model", "sequence_id", "item_id", "window"])["d"]
        .mean()
    )
```

What it does:
- A batch folder that was sent but not collected (no `results.jsonl`) is skipped without a
  message. Test A is sent in several chunks (`confirmatory.py:832-836`); a missing chunk
  removes its sequences from A, and only the `sequences` column would show it.
- Two folders that hold the same model, item, prompt and sample (two chunkings with a
  different N, a batch sent under another `--name`, `cli.py:1522`) are both read. The cell
  mean is then over six answers, and nothing reports it. `invalid_rates` would drop the
  duplicates (`sensitivity.py:183`) while the scores keep them.
- Any folder with matching answers counts, whatever its block or ledger.
- k is never checked. After persistent transport failures a cell's mean is over one or two
  answers; with all k failed the cell is absent (this part follows P 745-746).

Direction: either way for the primary estimate; a missing chunk changes the set A is tested
on. Reading: not a deviation in itself, but the one place where a silent input problem can
move test A. It can be closed blind, before unsealing, from the ledgers alone (requests and
result types, no outcome): the set of (model, item, prompt, sample) across folders against
`confirmatory.batch_items`, each exactly once. Doing that check with new code is not a change
to the frozen analysis.

### U2. The gate checks the local tags and the local clock, not the snapshot

Code, `src/laf/splits.py:48-49` and `:88-89`:

```python
def _git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], capture_output=True, text=True)
```
```python
    now = time.time() * 1000 if now_ms is None else now_ms
    return s is not None and now >= s + SETTLE_MS
```

and `src/laf/cli.py:802-804`:

```python
        proc = a.data_dir / "processed" / a.snapshot
        tables = load_tables(proc)
        require_outcome_table(tables["observed_counts"])  # first: refuses while sealed
```

What it does: the gate opens on tags of the repository the command runs in (a local,
unpushed annotated tag counts) and on the machine's clock. Once open, any `--snapshot` whose
`observed_counts` has no null is accepted; nothing checks that it is the outcome snapshot of
P 481 (taken at S + 90 days, written once by `laf outcome-snapshot`). On an older snapshot
rebuilt after the gate, cells not yet settled are dropped without a message (`d2.py:237`).
ADR 0013 says as much ("a brake against accidents, not a proof",
`docs/adr/0013-data-splits.md:37-38`). Reading: harmless if the registered command line is
used; the paper should name the snapshot id.

### U3. A transport error drops out when any folder answered the same key

Preregistration, line 749 to 751: "A retried error that a later attempt answered drops out
(`d2.samples`); the rest are listed".

Code, `src/laf/d2.py:60-61` and `:64-65`:

```python
    answered = {_attempt_key(r) for r in out if r["status"] != "transport_error"}
    return [r for r in out if r["status"] != "transport_error" or _attempt_key(r) not in answered]
```
```python
def _attempt_key(r: dict) -> tuple:
    return tuple(r[k] for k in ("model", "item_id", "effort", "paraphrase", "sample", "window"))
```

The key has no run name: the error drops out if any folder under `--runs` holds an answer
for the same model, item, effort, prompt and sample, not only a later attempt of the same
batch. With the registered folders the two are the same. Reading: harmless unless U1's
duplicates exist.

### U4. The primary table is written and printed before the other steps run

Code, `src/laf/cli.py:823-826` (the lines that write and print `confirmatory_<snapshot>.csv`)
come before the secondary table, the sensitivity table, the scoring variants, the live report
and the descriptive table (`cli.py:827-905`). A failure in any later step leaves test A's
result on screen and on disk, and any repair of the later step is then made after unsealing,
which section 12 makes exploratory (P 929-931). The later steps were rehearsed on development
data and on a synthetic live folder (P 869-870, 890), not on the real `live` branch. Reading:
an operational risk, not a mismatch.

### U5. Choices inside "with bootstrap intervals"

Preregistration, line 555: "  - The 10% trimmed mean and the median of the sequence effects,
with bootstrap intervals."

Code, `src/laf/confirmatory.py:235-236` and `:240`:

```python
    """Reported beside the mean (ADR 0018): the 10% trimmed mean and the median, each with a
    95% sequence-bootstrap interval."""
```
```python
    k = int(0.1 * len(x))
```

Unstated: the interval is a 95% percentile interval (the tests use 90% bootstrap-t); 10% is
cut from each end, `int(0.1 n)` values (8 of 89); test B's retrospective sequences are
resampled together. Reading: harmless; state them in the paper.

### U6. The hierarchical model carries a verdict column and drops one-level factors

Code, `src/laf/confirmatory.py:353` and `:364-366`:

```python
    fixed = [f"C({c}, Sum)" for c in ("window", "stratum") if cells[c].nunique() > 1]
```
```python
        upper = mu + float(stats.norm.ppf(1 - alpha)) * se
        return {
            "hier_mu": mu, "hier_se": se, "hier_upper": upper, "hier_noninferior": upper < delta,
```

The preregistration calls it "a robustness check" (P 559) and registers no bound or verdict
for it. The code gives A a `hier_noninferior` column from a one-sided 0.05 Wald bound.
Reading: harmless if the paper reports it as the check it is.

### U7. `decide` labels a constant deficit "inferior"

Code, `src/laf/confirmatory.py:264-268`:

```python
    if len(x) >= 2 and np.ptp(x) == 0:
        # identical effects give no spread, so no bound: they never support non-inferiority
        # (ties), but a constant deficit above the margin, as when every answer is invalid, is
        # inferior
        lower = float(x[0]) if x[0] > delta else lower
```

Not in section 2 or 6. It applies only when every sequence effect is the same number (every
answer invalid gives log 2 everywhere). Related: with fewer than two sequences, or no spread,
the bound is infinite and nothing is claimed (`confirmatory.py:63-66`, `:82-83`); a resample
with no spread gets T* of plus or minus infinity (`confirmatory.py:79-81`). Reading:
harmless edge rules; unreachable with 89 real sequences.

### U8. Defaults in the depth and region classes

Code, `src/laf/sensitivity.py:51-52`:

```python
def depth_class(depth_km: float) -> str:
    return "depth 70 km or more" if depth_km >= DEPTH_KM else "depth under 70 km"
```

A missing depth is classed "depth under 70 km". A place name matching both patterns is
"Alaska" (first match, `sensitivity.py:60-63`). Reading: harmless.

### U9. A row with no cells is absent, not reported as empty

Preregistration, line 562: "- **Sensitivity analyses**, all reported in one table whatever
their result; anything not".

Code, `src/laf/sensitivity.py:95`: `for m, g in cells[cells["model"].isin(models)].groupby("model"):`
and `sensitivity.py:77-78`:

```python
    if min(len(x), len(y)) < 2:
        return None
```

A model with no cell in a variant (a missing v3B batch, an empty exact-match subset, an
empty stratum) gets no row and no message; only `scoring_variants` writes a row with 0
sequences (`sensitivity.py:272-274`). The contamination row is absent when a side has fewer
than two sequences (Opus 5.5, released before its clean date, has none before). Also: the
rows `unbuffered clean rule` and `release clean rule` are written for Opus 5.5 and Opus 4.6
although no batch answered the extra sequences those rules admit, so where the rule widens
the set they repeat the main row. Reading: harmless; a reader of the table should be told.

### U10. Which samples reach the analysis at all

Code, `src/laf/d2.py:237`:

```python
    cells = cells[cells[settle] & cells["oaf_cell"] & cells["role"].isin(roles)]
```

and `d2.py:278-279`, `:319-320`:

```python
        if prob and (p_off is None or pd.isna(p_off)):
            continue  # no published probability to score against
```
```python
        if k not in info:
            continue
```

An answer-window is dropped without a count when its cell is not an official-forecast cell,
is not settled, has a role other than `test-post` (every confirmatory config uses that
placeholder), or has no published M>=5 probability. The last rule belongs to section 1 and
the other audit; I list it because the drop is silent here and also removes those answers
from the failures list and the invalid rates.

### U11. An OpenAI response delivered with HTTP 200 but a failed body counts as an answer

Preregistration, line 699 to 701: "A delivered answer without text (cut off while reasoning,
or a refusal with no text) is invalid too, batch or live; only a failure to deliver an answer
is a transport error."

Code, `src/laf/openai_runner.py:350-351` and `:89`:

```python
        if resp.get("status_code") == 200 and not x.get("error"):
            row |= {"result": "succeeded", **_record(resp["body"])}
```
```python
    return body.get("status")
```

A batch line with status code 200 whose body reports a status other than completed, for a
reason that is neither the output cap nor a refusal, is stored as `succeeded` with no text.
It is then `schema_invalid` (`schemas.py:135-138`), scores log 2 in every window, and is
never resent (`runner.py:357`). Whether that is "a delivered answer" or "a failure to
deliver" is not settled by the text. Direction: against the model (gpt-5.1 in test A).
Reading: a wording ambiguity; it matters only if such lines exist, which can be counted from
the stored `status` field without reading an answer or an outcome.

### U12. The size simulation uses 2,000 resamples per test and 1,000 simulated studies

Code, `src/laf/confirmatory.py:194-196` (`sims: int = 2000`, `b: int = 2000`) and
`src/laf/cli.py:262` (`--sims`, default 1000). The registered test uses B = 10,000. The
quoted sizes (P 541-553) therefore carry Monte Carlo error of about 0.007 at 0.05, and are
sizes of the B = 2,000 version. Reading: harmless; a number for the paper's methods.

### U13. Descriptive table: a baseline's Brier mean can be on fewer cells

Preregistration, line 642 to 643: "and the Brier score of P(M>=6) for the model, the official
forecast (its published M>=6 probability) and the pipeline baselines on the same cells".

Code, `src/laf/descriptive.py:28` and `:35`:

```python
    both = ok["brier_m6"].notna() & ok["brier_m6_official"].notna()
```
```python
        cols[("brier_m6", f)] = b.where(both)
```

"Same cells" is enforced for the model and the official forecast. A baseline without a
forecast in a cell (the ETAS refit) drops that cell for itself only
(`confirmatory.py:533`: `cells = cells.dropna()...`). The `cells` column shows the count.
Reading: harmless; check that the counts agree before comparing rows.

### U14. The 2-day settling row repeats the main row on the outcome snapshot

Code, `src/laf/analysis.py:70-71`:

```python
    c["primary"] = c["closed"] & (c["days_since_close"] >= PRIMARY_SETTLING_DAYS)
    c["settled_2d"] = c["closed"] & (c["days_since_close"] >= SENSITIVITY_SETTLING_DAYS)
```

Both flags are computed against the same catalog end (`outcome.py:179-181`). On a snapshot
taken at S + 90 days every batch window closed more than 21 days earlier, so the two rules
keep the same cells and the row equals the main row. The rule is built as registered
(P 379-380); it cannot differ by design. Live windows have no 2-day variant
(`live_scores.py:115`). Reading: harmless; say so in the paper.

### U15. Diagnostics count per answer, and baselines on the union of the tested sets

Code, `src/laf/sensitivity.py:337` (`above += y > q[-1]`) inside a loop over answers
(`:333`), and `:310-311` (`union = set().union(*sets.values())`). For a model, "cells above
its 97.5% quantile" (P 581-582) is a count of answers (up to three per cell); a baseline is
counted once per cell over the sequences of any tested model. Reading: harmless; label the
columns.

## What I did not cover

- Sections 1 to 5 and 8 to 12, and section 13's decisions on them. In particular the content
  of the secondary table (S3, S4, S5, the generic-model check, the controls, the
  informative-sequence estimand) and `confirmatory.informative`: read, not audited.
- `countdist` (the reconstruction, the log floor, the negative-binomial tail, the N-test and
  PIT functions), `etas`, `generic_rj`, `tables`, `freeze`, `prospective`, `live_watch`,
  `publish`: read only where the scoped code calls them.
- `power.py` and `d1.py` beyond their call sites: neither is on the path of `laf confirmatory`.
  `hindsight.py` was read; sections 6 and 7 promise nothing about it.
- The population counts of P 597-600 and 613 (89; 36, 35, 18; 20; 62 and 27) and the 13
  unbuffered sequences: not verified, they need the sealed tables.
- Row 41 (no recall probe on confirmatory mainshocks): not verified; nothing in the scoped
  code runs one, and I did not audit `probe.py`.
- Whether U1, U11 or row 54 occur in the collected data: `runs/`, `data/` and the live
  worktree were not opened.
- No code was run, so statements about what a function returns come from reading it and the
  tests that pin it (`tests/test_sensitivity.py`, `tests/test_confirmatory.py`,
  `tests/test_d2_prompts.py` were read in part).
