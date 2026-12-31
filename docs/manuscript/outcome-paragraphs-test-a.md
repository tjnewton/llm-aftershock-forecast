# Outcome paragraphs for the primary test (A)

Text for Section 3 (Results), the abstract, the non-technical summary and the conclusions of
`manuscript.md`, written for every outcome that the frozen protocol allows for the primary
test, before any confirmatory score exists. When the registered analysis has run, the author
finds the case that the outputs name, pastes its text and fills the placeholders.

This file covers hypothesis A and everything that conditions how A may be reported. Test B,
the prospective arm, the secondary tests (S1 to S5), the informative-sequence estimand and the
sensitivity and descriptive tables have their own text elsewhere and are only pointed to here.

## 0. Conventions

- **Authority.** `docs/preregistration-v2.md` as frozen at the tag `prereg-v2`. "L 123" means
  line 123 of that file at the tag. Nothing here adds a decision rule; where the protocol is
  silent or can be read two ways, Sections 2.4 and 2.5 say so.
- **Quantities** are named placeholders in square brackets, for example `[delta_A]`. Section 8
  lists each one with the registered output that supplies it.
- **Alternatives** that a registered label decides are in braces with a bar,
  `{this | that}`: keep one. A sentence that starts with a condition in italics inside braces,
  `{*only if ...:* text}`, is kept only when the condition holds.
- **No result appears in this file.** No number comes from a model answer, a score,
  development data or a dry run. Every number below is a constant of the frozen protocol,
  listed in Section 1 with its line, or a count of label combinations or words made here.
- Manuscript sections are cited by number and title, not by line, because the manuscript is
  still being edited.
- Signs: $dS$ is the model's score minus the official forecast's, so a positive value means
  the model scored worse (L 47 to L 51).

## 1. Constants fixed by the protocol

| Constant | Value | Protocol line |
|---|---|---|
| Margin $\delta$ | 0.02 nats per cell | L 89, L 157 |
| Level of the primary test | one-sided 0.05 | L 100, L 150, L 533 |
| Interval reported with the estimate | 90% (the lower and the upper bound, each one-sided at 0.05) | L 184, L 534, L 980 to L 981 |
| Second level, reported beside | one-sided 0.025; changes no verdict | L 535 to L 537 |
| Sensitivity margins, reported beside | 0.05 and 0.10; neither changes the result | L 180 to L 181 |
| Bootstrap | 10,000 resamples of whole sequences, fixed seed, studentized (bootstrap-*t*) bound | L 515 to L 517 |
| Expected size of the primary set | 89 sequences; 1,415 cells; 472 issue times | L 89 and L 351; L 160; L 837 |
| Scope of the claim | mainshocks of M5.0 to 6.4 (61 of 89 are M5.0 to 5.4, none is M6.5 or larger), automatic forecasts; the official forecast is the generic RJ product at the first issue of 76 of the 89 | L 113 to L 116 |
| Answers per item | 3 | L 311 |
| Clip of probabilities | [0.001, 0.999] | L 50 |
| Score difference of an invalid answer | log 2 (0.69 nats) | L 694 |
| Invalid rate that alone uses up the margin | 3% | L 723 |
| Settling time before a cell is scored | 21 days | L 379 |
| Attempts for a request that returned no answer | up to 10 | L 745 |
| Constant probability of control C2 | 0.041 in every cell | L 91, L 205 to L 206 |
| Scale for reading the estimate (expected loss if the official probability were the truth; from forecasts alone, no outcome) | 0.006 at half the official probability, 0.012 at double, 0.014 at one third, 0.025 at one fifth, 0.042 at one tenth, 0.052 at three times, at least 0.031 for one constant probability | L 159 to L 164 |
| One outcome snapshot for A and B | at *S* + 90 days; no interim look | L 481, L 492 |
| Strata by time since the mainshock | under 1 day; 1 to 7 days; 7 days or more | L 592 to L 593 |
| Clusters of the cluster-block bootstrap | mainshocks within 100 km and 30 days of each other, and their neighbors' neighbors | L 604 to L 606 |

The scope line describes the set as registered. If attrition removes sequences, check the
range of mainshock magnitudes of the analyzed set before using "M5.0 to 6.4" (the range can
only narrow).

## 2. The outcome space

### 2.1 What the registered outputs decide

| Dimension | Values | Defined at | Registered output |
|---|---|---|---|
| Label of A | supported; supported, worse inside the margin; inconclusive; inconclusive, worse than the official forecast; inferior | L 100 to L 106, L 623 to L 626 | `status` (and `noninferior`) of the `gpt-5.1` row of the test table |
| Superiority of A over the official forecast | tested at 0.05 only after A is supported; supported or not | L 107 to L 108 | `superior`, `p_sup` of the same row |
| Generic-model check (generic RJ, same test, same cells) | non-inferior; inconclusive; inferior | L 186 to L 197 | `generic_rj_status` of the `assay` row of the secondary table |
| Negative control C1 (rule of thumb) | the five labels of A | L 198 to L 204 | `naive_status` of its `control` row |
| Negative control C2 (constant probability) | the five labels of A | L 205 to L 210 | `constant_status` of its `control` row |
| The reference's own effect | the lower bound of C2's difference is above 0, or it is not | L 130 to L 137 | `official_beats_constant` of C2's `control` row |
| Cluster-block bootstrap | verdict the same, or different | L 603 to L 610 | row `cluster-block bootstrap` of the sensitivity table |
| Invalid answers at the worst case | verdict the same, or different | L 718 to L 720 | row `invalid answers at the worst case` of the sensitivity table |

The reference's own effect is not a free dimension. It is read from the same row as C2's
label: the lower bound is above 0 when C2 is "inferior", "inconclusive, worse than the
official forecast" or "supported, worse inside the margin", and not above 0 when C2 is
"supported" or "inconclusive".

"Supported" in the protocol's table is read here as both supported labels, for A and for the
controls: "supported, worse inside the margin" is defined as supported with one more
condition ("in addition", L 102), so a control with that label has passed the test.

Without the two sensitivity rows there are 5 x 3 x 5 x 5 = 375 combinations of labels (A,
generic RJ, C1, C2). They reduce to the seven reporting cases below. The two sensitivity rows
and the superiority test add sentences to a case (Section 5); they do not change which case
applies, because no sensitivity analysis overturns the primary result (L 149).

### 2.2 Reporting cases

| Case | A | Generic RJ | Controls C1 and C2 | Official forecast shown to beat the constant | What the paper may say | Protocol lines |
|---|---|---|---|---|---|---|
| 1 | supported (either supported label) | inferior or inconclusive | neither supported | yes (C2 is "inferior" or "inconclusive, worse than the official forecast") | Non-inferior to the official forecast at the margin, on moderate sequences | L 123; scope L 113 to L 118; L 135 to L 137 |
| 2 | supported (either supported label) | non-inferior | neither supported | yes (as in case 1) | Within the margin of the official forecast, and so is the generic model; no claim of skill specific to a sequence, in the same sentence | L 124; L 186 to L 192 |
| 3 | supported (either supported label) | any | at least one supported | yes (C1 supported while C2 is "inferior" or "inconclusive, worse than the official forecast"; or C2 "supported, worse inside the margin", any C1) | The test did not tell forecasters apart. No claim | L 125; L 211 to L 212 |
| 4 | supported (either supported label) | any | neither supported | no (C2 is "inconclusive") | The official forecast is not shown to beat one constant probability, so being within the margin shows nothing about skill. No claim rests on "supported", said in the same sentence | L 128; L 130 to L 137 |
| 5 | supported (either supported label) | any | at least one supported | no (C2 is "supported", any C1; or C1 supported while C2 is "inconclusive") | No claim, for both reasons of cases 3 and 4; both are stated | L 125 and L 128; L 137; L 211 to L 212 |
| 6 | inconclusive (either inconclusive label) | any | any | any | Nothing in either direction. The estimate and its interval; the abstract says the comparison was inconclusive | L 126; L 144 to L 148; L 182 to L 185 |
| 7 | inferior | any | any | any | Worse than the official forecast by more than the margin | L 127 |

Count of the 375 combinations: case 1 holds 24, case 2 holds 12, case 3 holds 54, case 4
holds 18, case 5 holds 42, case 6 holds 150 and case 7 holds 75.

What was merged, and why:

- **The two supported labels of A** share a row in each of cases 1 to 5, because the
  protocol's table names only "supported". The label changes one sentence in each text
  (open question 2).
- **The two inconclusive labels of A** are one case because the protocol's own row says
  "either label" (L 126). The label changes one sentence of the Results paragraph (open
  question 3).
