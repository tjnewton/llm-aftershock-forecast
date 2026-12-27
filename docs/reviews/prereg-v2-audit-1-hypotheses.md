# Audit 1: preregistration v2 sections 1 and 2 against the code

Scope: `docs/preregistration-v2.md` lines 17 to 266 (sections 1 and 2) and the entries of
section 13 that restate them, against `src/laf` at the tagged commit (read in the review
worktree). Read in full: `confirmatory.py`, `scoring.py`, `countdist.py`, `power.py`,
`forecast.py`, `d2.py`, `sensitivity.py`, `splits.py`, `schemas.py`, `outcome.py`; the
`confirmatory`, `confirmatory-size`, `confirmatory-dryrun` and `power` commands of `cli.py`;
`analysis.py` lines 1 to 260; the scoring part of `live_scores.py`; ADR 0018, ADR 0001 and
the v2 part of `docs/deviations.md`. Nothing was run. Nothing under `runs/` or `data/` was
opened, so every count that needs data is marked "not verified".

"Prereg" below is `docs/preregistration-v2.md`. Line numbers of code are those of the
worktree files.

## Summary

- The estimator and the decision path match the text: the score and its clip, dS per cell,
  the mean over samples, the per-sequence and overall means, the sequence bootstrap-t
  (B = 10,000, fixed seed), both one-sided bounds at 0.05, the five labels, superiority after
  non-inferiority, the margin and the sensitivity margins, the controls C1 and C2, the
  generic-model check, `official_beats_constant`, and the informative-sequence rule. I found
  no place where the code computes a different primary number or a different verdict from
  the one the text promises.
- One small mismatch, on a number already computed: the size and power simulation uses
  2,000 bootstrap resamples per simulated study, not the registered 10,000 (finding F1).
- One figure in the text has no code or file behind it that I could find: the control C1's
  "inferior in about 63% and inconclusive in about 37%" (finding F2).
- Seven unregistered behaviors, none of which changes the estimator: cells and sequences
  can drop out without a listing (F4), test A's set is not pinned to the candidate snapshot
  (F5), the number of samples per cell is not checked (F6), zero-spread rules (F7),
  bootstrap conventions (F8), a verdict flag on the informative row (F9), and an optional
  `--live` (F10).
- `docs/deviations.md`, v2 part, holds three entries (live reserves, the February OpenAI
  cap, batch order). None concerns anything in this audit, so nothing below is recorded
  there.

## Table of rows

Verdicts: MATCH, MISMATCH, NOT BUILT, UNCLEAR. "nv" means the promise holds a count or a
development number that needs data or a results file I may not read: the rule was checked,
the number was not verified.

### Section 1

