# Final read of the short manuscript and the conditional results text

Report only; no other file was changed. Names used below:

- "Test-a" is `docs/manuscript/outcome-paragraphs-test-a.md`.
- "Other-tests" is `docs/manuscript/outcome-paragraphs-other-tests.md`.
- "Short" is `docs/manuscript/manuscript-short.md` (now `manuscript.md`).
- "Supp" is `docs/manuscript/supplement-short.md` (now `supplement.md`).
- "ADR" is `docs/adr/0019-readings-of-prereg-v2.md`.
- "L n" is a line of `docs/preregistration-v2.md`.

Findings that the earlier checks in `docs/reviews/` already handled, or listed and left, are not
repeated.

**Severity.** *High*: the text would be false or overclaim if pasted as written. *Medium*: it is
false or silent for some possible result, or a specialist would misread it. *Low*: a small
mismatch or an unlikely case.

**Count:** 8 high, 8 medium, 11 low.

## High

### 1. Table 2 caption: the "beside the mean" columns do not describe the row for B

**Test-a 334-337:** "The columns for the 10% trimmed mean and the median (95% percentile bootstrap
intervals) and for the hierarchical model stand beside the mean and carry no label (Supplement
Section S10)."

**Against other-tests 709-711:** "For B the registered tables carry the trimmed mean, the median and
the hierarchical model on its retrospective part only (Section 7, gap G1)."

- In B's row the mean covers both parts and these three columns cover one. A reader would compare
  the median of one set with the mean of another, and the caption does not say so.
- The registered software has no such columns for S2, the generic RJ row, C1, C2 or S3 to S5
  (`confirmatory.report` adds them; `live_report`, `assay` and `contrasts` do not).
- The hierarchical column has a different estimand, "an unweighted mean over windows and strata,
  not the mean of sequence means" (L 559 to L 560), and the caption does not say what it holds.
- The Results template has the same gap. Other-tests 715-721 prints "[trimmed, test]" beside
  "[mean, test]", and only the author's note says that B's figures are the retrospective part's.

**Proposed (caption):** "For A, for S1 and for the retrospective part of B alone, the table also
gives the 10% trimmed mean and the median of the sequence effects (95% percentile bootstrap
intervals) and the hierarchical model's mean with its one-sided 95% upper bound. The last estimates
an unweighted mean over windows and strata, not the mean over sequences. None of these carries a
label (Supplement Section S10), and the other rows have none."

**Proposed (other-tests 716):** for B, write "for the retrospective part of test B" in place of
"for [test]", and compare with [mean_B_retro].

### 2. Table 2 caption: "*p*" and "for each row" are wrong for most rows

**Test-a 311-316:** "For each row: the number of sequences; the mean [...] forecaster minus official
forecast [...]; and its lower and upper bounds [...] which together make a 90% interval."
**Test-a 324-325:** "*p* is the one-sided bootstrap *p*-value against $\delta$."