- **Generic RJ "inferior" and "inconclusive"** are one case because the protocol's row joins
  them (L 123).
- **Cases 1 and 2 against case 4.** A supported A with neither control supported matches the
  first two rows of the protocol's table and, when C2's lower bound is not above 0, its last
  row as well. The protocol settles it: "the last row of the table applies when it is not"
  (L 137). So cases 1 and 2 need the official forecast to be shown to beat the constant.
- **Cases 3, 4 and 5** all end in "no claim". They stay apart because the sentence the paper
  must write differs: the test did not tell forecasters apart (case 3), the reference's own
  effect is not shown (case 4), or both (case 5).
- **In cases 6 and 7** the generic-model check, the controls and the reference's own effect
  do not change the permitted claim ("any" in the protocol's rows). They are still reported
  beside A, the last of them "whatever A's result" (L 134 to L 136), so the Results
  paragraphs of those cases carry alternatives for them.

### 2.3 What attaches to every case

| Addition | When | Protocol lines | Text |
|---|---|---|---|
| Superiority over the official forecast, reported as tested, with the generic model's and the constant's results beside it; no claim from it in the title, abstract or conclusions | cases 1 to 5 only (tested only after A is supported) | L 107 to L 108, L 138 to L 142 | Section 5.1 |
| The primary result depends on the independence of neighboring sequences | the cluster-block bootstrap's verdict differs | L 603 to L 610 | Section 5.2 |
| The result depends on how invalid answers are handled | the verdict differs between log 2 and the worst case | L 718 to L 720 | Section 5.3 |
| The bound at one-sided 0.025 and the reading at margins 0.05 and 0.10, beside the result | always | L 180 to L 181, L 535 to L 537 | Section 5.4 |

Reported beside A without any rule that changes its wording, and written elsewhere: the
trimmed mean, the median, the leave-one-sequence-out influence and the hierarchical model
(L 554 to L 561); the strata by time since the mainshock, depth and region, each an estimate
without a verdict (L 592 to L 602, L 138 to L 142); the release contrast (L 611 to L 615);
the informative-sequence estimand (L 216 to L 227); the remaining rows of the sensitivity
table (L 562 to L 618).

### 2.4 Not covered by the protocol

No claim is written for any of these. Each is a situation in which the registered outputs
exist but the protocol fixes no sentence and no consequence for A.

1. **A minimum number of sequences or cells.** The protocol has none. The count 89 is an
   "expected size" (L 351; 1,415 cells, L 160, and 472 issue times, L 837, are counts on the
   frozen forecast tables), and "a sequence with no valid official version or no primary
   cell drops out, and that attrition is reported" (L 351 to L 352). It does not say what
   follows for A if the analyzed set is well below 89, the number at which the size of the
   bound was simulated (L 541 to L 544).
2. **Too many invalid answers.** The protocol has no rate above which A is void or reported
   differently. It fixes the penalty (L 694), the sentence for a verdict that differs between
   log 2 and the worst case (L 718 to L 720) and the tables of invalid rates (L 721 to
   L 722, L 752). It fixes no sentence for a verdict that differs under "valid answers only"
   or "invalid by the whole answer", nor for a label that invalid answers alone produce. The
   consequence is settled: both are listed sensitivity analyses (L 571 to L 572), and none of
   those "overturns a primary result" (L 149).
3. **The release contrast.** It is registered "with a 90% interval" (L 611 to L 615) as a
   check on contamination. It is a sensitivity analysis, so by L 149 it does not overturn
   the result on A; what is missing is a sentence for an interval that excludes 0.
4. **A different verdict at one-sided 0.025 or at a sensitivity margin.** The protocol says
   that the bound at 0.025 "changes no verdict" (L 537) and that neither sensitivity margin
   changes the result (L 181). It fixes no sentence for the case where they disagree with
   the registered verdict, unlike the cluster-block bootstrap and the worst-case rule.
   Section 5.4 reports the numbers and draws nothing from them.
5. **The analyses beside the mean.** The trimmed mean, the median, the hierarchical model and
   the leave-one-sequence-out influence are reported (L 554 to L 561). The protocol fixes no
   sentence for the case where removing one sequence changes the label, or where the median
   or the hierarchical model points the other way.
6. **A generic model that passes a test the language model does not.** The generic-model
   check is written for the case where generic RJ is "also non-inferior" (L 190 to L 192).
   For an inconclusive or inferior A with a non-inferior generic RJ the protocol's rows say
   "any" and fix no sentence about the pair. For the joint outcome it calls most likely (A
   inconclusive, no control supported, generic RJ non-inferior) it does say what is reported
   (L 144 to L 148), and case 6 follows that. The Results paragraphs of cases 6 and 7 report
   the two labels side by side and compare nothing (the model against generic RJ is S4).
7. **A bound that cannot be computed.** With fewer than two sequences, or with no spread
   among the sequence effects, the code returns no support. The protocol does not mention
   the situation.

### 2.5 Open questions for the author

All are settled as the text follows them (docs/adr/0019, fixed before the analysis). Each
quotes the wording and says which reading the text follows; it is not the stricter one in
questions 1, 3, 4 (the trigger) and 6.

1. **A supported control when A is not supported.** Reading (a), from the table: the rows
   for an inconclusive and an inferior A say "any" under the controls (L 126 and L 127), so
   their sentences stand whatever the controls did: "Nothing in either direction" and
   "gpt-5.1 is worse than the official forecast by more than the margin." Reading (b), from
   the controls' own paragraph, which names no label of A: "If either control is supported,
   the paper says that the test could not tell forecasters apart, and no claim rests on A
   (the table above)" (L 211 to L 212). Stricter: (b). Settled as (a) (docs/adr/0019). L 212
   ends "(the table above)", so it restates the table's row for a *supported* A, and the
   rows for the other labels say "any". Reading (b) would also take an unfavorable finding
   that L 127 licenses out of the abstract. The supported control is reported beside the
   claim, in the abstract too (case 7); in case 6, which makes no claim, in the Results
   only.
2. **The label "supported, worse inside the margin" in the abstract and conclusions.**
   Reading (a): the table's "supported" rows (L 123 to L 125, L 128) cover this label, and
   their sentences are used unchanged. Reading (b): the label's own definition travels with
   the claim: "the model is non-inferior at this margin and measurably worse than the
   official forecast" (L 102 to L 103). Stricter: (b) in cases 1, 2 and 4: the same sentence
   says that the model is measurably worse than the official forecast. In cases 3 and 5 no
   claim may rest on A (L 125, L 211 to L 212), and a direction read from A's bound is a
   claim, so there the abstract, summary and conclusions leave it out and the Results and
   Table 2 carry the label in full. The summary sentence of case 4 leaves it out for length.
   Case 4 differs from cases 3 and 5 because L 128 withholds only what rests on "supported",
   while L 125 says "No claim".
3. **The label "inconclusive, worse than the official forecast" in the abstract and
   conclusions.**
   Reading (a): "inconclusive (either label) [...] Nothing in either direction. The estimate
   and its interval are reported, and the abstract says the comparison with the official
   forecast was inconclusive" (L 126): no statement of direction outside the Results.
   Reading (b): the label is itself registered ("inconclusive, worse than the official
   forecast if the lower bound is above 0 while the upper bound is above delta", L 105 to
   L 106), and Section 2.8 of the manuscript says that such a result "says so on either side
   of the margin", so the abstract may say that the model was measurably worse.
   L 126 says "either label", which settles it as (a), also the reading that states less. The abstract, summary and conclusions of
   case 6 say "inconclusive" and give the interval, whose lower end shows the rest; the
   Results paragraph and Table 2 carry the label in full.
4. **What "its verdict differs" compares, and where the sentence goes.** The rules: "if its
   verdict differs, the paper reports the primary result as depending on the independence of
   neighboring sequences" (L 609 to L 610) and "if the verdict differs between the two rules
   the paper reports the result as depending on how invalid answers are handled" (L 719 to L
   720). Reading (a): the verdict is supported or not supported, the `noninferior` column
   ("The registered decision for A is its `noninferior` column at 0.05", L 623). The rows of
   the sensitivity table hold this column and an upper bound. Reading (b): the verdict is
   the full label of L 623 to L 626, so a change between "inconclusive" and "inferior" also
   counts. That needs a lower bound, which the rows of the sensitivity table do not hold.
   The text uses (a), which the registered table decides without a new computation. The
   sentences of Sections 5.2 and 5.3 are the same under both readings; only the trigger
   differs, and under (b) it cannot be read from a registered table. The protocol also does
   not say where the sentence goes. Stricter: it is added wherever the primary result is
   stated, so Sections 5.2 and 5.3 give a sentence for the abstract and conclusions too.