| # | Prereg lines | Promise | Code | Verdict |
|---|---|---|---|---|
| 1 | 18-19 | LLMs compared with the official forecast and statistical baselines | `d2.py:160-162`, `d2.py:224-232` | MATCH |
| 2 | 20-21 | every forecaster is given the as-of catalog of the issue time | `items.py:130-131`, `analysis.py:113-116` (both read `issue_catalogs`) | MATCH (the rebuild itself is another audit's) |
| 3 | 22-26 | catalog rebuilt from product histories; 99.05% of 23,264 checks | `tables.py` (`as_of_or_hindsight`) | not audited; nv |
| 4 | 27 | at most 800 events listed, daily counts beyond that | `items.py:15`, `items.py:133-134`, `prompts.py:48-57` | MATCH (daily counts cover the whole period, not only the part beyond the list) |
| 5 | 28 | prospectively, the catalog fetched at detection | `prospective.py` | not audited (section 5) |
| 6 | 31-32 | mainshock location, depth, magnitude type, place from the snapshot's event; magnitude from the official version | `items.py:120-129` | MATCH |
| 7 | 29-30, 33-37 | known gaps, stated and not corrected | none needed | statements, no behavior |
| 8 | 38-42 | prompt lists the catalog from M3.0; completeness counts 47, 39, 3 | `cli.py:711` (`load_items(..., 3.0)`) | MATCH; counts nv |
| 9 | 43-45 | scored only on sequences after cutoff plus 3 months | `confirmatory.py:385-393`, `confirmatory.py:459-460` | MATCH with the section 3 table; UNCLEAR at the boundary day (F3) |
| 10 | 47 | per cell, dS = S(model) - S(official) | `d2.py:336-337` | MATCH |
| 11 | 48-51 | S = -log p or -log(1 - p), p clipped to [0.001, 0.999], nats | `scoring.py:11`, `scoring.py:52-54` | MATCH |
| 12 | 48-49 | the event is at least one M>=5 earthquake in the window | `d2.py:337` (`ci["y5"] >= 1`), `catalog.py:54-61` (half-open window) | MATCH |
| 13 | 53 | the model reports the probability it states | `schemas.py:89-108`, `d2.py:49`, `d2.py:336-337` | MATCH |
| 14 | 54-55 | official: published probability of the M>=5 bin, full resolution | `oaf.py:36`, `tables.py:194`, `d2.py:258-259`, `d2.py:277` | MATCH |
| 15 | 56 | each baseline: probability from its own count distribution | `d2.py:230-232` (`1.0 - fc.cdf_m5[0]`) | MATCH |
| 16 | 57 | nothing is reconstructed by the scorer | `d2.py:224-232` | MATCH |
| 17 | 58-64 | shares of cells at or below the clip (15.3%, 95.8%, 49% and so on) | none | nv |
| 18 | 60-61 | rule of thumb states exactly 0, scores 0.001 or 6.9 | `forecast.py:164-173`, `analysis.py:113-116`, `scoring.py:53` | MATCH (lam = 0 gives cdf[0] = 1, so p = 0) |
| 19 | 65 | the scorer uses 0.001 in place of the stated value | `scoring.py:53` | MATCH |
| 20 | 65-68 | clips 0.0001 and 0.01 are sensitivity analyses without a verdict | `sensitivity.py:243-244`, `sensitivity.py:278-279` | MATCH |
| 21 | 78-81 | count score (latent PCHIP, power-law tail, floor 1e-6) is secondary | `countdist.py:25`, `countdist.py:62-90`, `countdist.py:136-139`, `sensitivity.py:246` | MATCH |
| 22 | 82 | estimand: mean over sequences of the per-sequence mean dS | `confirmatory.py:23-25`, `confirmatory.py:67` | MATCH |
| 23 | 83-84 | a model's dS in a cell is the mean over its k samples | `confirmatory.py:528-532`; k = 3 at `runner.py:124`, `openai_runner.py:113` | MATCH; unregistered detail F6 |

### Section 2

| # | Prereg lines | Promise | Code | Verdict |
|---|---|---|---|---|
| 24 | 89 | A's set: gpt-5.1's clean M>=5 sequences (89) | `confirmatory.py:403`, `confirmatory.py:450-462` | MATCH for the rule; 89 nv; unregistered detail F5 |
| 25 | 89 | A's test: one-sided, delta = 0.02 nats per cell | `confirmatory.py:17`, `confirmatory.py:28-30` | MATCH |
| 26 | 90 | C1: the rule of thumb tested as a model on test A's cells, as A | `confirmatory.py:589-602`, `confirmatory.py:620`, `confirmatory.py:663-664` | MATCH |
| 27 | 91 | C2: one constant probability, 0.041, tested the same way | `d2.py:16`, `d2.py:309`, `confirmatory.py:601-602` | MATCH |
| 28 | 92 | B: estimate, 90% interval, no verdict | `confirmatory.py:744-757` | MATCH (the prospective inputs are another audit's) |
| 29 | 93 | S1: Opus 4.6 on its clean M>=5 sequences, as B | `confirmatory.py:406`, `confirmatory.py:325-326`, `cli.py:817` | MATCH; 23 nv |
| 30 | 94 | S2: gpt-6.1-sol, prospective only | `confirmatory.py:404-406`, `confirmatory.py:758` | MATCH |
| 31 | 95 | S3: superiority over the rule of thumb, alpha 0.05, each model's own set | `confirmatory.py:550`, `confirmatory.py:567-569`, `confirmatory.py:761-776` | MATCH |
| 32 | 96 | S4: superiority over generic RJ; estimate and 95% CI against ETAS | `confirmatory.py:550-551`, `confirmatory.py:570-573`, `confirmatory.py:537-545` | MATCH |
| 33 | 97 | S5: strict prospective items, as S3 and S4 | `confirmatory.py:796-799` | MATCH |
| 34 | 98 | D: no test | `cli.py:815`, `confirmatory.py:323-324` | MATCH |
| 35 | 100-101 | supported if the upper bound of mean dS is below delta, one-sided 0.05 | `confirmatory.py:86-87`, `confirmatory.py:93`, `confirmatory.py:311-318` | MATCH |
| 36 | 102-103 | supported, worse inside the margin if the lower bound is above 0 | `confirmatory.py:280-281` | MATCH |
| 37 | 104 | inferior if the lower bound is above delta | `confirmatory.py:282-283` | MATCH |
| 38 | 105-106 | inconclusive otherwise; "worse than the official forecast" if the lower bound is above 0 | `confirmatory.py:284` | MATCH |
| 39 | 107-108 | superiority for A at 0.05 only after non-inferiority is supported | `confirmatory.py:88`, `confirmatory.py:313`, `confirmatory.py:319` | MATCH |
| 40 | 109-112 | B, S1, S2: estimate and 90% interval, no verdict | `confirmatory.py:289`, `confirmatory.py:325-326`, `confirmatory.py:750` | MATCH |
| 41 | 113-118 | scope facts (61 of 89, 76 of 89) | none | nv |
| 42 | 119-128 | what each outcome licenses | the four inputs exist: `status`, `generic_rj_status`, `naive_status` and `constant_status`, `official_beats_constant` | MATCH for the inputs; the mapping to sentences is the paper's, no code |
| 43 | 130-137 | `official_beats_constant` in the `control` row, whatever A's result | `confirmatory.py:608-612`, `confirmatory.py:663` | MATCH; development numbers nv |
| 44 | 149 | no secondary set or sensitivity analysis overturns a primary result | no code | UNCLEAR on one output (F9) |
| 45 | 150 | one primary hypothesis, A, at one-sided 0.05 | `confirmatory.py:403`, `confirmatory.py:216-221` (one hypothesis: level 0.05) | MATCH |
| 46 | 153 | S3, S4, S5 at 0.05 each | `confirmatory.py:568` (default alpha 0.05) | MATCH |
| 47 | 155-156 | A and B computed together on the final outcome snapshot | `cli.py:804`, `cli.py:853` | MATCH for the gate; not enforced that B's live part is given (F10) |
| 48 | 157 | delta = 0.02 nats per cell | `confirmatory.py:17` | MATCH |
| 49 | 159-167 | expected losses on test A's 1,415 cells (0.006, 0.012 and so on) | none under `src/laf` | nv: no code found that computes them |
| 50 | 180-181 | sensitivity margins 0.05 and 0.10, same estimate and bound | `confirmatory.py:18`, `sensitivity.py:127-128` | MATCH |
| 51 | 182-185 | test A supported in 4% to 11% of simulated studies | `results/confirmatory_size_d3_20261021T2300Z.csv` line 8 (power 0.038, at zero 0.112) | MATCH with the file |
| 52 | 186-197 | generic-model check: the same test for generic RJ on test A's cells; no label on B's and S1's cells | `confirmatory.py:589-605` | MATCH; simulated shares match the file's lines 116-128; development numbers nv |
| 53 | 198-200 | controls tested exactly as a model would be | `confirmatory.py:597-602` | MATCH; one edge differs (F7) |
| 54 | 201-204 | C1 simulated: 0.3% at 0.05, none at 0.02; inferior 63%, inconclusive 37% | the file's lines 84 and 92 | first part MATCH with the file; the 63% and 37% not verified (F2) |
| 55 | 205-210 | C2 = 0.041 (22 of 536), `d2.CONTROL_P`; simulated 8%, 33%, 83%; size 0.08 | `d2.py:16`; the file's lines 100-112 | MATCH; 22 of 536 and +0.021 nv |
| 56 | 216-219 | informative set: generic RJ's month-window probability at least 0.10 at the first issue with a month window | `confirmatory.py:617`, `confirmatory.py:623-639` | MATCH |
| 57 | 220-221 | outcome-blind and blind to both contestants | `confirmatory.py:631` (`window_cells`, no count read), `freeze.py:43-49` | MATCH |
| 58 | 222-224 | prospective sequences: the sealed baselines record of the first released issue with a month window, matched item | `live_scores.py:186-204` | MATCH |
| 59 | 225-227 | 49 of 89 qualify; fixed by the frozen forecasts | `outcome.py:131-137` (forecast-time tables stay frozen) | MATCH for the rule; 49 nv |
| 60 | 228-232 | power simulated with the registered bootstrap-t, 1,000 simulations | `cli.py:906-975`, `confirmatory.py:194-213` | MISMATCH, small (F1) |
| 61 | 233-246 | the table of shares; Opus-like 39% to 45% | the file's lines 8, 16, 24, 32, 40, 84-112 | MATCH with the file |
| 62 | 247-253 | development facts on gpt-5.1's effects | none | nv |
| 63 | 254-257 | S3 power 0.996, size 0.032; 0.64 and 0.022 at 23; 0.80 and 0.031 at 33 | the file's lines 132, 136, 140; `cli.py:937`, `cli.py:948-949` | MATCH with the file |
| 64 | 258-261 | row names of the controls, S3 and generic RJ in the file | `cli.py:938-940`, `cli.py:948` | MATCH |
| 65 | 262-265 | earlier draft: power 0.42 and 0.64; `laf.power` was a normal approximation | `results/confirmatory_size_d2_20261021T2300Z.csv` lines 8 and 12; `power.py:95-115` | MATCH |

### Section 6 line followed as a cross-reference, and section 13

| # | Prereg lines | Promise | Code | Verdict |
|---|---|---|---|---|
| 66 | 515-517 | sequence block bootstrap, B = 10,000, fixed seed, studentized upper bound | `confirmatory.py:19-20`, `confirmatory.py:68-69`, `confirmatory.py:76-88` | MATCH; conventions in F8 |
| 67 | 935 (decision 1) | bootstrap-t bound, simulated size check, calibrated level where needed | `confirmatory.py:75-88`, `confirmatory.py:194-213`; no calibrated level in code, none registered (prereg 542-543) | MATCH |
| 68 | 936 (2), 951-952 (14) | one-sided 0.05; A the sole primary | `confirmatory.py:403`, `confirmatory.py:253-254` | MATCH |
| 69 | 940 (5), 1018-1019 (38) | generic-model check; informative rule on generic RJ's month probability, at least 0.10 | `confirmatory.py:578-614`, `confirmatory.py:617-639` | MATCH |
| 70 | 946 (11) | superiority over generic RJ in S4 | `confirmatory.py:550` | MATCH |
| 71 | 948 (13) | k = 3 | `runner.py:119-142`, `openai_runner.py:113` | MATCH |
| 72 | 979 (24) | S2 prospective only; the retrospective gpt-6.1-sol batch descriptive | `confirmatory.py:404-406`, `cli.py:815` | MATCH |
| 73 | 980-981 (25) | the lower bound at the same one-sided level; each tested row labelled | `confirmatory.py:253-269` | MATCH |
| 74 | 1002-1004 (32) | primary score: log score of the stated probability, clip [0.001, 0.999], against the published probability | `confirmatory.py:411`, `cli.py:808`, `d2.py:217-232` | MATCH |
| 75 | 1007-1010 (34), 1030-1033 (42) | margin 0.02; sensitivity margins 0.05 and 0.10 | `confirmatory.py:17-18` | MATCH |
| 76 | 1013-1014 (36), 1037-1038 (44) | controls: the rule of thumb and a constant; Sonnet 4.6 descriptive | `confirmatory.py:620`, `confirmatory.py:403-406` | MATCH |
| 77 | 1015-1017 (37), 1034-1036 (43) | an invalid answer counts log 2; invalid only without a usable M>=5 probability | `confirmatory.py:412`, `confirmatory.py:501-502`, `confirmatory.py:510-513`, `d2.py:331` | MATCH (section 7 is another audit's) |
| 78 | 1020-1021 (39) | B, S1, S2 without a verdict | `confirmatory.py:289`, `confirmatory.py:325-326`, `confirmatory.py:750` | MATCH |
| 79 | 1022-1023 (40) | a supported row with its lower bound above 0 is labelled worse inside the margin | `confirmatory.py:272`, `confirmatory.py:281` | MATCH |
| 80 | 1043-1048 (45) | `official_beats_constant`; the bound also at one-sided 0.025; "assay sensitivity" renamed in the text | `confirmatory.py:612`, `sensitivity.py:155` | MATCH (code keeps the row name `assay`, as prereg 186-188 says) |

## Rows that are not MATCH, and unregistered behavior

### F1. The size and power simulation uses 2,000 resamples per study (row 60). MISMATCH, small

Prereg, lines 228-230:

> - **Power, with the registered bootstrap-t:**
>   - It is simulated from each model's own sequence effects in the development rerun with
>     prompt v3 (39 sequences for gpt-5.1, 1,000 simulations):

Prereg, line 515:

> - **Primary:** a sequence block bootstrap (B = 10,000, fixed seed) over the per-sequence mean

Code, `src/laf/confirmatory.py:194-197`:

```python
def size(
    effects: np.ndarray, n: int, delta: float = DELTA, alpha: float = 0.025, sims: int = 2000,
    b: int = 2000, seed: int = SEED, method: str = "student", truth: float | None = None,
) -> float:  # fmt: skip
```

`src/laf/confirmatory.py:211`:

```python
        r = noninferiority(sample, delta, alpha, b, seed + 1 + i, method)
```

`src/laf/cli.py:965`, the only caller, passes no `b`:

```python
                    size(e, n, delta, alpha=alpha, sims=a.sims, method=method, truth=t)
```

What differs: each simulated study applies the bootstrap-t with 2,000 resamples. The
registered test uses 10,000. The text says "the registered bootstrap-t" and gives the
number of simulations, not the number of resamples.

Effect: none on any confirmatory number. The simulated sizes and powers of sections 2 and 6
(lines 233-257, 538-553) carry a little extra Monte Carlo noise in each study's bound; the
statistic and the rule are the same.

Recorded in `docs/deviations.md`: no. It is not a change after the freeze, so it is not a
deviation.

My reading: harmless. The paper should state "2,000 resamples per simulated study" where it
describes the simulation.

### F2. "Inferior in about 63% and inconclusive in about 37%" has no source I could find (row 54)

Prereg, lines 202-204:

> is set by the clip. Simulated: supported in 0.3% of studies of 89 sequences at the
> margin of 0.05 and in none at 0.02; labelled inferior in about 63% and inconclusive in
> about 37%. Its prediction can hardly fail, which makes it a weak control.

Prereg, lines 258-259, names the source of the controls' figures:

>   - The controls' columns in the table above and these S3 figures are the rows `rule of thumb
>     (control C1)`, `constant probability (control C2)` and `... minus the rule of thumb (S3)`

Code, `src/laf/confirmatory.py:212-213`: the simulation counts supported studies only.

```python
        hits += r["noninferior"]
    return hits / sims
```

The file's header is `effects,n,alpha,method,delta,size,power,power_at_zero,sims`. It has no
column for the shares labelled inferior or inconclusive. The 0.3% and the 0% are in the file
(lines 92 and 84: power 0.003 and 0.0).

Not verified: I found no command, function or results column that produces the 63% and the
37%. A search of `src` and `tests` for these figures finds nothing.

Effect: none on a confirmatory number. The figure supports the sentence that C1 is a weak
control.

My reading: bring to the author. Either name the computation that gave it, or mark the
figure in the paper as not reproducible from the named file.

### F3. The first clean day (row 9). UNCLEAR, harmless

Prereg, lines 43-44:

> - **Contamination:** each model is scored only on sequences whose mainshock falls after its
>   training cutoff plus a 3-month buffer (section 3). In the prospective arm, contamination is

Prereg, line 270 (section 3 table), gives cutoff 2024-09-30 and clean from 2025-01-01 for
gpt-5.1.

Code, `src/laf/confirmatory.py:385-386` and `:459-460`:

```python
CLEAN_FROM = {
    "gpt-5.1-2025-11-13": "2025-01-01",
```

```python
    clean_ms = clean_from(model, rule).value // 1_000_000
    s = sequences[(sequences["origin_ms"] >= clean_ms) & (sequences["mag"] >= min_mag - 1e-9)]
```

Two readings. (a) Literal: 2024-09-30 plus three months is 2024-12-30, so a mainshock on
2024-12-31 is "after" it and would be scored. (b) The section 3 table: clean from
2025-01-01 00:00 UTC, inclusive. The code takes (b), and all five models' dates in
`CLEAN_FROM` equal the table's "Clean from" column.

Effect: only a gpt-5.1 mainshock of M>=5 on 2024-12-31 UTC would differ between the
readings. Whether one exists: not verified (needs data). Under (b) it would sit in the
unbuffered sensitivity set instead.

My reading: a wording ambiguity. The table is explicit and the code follows it.

### F4. Cells and sequences can drop out with no listing. UNREGISTERED BEHAVIOR

The text that comes closest is in section 4, lines 351-352:

>   - The counts quoted (89, 23, 7) are expected sizes. A sequence with no valid official version
>     or no primary cell drops out, and that attrition is reported.

The code drops a cell or a sequence at five points, silently:

`src/laf/cli.py:805` reads only folders directly under `--runs`:

```python
        runs = sorted(d for d in a.runs.iterdir() if (d / "results.jsonl").exists())
```

`src/laf/cli.py:225` lets an OpenAI confirmatory batch be written anywhere under `runs/`:

```python
    oa.add_argument("--name", dest="run_name", help="run name under runs/ (confirmatory blocks)")
```

`src/laf/d2.py:237` keeps settled official cells of sequences with a listed role:

```python
    cells = cells[cells[settle] & cells["oaf_cell"] & cells["role"].isin(roles)]
```

`src/laf/d2.py:278-279` drops a cell for every forecaster:

```python
        if prob and (p_off is None or pd.isna(p_off)):
            continue  # no published probability to score against
```

`src/laf/d2.py:319-320` drops every answer of a cell that is not kept:

```python
        if k not in info:
            continue
```

`src/laf/confirmatory.py:499` leaves transport errors out before the cell mean, so a cell
whose samples all failed, and a sequence whose cells all failed, are gone:

```python
    s = samples[samples["status"] != "transport_error"]
```

What the outputs show: the `sequences` column of each row, and the persistent transport
failures per answer (`sensitivity.py:208-213`, `confirmatory_failures_*.csv`). Nothing
lists the sequences or cells that are missing from test A, and nothing compares the scored
set with the expected 89 sequences or the 1,415 cells of line 160. A search of `src` and
`tests` for "attrition" finds nothing.

Two side effects of the same lines:
- `roles` defaults to `("test-post",)` (`d2.py:193`). All 195 candidates, the 3
  forward-excluded and the 16 supplementary sequences carry that role in `config/`, and
  `outcome.py:49` writes it for live sequences, so nothing drops with these configs. A sequence with
  another role would drop without a message.
- The count-score variants keep cells without a published probability (the test at
  `d2.py:278` applies only when `prob` is true), so those rows of the sensitivity table can
  rest on a different cell set from the primary one.

Direction: unknown. A missing chunk of a batch (the chunks are round-robin by origin,
`confirmatory.py:836`) would remove a share of the 89 sequences and widen the interval; a
missing cell changes one sequence's mean.

Recorded in `docs/deviations.md`: no.

My reading: not a bug in the estimator, and the dropping rules themselves are registered or
implied (transport errors, section 7; no primary cell, section 4). What is missing is the
promised report of attrition. I would bring it to the author with this proposal: before
scoring, count the sequences and cells with at least one delivered answer per tested model
against the frozen items (89 sequences and 1,415 cells for test A). That count reads request
ledgers and item files only, no outcome and no forecast value, so it can be made while the
outcomes are sealed. Done as a separate script it changes no frozen code; adding it to
`laf confirmatory` would be a change to frozen code and so a deviation to log.

### F5. Test A's set is fixed by which batches exist, not by the candidate snapshot. UNREGISTERED BEHAVIOR

Prereg, line 89:

> | **A** (primary) | gpt-5.1 is non-inferior to the official forecast | retrospective: gpt-5.1's clean M>=5 sequences (89 among the current candidates) | one-sided, delta = 0.02 nats per cell |

Code, `src/laf/confirmatory.py:459-462`:

```python
    clean_ms = clean_from(model, rule).value // 1_000_000
    s = sequences[(sequences["origin_ms"] >= clean_ms) & (sequences["mag"] >= min_mag - 1e-9)]
    out = set(s["sequence_id"]) - development_ids()  # development data is never confirmatory
    return out if include_forward else out - forward_excluded()
```

`sequences` is the outcome snapshot's table, which joins the candidates, the
forward-excluded and the supplementary snapshot (`outcome.py:117-137`). The 16
supplementary sequences are after 2025-01-01, so each of M>=5 is in gpt-5.1's eligible set
(and in Opus 4.6's, for S1). They enter test A only if gpt-5.1 answers for them are under
`--runs`; the cells come from the answers (`confirmatory.py:528-533`).

What differs: the text fixes the set as 89 among the candidates. The code has no such pin.
If no gpt-5.1 or Opus 4.6 batch was ever sent on the supplementary snapshot, the two agree.
Not verified: I may not list `runs/`.

Direction: none if no such batch exists. If one does, test A and S1 gain sequences that the
text does not count.

Recorded in `docs/deviations.md`: no.

My reading: harmless if the lead confirms that only Opus 5.5 was sent on the supplementary
snapshot. Worth one line in the pre-scoring check of F4.

### F6. The cell mean is over the samples loaded, not checked to be k = 3 (row 23). UNREGISTERED BEHAVIOR

Prereg, lines 83-84:

> - **Unit of answer:** a single chatbot answer to a fixed prompt. A model's dS in a cell is the
>   mean over its k samples.

Code, `src/laf/confirmatory.py:528-533`:

```python
    cells = (
        s[np.asarray(keep, dtype=bool)]
        .groupby(["model", "sequence_id", "item_id", "window"])["d"]
        .mean()
    )
    cells = cells.dropna().reset_index().rename(columns={"item_id": "issue_id"})
```

What the code does beyond the text: the mean is over every row left for the cell. With one
or two persistent transport errors it is over two samples or one (registered in section 7,
lines 745-751). Two delivered answers with the same model, item, effort, prompt and sample
number in two run folders would both count; `d2.py:60-61` removes only a transport error
that a later attempt answered. `runner.retry_plan` resends failures only, so a retry does
not create such a pair.

Direction: none unless a batch was sent twice.

My reading: harmless. The count of F4 can include samples per cell.

### F7. Rules for effects with no spread (rows 35-38, 53). UNREGISTERED BEHAVIOR

The text has no rule for a set of sequence effects without spread. The code has three.

`src/laf/confirmatory.py:63-66`, fewer than two sequences:

```python
    if n < 2:  # no spread to estimate from one sequence (or none): no claim
        return {"sequences": n, "mean": float(x.mean()) if n else float("nan"),
                "upper": float("inf"), "p": 1.0, "p_sup": 1.0,
                "noninferior": False, "superior": False}  # fmt: skip
```

`src/laf/confirmatory.py:82-83`, a standard error of zero:

```python
        if not np.isfinite(se) or se == 0:  # no spread to estimate: no claim
            upper, p, p_sup = float("inf"), 1.0, 1.0
```

`src/laf/confirmatory.py:264-268`, in `decide` only:

```python
    if len(x) >= 2 and np.ptp(x) == 0:
        # identical effects give no spread, so no bound: they never support non-inferiority
        # (ties), but a constant deficit above the margin, as when every answer is invalid, is
        # inferior
        lower = float(x[0]) if x[0] > delta else lower
```

So identical effects are never "supported", whatever their value, and identical effects
above delta are "inferior". `assay`, which labels the controls, computes its lower bound at
`confirmatory.py:598` without the third rule:

```python
        lower = -noninferiority(-e, -delta, strata=st)["upper"]
```

Prereg, lines 198-200, says the controls are tested "exactly as a model would be". In this
one case they are not: a control with identical effects above delta would be labelled
"inconclusive", a model "inferior".

Direction: none in practice. Eighty-nine sequences with identical mean dS cannot happen
unless every answer is invalid. The tests pin the behavior
(`tests/test_confirmatory.py:489-496`, `:243`).

My reading: harmless. One sentence in the paper's methods covers it.

### F8. Bootstrap conventions the text leaves open (row 66). UNREGISTERED BEHAVIOR

Prereg, lines 515-517, fixes "B = 10,000, fixed seed" and "a studentized (bootstrap-t)
upper bound". The code fixes the rest:

- The seed is 20261031 (`confirmatory.py:20`), and every test starts a new generator from
  it (`confirmatory.py:68`), so A, the controls and the generic-model check resample the
  same sequence positions. Sequences are in the order of their sorted IDs
  (`confirmatory.py:25`, a pandas group-by).
- The upper bound uses an order statistic with no interpolation, `confirmatory.py:86`:

  ```python
            upper = float(mean - np.quantile(t, alpha, method="inverted_cdf") * se)
  ```

  At alpha 0.05 and B = 10,000 this is the 500th smallest T*. The lower bound is the upper
  bound of the negated effects on the same resamples (`confirmatory.py:263`), which is the
  9,501st smallest T*, one rank further out than a symmetric choice. It makes "inferior",
  "worse" and `official_beats_constant` slightly harder to reach, by one rank in 10,000.
- The p-value is `(1 + count) / (b + 1)` (`confirmatory.py:87`). With one primary test the
  verdict `p <= 0.05` and the verdict `upper < delta` agree exactly: both hold when at most
  499 of the T* are at or below `(mean - delta) / se`.
- A resample with no spread gives T* of plus or minus infinity by the sign of its
  difference (`confirmatory.py:79-81`). With 89 distinct effects this does not occur.
- `eligible` admits a magnitude within 1e-9 below 5.0 (`confirmatory.py:460`).

Direction: none that I can name; each is a fixed convention chosen before the freeze.

My reading: harmless. State the seed, the order statistic and the p-value formula in the
paper's methods.

### F9. The informative row carries a verdict flag for gpt-5.1 (rows 44, 56). UNCLEAR

Prereg, lines 216-217:

>   - **Informative-sequence secondary estimand** (revised 2026-11-11): the primary estimand on
>     the sequences where generic RJ's probability of at least one M>=5 earthquake is at least

Prereg, line 149:

>   - No secondary target, secondary set or sensitivity analysis overturns a primary result.

Code, `src/laf/confirmatory.py:653-659`:

```python
    rows = [
        {"hypothesis": "informative", "model": m}
        | {k: t[k] for k in ("sequences", "mean", "upper")}
        | {"noninferior": t["noninferior"] if m in PRIMARY else None}  # no verdict for B, S1
        for m, g in tested[tested["sequence_id"].isin(keep)].groupby("model")
        for t in [noninferiority(sequence_effects(g).to_numpy())]
    ]
```

Two readings. (a) "The primary estimand" on a subset is an estimate, like a stratum, and
carries no verdict. (b) It is the primary test repeated on the subset. The code takes a
middle path: for gpt-5.1 it writes `noninferior` (the upper bound below 0.02), with no lower
bound and no status label; for B and S1 it writes no verdict. The rows `margin 0.05`,
`margin 0.1` and `one-sided 0.025` of the sensitivity table carry the same flag
(`sensitivity.py:101-105`, `:127-128`, `:155`), which the text does describe as readings of
the same bound.

Direction: none on the primary result (line 149).

My reading: a wording ambiguity. The paper should present the informative row as an
estimate with its bound, and say in one clause that the flag is a reading at the registered
margin, not a second test.

### F10. `--live` is optional, so A can be computed without B's prospective part (row 47). UNREGISTERED BEHAVIOR

Prereg, lines 155-156:

>   - A and B are still computed together on the final outcome snapshot (section 5), because
>     computing A early would reveal outcomes of October sequences that A and B share.

Code, `src/laf/cli.py:853`:

```python
        if a.live:
```

Both gates must be open before anything is computed (`cli.py:804`), so A cannot be computed
early. But a run without `--live` writes A, and B's retrospective part as an unlabeled row,
and no two-part B.

Direction: none on a number. It is a matter of procedure.

My reading: harmless if the single registered run passes `--live`. The freeze runbook is
the place to check that it says so; I did not read it.

## What I did not cover

- Nothing was executed, so every statement about what the code does is from reading. I did
  not open `runs/` or `data/`. Not verified for that reason: every count in sections 1 and 2
  that needs data (89, 23, 49, 1,415, 15.3%, 95.8%, 71%, 76 of 89, 61 of 89, 22 of 536, the
  completeness counts, the 99.05%).
- Development numbers quoted in section 2 (+0.017, +0.021 with its interval, -0.009 with
  its interval, the two sequences at +0.83 and +0.54, the median -0.013) come from dry-run
  files that the text does not cite by name, so I did not open them. Not verified.
- The expected losses that give the margin its meaning (lines 159-167) and the history of
  the margin (lines 168-179): I found no code under `src/laf` that computes them. Not
  verified.
- Section 1's information-parity bullets beyond the three I checked in `items.py` and
  `prompts.py`: the as-of rebuild (`asof.py`, `tables.py`), the matching of official
  versions, and the prospective catalog are other audits'.
- Followed only as cross-references, not audited: the rule for invalid answers and
  transport errors (section 7), settling and the outcome count (section 4), test B's
  prospective part, on-time rule and S (section 5), the hierarchical model, trimmed mean,
  cluster bootstrap, strata and scoring variants (section 6), the freeze manifest
  (section 11). One observation for those audits: the scorer recomputes generic RJ, RJ-MLE
  and the rule of thumb from the frozen tables at scoring time (`d2.py:238`) and does not
  compare them with the hashed baseline file.
- `countdist.py` and `forecast.py` were read in full, but only the parts that feed the
  probability score, the controls and the informative rule were checked against sections 1
  and 2. The count score's reconstruction was checked only against the one clause at lines
  78-79.
- The Claude batch runner's request building and `providers.py` (model settings) were not
  read beyond the value of k.
- Whether the batches that exist match what the analysis expects (F4, F5) cannot be told
  from the code alone.