- Only A has this *p*. The generic RJ row and the controls have a mean, two bounds and a label, and
  no *p* (`confirmatory.assay`; test-a's own table, lines 990-992, lists none).
- For B, S1 and S2 a *p* against the margin would be a test. L 154: they "carry no test against the
  official forecast". The caption does not say that the column is empty for them.
- S3 to S5 have a third kind of *p* (against 0), and it is not said which column holds it.
- S3 to S5 have no lower bound at 0.05 and are not differences from the official forecast, so "for
  each row" is contradicted twelve lines later (331-333).
- For B the bounds come from resampling the two parts separately (L 516). The caption says only
  "over resampled sequences".

**Proposed:** open with "For A, its three checks, B, S1 and S2: ..." in place of "For each row:
...". Replace the *p* sentence by "*p* is given for A only, as the one-sided bootstrap *p*-value
against $\delta$; the checks, B, S1 and S2 have none." Add after "(10,000 resamples)": "(for B, and
for S3 and S4 on B's set, the two parts resampled separately)". In the S3 to S5 sentence write
"... and, in the column *p*~sup~, the *p*-value of superiority (against 0)". Define *p*~sup~ outside
the clause "only if A is supported", because S3 to S5 need it whatever A shows.

### 3. The summary says that the models "could not have read what happened next"

**Short 78-80:** "Each model was tested only on earthquakes that struck after its training data
ended, so it could not have read what happened next".

**Against Short 590-598:** "cleanliness rests on the cutoffs that the vendors document [...] and a
model's effective cutoff can differ from the documented one"; "only the 62 that predate its public
release can have been in material published before the model existed"; "Only the prospective arm
excludes it by construction."

**Against L 43-45:** the protocol says contamination is "impossible" for the prospective arm only.

The summary is what most readers see, and it states as certain what the paper lists as a limitation.

**Proposed:** "Each model was tested only on earthquakes that struck at least three months after the
date its maker gives for the end of its training data, so that it is unlikely to have read what
happened next".

### 4. Case 1 calls the official forecast close to a generic model that may have been labeled inferior

Case 1 applies when generic RJ is "inferior or inconclusive".

**Test-a 387-388:** "its label is "{inferior | inconclusive}", so the generic default did not pass the
test that the model passed."
**Test-a 395-396, same paragraph:** "mainshocks of M5.0 to 6.4 with automatic forecasts, for which the
official forecast is close to the generic model."

If the label is "inferior", generic RJ is worse than the official forecast by more than the margin
on these cells, and the paragraph contradicts itself. The protocol's sentence (L 114 to L 116)
rests on a count made before any outcome: "it is the generic RJ product at the first issue of 76 of
the 89". It says nothing about the scores.

**Proposed:** "... with automatic forecasts, for which the official forecast is a generic RJ product
at the first issue of 76 of the 89 registered sequences."

### 5. The strata sentence is false when the model is favored, and one order has no sentence

**Other-tests 889-890:** "the first-day estimate is the largest: "The difference from the official
forecast is largest in the first day.""

The condition is about the signed estimate and the sentence about the size of the difference. With
estimates of a, b and c below zero and the first day's nearest to zero, the condition holds and the
first day's difference is the *smallest*.

**Other-tests 892-893** offers "{smallest | only negative}" for "the smallest or of the other sign".
A first day that is the only positive one has no wording. A first-day estimate between the other
two has no pattern at all.

**Proposed, one sentence for every order:** "The first-day estimate is the {highest | middle |
lowest} of the three{*only if it alone has its sign:* and the only {positive | negative} one}."
Keep the fixed sentence that follows it (894-895).

### 6. Outcome P-b can state that test B is smaller than planned when it is not

**Other-tests 1315-1320:** "The prospective part of test B therefore has at most
[N_seq_pro_eligible] sequences where 26 were planned, and test B [N_seq_B] where about 33 were. The
size of its bound was simulated at 33 sequences [...]; no size was simulated for a smaller sample.
Test B stays [...] an estimate with an interval and no verdict, on fewer sequences than planned."

- "About 33" is 26 plus the 7 sequences of the candidate list. The supplementary snapshot adds
  sequences to the retrospective part (L 461 to L 466; other-tests 1263 says "7, before the
  supplementary snapshot"). With fewer than 26 prospective sequences B can still hold 33 or more.
  "Fewer sequences than planned" is then false.
- "No size was simulated for a smaller sample" is false as written: S1's was simulated at 23
  (L 546 to L 547).

**Proposed:** "The prospective part of test B therefore has at most [N_seq_pro_eligible] sequences
where 26 were planned. Test B as a whole has [N_seq_B], supplementary sequences included; the size
of its bound was simulated at 33, where it is above the nominal level (Section 2.8), and not again
at the realized number. Test B stays what it was registered as, an estimate with an interval and no
verdict."

### 7. Invalid answers: the text counts answers, the source counts answer-windows

**Other-tests 363-365 (W-1; the same in W-2, 377-379):** "[N_invalid, gpt-5.1, retrospective] of
`gpt-5.1`'s [N_answers, gpt-5.1, retrospective] answers [...] gave no usable probability of an M≥5
earthquake and counted log 2 each."

**Other-tests 1905** takes the figures for the primary score from the "invalid cells table". That
table has one count per answer *and window* (`sensitivity.invalid_by_cell`), up to three per answer.
Test-a 999 says so for the same file: "forecasts of a window (one answer, one window)". L 696 to
L 697 defines invalidity "for the window".

- Pasted as written, the Results would give about three times the number of answers, and would
  disagree with test-a 281-288 ("[N_answer_windows] forecasts of a window").
- W-0 (352), 3.13 (1146-1147) and 4.4 (1430-1432) have the same unit.
- V-0 (1519-1521) uses the same placeholder where whole answers are meant.

**Proposed (W-1 and W-2):** "[N_invalid, gpt-5.1, retrospective] of `gpt-5.1`'s [N_answer_windows,
gpt-5.1, retrospective] forecasts of a window ([invalid_rate, ...]) gave no usable probability of an
M≥5 earthquake and counted log 2 each." Use the same phrase in W-0, 3.13 and 4.4, keep
[N_answers, ...] for whole answers in V-0, and define the two units separately in 8.6.

### 8. The sensitivity-table count would report margin rows as moving the bound

**Other-tests 822-823:** "In [N_rows_differ] of them the bound lies on the other side of the margin:
[rows_differ]."
**Other-tests 1891** defines the count as rows "whose `noninferior` differs from the main row's".

The rows `margin 0.05` and `margin 0.1` record `noninferior` too, read at another margin
(`sensitivity.sensitivity`, `_row(f"margin {delta:g}", main, ...)`). If A's upper bound is at or
above 0.02 and below 0.10, at least one of them differs from the main row, although it is the same
bound. The sentence would then say that the bound moved across the margin when only the margin
moved. The row `main` would also be counted among rows that "repeat the test of (A) with another
set of sequences, cells or answers or another rule" (810-811).

**Proposed (1891):** "rows that carry a verdict for the primary model, without `main`, `margin 0.05`,
`margin 0.1` and `one-sided 0.025` (Section 2.6 reports the last three); those of them whose
`noninferior` differs from the main row's".

## Medium

### 9. "Two registered analyses bracket that penalty": both are stricter rules

**Short 303-305:** "Two registered analyses bracket that penalty: the worst possible score in place of
$\log 2$, and the earlier rule, under which a defect anywhere in the answer makes it invalid".
**Supp 206-209** says the same.

To bracket is to give one bound on each side. The first rule raises the penalty, and the second
applies the same penalty to more answers. Neither is milder. The registered analysis on the milder
side is "valid answers only" (L 571), which is not mentioned here. The protocol's "two registered
safeguards" (L 717 to L 722) are also a different pair: the worst case, and the invalid rates by
stratum and event.

**Proposed (Short):** "Three registered analyses vary that rule: the worst possible score in place of
$\log 2$; invalid answers left out; and the earlier rule, under which a defect anywhere in the
answer makes it invalid (Section 4.1)."

**Proposed (Supp):** "No fixed penalty is both mild and unable to help a model, so registered
analyses vary it: the worst possible score in place of $\log 2$, invalid answers left out, and a
stricter rule under which ..."

### 10. Attrition: the numbers would not add up for test B

**Other-tests 1262-1264:** expected sizes are "7, before the supplementary snapshot, for the
retrospective part of test B".
**Other-tests 1268-1272:** "[N_seq_dropped, test] of [test]'s sequences dropped out [...], leaving
[N_seq_A], [N_seq_S1] and [N_seq_B_retro]."

[N_seq_B_retro] is the whole retrospective part, supplementary sequences included (502-504, 1869).
"7 [...] leaving [N_seq_B_retro]" can therefore leave more than it started with. The no-attrition
sentence has the same gap: "Every one of them" does not cover the supplementary sequences.

**Proposed:** after the expected sizes add "The supplementary snapshot added [N_seq_supp_M5] M≥5
sequences to the last." Define the new placeholder in 8.6, and count drop-outs against 7 plus that
number.

### 11. Informative sequences: no pattern when the estimate shrinks

**Other-tests 671-676** has patterns for "further from 0 [...] same sign", "close to the estimate on
all sequences" and "opposite sign". An estimate clearly *closer* to 0 with the same sign fits none.
"Close" has no definition, so the author would choose the wording after seeing the result.

**Proposed, replacing the first two patterns:** "same sign: "The estimate is {further from | closer
to} 0 on this subset ([mean_inf, A] against [mean_A]); no test of the difference was registered.""

### 12. Outcome M-0 claims more than its condition

**Other-tests 1450-1453:** the outcome is "no answer missed for budget on a primary sequence", and the
text says "each vendor's monthly reserve [...] covered every scheduled call."
**Other-tests 1468-1471, "either outcome":** on the secondary sequences "[N_missed_budget, secondary]
answers were not requested".

With M-0 and any secondary miss, the two sentences contradict each other.

**Proposed:** "... covered every scheduled call on these sequences."

### 13. "The result rests on those sequences" is a conclusion the other file rules out

**Other-tests 737-739:** "Leaving out any one of [N_seq_flip, A] sequences moves the bound to the
other side of the margin ([seqs_flip, A]): the result rests on {that sequence | those sequences}."

**Against test-a 166-169:** the protocol "fixes no sentence for the case where removing one sequence
changes the label".
**Against test-a 356-357:** the same fact in Figure 3's caption "draws nothing from it".

The clause works as an unregistered "depending on" sentence. Only two rows have one (other-tests
1674-1678). If many sequences can each flip the bound, it is also not what the table shows: the
bound is then simply near the margin.

**Proposed:** end the sentence at "([seqs_flip, A])." and keep "The registered result is the one with
every sequence in."

### 14. Region and depth: "stands apart" is paired with "has the other sign"

**Other-tests 916:** the condition is "one group differs in sign or stands apart", and the sentence is
"The estimate for [group] has the other sign." A group that stands apart with the same sign gets a
false sentence. Two groups on the other side of 0 have no pattern.

**Proposed:** condition "the signs differ"; sentence "The estimate for {[group] has | [groups] have}
the other sign." Delete "or stands apart": the case with equal signs already has its sentence (915).

### 15. "Reported in one table" covers more than the protocol and the paper's own plan

**Short 501-502:** "The registered sensitivity, diagnostic and descriptive analyses are defined in
Supplement Section S10 and are reported in one table whatever their result".
**Supp 403:** "All of the following were registered and are reported in one table".

L 562 says this of the sensitivity analyses only. The protocol writes the descriptive results to
their own table (L 636), the diagnostics are Figure 5, and Short 532-533 plans "The sensitivity table
and the descriptive tables".

**Proposed (Short):** "The registered sensitivity, diagnostic and descriptive analyses are defined in
Supplement Section S10. All are reported whatever their result, the sensitivity analyses in one
table [TBD: Supplemental Table]". Change Supp 403 to match.

### 16. All 16 supplementary sequences are assigned to test B

**Short 208-212:** "a supplementary snapshot of 16 sequences [...]. They belong to the retrospective
part of test B (Section 2.8)."

Test B's retrospective part is "the Opus-5.5-clean qualifying M>=5 sequences" (L 460). The snapshot
is defined as all new OAF events that are not development data or aftershocks (L 464 to L 466), with
no magnitude limit. If any mainshock in it is below M5, the sentence is false, and [N_seq_B_retro_supp]
will not be 16. I did not look up the magnitudes.

**Proposed:** "Those with a mainshock of M≥5 belong to the retrospective part of test B (Section 2.8)."

## Low

### 17. Median and trimmed mean: one case has no sentence

**Other-tests 720-726** covers both on the mean's side, and "median (or both)" on the other. A trimmed
mean on the other side with the median on the mean's side has no wording.

**Proposed:** "The {median lies | trimmed mean lies | median and the trimmed mean lie} on the other
side of 0 from the mean".

### 18. Figure 3 caption: the rule given cannot produce two of the labels

**Test-a 347-349:** "The registered label, "[label_A]", is read from the band: supported when its
upper edge is below the margin, inferior when its lower edge is above it, inconclusive otherwise."
[label_A] can be "supported, worse inside the margin" or "inconclusive, worse than the official
forecast" (L 102 to L 106).

**Proposed:** add "; "worse" is added to the first and the last when the lower edge is above zero".

### 19. Table 2: title, and "the last column"

**Test-a 310:** "The primary test and the secondary comparisons with the official forecast." S3 to S5
are not comparisons with it. **Test-a 323:** "The last column of row C2" conflicts with the columns
added at the end of the caption.

**Proposed:** "The primary test, its three checks and the secondary comparisons with the official
forecast and with the baselines."; and "In row C2 the column "beats constant" says whether ...".

### 20. S5's figures are placed in two tables

**Test-a 328-334** puts S5 in Table 2. **Other-tests 326** sends its means to "Table [S5 table]",
which 1846 defines as a supplement table.

**Proposed:** "Table 2" at 326, and drop [S5 table] from 1846.

### 21. On-time share: no pattern if early versions were mostly on time

**Other-tests 1378-1380** says of "more early versions on time than in the dry run" that test B "still
holds only [N_cells_B_pro_day1] first-day cells". "Still" and "only" would be wrong if most early
versions were on time. The fixed text at 535-539 has a note for this; 1378-1380 has none.

**Proposed:** "The prospective part of test B holds [N_cells_B_pro_day1] first-day cells of
[N_cells_B_pro]."

### 22. Supplement S8 on the informative sequences misses reading 10

**Supp 302-303:** "The *informative-sequence* estimand repeats the primary analysis on the sequences
...". ADR reading 10 makes it "an estimate with its bound, without a label", and Short 418-419 was
changed to say so.

**Proposed:** "gives the primary estimate and its bound, without a label, on the sequences ...".

### 23. Supplement S5, "the full rule", leaves out a cause and has a misleading sentence

- **Supp 201-203** lists the causes of an invalid answer without a mismatched `response.model` in the
  batches (L 698 to L 699). Test-a 287 counts "answered by another model".
- **Supp 213-215:** "In the Brier-score analysis an invalid answer takes the worst Brier score, 1, and
  on the strict items of Section 2.9 [...] it scores $\log 2$ itself" reads as if the strict items
  belonged to the Brier analysis.

**Proposed:** add "or, in the retrospective runs, an answer from another model"; and split the
sentence: "In the Brier-score analysis an invalid answer takes the worst Brier score, 1. On the
strict items of Section 2.9, which have no official forecast, it scores $\log 2$ itself."

### 24. An invalid answer in S3 and S4 is not explained to the reader

Other-tests 1706-1708 notes that the protocol does not fix it. The registered software does: the
invalid answer scores the official forecast's score plus $\log 2$, and the baseline's score is then
subtracted (`confirmatory_cells`, `reference`). Neither Short, Supp nor the Table 2 caption says so.
It matters only if an answer was invalid.

**Proposed (Supp S5):** "In the contrasts S3 and S4 an invalid answer is given the official forecast's
score plus $\log 2$; the protocol does not state this, the frozen code does it."

### 25. "Six prior exposures" against seven entries

**Short 188-189:** "the protocol lists six prior exposures". L 803 to L 840 has seven bullets; Supp S1
joins the two paid checks into one item. The content is complete.

**Proposed:** "the protocol lists prior exposures to confirmatory data, which Supplement Section S1
gives in full under six headings".

### 26. A promised comparison that the outcome file calls unregistered

**Short 642-643:** "[TBD: the count and the comparison of missed with issued versions]".
**Other-tests 1476-1477:** "A comparison of the missed with the issued versions on covariates is not a
registered output". ADR and protocol name only on-time against late versions (L 451).

**Proposed:** "[TBD: the count]"; or keep the comparison and label it exploratory.

### 27. Two templates with a fixed reason or range that may not hold

- **Other-tests 757-758:** "The hierarchical model could not be fitted for [test] ([hier_error, test]),
  as the protocol foresaw for small sets." The protocol gives "too few sequences" as the reason
  (L 560 to L 561). For A, with about 89 sequences, another cause is likelier. Proposed: make the
  last clause "{*only for a small set:* ...}".
- **Other-tests 1225-1226:** "these scores rest on {no | one | a handful of} events". There is no
  wording for more. Proposed: "these scores rest on [N_m6_events] events."

## Parts that are clean

- **The case logic of test A.** I rebuilt the 375 combinations and the seven case counts. Every
  combination maps to one case, and the picking steps in test-a Section 7 agree with L 119 to L 137.
- **Cases 2 to 7, Sections 5.1 to 5.4 and the ten summary sentences** follow the licensing table and
  readings 1 to 9. The word counts are right. Findings 4 and 18 are the only ones in test A's own
  results text and Figure 3.
- **S3, S4, S5, K-0 to K-2 and 2.6** claim nothing beyond the registered test, and none puts a
  sentence in the abstract, as reading 2 requires.
- **Figures 4 to 6:** no conflict found with the protocol.
- **References.** Every citation key in the two short files is in `references.bib`. Every numbered
  section, supplement section, table and figure reference resolves; "Section 3.x" is an intended
  placeholder. No brace or bracket is unbalanced, apart from half-open intervals.
- **Placeholders.** Every quantity used in the two outcome files is defined in that file's own list or
  is introduced as the other file's name.
- **Protocol constants in the short manuscript** (margin, scale, sizes, power, dates of the clean
  periods, slot shares, population counts) match the protocol.

## Not checked

- Anything under `runs/`, `data/` or `results/`; no forecast result was looked at or computed.
- Whether the cited papers support the sentences, and the metadata in `references.bib`.
- The supplement's figures that the protocol does not hold (for example the development history in
  Table S1, the ETAS refit's checks, the retry counts).
- The deviations log against Supplement Section S3.
- The code beyond `confirmatory.py` and `sensitivity.py`, which were read only for what each table
  holds. No code or test was run on the project.
- How the text renders, and the abstract's length once filled in.

## What was applied afterwards

All 27 findings were checked against the protocol or the frozen code, and all were applied. No
reading of ADR 0019 changed. Where the applied text differs from the proposal:

- **3:** worded to the same length as the old sentence, because the summary is at its word cap:
  "on earthquakes after the stated end of its training data, so it probably never read what
  happened next".
- **7:** the new placeholder is [N_answer_windows, model, arm]; [N_answers, ...] now means whole
  answers only.
- **10:** the new placeholder is [N_seq_supp_M5].
- **16:** worded so that it holds whatever the magnitudes are; they were not looked up.
- **25:** the number of exposures is left out instead of explained.
- **26:** the promised comparison is removed, and "[TBD: the count]" stays.
- **27:** the reason is printed for a small set only; the M≥6 sentence has "no event", "one
  event" and a number.

The applied text has not had an independent read.