5. **Where the reference's own effect is reported when no row requires it.**
   Reading (a): "The paper therefore reports, beside test A, whether the lower bound of the
   constant control's difference is above 0 [...] whatever A's result" (L 134 to L 136) is
   met by the Results and Table 2; only the last row of the table puts it in the abstract's
   sentence (L 128).
   Reading (b): "beside test A" means wherever test A is reported, the abstract included.
   Stricter: (b). Each case gives a second abstract sentence for it. Under reading (a) it is
   needed only in cases 4 and 5, where it is already inside the first sentence.

6. **The generic model in the abstract of cases 3 to 5.** Reading (a): no claim is made
   there, so the abstract need not mention the generic model. Reading (b): "The abstract
   carries that clause whenever it carries the first" (L 124), and those abstracts say that
   the model was within the margin. Also for (b): "If generic RJ is also non-inferior, A is
   reported as unable to separate the model from the generic default" (L 190 to L 192), with
   no condition on the controls. For (a): L 125 and L 128 fix the wording of those rows with
   "any" under generic RJ. Stricter: (b). The text follows (a) in the abstract; the Results
   carry the clause in all three cases.
7. **"As good as a calibrated generic model" under "supported, worse inside the margin"
   (case 2).** The phrase is the protocol's (L 124), but the model is then measurably worse
   than the official forecast, and the generic model may not be. Its label does not say;
   `[lower_G]` above 0 does. The text keeps the phrase and states both facts.

## 3. Shared text, the same in every case

### 3.1 Opening of Section 3 (sample analyzed, attrition, invalid answers)

> I ran the registered analysis once, on the outcome snapshot taken at *S* + 90 days
> ([date_outcome_snapshot]), after both software gates had opened (Section 2.1). No score or
> test of a confirmatory sequence was computed before that. The [N_dev] deviations from the
> protocol are listed in Supplement Section S3. The score, the margin and the bound of the
> primary test are as registered. Three points could touch its cells or answers, all fixed
> before any outcome was opened. A window counts as settled if it closed at least 21 days
> before the end of its sequence's catalog, not before the snapshot; [N_cells_unsettled] cells
> were not settled by that rule. A
> response that the vendor marked as failed was sent again and not scored as invalid
> ([N_failed_status] {response | responses}). A sequence whose catalog ID had changed was
> accepted, where the frozen code stopped ([N_seq_id_changed] {sequence | sequences}).
> {*only if a later deviation touched the primary analysis:* [what changed, and its effect].}
>
> The primary set was registered with an expected 89 sequences; on the frozen forecast tables
> they have 472 issue times and 1,415 cells, a cell being one forecast window at one issue time. The analysis used [N_seq]
> sequences, [N_issues] issue times and [N_cells] cells. {*only if nothing dropped out:* No
> sequence and no cell dropped out.} {*only if something dropped out:* [N_seq_dropped]
> sequences dropped out: [N_seq_no_official] had no valid official forecast,
> [N_seq_no_cell] had no cell that could be scored and [N_seq_no_answer] had no delivered
> answer in any cell. In the remaining sequences [N_cells_dropped] cells dropped out,
> [N_cells_no_answer] of them because none of the three requests returned an answer after
> ten attempts; the persistent failures are listed in [Table S_failures].} At least one M≥5
> earthquake occurred in [N_cells_event] of the [N_cells] cells, which lie in [N_seq_event]
> of the [N_seq] sequences. The result turns on those sequences (Section 4.1).
>
> Each item was sent to the primary model three times. Of the [N_requests] requests,
> [N_delivered] returned an answer{*only if any failed:* and [N_transport] did not after ten
> attempts}. The delivered answers hold [N_answer_windows] forecasts of a window that enter
> the primary score. [N_invalid] of them ([share_invalid]%) gave no usable probability of an
> M≥5 earthquake and count as a score difference of log 2 (0.69 nats){*only if any:* :
> [N_invalid_by_cause, one count per cause: refusal, cut off at the output limit, not
> parsable, probability missing or outside 0 to 1, answered by another model]}. For scale,
> an invalid rate of 3% would alone use up the margin (Section 2.5). {*only if any:* In
> cells where an M≥5 earthquake occurred the invalid rate is [share_invalid_event]%, against
> [share_invalid_no_event]% in the others; it is [share_invalid_day1]% under 1 day after the
> mainshock, [share_invalid_week1]% from 1 to 7 days and [share_invalid_later]% later
> ([Table S_invalid_cells]).} Under the stricter rule, by which a defect anywhere in an
> answer makes it invalid, [N_invalid_whole] ([share_invalid_whole]%) would be invalid; that
> rule and the worst possible score in place of log 2 are in the sensitivity table
> ([Table S_sensitivity]).

Notes for the author, not for the paper:

- The sentence "The result turns on those sequences" restates L 247 and Section 4.1 of the
  manuscript. It says nothing about which way.
- [N_dev] is the number of entries in the first group of Supplement Section S3, not of all
  entries in the log: 11 of 13 when this was written. Three points in them can touch test A: the
  settling rule and the failed responses of entry 4 (coded in entry 9), and the outcome fetch of
  entry 10. Check the log and S3 again before pasting.
- If not all of the primary model's requests could be sent before the model was withdrawn,
  add after the request counts: "[N_unsent] requests were not sent before the model was
  withdrawn; the test uses what was answered" (L 314 to L 317).

### 3.2 Caption of Table 2 (primary and secondary tests)

> **Table 2.** The primary test, its three checks and the secondary comparisons with the
> official forecast and with the baselines. For A, its three checks, B, S1 and S2: the
> number of sequences; the mean over sequences of each sequence's mean score difference $dS$
> (the logarithmic score of the stated probability of at least one M≥5 earthquake,
> forecaster minus official forecast, in nats per cell; positive means worse than the
> official forecast); and its lower and upper bounds, each a one-sided studentized bootstrap
> bound at 0.05 over resampled sequences (10,000 resamples; for B, and for S3 and S4 on B's
> set, its two parts are resampled separately), which together make a 90% interval. Labels
> follow the rule registered for the margin $\delta$ = 0.02: *supported* when the upper
> bound is below $\delta$, *inferior* when the lower bound is above $\delta$, *inconclusive*
> otherwise, with "worse" added to *supported* or *inconclusive* when the lower bound is
> above 0. Only the primary test (A: `gpt-5.1`, [N_seq] sequences, [N_cells] cells) and the
> three rows that say what it can mean carry a label. The generic RJ row reads *non-inferior*
> where the others read *supported*, and "worse" is not added to it.
> The three rows run the same test on the same cells for the generic RJ forecast (the
> generic-model check) and for two negative controls that were predicted not to be supported: the rule of thumb (C1) and a constant
> probability of 0.041 in every cell (C2). In row C2 the column "beats constant" says
> whether the official forecast is shown to beat that constant (the lower bound of C2's
> difference is above 0). *p* is given for A only: the one-sided bootstrap *p*-value against
> $\delta$. *p*~sup~ is the *p*-value of a superiority test (against 0){*only if A is
> supported:* ; for A it is given because non-inferiority was supported}. B, S1 and S2 are
> estimates with their 90% intervals and no label: at their numbers of sequences the size of
> the bound is not controlled (Section 2.8). Rows S3, S4 and S5 are secondary tests of the
> models against baselines: there the difference is the model's score minus the baseline's,
> negative values favor the model, and the margin plays no part. Against the rule of thumb
> and generic RJ they give the one-sided 95% upper bound and *p*~sup~, each test at 0.05
> without correction; against the ETAS refit they give a 95% interval and no test. S3 and S4
> use each model's own test cells, S5 the on-time strict items of the primary sequences, for
> which no official forecast exists. For A, B and S1 the table also gives the 10% trimmed mean
> and the median of the sequence effects (95% percentile bootstrap intervals, for B with its two
> parts resampled separately) and the hierarchical model's mean with its one-sided
> 95% upper bound; that model estimates an unweighted mean over windows and strata, not the
> mean over sequences. None of these carries a label (Supplement Section S10).

### 3.3 Caption of Figure 3 (sequence effects with the bound and the margin)

> **Figure 3.** Sequence effects in the primary test. Each point is one of the [N_seq]
> sequences of the primary set: the mean over its cells of $dS$, the score of `gpt-5.1`
> minus that of the official forecast, in nats per cell. Positive values mean that the model
> scored worse. Sequences are ordered by their effect. Filled points are the [N_seq_event]
> sequences in which at least one M≥5 earthquake occurred in a scored window. The solid line
> is the mean of the sequence effects, [delta_A]; the band is its 90% interval, from
> [lower_A] to [upper_A] (studentized bootstrap over sequences). The dashed line is the
> non-inferiority margin, $\delta$ = 0.02, and the thin line is zero. The registered label,
> "[label_A]", is read from the band: supported when its upper edge is below the margin,
> inferior when its lower edge is above it, inconclusive otherwise, with "worse" added to
> the first and the last when the lower edge is above zero. {*only if the axis is not
> linear:* The vertical axis is linear up to ±[y_linear] and logarithmic beyond.} Leaving
> out one sequence at a time moves the mean between [mean_without_min] and
> [mean_without_max] and the upper bound between [upper_without_min] and
> [upper_without_max]{*only if any:* ; without [N_flip] of the sequences, taken one at a
> time, the upper bound falls on the other side of the margin}.

The last sentence of the caption reports the registered leave-one-sequence-out table and
draws nothing from it (Section 2.4, item 5).

## 4. Text for each case

Each case has: (a) the Results paragraphs; (b) the abstract sentences; (c) the sentence for
the conclusions; (d) what may not be said. The sentences of Section 5 are added after (a) in
every case. The plain-language sentence for the non-technical summary is in Section 6.

In (b), sentence 2 (in cases 4 and 5 the first sentence) reports the reference's own effect
in the abstract, in every case (docs/adr/0019, reading 7).

In every case the label "supported, worse inside the margin" adds the words shown for it
(open question 2).

### 4.1 Case 1: supported; generic model not within the margin; controls as predicted; the official forecast beats the constant

**(a) Results**

> The primary test asks whether `gpt-5.1` is non-inferior to the official forecast: whether
> the mean over sequences of each sequence's mean $dS$ is below the margin of $\delta$ = 0.02
> nats per cell, one-sided at 0.05. On the [N_seq] sequences and [N_cells] cells of the
> primary set that mean is [delta_A] nats per cell, with a 90% interval from [lower_A] to
> [upper_A] (Table 2, Figure 3). The upper bound is below the margin (*p* = [p_A]), so the
> registered label is "{supported | supported, worse inside the margin}": the model is
> non-inferior to the official forecast at this margin{*only for "supported, worse inside
> the margin":* and, because the lower bound is above 0, measurably worse than it}.
>
> Three registered checks say what this result can mean (Section 2.8). The generic RJ
> forecast, which uses nothing about a sequence but its mainshock, was run through the same
> test on the same cells: its mean difference from the official forecast is [delta_G]
> ([lower_G] to [upper_G]) and its label is "{inferior | inconclusive}", so the generic
> default did not pass the test that the model passed. Neither negative control was
> supported, as predicted: the rule of thumb has a mean difference of [delta_C1] ([lower_C1]
> to [upper_C1]; "[label_C1]") and the constant probability one of [delta_C2] ([lower_C2] to
> [upper_C2]; "[label_C2]"). And the lower bound of the constant's difference is above 0, so
> on these cells the official forecast is shown to beat a forecaster that knows nothing
> about the sequence. By the rule fixed before any confirmatory score existed, I therefore
> report that `gpt-5.1` is non-inferior to the official forecast at the margin, on moderate
> sequences: mainshocks of M5.0 to 6.4 with automatic forecasts, for which the official
> forecast is a generic RJ product at the first issue of 76 of the 89 registered sequences.
> "Supported" means that the model matches the operational forecast on such sequences within
> the margin. It does not show skill specific to a sequence.

**(b) Abstract.** Wording fixed by the protocol (L 123): "gpt-5.1 is non-inferior to the
official forecast at the margin, on moderate sequences."

> 1. On [N_seq] moderate sequences (mainshocks of M5.0 to 6.4), `gpt-5.1` was non-inferior to
>    the official forecast at a margin of 0.02 nats per cell{*only for "supported, worse
>    inside the margin":* , and measurably worse than it inside that margin}: its mean score
>    difference was [delta_A] nats per cell (90% interval [lower_A] to [upper_A]).
> 2. On the same cells the generic model and two negative controls did not pass that test,
>    and the official forecast was shown to beat a constant probability; none of this shows
>    that the model has skill specific to a sequence.

**(c) Conclusions**

> On moderate sequences, one general-purpose language model, asked once with a fixed prompt
> and no tools, stated probabilities of an M≥5 aftershock that were non-inferior to those of
> the official forecast at a margin of 0.02 nats per cell{*only for "supported, worse inside
> the margin":* , and measurably worse inside it}. This says that the model {matched the
> operational forecast on such sequences | *for "supported, worse inside the margin":*
> stayed within the margin of the operational forecast on such sequences while scoring
> measurably worse}, not that it has skill specific to a sequence.

**(d) May not say**

- That the model has skill specific to a sequence (L 116 to L 118), even though the generic
  model did not pass.
- That the model is better than the official forecast in the title, abstract or
  conclusions, whatever the superiority test of Section 5.1 shows (L 138 to L 142).
- Anything about mainshocks outside the scope, in particular M6.5 or larger (L 113 to
  L 118).
- A headline from a stratum or from a secondary interval below 0 (L 138 to L 141).
- That a sensitivity margin or any other secondary or sensitivity analysis strengthens,
  weakens or replaces the result (L 149, L 180 to L 181).
- Under the label "supported, worse inside the margin": the supported result without
  "measurably worse" (open question 2).

### 4.2 Case 2: supported; generic model also within the margin; controls as predicted; the official forecast beats the constant

**(a) Results**

> The primary test asks whether `gpt-5.1` is non-inferior to the official forecast: whether
> the mean over sequences of each sequence's mean $dS$ is below the margin of $\delta$ = 0.02
> nats per cell, one-sided at 0.05. On the [N_seq] sequences and [N_cells] cells of the
> primary set that mean is [delta_A] nats per cell, with a 90% interval from [lower_A] to
> [upper_A] (Table 2, Figure 3). The upper bound is below the margin (*p* = [p_A]), so the
> registered label is "{supported | supported, worse inside the margin}": the model is
> within the margin of the official forecast{*only for "supported, worse inside the
> margin":* and, because the lower bound is above 0, measurably worse than it}.
>
> The generic model is within the margin too. The generic RJ forecast, which uses nothing
> about a sequence but its mainshock, was run through the same test on the same cells: its
> mean difference from the official forecast is [delta_G] ([lower_G] to [upper_G]), and it
> is non-inferior too. The test therefore cannot separate `gpt-5.1` from the generic
> default, as the protocol expected (Section 2.8). Neither negative control was supported,
> as predicted: the rule of thumb has a mean difference of [delta_C1] ([lower_C1] to
> [upper_C1]; "[label_C1]") and the constant probability one of [delta_C2] ([lower_C2] to
> [upper_C2]; "[label_C2]"). The lower bound of the constant's difference is above 0, so on
> these cells the official forecast is shown to beat a forecaster that knows nothing about
> the sequence. By the rule fixed before any confirmatory score existed, what I report is
> this: on moderate sequences (mainshocks of M5.0 to 6.4 with automatic forecasts) `gpt-5.1`
> is within the margin of the official forecast, and so is the generic model. The model is a
> forecaster as good as a calibrated generic model, and I claim no skill specific to a
> sequence.

**(b) Abstract.** Wording fixed by the protocol (L 124): "gpt-5.1 is within the margin of the
official forecast, and so is the generic model: a forecaster as good as a calibrated generic
model, with no claim of skill specific to a sequence. The abstract carries that clause
whenever it carries the first."

> 1. On [N_seq] moderate sequences (mainshocks of M5.0 to 6.4), `gpt-5.1` was within a
>    margin of 0.02 nats per cell of the official forecast (mean score difference [delta_A];
>    90% interval [lower_A] to [upper_A]), and so was the generic model, which uses nothing
>    about a sequence but its mainshock: a forecaster as good as a calibrated generic model,
>    with no claim of skill specific to a sequence{*only for "supported, worse inside the
>    margin":* ; `gpt-5.1` was measurably worse than the official forecast inside that
>    margin}.
> 2. Two negative controls did not pass that test, and on the same cells the official
>    forecast was shown to beat a constant probability.

**(c) Conclusions**

> On moderate sequences, one general-purpose language model, asked once with a fixed prompt
> and no tools, stated probabilities of an M≥5 aftershock within a margin of 0.02 nats per
> cell of the official forecast, and so did the generic model that knows only the
> mainshock{*only for "supported, worse inside the margin":* ; the language model's were
> measurably worse than the official ones inside that margin}. The language model is a
> forecaster as good as a calibrated generic model, and I claim no skill specific to a
> sequence.

**(d) May not say**

- The first clause without the second, anywhere: no "non-inferior to the official forecast"
  or "within the margin" without "and so is the generic model" (L 124).
- That the model has skill specific to a sequence (L 116 to L 118, L 190 to L 192).
- That the model is better than the official forecast in the title, abstract or
  conclusions, whatever the superiority test of Section 5.1 shows (L 138 to L 142).
- Anything about mainshocks outside the scope (L 113 to L 118).
- A headline from a stratum or from a secondary interval below 0 (L 138 to L 141).
- That a sensitivity or secondary analysis strengthens, weakens or replaces the result
  (L 149, L 180 to L 181).
- Under the label "supported, worse inside the margin": the supported result without
  "measurably worse" (open question 2).

### 4.3 Case 3: supported; at least one negative control supported; the official forecast beats the constant

**(a) Results**

> The primary test asks whether `gpt-5.1` is non-inferior to the official forecast: whether
> the mean over sequences of each sequence's mean $dS$ is below the margin of $\delta$ = 0.02
> nats per cell, one-sided at 0.05. On the [N_seq] sequences and [N_cells] cells of the
> primary set that mean is [delta_A] nats per cell, with a 90% interval from [lower_A] to
> [upper_A] (Table 2, Figure 3). The upper bound is below the margin (*p* = [p_A]), so the
> registered label is "{supported | supported, worse inside the margin}"{*only for
> "supported, worse inside the margin":* : the lower bound is above 0, so the model is
> measurably worse than the official forecast}. No claim rests on that label, because the
> test did not tell forecasters apart.
>
> Two forecasters that should not pass were run through the same test on the same cells and
> were predicted not to be supported (Section 2.8). {The rule of thumb was supported | The
> constant probability was supported | Both were supported}: the rule of thumb has a mean
> difference from the official forecast of [delta_C1] ([lower_C1] to [upper_C1];
> "[label_C1]") and the constant probability of 0.041 in every cell one of [delta_C2]
> ([lower_C2] to [upper_C2]; "[label_C2]"). A forecaster that the margin was set to keep out
> passed, so on these cells the test could not tell forecasters apart, and I make no claim
> from the supported result for `gpt-5.1`. For completeness: the generic RJ forecast has a
> mean difference of [delta_G] ([lower_G] to [upper_G]; "[label_G]"){*only if
> "non-inferior":* , so the test also could not separate the model from the generic
> default}. The lower bound of the constant's difference is above 0, so the official
> forecast is shown to beat the constant on these cells. That does not restore the claim.

If only the rule of thumb was supported, replace "A forecaster that the margin was set to
keep out passed" by "A forecaster that was predicted to fail passed": the protocol describes
the constant, not the rule of thumb, as "the forecaster the margin is set to keep out"
(L 206 to L 207).

**(b) Abstract.** Wording fixed by the protocol (L 125): "The test did not tell forecasters
apart. No claim."

> 1. On [N_seq] moderate sequences the mean score difference of `gpt-5.1` from the official
>    forecast was [delta_A] nats per cell (90% interval [lower_A] to [upper_A]), inside the
>    margin of 0.02, but {a negative control | both negative controls} passed the same test:
>    the test did not tell forecasters apart, and I make no claim from it.
> 2. On the same cells the official forecast was shown to beat a constant probability.

**(c) Conclusions**

> The primary test did not tell forecasters apart: `gpt-5.1` was within the margin of the
> official forecast, and so {was a negative control | were both negative controls} that
> should not have been. I therefore draw no conclusion from it about how the model compares
> with the official forecast.

**(d) May not say**

- That the model is non-inferior to, within the margin of, or as good as the official
  forecast as a finding, in any section (L 125, L 211 to L 212). The label is reported; no
  claim is made from it.
- That the model is better than the official forecast, whatever Section 5.1 shows (L 138 to
  L 142).
- That the model has skill specific to a sequence (L 116 to L 118).
- That the test "would have worked" at another margin or level: the sensitivity margins are
  reported beside the result and change nothing (L 180 to L 181).
- A headline from a stratum or from a secondary interval below 0 (L 138 to L 141).

### 4.4 Case 4: supported; controls as predicted; the official forecast not shown to beat the constant

**(a) Results**

> The primary test asks whether `gpt-5.1` is non-inferior to the official forecast: whether
> the mean over sequences of each sequence's mean $dS$ is below the margin of $\delta$ = 0.02
> nats per cell, one-sided at 0.05. On the [N_seq] sequences and [N_cells] cells of the
> primary set that mean is [delta_A] nats per cell, with a 90% interval from [lower_A] to
> [upper_A] (Table 2, Figure 3). The upper bound is below the margin (*p* = [p_A]), so the
> registered label is "{supported | supported, worse inside the margin}"{*only for
> "supported, worse inside the margin":* (the lower bound is above 0, so the model is
> measurably worse than the official forecast)}, but on these cells the official forecast
> is not shown to beat one constant probability, so being within its margin shows nothing
> about skill, and no claim rests on this label.
>
> A non-inferiority result means something only if the reference is itself better than a
> forecaster that knows nothing (Section 4.1). The constant probability of 0.041 in every
> cell is such a forecaster. Its mean difference from the official forecast on these cells
> is [delta_C2], with a 90% interval from [lower_C2] to [upper_C2]: the lower bound is not
> above 0. As a negative control it was not supported, as predicted (its label is
> "inconclusive"), and neither was the rule of thumb ([delta_C1]; [lower_C1] to [upper_C1];
> "[label_C1]"). The generic RJ forecast, run through the same test, has a mean difference
> of [delta_G] ([lower_G] to [upper_G]; "[label_G]"){*only if "non-inferior":* , so the test
> also could not separate the model from the generic default}.

**(b) Abstract.** Wording fixed by the protocol (L 128): "The official forecast is not shown
to beat one constant probability on these cells, so being within the margin of it shows
nothing about skill. No claim rests on 'supported'; the paper says so in the same sentence."

> 1. On [N_seq] moderate sequences `gpt-5.1` was within a margin of 0.02 nats per cell of
>    the official forecast (mean score difference [delta_A]; 90% interval [lower_A] to
>    [upper_A]){*only for "supported, worse inside the margin":* and measurably worse than
>    it}, but on the same cells the official forecast was not shown to beat one constant
>    probability, so being within its margin shows nothing about skill, and I make no claim
>    from that result.

No second sentence: the reference's own effect is inside the first.

**(c) Conclusions**

> `gpt-5.1` was within the margin of the official forecast on moderate sequences{*only for
> "supported, worse inside the margin":* and measurably worse than it}, but on the same
> cells the official forecast was not shown to beat one constant probability, so that result
> shows nothing about skill and I draw no conclusion from it.

**(d) May not say**

- "Supported", "non-inferior" or "within the margin" in a sentence that does not also say
  that the official forecast is not shown to beat the constant (L 128).
- That the official forecast has no skill, or is no better than a constant: "not shown to
  beat" is the registered wording (L 128, L 135 to L 136).
- That the model is as good as the official forecast, or better, whatever Section 5.1 shows
  (L 128, L 138 to L 142).
- That the model has skill specific to a sequence (L 116 to L 118).
- A headline from a stratum or from a secondary interval below 0 (L 138 to L 141).

### 4.5 Case 5: supported; at least one negative control supported; the official forecast not shown to beat the constant

**(a) Results**

> The primary test asks whether `gpt-5.1` is non-inferior to the official forecast: whether
> the mean over sequences of each sequence's mean $dS$ is below the margin of $\delta$ = 0.02
> nats per cell, one-sided at 0.05. On the [N_seq] sequences and [N_cells] cells of the
> primary set that mean is [delta_A] nats per cell, with a 90% interval from [lower_A] to
> [upper_A] (Table 2, Figure 3). The upper bound is below the margin (*p* = [p_A]), so the
> registered label is "{supported | supported, worse inside the margin}"{*only for
> "supported, worse inside the margin":* (the lower bound is above 0, so the model is
> measurably worse than the official forecast)}, but on these cells the official forecast
> is not shown to beat one constant probability, so being within its margin shows nothing
> about skill, and no claim rests on this label.
>
> There is a second reason. Two forecasters that should not pass were run through the same
> test on the same cells and were predicted not to be supported (Section 2.8). {The rule of
> thumb was supported | The constant probability was supported | Both were supported}: the
> rule of thumb has a mean difference from the official forecast of [delta_C1] ([lower_C1]
> to [upper_C1]; "[label_C1]") and the constant probability of 0.041 in every cell one of
> [delta_C2] ([lower_C2] to [upper_C2]; "[label_C2]"). So the test could not tell
> forecasters apart on these cells. The lower bound of the constant's difference is not
> above 0, which is the first reason: a non-inferiority result means something only if the
> reference is itself better than a forecaster that knows nothing. The generic RJ forecast
> has a mean difference of [delta_G] ([lower_G] to [upper_G]; "[label_G]"){*only if
> "non-inferior":* , so the test also could not separate the model from the generic
> default}.

**(b) Abstract.** Wording fixed by the protocol: L 125 ("The test did not tell forecasters
apart. No claim.") and L 128 ("The official forecast is not shown to beat one constant
probability on these cells, so being within the margin of it shows nothing about skill. No
claim rests on 'supported'; the paper says so in the same sentence.").

> 1. On [N_seq] moderate sequences `gpt-5.1` was within a margin of 0.02 nats per cell of
>    the official forecast (mean score difference [delta_A]; 90% interval [lower_A] to
>    [upper_A]), but {a negative control | both negative controls} passed the same test and
>    the official forecast was not shown to beat one constant probability, so the test did
>    not tell forecasters apart, being within the margin shows nothing about skill, and I
>    make no claim from that result.

No second sentence.

**(c) Conclusions**

> The primary test did not tell forecasters apart: `gpt-5.1` was within the margin of the
> official forecast, but so {was a negative control | were both negative controls}, and on
> the same cells the official forecast was not shown to beat one constant probability, so I
> draw no conclusion from it about how the model compares with the official forecast.

**(d) May not say**

- Everything listed for cases 3 and 4.
- One reason without the other: both rows of the protocol's table apply (L 125, L 128,
  L 137).

### 4.6 Case 6: inconclusive (either label)

**(a) Results**

> The primary test asks whether `gpt-5.1` is non-inferior to the official forecast: whether
> the mean over sequences of each sequence's mean $dS$ is below the margin of $\delta$ = 0.02
> nats per cell, one-sided at 0.05. On the [N_seq] sequences and [N_cells] cells of the
> primary set that mean is [delta_A] nats per cell, with a 90% interval from [lower_A] to
> [upper_A] (Table 2, Figure 3). The upper bound is not below the margin (*p* = [p_A]) and
> the lower bound is not above it, so the registered label is "{inconclusive |
> inconclusive, worse than the official forecast}". On the registered question, whether the
> model's deficit is smaller than the margin, this is evidence in neither direction: the
> test does not support non-inferiority, and it does not show the model to be worse than
> the official forecast by more than the margin. {*only for "inconclusive, worse than the
> official forecast":* The lower bound is above 0, so the model is measurably worse than
> the official forecast on these sequences; the study cannot say whether that deficit lies
> inside the margin.} I do not present this result as support for the model.
>
> As the protocol stated in advance (Section 2.8), the finding is then the estimate with its
> interval, read against the scale of that section. If the official probability were the
> truth, stating half of it in every cell would cost 0.006 nats per cell, stating double
> 0.012, and using one constant probability at least 0.031. The estimate, [delta_A], is
> {below zero (the interval reaches above the margin, so this is not evidence that the model
> is better) | zero or more and below the cost of halving the official probability | between
> the costs of halving and of doubling it | between the cost of doubling it and the margin |
> between the margin and the cost of one constant probability | above the cost of one
> constant probability}. The interval {includes | does not include} zero, and its upper end,
> [upper_A], is {below | above} the cost of one constant probability.
>
> The registered checks stand beside it (Section 2.8). The generic RJ forecast, run through
> the same test on the same cells, has a mean difference from the official forecast of
> [delta_G] ([lower_G] to [upper_G]) and the label "[label_G]". The rule of thumb has a mean
> difference of [delta_C1] ([lower_C1] to [upper_C1]; "[label_C1]") and the constant
> probability of 0.041 in every cell one of [delta_C2] ([lower_C2] to [upper_C2];
> "[label_C2]"). {Neither negative control was supported, as predicted. | Contrary to its
> prediction, {the rule of thumb | the constant probability | each of the two controls} was
> supported.} The lower bound of the constant's difference is {above 0, so on these cells
> the official forecast is shown to beat a forecaster that knows nothing about the sequence
> | not above 0, so on these cells the official forecast is not shown to beat one constant
> probability (Section 4.1)}. Beside the primary result I report the contrast with the rule
> of thumb (S3), the one analysis with power, whose meaning is limited because the rule of
> thumb states a probability of zero in almost every cell, and the descriptive results
> ([Sections 3.x]).

Notes for the author:

- The scale sentence compares the estimate with constants of the protocol (L 159 to L 164).
  Pick the alternative by arithmetic once [delta_A] is known; if the estimate or [upper_A]
  equals a boundary to the reported digits, say "at". "Does not include" zero goes with the
  label "inconclusive, worse than the official forecast" and with no other; "below zero"
  cannot occur with it.
- A supported control is reported and changes nothing (open question 1, settled as (a)).
- The last sentence is what the protocol says the paper reports in the joint outcome it
  calls most likely (L 144 to L 148): an inconclusive A, controls not supported, generic RJ
  non-inferior. The S3 and descriptive text itself is in the files that cover them.

**(b) Abstract.** Wording fixed by the protocol (L 126): "Nothing in either direction. The
estimate and its interval are reported, and the abstract says the comparison with the
official forecast was inconclusive."

> 1. The comparison of `gpt-5.1` with the official forecast was inconclusive: on [N_seq]
>    moderate sequences (mainshocks of M5.0 to 6.4) its mean score difference was [delta_A]
>    nats per cell (90% interval [lower_A] to [upper_A]), against a margin of 0.02.
> 2. On the same cells the official forecast was {shown | not shown} to beat a constant
>    probability.

Both inconclusive labels use the same sentences (open question 3).

**(c) Conclusions**

> The primary test was inconclusive. On [N_seq] moderate sequences the mean score
> difference of `gpt-5.1` from the official forecast was [delta_A] nats per cell, and its
> 90% interval, from [lower_A] to [upper_A], does not settle on which side of the margin of
> 0.02 the difference lies. This study therefore shows neither that the model is
> non-inferior to the official forecast nor that it is worse by more than the margin. What
> it gives on this question is the estimate with its interval.

**(d) May not say**

- That the result supports the model in any wording: "comparable", "similar", "no
  significant difference", "on par" (L 126, L 147 to L 148).
- That the model is inferior, or worse by more than the margin (L 126).
- In the title, abstract or conclusions, that the model is worse than the official forecast,
  also under the label "inconclusive, worse than the official forecast" (L 126; open
  question 3). The Results paragraph and Table 2 give that label in full.
- That the model is non-inferior at 0.05 or 0.10 as a finding: the sensitivity margins are
  read beside the result and do not change it (L 180 to L 181).
- That the contrast with the rule of thumb (S3), a stratum, the informative sequences or any
  sensitivity analysis answers the primary question (L 149).
- A headline from a stratum or from a secondary interval below 0 (L 138 to L 141).

### 4.7 Case 7: inferior

**(a) Results**

> The primary test asks whether `gpt-5.1` is non-inferior to the official forecast: whether
> the mean over sequences of each sequence's mean $dS$ is below the margin of $\delta$ = 0.02
> nats per cell, one-sided at 0.05. On the [N_seq] sequences and [N_cells] cells of the
> primary set that mean is [delta_A] nats per cell, with a 90% interval from [lower_A] to
> [upper_A] (Table 2, Figure 3). The lower bound is above the margin, so the registered
> label is "inferior" (*p* = [p_A] for non-inferiority): on moderate sequences, mainshocks
> of M5.0 to 6.4 with automatic forecasts, `gpt-5.1` is worse than the official forecast by
> more than the margin.
>
> The registered checks stand beside it (Section 2.8). The generic RJ forecast, run through
> the same test on the same cells, has a mean difference from the official forecast of
> [delta_G] ([lower_G] to [upper_G]) and the label "[label_G]". The rule of thumb has a mean
> difference of [delta_C1] ([lower_C1] to [upper_C1]; "[label_C1]") and the constant
> probability of 0.041 in every cell one of [delta_C2] ([lower_C2] to [upper_C2];
> "[label_C2]"). {Neither negative control was supported, as predicted. | Contrary to its
> prediction, {the rule of thumb | the constant probability | each of the two controls} was
> supported, although it was included to fail. The protocol's table licenses the claim of
> the previous paragraph whatever the controls do, and withholds a claim because of a
> supported control only when (A) is itself supported; I fixed that reading before the
> analysis ran (docs/adr/0019).} The lower bound of the constant's difference is {above 0,
> so on these cells the official forecast is shown to beat a forecaster that knows nothing
> about the sequence | not above 0, so on these cells the official forecast is not shown to
> beat one constant probability (Section 4.1)}.

Notes for the author:

- A supported control is reported beside the claim and does not withdraw it (open question
  1, settled as (a)).
- If invalid answers are frequent, an inferior label can come from the penalty alone. The
  protocol fixes no sentence for that (Section 2.4, item 2); Sections 3.1 and 5.3 carry the
  numbers a reader needs to see it.

**(b) Abstract.** Wording fixed by the protocol (L 127): "gpt-5.1 is worse than the official
forecast by more than the margin."

> 1. On [N_seq] moderate sequences (mainshocks of M5.0 to 6.4), `gpt-5.1` was worse than the
>    official forecast by more than the margin of 0.02 nats per cell: its mean score
>    difference was [delta_A] nats per cell (90% interval [lower_A] to [upper_A]).
> 2. On the same cells the official forecast was {shown | not shown} to beat a constant
>    probability.

If a negative control was supported, this sentence follows sentence 1 (open question 1,
settled as (a)):

> {A negative control | Both negative controls}, predicted to fail the same test, passed it.

**(c) Conclusions**

> On moderate sequences, one general-purpose language model, asked once with a fixed prompt
> and no tools, stated probabilities of an M≥5 aftershock that were worse than those of the
> official forecast by more than a margin of 0.02 nats per cell.

If a negative control was supported, add:

> {A negative control | Both negative controls}, predicted to fail the same test, passed it.

**(d) May not say**

- That language models in general, or this model with tools, another prompt or another
  setting, are worse than the official forecast: the unit is a single answer to a fixed
  prompt (L 83 to L 84).
- From this test, that the model is worse than the generic model or than any baseline:
  those comparisons are S3 and S4.
- That the official forecast is skillful on these cells, unless the lower bound of the
  constant's difference is above 0 (L 130 to L 137).
- Anything about mainshocks outside the scope (L 113 to L 118).
- A favorable stratum, secondary interval or sensitivity analysis as a counterweight in the
  title, abstract or conclusions, or as overturning the result (L 138 to L 141, L 149).

## 5. Sentences added to the Results in every case

They follow the case's paragraphs, in this order.

`outcome-paragraphs-other-tests.md` writes the same three sensitivity rows (the worst-case
rule, the cluster-block bootstrap, the sensitivity margins with the second level) at greater
length, outcome by outcome. The two files read the rules the same way and give the same
sentence for the abstract. Use one version of each sentence, not both: Sections 5.2 to 5.4
below are the short form. Placeholder names differ between the files: `[N_seq]` and
`[delta_A]` here are `[N_seq_A]` and `[mean_A]` there, and `[upper_A_cluster]`,
`[upper_A_worst]`, `[delta_A_worst]` and `[upper_A_025]` here are the `[upper_sens, ...]`
and `[mean_sens, ...]` entries there.

### 5.1 Superiority over the official forecast (cases 1 to 5 only)

The test is run only after non-inferiority is supported (L 107 to L 108). The protocol has no
pre-written sentence for its result; it is "reported as tested [...] with the generic
model's and the constant's results beside it" (L 141 to L 142).

> Because non-inferiority was supported, superiority over the official forecast was tested
> next, at 0.05; the two tests form a fixed sequence on one hypothesis, so no error rate is
> added. The upper bound, [upper_A], is {below | not below} 0 (*p* = [p_sup_A]), so
> superiority is {supported | not supported}. Beside it stand, on the same cells, the
> generic RJ forecast ([delta_G]; [lower_G] to [upper_G]) and the constant probability
> ([delta_C2]; [lower_C2] to [upper_C2]). I make no claim from this test in the title, the
> abstract or the conclusions.

Under the label "supported, worse inside the margin" the lower bound is above 0, so the upper
bound cannot be below 0: keep "not below" and "not supported". In cases 3, 4 and 5 no claim
rests on the primary test at all, and this sentence does not change that.

May not say, in any case: that the model beats, outperforms or is superior to the official
forecast in the title, abstract or conclusions (L 138 to L 142).

### 5.2 Dependence between sequences (every case)

> The primary analysis resamples sequences as if they were independent. A registered
> sensitivity analysis resamples clusters instead: mainshocks within 100 km and 30 days of
> each other, and their neighbors' neighbors, are joined, which gives [N_clusters] clusters
> among the [N_seq] sequences. Its upper bound is [upper_A_cluster], {on the same side of
> the margin as the registered bound, so the verdict does not change | on the other side of
> the margin, so the verdict differs: I therefore report the primary result as depending on
> the independence of neighboring sequences}. The registered result is the one above; a
> sensitivity analysis does not overturn it.

*Only if no two sequences are neighbors* ([N_clusters] equals [N_seq]), replace the second
and third sentences by: "No two sequences of the analyzed set are neighbors by the rule of
the registered sensitivity analysis (within 100 km and 30 days), so that analysis repeats
the primary one."

If the verdict differs, the abstract and the conclusions take one more sentence: "The result
of the primary test depends on treating neighboring sequences as independent." (open
question 4).

### 5.3 Invalid answers (every case)

*Only if no answer was invalid for the primary score:*

> No answer was invalid for the primary score, so the rule for invalid answers plays no part
> in this result.

*Otherwise:*

> An invalid answer counts as a score difference of log 2, which is milder than a valid
> answer that was badly wrong. With each invalid answer scored at the worst possible value
> instead, the estimate is [delta_A_worst] and the upper bound [upper_A_worst], {on the
> same side of the margin as the registered bound, so the verdict does not change | on the
> other side of the margin, so the verdict differs: I therefore report the result as
> depending on how invalid answers are handled}. The registered result is the one above.

If the verdict differs, the abstract and the conclusions take one more sentence: "The result
of the primary test depends on how invalid answers are handled." (open question 4).

### 5.4 The second level and the sensitivity margins (every case)

> At the one-sided level of 0.025 that is usual for non-inferiority, the upper bound is
> [upper_A_025], which is {below | not below} the margin. Read at the two sensitivity
> margins named in advance, the registered upper bound, [upper_A], is {below | not below}
> 0.05 and {below | not below} 0.10. These readings stand beside the primary result and do
> not change it.

The protocol fixes no sentence for a reading that disagrees with the registered verdict
(Section 2.4, item 4), so this paragraph states the numbers and stops.

## 6. Non-technical summary: finding sentence

One sentence per case for the placeholder in the non-technical summary of `manuscript.md`,
each at most 30 words, in the summary's own terms ("the model", "chances", "a small margin
set in advance"). Each agrees with sentence 1 of the case's abstract text. "The official
ones" are the chances in the official forecast, as in the sentence of the summary that
introduces the main test.

| Case | Sentence | Words |
|---|---|---|
| 1 | On [N_seq] moderate earthquakes, the model's chances were not worse than the official ones by more than the small margin set in advance. | 23 |
| 1, label "supported, worse inside the margin" | On [N_seq] moderate earthquakes, the model's chances were measurably worse than the official ones, but by less than the small margin set in advance. | 24 |
| 2 | The model's chances passed the test, but so did a standard formula that ignores what follows the first earthquake, so I claim no insight into individual aftershock sequences. | 28 |
| 2, label "supported, worse inside the margin" | The model passed the test but scored measurably worse than the official forecast; a formula that ignores later earthquakes passed too, so I claim no insight into individual sequences. | 29 |
| 3 | The model passed the main test, but so did a crude forecast expected to fail, so the test could not tell forecasts apart and I draw no conclusion. | 28 |
| 4 | The model's chances were within the margin of the official ones, but the official forecast was not shown to beat a single fixed guess, so I draw no conclusion. | 29 |
| 5 | The model passed the main test, but so did a crude forecast, and the official forecast was not shown to beat a fixed guess, so I draw no conclusion. | 29 |
| 6 (either label) | The main test was inconclusive: with [N_seq] moderate earthquakes, the data could not show whether the model's chances were worse than the official ones by more than the small margin. | 30 |
| 7 | On [N_seq] moderate earthquakes, the model's chances were worse than the official ones by more than the small margin set in advance. | 22 |
| 7, a negative control supported | The model's chances were worse than the official ones by more than the small margin; a crude forecast that should have failed the same test passed it. | 27 |

Notes:

- In cases 3, 5 and 7 "a crude forecast" stands for either negative control. If both were
  supported, write "two crude forecasts" for "a crude forecast" and recount the words.
- The sentence of case 6 is the same under both inconclusive labels (open question 3).
- If the verdict differs under the cluster-block bootstrap or the worst-case rule (Sections
  5.2 and 5.3), the summary has no room for the clause; the abstract carries it.

## 7. Picking the case from the outputs

1. Read `status` in the `gpt-5.1` row of the test table. "inferior": case 7. "inconclusive"
   or "inconclusive, worse than the official forecast": case 6.
2. Otherwise A is supported. Read `naive_status`, `constant_status` and
   `official_beats_constant` in the two `control` rows of the secondary table.
   - A control's status starts with "supported": case 3 if `official_beats_constant` is
     true, case 5 if it is false.
   - No control is supported and `official_beats_constant` is false: case 4.
   - No control is supported and `official_beats_constant` is true: read `generic_rj_status`
     in the `assay` row. "noninferior": case 2. Otherwise: case 1.
3. Add Sections 5.1 (cases 1 to 5), 5.2, 5.3 and 5.4.
4. Take the summary sentence from Section 6.
5. Check Section 2.4: if one of its situations has occurred, the protocol gives no sentence
   for it, and what is written about it is the author's and is labeled as outside the
   registered rules.

## 8. Placeholders

Registered outputs, as section 6 of the protocol names them:

- **Test table:** `laf confirmatory` (L 619 to L 626), from
  `d2.analyze(score="probability")`; the row of `gpt-5.1-2025-11-13`, with the columns that
  `confirmatory.decide` fills.
- **Secondary table:** `laf.confirmatory.secondary` (L 629 to L 635); the `assay` row (the
  generic-model check, under its earlier name) and the two `control` rows of the same model.
- **Sensitivity table:** `laf.sensitivity` (L 663 to L 678), rows of the same model.
- **Influence table:** `confirmatory.influence` (L 556 to L 557), rows of hypothesis A.
- **Invalid and failure tables:** `confirmatory_invalid_*.csv`,
  `confirmatory_invalid_cells_*.csv` (L 668 to L 669) and `confirmatory_failures_*.csv`
  (L 751).

| Placeholder | What it is | Supplied by |
|---|---|---|
| `[N_seq]` | sequences in the primary analysis | test table, `sequences` |
| `[delta_A]` | mean over sequences of each sequence's mean $dS$, nats per cell | test table, `mean` |
| `[lower_A]`, `[upper_A]` | lower and upper bounds, each one-sided at 0.05 (the 90% interval) | test table, `lower`, `upper` |
| `[p_A]` | one-sided bootstrap *p*-value against the margin | test table, `p` |
| `[label_A]` | the registered label | test table, `status` (decision: `noninferior`) |
| `[p_sup_A]` | *p*-value of the superiority test (cases 1 to 5) | test table, `p_sup` (decision: `superior`) |
| `[delta_G]`, `[lower_G]`, `[upper_G]`, `[label_G]` | generic RJ minus official on A's cells: mean, bounds, label | secondary table, `assay` row: `generic_rj_mean`, `generic_rj_lower`, `generic_rj_upper`, `generic_rj_status` (written "noninferior" there, "non-inferior" in the paper) |
| `[delta_C1]`, `[lower_C1]`, `[upper_C1]`, `[label_C1]` | rule of thumb minus official on A's cells | secondary table, `control` row: `naive_mean`, `naive_lower`, `naive_upper`, `naive_status` |
| `[delta_C2]`, `[lower_C2]`, `[upper_C2]`, `[label_C2]` | constant probability minus official on A's cells | secondary table, `control` row: `constant_mean`, `constant_lower`, `constant_upper`, `constant_status` |
| "shown / not shown to beat the constant" | whether `[lower_C2]` is above 0 | secondary table, `control` row: `official_beats_constant` |
| `[upper_A_025]` | upper bound at one-sided 0.025 | sensitivity table, row `one-sided 0.025`, `upper` |
| "below / not below 0.05 and 0.10" | `[upper_A]` read at the sensitivity margins | sensitivity table, rows `margin 0.05` and `margin 0.1`, `noninferior` |
| `[upper_A_cluster]`, `[N_clusters]` | upper bound and number of clusters under the cluster-block bootstrap | sensitivity table, row `cluster-block bootstrap`, `upper`, `clusters` (verdict: `noninferior`) |
| `[delta_A_worst]`, `[upper_A_worst]` | estimate and upper bound with invalid answers at the worst case | sensitivity table, row `invalid answers at the worst case`, `mean`, `upper` (verdict: `noninferior`); the row repeats the main one when there is nothing to rescore |
| `[mean_without_min]`, `[mean_without_max]`, `[upper_without_min]`, `[upper_without_max]`, `[N_flip]` | range of the mean and of the upper bound with one sequence left out; number of sequences whose removal changes `noninferior` | influence table: `mean_without`, `upper_without`, `noninferior_without` |
| `[N_answer_windows]`, `[N_invalid]`, `[share_invalid]` | forecasts of a window (one answer, one window) on the primary set's cells; those invalid for the primary score; their share | `confirmatory_invalid_cells_*.csv`: sums of `answers` and `invalid` over the model's rows |
| `[share_invalid_event]`, `[share_invalid_no_event]` | invalid rate in cells with and without an M≥5 earthquake | same file, by `m5_event` |
| `[share_invalid_day1]`, `[share_invalid_week1]`, `[share_invalid_later]` | invalid rate by time since the mainshock | same file, by `stratum` |
| `[N_invalid_whole]`, `[share_invalid_whole]` | invalid under the whole-answer rule, in the same unit | same file, `invalid_whole_answer` |
| `[N_transport]` | requests of the primary set with no answer after ten attempts | `confirmatory_failures_*.csv`, rows of the model, the registered prompt and the primary set's sequences |
| `[Table S_failures]`, `[Table S_invalid_cells]`, `[Table S_sensitivity]`, `[Sections 3.x]` | numbers of supplement tables and of Results subsections | the manuscript, once laid out |
| `[date_outcome_snapshot]` | date of the outcome snapshot at *S* + 90 days | `laf outcome-snapshot` (L 483), the snapshot's name |
| `[N_dev]` | deviations: the entries of the first group in Supplement Section S3 | Supplement Section S3, against the prereg v2 part of `docs/deviations.md` (protocol section 12) |
| `[N_cells_unsettled]` | cells of the primary set left out because their window had not settled | `confirmatory_attrition_cells_*.csv`, rows of the model and the retrospective arm with `reason` `window not settled` |

**Placeholders that no registered table holds as a column.** Each needs a count made with
the registered code on the outcome snapshot, and the count is reported as descriptive.

| Placeholder | What it is | Where it can come from |
|---|---|---|
| `[N_cells]`, `[N_issues]` | cells and issue times in the primary analysis | cells: also `confirmatory_attrition_*.csv` (`what` cells, `scored`); rows, and distinct `issue_id`, of the model's cells in `laf.confirmatory` (`confirmatory_cells`), the frame the test table is computed from |
| `[N_seq_dropped]`, `[N_seq_no_official]`, `[N_seq_no_cell]`, `[N_seq_no_answer]`, `[N_cells_dropped]`, `[N_cells_no_answer]` | attrition against the registered 89 sequences and 1,415 cells, by reason (L 351 to L 352) | `confirmatory_attrition_*.csv` (counts by reason) and `confirmatory_attrition_cells_*.csv` (every lost cell and sequence), rows of the model and the retrospective arm; a sequence without a scorable cell, or without a delivered answer in any, is one of which every cell is listed |
| `[N_failed_status]`, `[N_seq_id_changed]` | responses of the primary set that the vendor delivered with the status `failed`; sequences of the primary set whose catalog ID changed | the batch records: rows with `result` `errored` that have a `usage` key; the outcome snapshot's event files whose `id` differs from the ID in the file name (the tables keep the old ID) |
| `[N_cells_event]`, `[N_seq_event]` | cells, and sequences, of the primary analysis with at least one M≥5 earthquake | `m5_event` of the scored samples (`d2.analyze`) joined to the same cells frame |
| `[N_requests]`, `[N_delivered]`, `[N_unsent]` | requests for the primary set with the registered prompt, those answered, those never sent | the batch records. `confirmatory_invalid_*.csv` counts answers per model and prompt over every item the model answered, the sensitivity set included, so it cannot be quoted for the primary set without restricting it |
| `[N_invalid_by_cause]` | invalid answers for the primary score by cause | the scored samples. The `status` counts of `confirmatory_invalid_*.csv` are by the whole answer and per answer, not per window |
| `[y_linear]` | where the axis of Figure 3 changes scale, if it does | the figure |

