# Outcome paragraphs for the registered tests and analyses other than the primary test (A)

<!--
WORKING FILE for docs/manuscript/manuscript.md, Section 3 (Results), and for the figure
captions. It is not part of the manuscript and is removed at submission.

What it holds: for every registered test and analysis other than the primary test (A), the
text for each outcome the frozen protocol (docs/preregistration-v2.md, tag `prereg-v2`) allows,
with a placeholder in place of every quantity. It was written before any confirmatory outcome
was scored. When the registered analysis has run, the author picks the paragraph that matches
the registered output and fills in its figures; no wording is chosen after the results are
known.

Not here, and referred to only as "the outcome of (A)": test A itself, its negative controls
(C1, C2), the generic-model check on A's cells, the reference's own effect
(`official_beats_constant`), and the superiority test that follows a supported (A).
-->

## 0 How to read this file

- **Authority.** The frozen protocol, cited as "prereg" with its section or decision number.
  Section numbers without "prereg" are those of the manuscript. Where the protocol and the
  manuscript's methods differ, the protocol is followed and the difference is listed in
  Section 7; the two points of G8 there follow Supplement Section S3 instead.
- **Placeholders.** Every quantity is a named placeholder in square brackets, for example
  [mean_B] or [on-time share, slot 1 d]. A comma inside a placeholder separates the quantity
  from what it is indexed by: [upper_S3, model] is one value per model. Section 8 lists every
  placeholder with the registered output that supplies it.
- **Numbers.** No number here comes from a confirmatory, development or dry-run result. The
  numbers that do appear are constants of the frozen protocol, each with its protocol line,
  or come from the manuscript's Methods where the text points to a section of it (for
  example the 95% intervals of the trimmed mean and the median, and the tails of the number
  test). The simulated sizes and powers and the dry run's on-time shares, which the protocol
  itself quotes, come from development data and from the dry run, so they are placeholders
  here as well; Section 8 names the protocol line each is copied from (they already stand in
  Sections 2.8 and 2.9 and in Supplement Sections S8 and S9).
- **Choices.** {this | that} marks a choice between wordings that the registered output
  decides. Text in *italics inside parentheses* is an instruction to the author and is
  deleted. {*only if ...:* text} marks a clause kept only under the condition.
- **Parts of each entry.** (a) the Results paragraph; (b) what the abstract or the conclusions
  may carry; (c) what may not be said.
- **Signs.** dS = S(model) − S(official forecast), in nats per cell; negative favors the
  model. A contrast with a baseline is S(model) − S(baseline), with the same sign convention.
- **Rules that bind every entry below**, quoted from the protocol:
  - "No secondary target, secondary set or sensitivity analysis overturns a primary result."
    (prereg 2)
  - "The paper has no pre-written sentence for superiority over the official forecast or for
    a stratum or secondary interval below 0, and makes no headline claim from either in its
    title, abstract or conclusions" (prereg 2)
  - "It does not present an inconclusive A as support." (prereg 2)
  - "B, S1 and S2 get no verdict [...] a label would claim more than the data can carry."
    (prereg 2, decision 39)
  - "Sensitivity analyses, all reported in one table whatever their result; anything not
    listed is exploratory" (prereg 6)
  - "A change made after outcomes are unsealed is exploratory, and the registered analysis is
    still reported." (prereg 12)

## 1 Inventory

Every registered test or analysis other than (A) that produces a label or a reportable
quantity. "Rule" entries have a decision rule in the protocol and are written out in Section
2; the others are estimates, descriptive results or reporting duties and are in Sections 3
and 4.

| No. | Test or analysis | Possible outcomes or labels | Protocol lines that define it | Here |
|---|---|---|---|---|
| 1 | **S3**: each of the four tested models against the rule of thumb, on its own set (A, B, S1 or S2) | per model: *superior* (upper bound below 0 at one-sided 0.05) or *superiority not shown*; no bound from fewer than two sequences | prereg 2, table row S3 ("superiority, alpha 0.05"); "The secondary superiority tests (S3, S4, S5) are at 0.05 each and labelled secondary"; prereg 6, "S3 and S4 use each model's full set (B's two parts, S2's items)" | 2.1 |
| 2 | **S4, generic RJ**: the same four models against generic RJ | per model: *superior* or *superiority not shown* | prereg 2, table row S4 ("superiority over generic RJ (alpha 0.05)"); decision 11 | 2.2 |
| 3 | **S4, ETAS refit**: the same four models against the ETAS refit | no label: estimate and 95% interval | prereg 2, table row S4 ("estimate and 95% CI against ETAS") | 2.2 |
| 4 | **S5**: the two live models against the pipeline's baselines on the on-time strict items | per model and baseline (rule of thumb, generic RJ): *superior* or *superiority not shown*; ETAS refit: estimate and 95% interval | prereg 2, table row S5 ("as S3 and S4"); prereg 6, "S5 contrasts the on-time strict items with each baseline"; prereg 7 (an invalid answer on a strict item scores log 2 itself); decision 6 | 2.3 |
| 5 | **Invalid answers at the worst case** (sensitivity analysis with a registered sentence) | (A)'s verdict the same under both rules, or different: then the result is reported "as depending on how invalid answers are handled" | prereg 7, first safeguard; prereg 6 list; decisions 37 and 43 | 2.4 |
| 6 | **Cluster-block bootstrap** (sensitivity analysis with a registered sentence) | (A)'s verdict the same, or different: then the primary result is reported "as depending on the independence of neighboring sequences" | prereg 6, "dependence between sequences"; decision 47 | 2.5 |
| 7 | **Sensitivity margins 0.05 and 0.10; the bound at one-sided 0.025** | the same estimate and bound read at another margin or level: below it or not; neither changes (A) | prereg 2, "Sensitivity margins, named in advance"; prereg 6, "The level"; decisions 42 and 45 | 2.6 |
| 8 | **B**: `claude-opus-5-5` against the official forecast, both parts joined | no label: estimate, 90% interval, simulated size | prereg 2, table row B and "B, S1 and S2 get no verdict"; prereg 5, "Arms of test B"; prereg 6, "Test B resamples its retrospective and prospective parts separately"; decisions 8, 14, 39 | 3.1 |
| 9 | **B, retrospective part alone** (mainshocks from 1 October 2026 to *L*: the candidate list and the supplementary snapshot) | no label: estimate and 90% interval | prereg 5, "Test B is also reported for each part alone"; decisions 8, 19, 26 | 3.1 |
| 10 | **B, prospective part alone** (mainshocks from *L* to *S*, on-time matched items) | no label: estimate and 90% interval; no interval from fewer than two sequences | prereg 5, "On time" and "Arms of test B"; prereg 6, prospective inputs; decision 22 | 3.1 |
| 11 | **S1**: `claude-opus-4-6` against the official forecast | no label: estimate, 90% interval, simulated size | prereg 2, table row S1; decisions 10, 30, 39 | 3.2 |
| 12 | **S2**: `gpt-6.1-sol` against the official forecast on the prospective on-time matched items | no label: estimate and 90% interval; size not simulated | prereg 2, table row S2; prereg 6, "S2 is gpt-6.1-sol on the same prospective items"; decisions 24, 39 | 3.3 |
| 13 | **Informative-sequence estimand** (sequences where generic RJ gives at least 0.10 to an M≥5 earthquake in the first month window) | estimate and bound; no label (docs/adr/0019, reading 10) | prereg 2, "Informative-sequence secondary estimand"; decisions 5, 38 | 3.4 |
| 14 | **Generic RJ against the official forecast on B's and S1's cells** | no label: estimate and interval | prereg 2, "On B's and S1's cells the same contrast is an estimate with its interval, without a label" | 3.5 |
| 15 | **Beside the mean**: 10% trimmed mean and median of the sequence effects | no label: estimates with bootstrap intervals | prereg 6, "Beside the mean" | 3.6 |
| 16 | **Leave-one-sequence-out influence** on A and B | no label: each sequence's effect, and the mean and bound without it | prereg 6, "Leave-one-sequence-out influence on A and B" | 3.6 |
| 17 | **Hierarchical model** | a robustness estimate, or "fails to converge or cannot be fitted", reported in its row | prereg 6, "The hierarchical model" | 3.6 |
| 18 | **The sensitivity table**: sequence sets, cells, answers, settling, exact-match subset | for the primary model, each row's bound below the margin or not; for the others, estimate and bound | prereg 6, "Sensitivity analyses" and the `laf.sensitivity` paragraph | 3.7 |
| 19 | **Strata by time since the mainshock** (under 1 day, 1 to 7 days, 7 days or more) | no label: estimates | prereg 4, "Strata"; prereg 6; prereg 2, "a stratum is an estimate without a verdict"; decision 40 | 3.8 |
| 20 | **Strata by who the sequences are** (depth under 70 km, 70 km or more; Alaska, the Marianas region, other) | no label: estimates | prereg 6, "results by who the sequences are"; decision 46 | 3.8 |
| 21 | **Release contrast** (before minus after the model's release) | no label: difference with a 90% interval | prereg 6, "contamination"; decision 49 | 3.9 |
| 22 | **Paraphrase check** (prompt `v3B`, the A and B models) | for the primary model, the bound below the margin or not; for `claude-opus-5-5`, estimate and bound | prereg 3, "`v3B` [...] is a preregistered robustness check"; prereg 6 list; decision 33 | 3.10 |
| 23 | **Score variants**: clips of 0.0001 and 0.01; Brier score; count score through nine quantiles and its variants; forecast circles of half and 1.5 times the radius | clips, Brier and count scores: estimate and bound, no verdict; radius: bound below the margin or not for the primary model | prereg 1, "Clips of 0.0001 and 0.01 are sensitivity analyses [...] reported without a verdict"; prereg 6 list and `laf.sensitivity` paragraph | 3.11 |
| 24 | **Calibration of the count forecasts**: number test and PIT | no label: failure share and distance from uniform, per forecaster | prereg 6, "CSEP-style N-test, PIT and information gain per earthquake (ADR 0015)" | 3.12 |
| 25 | **Information gain per earthquake**, floor-binding rates, cells above the 97.5% quantile | no label | prereg 6, same line and "with the floor-binding rate per forecaster and the number of cells above each forecaster's 97.5% quantile" | 3.12 |
| 26 | **Invalid answers**: rates per model and arm; by stratum and by whether an M≥5 earthquake occurred; persistent transport failures; warning rates | no label: rates and lists | prereg 7; prereg 6, "invalid rates by arm, and by stratum [...]" | 3.13 |
| 27 | **Descriptive (D)**: `claude-sonnet-4-6`; retrospective `gpt-6.1-sol`; M≥4 and M≥3 targets; Brier score of P(M≥6); behavioral probes; hindsight effect | "no test" | prereg 2, table row D; prereg 4, "Targets"; prereg 6, "the descriptive table"; decisions 10, 24, 30 | 3.14 |
| 28 | **Attrition of the retrospective sets** | counts | prereg 4, "The counts quoted (89, 23, 7) are expected sizes. [...] that attrition is reported." | 3.15 |
| 29 | **Prospective arm: size and stop** (26 eligible sequences, or *L* + 182 days) | the 26th sequence came first, or the date did | prereg 5, "Stopping rule"; decisions 23, 27 | 4.1 |
| 30 | **Prospective arm: on-time share by slot** | shares | prereg 5, "What the rule selects": "the paper says so and reports the on-time share by slot"; decision 48 | 4.2 |
| 31 | **Prospective arm: on-time against late versions** on covariates that use no outcome | counts and medians | prereg 5, "On-time and late versions are compared on outcome-blind covariates" | 4.3 |
| 32 | **Prospective arm: late, missed and failed items**, items missed for budget, versions never issued | lists with reasons | prereg 5, "Late, missed and failed items are listed with reasons and never backfilled"; "Budget priority" | 4.4, 4.5, 4.6 |
| 33 | **Prospective arm: a live model withdrawn or changed** | none; or accrual stopped at the first mismatched answer | prereg 3, "Model changes"; decision 28 | 4.7 |
| 34 | **Prospective arm: evidence of timeliness and release** | statement | prereg 5, "What the evidence is" and "the release" | 4.8 |

The controls C1 and C2 are defined on test A's cells (prereg 2). The registered secondary
table also holds their rows on B's retrospective and S1's cells, without a label; they go in
the supplement's table without prose.

## 2 Tests with a decision rule

### 2.1 S3: the tested models against the rule of thumb

**Rule.** Superiority at one-sided 0.05, one test per model, each on the model's own set: A's
for `gpt-5.1`, B's two parts for `claude-opus-5-5`, S1's for `claude-opus-4-6`, S2's items for
`gpt-6.1-sol` (prereg 2, table; prereg 6). Superiority is supported when the one-sided 95%
upper bound of the mean of S(model) − S(rule of thumb) is below 0, with the registered
bootstrap over sequences (for `claude-opus-5-5`, the two parts resampled separately). No
correction across models or baselines; all four tests are labeled secondary.

**Frame, used with every outcome.**

> The rule of thumb is the one baseline against which the study had power (Section 2.8). For
> each tested model I compared, as a registered secondary test, the model's score with the
> rule of thumb's on the model's own test cells; superiority is supported when the one-sided
> 95% upper bound of the mean difference is below 0, each test at 0.05, with no correction
> across the four models. The meaning of this contrast is limited whatever it shows. The
> rule of thumb states a probability of zero in almost every cell, so its score is set by
> the clip (Section 2.7): 0.001 nats where no M≥5 earthquake occurred and 6.9 nats where one
> did. A model that states any small probability above the clip loses a little in the many
> empty cells and gains much in the few cells with an earthquake.

(0.001 and 6.9: prereg 1, "its score is the clip: 0.001 nats without an event, 6.9 with one".)

**Lead-in, chosen by the outcome of (A).**

- (A) inconclusive, under either label: "The comparison with the official forecast was
  inconclusive, and this contrast does not turn it into support."
- (A) inferior: "The primary model is worse than the official forecast by more than the
  margin; this contrast asks only whether it is better than the rule of thumb."
- (A) supported, with or without a claim: no lead-in.

**Outcome S3-a: superior (one sentence per model for which it holds).**

(a)

> For [model], on [N_seq_S3, model] sequences, the mean difference from the rule of thumb is
> [mean_S3, model] nats per cell (upper bound [upper_S3, model]; p = [p_S3, model]):
> superiority over the rule of thumb is supported.

(b) No abstract or conclusions sentence (docs/adr/0019, reading 2). The protocol's only line
on where S3 is reported is: "The paper then reports the estimate with its interval, the
contrast S3 (the one analysis with power; its meaning is limited, because the rule of thumb
states a probability of 0 almost everywhere) and the descriptive results." It names the
paper, not the abstract, and the licensing table (prereg 2, "What each outcome licenses")
has no row for S3.

(c) May not say: that the model "has skill", "forecasts aftershocks" or "beats a standard
baseline" on the strength of S3; that S3 offsets or qualifies an inconclusive or inferior
(A); any version of the result without the sentence on the clip; that the result holds
across models "after correction" (none was registered); any ranking of the models by their
S3 differences (each model is tested on its own sequences, Section 4.1).

**Outcome S3-b: superiority not shown (one sentence per model for which it holds).**

(a)

> For [model], on [N_seq_S3, model] sequences, the mean difference from the rule of thumb is
> [mean_S3, model] nats per cell and its upper bound, [upper_S3, model], is not below 0
> (p = [p_S3, model]): superiority over the rule of thumb is not shown. The protocol registers
> no test of the reverse, so this is not a finding that the model is as good as the rule of
> thumb or worse than it.

(b) No abstract or conclusions sentence: the protocol pre-writes none (as above).

(c) May not say: that the model is "no better than", "equivalent to" or "worse than" the rule
of thumb; that the rule of thumb is "competitive". If the mean difference is above 0, it is
reported as a number and not interpreted.

**Outcome S3-c: no bound (possible only for a prospective set, most plausibly
`gpt-6.1-sol`'s).**

(a)

> For [model] the set holds [N_seq_S3, model] {sequence | sequences}, from which no bound can
> be computed; I report {its mean difference, [mean_S3, model] nats per cell, without a test
> | no result}.

(b) None. (c) May not say: anything about superiority in either direction.

**Sentence that joins the four results** (*pick one*):

- all four S3-a: "Superiority over the rule of thumb is supported for all four tested models
  (Table 2)."
- some: "Superiority over the rule of thumb is supported for [N_superior_S3] of the four
  tested models ([models_superior_S3]) and not shown for the {other | others} (Table 2)."
- none: "Superiority over the rule of thumb is shown for none of the four tested models
  (Table 2)."

### 2.2 S4: the tested models against generic RJ and against the ETAS refit

**Rule.** Against generic RJ: superiority at one-sided 0.05, per model, on the same sets as
S3 (prereg 2, table; decision 11). Against the ETAS refit: "estimate and 95% CI", no test
(prereg 2, table).

**Frame.**

> Generic RJ uses nothing about a sequence but its mainshock (Section 2.6). For each tested
> model I tested superiority over it as a secondary test, as over the rule of thumb, each at
> 0.05 without correction. A model can score better than generic RJ by using the sequence's
> catalog or by stating a better general rate for mainshocks of this kind; the test does not
> tell the two apart. Against the ETAS refit the protocol registers an estimate with a 95%
> interval and no test.

**Outcome S4-a: superior over generic RJ (per model).**

(a)

> For [model], on [N_seq_S4, model] sequences, the mean difference from generic RJ is
> [mean_S4_RJ, model] nats per cell (upper bound [upper_S4_RJ, model];
> p = [p_S4_RJ, model]): superiority over generic RJ is supported.

(b) No abstract or conclusions sentence: the protocol pre-writes none, and a secondary
interval below 0 carries no headline claim (docs/adr/0019, reading 2).

(c) May not say: that the model has "skill specific to a sequence" (the scope of the claim
in prereg 2 withholds that phrase even from a supported (A), and no line grants it to S4);
that the model is better than the official forecast because it is better than generic RJ
and the official forecast is close to generic RJ on these sequences (that is the comparison
(A) makes, and S4 cannot overturn or replace it); any ranking of models.

*If the generic-model check on A's cells finds generic RJ non-inferior to the official
forecast and S4-a holds for `gpt-5.1`, both are reported side by side and neither is used to
interpret the other: the protocol has no rule for the pair (Section 6).*

**Outcome S4-b: superiority over generic RJ not shown (per model).**

(a)

> For [model], on [N_seq_S4, model] sequences, the mean difference from generic RJ is
> [mean_S4_RJ, model] nats per cell and its upper bound, [upper_S4_RJ, model], is not below
> 0 (p = [p_S4_RJ, model]): superiority over generic RJ is not shown. No test of the reverse
> was registered.

(b) None. (c) May not say: that the model "does no better than a generic model" as a finding
of S4 (for the primary model that clause belongs to the generic-model check of (A) and is
written there); "equivalent to generic RJ".

**Outcome S4-c: no bound.** As S3-c, with "generic RJ" for "the rule of thumb".

**Joining sentence.** As in 2.1, with [N_superior_S4] and [models_superior_S4].

**ETAS refit (no rule; one sentence per model, with the pattern that applies).**

> Against the ETAS refit, [model]'s mean difference is [mean_S4_ETAS, model] nats per cell
> (95% interval [lower95_S4_ETAS, model] to [upper95_S4_ETAS, model]).

- interval includes 0: "The interval includes 0: no difference from the ETAS refit is
  shown."
- interval below 0: "The interval lies below 0. The protocol registers this contrast as an
  estimate and not as a test, and I make no claim from it."
- interval above 0: "The interval lies above 0, the side on which the ETAS refit scores
  better. The protocol registers this contrast as an estimate and not as a test, and I make
  no claim from it."

(b) No abstract or conclusions sentence: descriptive only. (c) May not say: "beats ETAS",
"matches ETAS", or "ETAS" without "refit" or "reimplementation" (it is not the USGS
product).

### 2.3 S5: the live models against the baselines on the strict items

**Rule.** "as S3 and S4" (prereg 2, table), on the on-time strict items (prereg 6; the
restriction to primary sequences is this file's, Open question 9): for `claude-opus-5-5` and
for `gpt-6.1-sol`, superiority over the rule of thumb and over generic RJ at one-sided 0.05
each, and the difference from the ETAS refit with a 95% interval. A strict item has no
official forecast, so nothing here is a difference from it; an invalid answer scores log 2
itself (prereg 7). The RJ refit is not a fourth baseline in S5 (docs/adr/0019, reading 11):
three baselines, two of them tested.

**Frame.**

> S5 compares the live models with the baselines on windows for which no official forecast
> exists. A strict item's windows open at the next full hour at least 30 minutes after the
> official version was detected, and an item counts only if the record of its answers was
> pushed before those windows opened. The two live models are compared, in secondary tests,
> with the baselines sealed in the same issue: superiority over the rule of thumb and over
> generic RJ, each at 0.05 without correction, and the difference from the ETAS refit with a
> 95% interval. The set is the on-time strict items of the prospective primary sequences:
> [N_items_S5] items from [N_seq_S5] sequences. It is not the set of test B's prospective
> part: [N_issues_matched_late_strict_on_time] issues enter S5 whose matched item was late
> and is absent from test B (Section 3.x), most of them early in a sequence (*confirm from
> Figure 6 before keeping the last clause; delete it otherwise*).

**Outcome S5-a: superior (per model and baseline; baseline is the rule of thumb or generic
RJ).**

(a)

> For [model], on [N_seq_S5, model] sequences and [N_cells_S5, model] cells, the mean
> difference from [baseline] is [mean_S5, model, baseline] nats per cell (upper bound
> [upper_S5, model, baseline]; p = [p_S5, model, baseline]): superiority over [baseline] is
> supported on the strict items.

For the rule of thumb, add: "As in S3, the rule of thumb's score is set by the clip, which
limits what this shows."

(b) No abstract or conclusions sentence: the protocol pre-writes none (Open question 1).

(c) May not say: that the model "forecasts aftershocks prospectively better than" anything
but the named baseline; that S5 says anything about the official forecast (there is none on
these windows); that S5 confirms, replicates or offsets test B or (A); "skill specific to a
sequence".

**Outcome S5-b: superiority not shown (per model and baseline).**

(a)

> For [model], on [N_seq_S5, model] sequences, the mean difference from [baseline] is
> [mean_S5, model, baseline] nats per cell and its upper bound,
> [upper_S5, model, baseline], is not below 0 (p = [p_S5, model, baseline]): superiority
> over [baseline] is not shown on the strict items. No test of the reverse was registered.

(b) None. (c) May not say: "no better than", "equivalent to" or "worse than" the baseline.

**Outcome S5-c: no bound.**

(a)

> For [model] the strict items come from [N_seq_S5, model] {sequence | sequences}, from which
> no bound can be computed; {the mean differences are in Table 2 without a test | no result
> is reported}.

**ETAS refit on the strict items (no rule).** As in 2.2, with [mean_S5, model, ETAS refit],
[lower95_S5_ETAS, model] and [upper95_S5_ETAS, model].

**Sentences that S5 needs when they apply** (each is written out in Section 4):

- a model did not answer every item (4.4, 4.5): "[model] answered [N_items_S5, model] of the
  [N_items_S5] items; the rest were missed for budget or failed (Section 3.x)."
- a model changed during the arm (4.7): "Its S5 result uses the items answered before the
  change."

### 2.4 Invalid answers at the worst case

**Rule.** "the worst-case rule (an invalid answer scored as the clipped probability on the
wrong side, 6.9 nats) is a sensitivity analysis, and if the verdict differs between the two
rules the paper reports the result as depending on how invalid answers are handled" (prereg
7). The verdict is (A)'s; B, S1 and S2 have none. What "the verdict differs" compares is Open
question 4; the text follows the registered sensitivity row (the bound below the margin, or
not).

**Outcome W-0: the primary model has no answer that is invalid for the primary score.**

(a)

> None of `gpt-5.1`'s [N_answer_windows, gpt-5.1, retrospective] forecasts of a window was
> invalid for the primary score, so the rule for invalid answers plays no part in the primary
> result, and the analysis that scores them at the worst case repeats it.

(b) Nothing to add to (A)'s sentence. (c) May not say: that the model "always answers
validly" (the rate under the whole-answer rule is reported beside it, 3.13).

**Outcome W-1: invalid answers, the same verdict under both rules.**

(a)

> [N_invalid, gpt-5.1, retrospective] of `gpt-5.1`'s [N_answer_windows, gpt-5.1,
> retrospective] forecasts of a window ([invalid_rate, gpt-5.1, retrospective]) gave no
> usable probability of an M≥5 earthquake and counted log 2 each. Scored at the worst case
> instead (6.9 nats), the mean dS is [mean_sens, worst case, gpt-5.1] in place of [mean_A]
> and the upper bound [upper_sens, worst case, gpt-5.1] in place of [upper_A]; it stays
> {below | not below} the margin under both rules.

(b) Nothing to add to (A)'s sentence. (c) May not say: that the estimate does not depend on
the rule (only the verdict is the same; both estimates are given).

**Outcome W-2: the verdict differs.**

(a)

> [N_invalid, gpt-5.1, retrospective] of `gpt-5.1`'s [N_answer_windows, gpt-5.1,
> retrospective] forecasts of a window ([invalid_rate, gpt-5.1, retrospective]) gave no
> usable probability of an M≥5 earthquake and counted log 2 each. Scored at the worst case
> instead (6.9 nats), the mean dS is [mean_sens, worst case, gpt-5.1] and the upper bound
> [upper_sens, worst case, gpt-5.1], {not below | below} the margin, where the registered
> rule puts it {below | not below}. As registered, I report the primary result as depending
> on how invalid answers are handled: under the registered rule (A) is [label_A]; under the
> worst-case rule the bound is {not below | below} the margin. [N_invalid_event_cells] of
> the invalid answer-windows lie in cells where an M≥5 earthquake occurred (Table [invalid
> cells table]).

(b) The abstract and the conclusions (docs/adr/0019, reading 6) take one
more sentence: "The result of the primary test depends on how invalid answers are handled."
The protocol's line is "the paper reports the result as depending on how invalid answers are
handled".

(c) May not say: that the worst-case result replaces the registered one ("No [...]
sensitivity analysis overturns a primary result"); that (A) is "robust"; any result with the
invalid answers dropped as the main one ("valid answers only" is a row of the same table).

### 2.5 Cluster-block bootstrap

**Rule.** "It is a sensitivity analysis, so it does not overturn the primary result (section
2); if its verdict differs, the paper reports the primary result as depending on the
independence of neighboring sequences" (prereg 6). Clusters: mainshocks of a model's set
within 100 km and 30 days of each other, and their neighbors' neighbors (prereg 6).

**Outcome K-0: the same verdict.**

(a)

> Resampling clusters of neighboring mainshocks in place of single sequences
> ([N_clusters, gpt-5.1] clusters among the [N_seq_A] sequences) gives an upper bound of
> [upper_sens, cluster, gpt-5.1], against [upper_A] with sequences resampled as independent;
> it is {below
> | not below} the margin in both.

(b) Nothing to add. (c) May not say: that the sequences "are independent" (the analysis
bounds one form of dependence, by distance and time alone).

**Outcome K-1: the verdict differs.**

(a)

> Resampling clusters of neighboring mainshocks in place of single sequences
> ([N_clusters, gpt-5.1] clusters among the [N_seq_A] sequences) gives an upper bound of
> [upper_sens, cluster, gpt-5.1], {not below | below} the margin, where resampling sequences
> as independent puts it {below | not below} ([upper_A]). As registered, I report the
> primary result as depending on the independence of neighboring sequences: (A) is [label_A]
> with sequences resampled as independent, and the bound is {not below | below} the margin
> with clusters resampled.

(b) The abstract and the conclusions (docs/adr/0019, reading 6) take one
more sentence: "The result of the primary test depends on treating neighboring sequences as
independent."

(c) May not say: that the cluster result replaces the registered one; that (A) is "robust".

**Outcome K-2: no two sequences of the set are neighbors** (possible for the small sets; for
the primary set the count of Section 2.8 makes it unlikely).

(a)

> No two mainshocks of [model]'s set lie within 100 km and 30 days of each other, so the
> cluster-block bootstrap repeats the main analysis.

Not for `claude-opus-5-5`: its cluster row resamples test B's two parts together, where the test
resamples them separately, so without neighbors it still is not the main analysis. There write:
"No two mainshocks of test B lie within 100 km and 30 days of each other; the row differs from
the test only in resampling the two parts together."

For `claude-opus-5-5` (test B's two parts, live sensitivity table; in this row the clusters are
resampled over both parts together) and `claude-opus-4-6` the row is an estimate and
a bound without a verdict: "[N_clusters, model] clusters among [N_seq_sens, cluster, model]
sequences; upper bound [upper_sens, cluster, model] against [upper_sens, main, model]".

### 2.6 The sensitivity margins and the bound at one-sided 0.025

**Rule.** "Sensitivity margins, named in advance: 0.05 and 0.10. The same estimate and bound
are read at both and reported beside the primary result. Neither changes it." (prereg 2)
"The bound at one-sided 0.025 is reported beside it [...]; it changes no verdict." (prereg 6)

(a) One sentence for the margins, by where (A)'s upper bound lies, and one for the level.

- [upper_A] below 0.02: "The bound is below the registered margin and so below the two
  sensitivity margins, 0.05 and 0.10."
- [upper_A] from 0.02 to below 0.05: "The bound, [upper_A], is not below the registered
  margin of 0.02. It is below 0.05 and 0.10, the two sensitivity margins named in advance;
  those readings do not change the primary result, which is [label_A]. A margin of 0.05
  would admit a forecaster that uses one constant probability in every cell (Section 4.1)."
- [upper_A] from 0.05 to below 0.10: "The bound, [upper_A], is below neither the registered
  margin of 0.02 nor the sensitivity margin of 0.05; it is below 0.10, which does not change
  the primary result."
- [upper_A] at or above 0.10: "The bound, [upper_A], is below none of the three margins."

(The clause on the constant forecaster is prereg 2, "How the margin was reached": 0.05
"would admit the tenfold under-forecast and the constant above".)

- level: "At the one-sided level of 0.025 usual for non-inferiority the bound is
  [upper_sens, one-sided 0.025, gpt-5.1], {also below the margin | also not below the margin
  | not below the margin, where the bound at 0.05 is}; the registered level is 0.05, and
  this reading changes no verdict."

(b) No abstract or conclusions sentence. (c) May not say: "non-inferior at a margin of 0.05"
or "at 0.10" as a finding or in the abstract; that the 0.025 bound is the result; any margin
other than 0.02, 0.05 and 0.10 (exploratory).

## 3 Analyses without a decision rule

Each of these is an estimate, a descriptive result or a sensitivity analysis. None has a
verdict, this file writes no sentence from any of them for the abstract or the conclusions,
and each is labeled in the protocol's terms: secondary and without a verdict, a sensitivity
analysis, or descriptive and without a test.

### 3.1 Test B: `claude-opus-5-5` against the official forecast, in two parts

**What the protocol fixes.** No verdict; "its estimate with a 90% interval, beside the
simulated size of the same bound" (prereg 2). The retrospective part is the model's clean
M≥5 sequences with a mainshock from 1 October 2026 to *L*, from the candidate list and the
supplementary snapshot; the prospective part is the sequences with a mainshock from *L* to
*S* that were included as primary when first detected, on their on-time matched items; "A
sequence belongs to exactly one part"; "Test B is also reported for each part alone" (prereg
5). The two parts are resampled separately; "a part with fewer than two sequences has no
spread, and then all sequences are resampled together" (prereg 6). "Test B at about 33
sequences cannot rule out a rare-event deficit, and the paper says so." (prereg 6) "Test B's
prospective part will therefore hold few first-day cells, where the official probability is
largest, and the paper says so" (prereg 5).

**Template (labeled: secondary, without a verdict).**

> **Test B.** I compared `claude-opus-5-5` with the official forecast on [N_seq_B]
> sequences. [N_seq_B_retro] are retrospective, with a mainshock between 1 October 2026 and
> *L* ([N_seq_B_retro_cand] from the candidate list and [N_seq_B_retro_supp] from the
> supplementary snapshot of Section 2.2), and [N_seq_B_pro] are prospective, with a mainshock
> between *L* and *S*, scored on the matched items whose answers were sealed on time
> (Section 2.9). The two parts hold [N_cells_B_retro] and [N_cells_B_pro] cells. The mean dS
> is [mean_B] nats per cell, with a 90% interval from [lower_B] to [upper_B]; the two parts
> were resampled separately. On the retrospective part alone the mean is [mean_B_retro]
> ([lower_B_retro] to [upper_B_retro]), and on the prospective part alone [mean_B_pro]
> ([lower_B_pro] to [upper_B_pro]). (*one of the three pattern sentences below*) As
> registered, this comparison has no verdict. The simulated size of its upper bound at a
> nominal 0.05 is [size_B_sim] (Section 2.8; simulated for one sample of 33 sequences, not
> for two parts of [N_seq_B_retro] and [N_seq_B_pro]): a sample this small can hold none of
> the rare sequences in which an M≥5 earthquake follows a low stated probability, and no
> bootstrap recovers an event that the sample missed. Test B therefore cannot rule out a
> deficit that shows only when such an earthquake occurs. [N_seq_B_event] of its
> [N_seq_B] sequences had an M≥5 earthquake in at least one scored window.

**Extra forecasts** (*only if there is any; Supplement Section S3, entry 7*). "[N_extra_B] on-time
live {forecast | forecasts}, issued for a slot that already had a forecast after the catalog
magnitude had been revised, {is | are} not in test B; with {it | them} the mean is [mean_B_extra]
([lower_B_extra] to [upper_B_extra])."

**The three patterns** (*the registered row decides; no other wording; docs/adr/0019,
reading 14*):

- the interval includes 0: "The interval includes 0. With the size of the bound not
  controlled, that is not evidence that the two forecasts are equally good."
- the interval lies above 0: "The interval lies above 0, the side on which the official
  forecast scores better. The protocol gives this no label, and the coverage of the lower
  bound was not simulated."
- the interval lies below 0: "The interval lies below 0. I make no claim from it: the
  protocol has no pre-written sentence for a secondary interval below 0, and at this number
  of sequences the bound's error rate is not controlled."

**Sentences the protocol requires beside it.** (*The first is written for the pattern the
protocol expects, most early versions late; if another pattern of 4.2 holds, its sentence
replaces the second sentence here.*)

> The prospective part holds few early cells. With polling every 10 minutes most first
> versions were detected after their first window had opened (Section 3.x and Figure 6), so
> [N_cells_B_pro_day1] of its [N_cells_B_pro] cells come from the first day after the
> mainshock, where the official probability is largest. The prospective part of test B is
> therefore a comparison mostly on later windows, where the official probability is lower.

> The two parts are not the same experiment at two times. The retrospective items were built
> from a rebuilt catalog and answered in batches after the fact; the prospective ones were
> built from the catalog fetched at detection and answered in real time. A mainshock's
> magnitude is the frozen snapshot's in the first part and the one at first detection in the
> second. Sequences of the supplementary snapshot and of the prospective part were selected
> by the backward-looking half of the exclusion rule only, so a sequence later followed by a
> larger earthquake nearby stays in (Section 4.1).

**The two parts compared** (*optional; the protocol registers no test of their difference*):

- same sign: "The two parts agree in sign."
- different sign: "The two parts differ in sign. I do not interpret the difference: no test
  of it was registered, each part alone is smaller than the whole, and the parts differ in
  more than time."

**Special cases the protocol foresees.**

- *The prospective part has one sequence with an on-time matched cell*: "Only one
  prospective sequence had a matched item sealed on time. One sequence gives no spread, so,
  as registered, all [N_seq_B] sequences were resampled together, and the prospective part
  alone is reported as that sequence's mean dS, [mean_B_pro], without an interval."
- *The prospective part is empty*: "No prospective sequence had a matched item sealed on
  time, so test B is its retrospective part: [N_seq_B_retro] sequences, mean dS
  [mean_B_retro] ([lower_B_retro] to [upper_B_retro])."
- *The retrospective part has fewer than two sequences*: the same sentences with the parts
  exchanged.
- *The model changed during the arm* (4.7): "The prospective part uses the issues answered
  before [date_model_change, claude-opus-5-5]."
- *The realized size is not about 33*: the template already states [N_seq_B] beside the 33
  of the simulation. The protocol has no rule for simulating the size again at the realized
  number (Section 6), so no new size is quoted.

(b) No abstract or conclusions sentence: an estimate without a verdict. The protocol
pre-writes nothing for B, and "makes no headline claim" from "a [...] secondary interval
below 0" (prereg 2). Whether the abstract may state B's estimate and interval neutrally is
not covered (Section 6); the text assumes it does not.

(c) May not say: "supported", "non-inferior", "inferior" or "inconclusive" for B, or any
sentence that reads its bound against the margin of 0.02 as a test would ("within the
margin", "inside the margin"); "the prospective test confirms", "replicates" or "validates"
anything about (A), a different model on different sequences; "prospectively as good as the
official forecast"; that B shows the absence of contamination effects; any comparison of
`claude-opus-5-5` with `gpt-5.1` (Section 4.1, different sequences for different models);
that the prospective part represents the first day of a sequence.

### 3.2 S1: `claude-opus-4-6` against the official forecast

**What the protocol fixes.** Its clean M≥5 sequences (23 expected, prereg 2 and 4; decision
30), "as B": estimate, 90% interval, simulated size, no verdict. The M≥4 and M≥3 targets on
the same sequences are descriptive (3.14).

**Template (labeled: secondary, without a verdict).**

> **S1.** On `claude-opus-4-6`'s [N_seq_S1] clean sequences ([N_cells_S1] cells) the mean dS
> is [mean_S1] nats per cell, with a 90% interval from [lower_S1] to [upper_S1]. (*pattern
> sentence, as in 3.1*) As registered, this comparison has no verdict: at 23 sequences the
> simulated size of the bound at a nominal 0.05 is [size_S1_sim] (Section 2.8), for the same
> reason as in test B. [N_seq_S1_event] of the [N_seq_S1] sequences had an M≥5 earthquake in
> at least one scored window. With the one forward-excluded sequence that falls in this
> model's clean period added back, the mean is
> [mean_sens, forward-excluded, claude-opus-4-6] (upper bound
> [upper_sens, forward-excluded, claude-opus-4-6]).

Patterns: the three of 3.1, word for word. (b) No abstract or conclusions sentence. (c) May
not say: as for B; also no comparison with `claude-opus-5-5` as "older against newer model"
(different sequences), and no statement about a trend across model generations.

### 3.3 S2: `gpt-6.1-sol` against the official forecast, prospective

**What the protocol fixes.** The prospective on-time matched items, the same as B's
prospective part (prereg 6); no verdict; the size "not simulated" (prereg 2 and 6); its
retrospective batch is descriptive (decision 24; 3.14).

**Template (labeled: secondary, without a verdict).**

> **S2.** `gpt-6.1-sol` answered the matched items of the prospective arm beside
> `claude-opus-5-5`. On the [N_seq_S2] sequences with an item sealed on time
> ([N_cells_S2] cells) its mean dS is [mean_S2] nats per cell, with a 90% interval from
> [lower_S2] to [upper_S2]. (*pattern sentence, as in 3.1*) This comparison has no verdict,
> and the size of its bound was not simulated, because this model's development sequences
> held no M≥5 aftershock to simulate from. It shares the limits of test B's prospective
> part: few sequences, few early cells, and [N_seq_S2_event] sequences with an M≥5
> earthquake in a scored window.

**Sentences when they apply.**

- not the same cells as B's prospective part: "It holds {fewer | more} cells than the
  prospective part of test B ([N_cells_S2] against [N_cells_B_pro]), because the two models
  did not answer the same items: [N_missed_budget, gpt-6.1-sol, matched] of `gpt-6.1-sol`'s
  matched items were missed for budget and [N_failed_answers, gpt-6.1-sol] of its answers
  failed, against [N_missed_budget, claude-opus-5-5, matched] and
  [N_failed_answers, claude-opus-5-5] for `claude-opus-5-5` (each vendor had its own
  reserve, Supplement Section S9)."
- fewer than two sequences: "Only [N_seq_S2] {sequence | sequences} had an answered item
  sealed on time, so no interval can be computed; the mean dS is [mean_S2]."
- the model changed (4.7): "The reported model changed on
  [date_model_change, gpt-6.1-sol]; S2 uses the issues answered before that."

(b) No abstract or conclusions sentence. (c) May not say: as for B; nothing that pairs S2
with the model's retrospective, descriptive result as "retrospective against prospective";
no comparison with `claude-opus-5-5` beyond stating both rows (the items are the same, but
no test between the two models was registered).

### 3.4 The informative-sequence estimand

**What the protocol fixes.** "the primary estimand on the sequences where generic RJ's
probability of at least one M>=5 earthquake is at least 0.10 in the month window of the
sequence's first issue that has a month window" (prereg 2); for a prospective sequence the
same probability is read from the sealed baselines record. The selection uses no outcome and
neither contestant. Of test A's 89 sequences 49 are expected to qualify, and "Seven lie
between 0.101 and 0.103, so the set is sensitive to the threshold's value" (prereg 2). The
text names no label for it; the registered table records, for the primary model only,
whether the bound is below the margin (docs/adr/0019, reading 10: an estimate and its
bound).

**Template (labeled: secondary estimand).**

> **Informative sequences.** Most of the primary set's windows are expected to be empty
> whatever the forecaster. On the [N_seq_inf, A] sequences for which generic RJ gave at
> least a 10% chance of an M≥5 earthquake in the first month, a selection that uses no
> outcome and neither forecast under comparison, `gpt-5.1`'s mean dS is [mean_inf, A] nats
> per cell (one-sided 95% upper bound [upper_inf, A]), against [mean_A] ([upper_A]) on all
> [N_seq_A]. On the same kind of subset the estimates are [mean_inf, B] ([lower_inf, B] to
> [upper_inf, B]; [N_seq_inf, B] sequences) for test B, [mean_inf, S1] (upper bound
> [upper_inf, S1]; [N_seq_inf, S1]) for S1 and [mean_inf, S2] ([lower_inf, S2] to
> [upper_inf, S2]; [N_seq_inf, S2]) for S2. The set is sensitive to the threshold (Section
> 2.8), and as a secondary set it cannot overturn the primary result.

**Patterns** (*for the primary model; a comparison of two numbers, not a test*):

- same sign: "The estimate is {further from | closer to} 0 on this subset ([mean_inf, A]
  against [mean_A]); no test of the difference was registered."
- opposite sign: "The estimate has the opposite sign on this subset; with [N_seq_inf, A]
  sequences I do not interpret the change."

(b) No abstract or conclusions sentence: descriptive only. (c) May not say: "non-inferior on
informative sequences" or "inferior on informative sequences" as a label; that this subset
is where "real" forecasting happens and so its result should be preferred to (A)'s; any
other threshold (exploratory).

### 3.5 Generic RJ against the official forecast on B's and S1's cells

**What the protocol fixes.** "On B's and S1's cells the same contrast is an estimate with
its interval, without a label." (prereg 2)

**Template.**

> On test B's cells the generic RJ forecast's own mean difference from the official forecast
> is [mean_RJ, B] nats per cell ([lower_RJ, B] to [upper_RJ, B]), and on S1's cells
> [mean_RJ, S1] ([lower_RJ, S1] to [upper_RJ, S1]); as registered, neither carries a label.
> They show how far the official forecast is from the generic model on the sequences of
> each secondary comparison.

Patterns: "Both intervals include 0." / "The interval on [test]'s cells lies {above | below}
0; at this number of sequences the bound's size is not controlled (Section 2.8)." (b) None.
(c) May not say: "non-inferior" or "the generic-model clause applies" for B or S1 (that
clause belongs to (A)); "the official forecast adds nothing to the generic model".

### 3.6 Beside the mean: trimmed mean, median, influence, hierarchical model

**What the protocol fixes.** "The 10% trimmed mean and the median of the sequence effects,
with bootstrap intervals. Leave-one-sequence-out influence on A and B [...]. The hierarchical
model [...] is a robustness check that estimates an unweighted mean over windows and strata,
not the mean of sequence means. If it fails to converge or cannot be fitted (too few
sequences), that is reported in its row and the analysis goes on." (prereg 6) The template is
written for a test [test]; for (A) it belongs with A's paragraph and Figure 3, and is given
here so that the wording is the same across tests. For B the live table's row `B` carries the
trimmed mean, the median and the hierarchical model on its two parts together, so in those
templates compare with [mean_B]. The influence template covers test B as a whole too.

**Template, trimmed mean and median (labeled: descriptive, beside the mean).**

> The mean gives a rare sequence with a large score difference its full weight. Beside it,
> for [test], the 10% trimmed mean of the sequence effects is [trimmed, test] nats per cell
> (95% interval, Supplement Section S10: [trimmed_lo, test] to [trimmed_hi, test]) and the
> median [median, test] ([median_lo, test] to [median_hi, test]).

- median and trimmed mean on the same side of 0 as the mean: "They agree in sign with the
  mean, [mean, test]."
- the median, the trimmed mean or both on the other side of 0: "The {median lies | trimmed
  mean lies | median and the trimmed mean lie} on the other side of 0 from the mean{*only
  for A and B:* (the influence table shows which sequences move the mean)}. The trimmed mean
  and the median discount the rare sequences with an M≥5 earthquake, which are the ones that
  matter for hazard, so they are not a substitute for the mean."

**Template, influence.**

> Leaving out one sequence at a time, the mean of [test] ranges from [mean_without_min, test]
> to [mean_without_max, test]. The most influential sequence is [seq_max_influence, test]
> (sequence effect [effect_max, test]); without it the mean is [mean_without_top, test] and
> the upper bound [upper_without_top, test].

- for (A), no single sequence changes on which side of the margin the bound lies: "Leaving
  out any one sequence leaves the bound on the same side of the margin."
- for (A), some do: "{Leaving out one sequence moves | Leaving out any one of [N_seq_flip, A]
  sequences moves} the bound to the other side of the margin ([seqs_flip, A]). The
  registered result is the one with every sequence in."
- for B (no verdict): the range and the most influential sequence only, with the part it
  belongs to: "It is a {retrospective | prospective} sequence."

**Template, hierarchical model.**

- fitted and converged: "A hierarchical model with random effects for sequence and issue
  and fixed effects for window and time since the mainshock gives a mean of [hier_mu, test]
  (standard error [hier_se, test]; one-sided 95% upper bound [hier_upper, test]). It
  estimates an unweighted mean over windows and strata, not the mean of sequence means, and
  its normal random effects fit heavy tails poorly; it is a robustness check, and the
  bootstrap result is the registered one."
  - for (A), bound on the same side of the margin as the registered bound: "Its bound lies
    on the same side of the margin as the registered one."
  - for (A), on the other side: "Its bound lies on the other side of the margin from the
    registered one ([upper_A]); the registered result is unchanged."
- not converged: "The hierarchical model did not converge for [test]
  ([hier_warnings, test] warnings); its row reports that, and I give no estimate from it."
- could not be fitted: "The hierarchical model could not be fitted for [test] ([hier_error,
  test]){*only for a small set:* , as the protocol foresaw for small sets}."

(b) No abstract or conclusions sentence: descriptive only. (c) May not say: that the median
or the trimmed mean "shows" the model is better or worse than the official forecast; that a
result holds "after removing outliers" (no sequence is an outlier by any registered rule);
any result with a sequence left out as a finding; the hierarchical model's bound as a
verdict for B, S1 or S2.

### 3.7 The sensitivity table

**What the protocol fixes.** "Sensitivity analyses, all reported in one table whatever their
result; anything not listed is exploratory" (prereg 6). "In every row of these tables a
secondary model keeps its estimate and bound and carries no verdict." (prereg 6) No row
overturns the primary result (prereg 2). Two rows have a sentence of their own (2.4, 2.5),
and the margins and the level are in 2.6.

**The registered rows.** "Short name" is the index used in the placeholders
[N_seq_sens, row, model], [mean_sens, row, model] and [upper_sens, row, model]. "Verdict"
says whether the row records, for the primary model, that the bound is below the margin.

| Registered row | Short name | Models | Verdict for the primary model |
|---|---|---|---|
| `main` | main | the three tested on batches | yes (it is (A)) |
| `margin 0.05`, `margin 0.1` | margin 0.05, margin 0.10 | all three | read at that margin (2.6) |
| `test A on all clean candidates` | all clean | `gpt-5.1` only (175 candidates expected, prereg 4) | yes |
| `unbuffered clean rule` | unbuffered | all three (for `gpt-5.1`, 13 more M≥5 sequences expected, decision 21) | yes |
| `release clean rule` | release-date rule | all three (for `gpt-5.1` a subset of its set, prereg 6) | yes |
| `with the 3 forward-excluded candidates` | forward-excluded | all three (one sequence added for `gpt-5.1` and for `claude-opus-4-6`, none for `claude-opus-5-5`, prereg 6) | yes |
| `non-overlapping subset` | non-overlapping | all three | yes |
| `v3B` | v3B | `gpt-5.1`, `claude-opus-5-5` | yes (3.10) |
| `valid answers only` | valid only | all three | yes |
| `invalid by the whole answer` | whole answer | all three | yes |
| `invalid answers at the worst case` | worst case | all three | yes (2.4) |
| `as-of catalog matches the official count` | exact match | all three | yes |
| `2-day settling rule` | 2-day settling | all three | yes |
| `stratum: under 1 day`, `1 to 7 days`, `7 days or more` | under 1 day, 1 to 7 days, 7 days or more | all three | no (3.8) |
| `one-sided 0.025` | one-sided 0.025 | all three | read at that level (2.6) |
| `cluster-block bootstrap` | cluster | all three | yes (2.5) |
| `stratum: depth under 70 km`, `depth 70 km or more` | shallow, deep | all three | no (3.8) |
| `stratum: Alaska`, `Marianas region`, `other regions` | Alaska, Marianas, other regions | all three | no (3.8) |
| `before minus after the model's release` | (own placeholders, 3.9) | each model with two or more sequences on each side | no |
| `probability clipped at 0.0001`, `at 0.01` | clip 0.0001, clip 0.01 | all three | no (3.11) |
| `Brier score of the probability` | Brier | all three | no (3.11) |
| `count score (nine quantiles)` and its five variants | count, count floor 1e-4, count floor 1e-8, count NB tail, count full, log-QS | all three | no (3.11) |
| `region radius x0.5`, `x1.5` | radius 0.5, radius 1.5 | all three | yes (3.11) |

For `claude-opus-5-5` the row to quote is the one on test B's two parts, in the live
sensitivity table, which also has S2. The margins 0.05 and 0.10 and v3B exist for its
retrospective part only, in the sensitivity table, and are named so: the margins change a
verdict that B does not carry, and the live arm never asks v3B. It has no release contrast (3.9).

**Template (labeled: sensitivity analyses).**

> Table [sensitivity table] lists every registered sensitivity analysis, whatever its result.
> For the primary model, [N_rows_verdict] rows repeat the test of (A) with another set of
> sequences, cells or answers or another rule, and record whether the upper bound is below
> the margin. (*pattern sentence*) Across these rows the mean dS ranges from
> [mean_sens_min] ([row_min]) to [mean_sens_max] ([row_max]), against [mean_A] in the primary
> analysis. The two sensitivity margins and the one-sided 0.025 level are reported with the
> primary test. The remaining rows (other clips and scores, the strata and the release
> contrast) give an estimate and a bound without a verdict. For `claude-opus-5-5` and
> `claude-opus-4-6` every row is an estimate and a bound.

**Patterns.**

- no row differs: "In all of them the bound lies on the same side of the margin as in the
  primary analysis: none of them moves the bound across it."
- some rows differ: "In [N_rows_differ] of them the bound lies on the other side of the
  margin: [rows_differ]. No sensitivity analysis overturns the primary result, which is
  [label_A]; the rows are in Table [sensitivity table]."
- the rows that differ include the worst case or the cluster row: add the sentence of 2.4
  (W-2) or 2.5 (K-1). For any other row no dependence sentence is registered, and none is
  written (Section 6).

**Row sentences, used where a row is discussed in the text.**

- all clean: "On all [N_seq_sens, all clean, gpt-5.1] of the primary model's clean
  candidates, the mainshocks below M5 included, the mean dS is
  [mean_sens, all clean, gpt-5.1] (upper bound [upper_sens, all clean, gpt-5.1])."
- forward-excluded: "With the one sequence added back that the forward-looking half of the
  exclusion rule had removed from the primary set, the mean dS is
  [mean_sens, forward-excluded, gpt-5.1] (upper bound
  [upper_sens, forward-excluded, gpt-5.1]). None of the three excluded events falls in
  `claude-opus-5-5`'s clean period, so its row repeats the main one."
- unbuffered: "Without the three-month buffer the primary set has
  [N_seq_sens, unbuffered, gpt-5.1] sequences, and the mean dS is
  [mean_sens, unbuffered, gpt-5.1] (upper bound [upper_sens, unbuffered, gpt-5.1])."
- release-date rule: "On the [N_seq_sens, release-date rule, gpt-5.1] sequences after the
  primary model's public release the mean dS is [mean_sens, release-date rule, gpt-5.1]
  (upper bound [upper_sens, release-date rule, gpt-5.1]); the size of the bound was not
  simulated at this number of sequences and is above the nominal level at 23 and 33 (Section
  2.8)."
- non-overlapping: "On the subset of windows with less overlap the mean dS is
  [mean_sens, non-overlapping, gpt-5.1] (upper bound
  [upper_sens, non-overlapping, gpt-5.1])."
- exact match: "On the issues where the rebuilt catalog reproduces the official product's
  own count of M≥5 events ([N_seq_sens, exact match, gpt-5.1] sequences) the mean dS is
  [mean_sens, exact match, gpt-5.1] (upper bound [upper_sens, exact match, gpt-5.1])."
- 2-day settling: "Counting a cell once its window had been closed for 2 days instead of 21
  gives [mean_sens, 2-day settling, gpt-5.1] (upper bound
  [upper_sens, 2-day settling, gpt-5.1]) on [N_seq_sens, 2-day settling, gpt-5.1]
  sequences."
- valid only and whole answer: "With invalid answers left out the mean dS is
  [mean_sens, valid only, gpt-5.1] (upper bound [upper_sens, valid only, gpt-5.1]); under
  the rule that held until the development run, by which a defect anywhere in an answer
  makes it invalid (Section 4.1), it is [mean_sens, whole answer, gpt-5.1]
  ([upper_sens, whole answer, gpt-5.1])."

(b) No abstract or conclusions sentence, except the dependence clauses of 2.4 and 2.5 when
they apply. (c) May not say: "robust to all sensitivity analyses" when any verdict row
differs; a sensitivity row as the result ("on the non-overlapping subset the model is
non-inferior"); any analysis outside the table without the word "exploratory".

### 3.8 Strata: time since the mainshock, depth, region

**What the protocol fixes.** "results by stratum, named in advance: under 1 day, 1 to 7
days, 7 days or more after the mainshock" and "results by who the sequences are [...], as
estimates without a verdict: mainshock depth under 70 km and 70 km or more, and region"
(prereg 6); "a stratum is an estimate without a verdict" and no headline claim from "a
stratum [...] interval below 0" (prereg 2). Each row holds the mean and the one-sided 95%
upper bound.

**Template, time since the mainshock (labeled: estimates without a verdict; Figure 4).**

> By time since the mainshock, the primary model's mean dS is
> [mean_sens, under 1 day, gpt-5.1] nats per cell in the first day (upper bound
> [upper_sens, under 1 day, gpt-5.1]; [N_seq_sens, under 1 day, gpt-5.1] sequences),
> [mean_sens, 1 to 7 days, gpt-5.1] ([upper_sens, 1 to 7 days, gpt-5.1];
> [N_seq_sens, 1 to 7 days, gpt-5.1]) from 1 to 7 days and
> [mean_sens, 7 days or more, gpt-5.1] ([upper_sens, 7 days or more, gpt-5.1];
> [N_seq_sens, 7 days or more, gpt-5.1]) later (Figure 4). These are estimates without a
> verdict: the margin was set for all cells together, and no stratum is read against it.
> The first day is where the official probability is largest (Section 2.10).

- in every case: "The first-day estimate is the {highest | middle | lowest} of the
  three{*only if it alone has its sign:* and the only {positive | negative} one}."
- in every case, after it: "No test of a difference between strata was registered, so I do
  not interpret the order."

For `claude-opus-5-5` (test B's two parts) and `claude-opus-4-6` the same sentence with
their placeholders, moved to the supplement if space is short.

**Template, depth and region (labeled: estimates without a verdict).**

> The primary set is narrow: most of its sequences are in Alaska or the Marianas region, and
> about a fifth are at 70 km or deeper (Supplement Section S11). For mainshocks shallower
> than 70 km the mean dS is [mean_sens, shallow, gpt-5.1] (upper bound
> [upper_sens, shallow, gpt-5.1]; [N_seq_sens, shallow, gpt-5.1] sequences) and for deeper
> ones [mean_sens, deep, gpt-5.1] ([upper_sens, deep, gpt-5.1];
> [N_seq_sens, deep, gpt-5.1]). By region it is [mean_sens, Alaska, gpt-5.1]
> ([upper_sens, Alaska, gpt-5.1]; [N_seq_sens, Alaska, gpt-5.1]) in Alaska,
> [mean_sens, Marianas, gpt-5.1] ([upper_sens, Marianas, gpt-5.1];
> [N_seq_sens, Marianas, gpt-5.1]) in the Marianas region and
> [mean_sens, other regions, gpt-5.1] ([upper_sens, other regions, gpt-5.1];
> [N_seq_sens, other regions, gpt-5.1]) elsewhere. As registered, these are estimates
> without a verdict.

- the estimates have the same sign: "The estimates have the same sign in every group."
- the signs differ: "The estimate is positive for {the groups, by name} and negative for {the
  groups, by name}. No test of a difference between groups was registered, so I report this
  without interpretation."

("most ... in Alaska or the Marianas region" and "about a fifth": prereg 6, 36, 35 and 18 of
89, and 20 of 89 at 70 km or deeper; counts that use no outcome, already in Supplement
Section S11.)

(b) No abstract or conclusions sentence: descriptive only; the protocol names strata among
the results from which no headline claim is made. (c) May not say: that the model is
"non-inferior after the first day", "better in the first day", "better in Alaska" or the
like; that a stratum's bound is below the margin, as a result; any subgroup not named in
the protocol (magnitude class, network, magnitude type) without "exploratory".

### 3.9 The release contrast (contamination)

**What the protocol fixes.** "the mean dS on a model's sequences before its release minus
that on the sequences after it, with a 90% interval [...]. Only the earlier group can have
been in material published before the model existed. No recall probe is run on confirmatory
mainshocks" (prereg 6; for `gpt-5.1`, 62 sequences before and 27 after are expected). The
registered row exists for a model with at least two sequences on each side;
`claude-opus-5-5` was released before its clean period begins (prereg 3 and 6), so it has
none.

**Template (labeled: sensitivity analysis, without a verdict).**

> Of the primary model's [N_seq_A] sequences, [N_before, gpt-5.1] have a mainshock before its
> public release and [N_after, gpt-5.1] after it. Only the first group can have been
> described in material published before the model existed. The mean dS on the earlier group
> minus that on the later one is [mean_release, gpt-5.1] nats per cell (90% interval
> [lower_release, gpt-5.1] to [upper_release, gpt-5.1]); a negative value means that the
> model did better against the official forecast on the sequences that predate its release.
> (*pattern sentence*) No recall probe was run on confirmatory mainshocks.

- the interval includes 0: "The interval includes 0: no difference between the two groups
  is shown. That does not exclude contamination; it bounds the difference between the groups
  only to within this interval."
- the interval lies below 0: "The interval lies below 0, the direction that contamination
  would produce and the direction that a non-inferiority test rewards. The contrast cannot
  tell contamination from other differences between the two periods, such as where the
  sequences were and how active they were. I report it beside the primary result and draw no
  conclusion from it; the analysis on the later group alone is in Table
  [sensitivity table]."
- the interval lies above 0: "The interval lies above 0: the opposite of the sign that
  contamination would produce. This is not evidence that the model had seen none of them."

For `claude-opus-4-6`, where the row exists: the same sentences with
[N_before, claude-opus-4-6], [N_after, claude-opus-4-6], [mean_release, claude-opus-4-6],
[lower_release, claude-opus-4-6] and [upper_release, claude-opus-4-6]. Where it does not:
"`claude-opus-4-6` has fewer than two sequences on one side of its release date, so no
contrast is computed for it."

(b) No abstract or conclusions sentence. (c) May not say: "no contamination", "contamination
is ruled out", "contamination was detected"; that the prospective arm confirms the absence
of contamination in the retrospective one (different model).

### 3.10 The paraphrase check (prompt v3B)

**What the protocol fixes.** "`v3B` [...] is a preregistered robustness check (ADR 0015
decision 4), run by the A and B models only" (prereg 3): one row of the sensitivity table,
the same test on the answers to the paraphrased prompt. No test of the difference between
the two prompts is registered (Section 6).

**Template (labeled: sensitivity analysis).**

> The same items were also sent with a paraphrase of the prompt. With it the primary model's
> mean dS is [mean_sens, v3B, gpt-5.1] nats per cell (upper bound
> [upper_sens, v3B, gpt-5.1]), against [mean_A] ([upper_A]) with the registered prompt.
> (*pattern sentence*) For `claude-opus-5-5`, on the retrospective part of test B, it is
> [mean_sens, v3B, claude-opus-5-5] (upper bound [upper_sens, v3B, claude-opus-5-5]) against
> [mean_B_retro]. The paraphrase keeps the structure, the order of the requested numbers and
> the answer schema of the registered prompt, so this checks one rewording, not the wording
> in general (Section 4.1). Invalid answers were [invalid_rate, gpt-5.1, v3B] with the
> paraphrase and [invalid_rate, gpt-5.1, retrospective] with the registered prompt.

- the bound on the same side of the margin: "The bound lies on the same side of the margin
  with both prompts."
- on the other side: "With the paraphrase the bound lies on the other side of the margin.
  The registered result is the one with the registered prompt; that a rewording of this
  kind moves the bound across the margin is reported with it."
- the two estimates differ in sign (either case): "The two estimates differ in sign."

(b) No abstract or conclusions sentence. (c) May not say: "robust to prompt wording" or
"insensitive to the prompt" (one paraphrase, two models); "the result depends on the
prompt" as a registered conclusion (the protocol registers that sentence for two other
analyses only); a significance statement about the difference between prompts.

### 3.11 Other scores, clips and forecast circles

**What the protocol fixes.** Clips of 0.0001 and 0.01 "reported without a verdict because the
margin is set at 0.001" (prereg 1); the Brier score of the probability, "estimate and bound
only: delta is defined for the log score"; the count score through nine quantiles, "estimate
and bound only", with its variants; region radius x0.5 and x1.5, "x1.5 only where the
catalog query covered it" (prereg 6). In the Brier row an invalid answer scores 1 (prereg
7); in the count-score rows it takes the worst score in its cell among the official
forecast and the baselines (prereg 7).

**Template, clips (labeled: sensitivity analyses, without a verdict).**

> The clip decides part of the score (Section 2.7). With probabilities clipped at 0.01 the
> primary model's mean dS is [mean_sens, clip 0.01, gpt-5.1] nats per cell (upper bound
> [upper_sens, clip 0.01, gpt-5.1]), and at 0.0001 it is [mean_sens, clip 0.0001, gpt-5.1]
> ([upper_sens, clip 0.0001, gpt-5.1]), against [mean_A] at the registered 0.001. These
> carry no verdict, because the margin was set for a clip of 0.001. The model's stated
> probability was at or below 0.001 in [share_p_at_clip, gpt-5.1] of its answer-windows.

- the estimate moves in one direction as the clip is lowered: "The estimate {grows |
  shrinks} as the clip is lowered: part of the difference comes from the cells in which a
  probability is at or below the clip."
- the estimate hardly moves: "The estimate changes little with the clip."
- the estimate changes sign: "The estimate changes sign with the clip; these rows carry no
  verdict."

**Template, Brier score and count score (labeled: sensitivity analyses, estimate and bound
only).**

> On the Brier score of the same probability, which has no logarithm and needs no clip, the
> primary model's mean difference from the official forecast is
> [mean_sens, Brier, gpt-5.1] (upper bound [upper_sens, Brier, gpt-5.1]). On the count
> score through nine quantiles, the primary score of an earlier draft of the protocol, it
> is [mean_sens, count, gpt-5.1] nats per cell (upper bound [upper_sens, count, gpt-5.1]);
> its variants (floors of 10⁻⁴ and 10⁻⁸, a negative-binomial tail, full distributions for
> the official and ETAS forecasts, and the log-scale quantile score) are in Table
> [sensitivity table] with the rate at which each floor binds. The margin is defined for the
> logarithmic score of the probability, so none of these is read against it. On most of the
> primary test's cells the count score cannot separate forecasters (Section 2.7).

- every score gives the same sign as the primary score: "Every score gives the same sign as
  the primary one."
- some differ: "The sign differs from the primary score's under [scores_sign_differ]."
- a variant has no scorable cell: "No cell could be scored under [variant]; the table says
  so."

**Template, forecast circles (labeled: sensitivity analyses).**

> Whether an earthquake counts can turn on a small difference in location (Section 4.1).
> With outcomes recounted in circles of half the radius the primary model's mean dS is
> [mean_sens, radius 0.5, gpt-5.1] (upper bound [upper_sens, radius 0.5, gpt-5.1]), and in
> circles of 1.5 times the radius, where the catalog query reached that far
> ([N_seq_sens, radius 1.5, gpt-5.1] sequences), [mean_sens, radius 1.5, gpt-5.1]
> ([upper_sens, radius 1.5, gpt-5.1]). The forecasts are those made for the official
> circle; only the outcome is recounted.

Patterns: as in 3.7 (the bound on the same side of the margin, or not).

(b) No abstract or conclusions sentence. (c) May not say: "non-inferior on the Brier
score" or on the count score (no margin exists for them); that the count score "confirms"
the primary result (it cannot separate forecasters on most cells); a preferred clip other
than the registered one.

### 3.12 Calibration of the count forecasts, and information gain per earthquake

**What the protocol fixes.** "CSEP-style N-test, PIT and information gain per earthquake (ADR
0015)" and, per forecaster, "the floor-binding rate [...] and the number of cells above each
forecaster's 97.5% quantile" (prereg 6). All are computed from the nine count quantiles at
M≥5, on valid answers; the batches' table covers the three models tested on batches
(`claude-opus-5-5` on B's retrospective part), the official forecast and the four baselines. No
test is registered.
They describe the counts, not the stated probability that the primary score reads; no
registered analysis describes the calibration of that probability (Section 6).

**Template (labeled: descriptive diagnostics; Figure 5).** The live forecasts have a table of
their own (Section 7, G6); quote it beside the batches' numbers, never pooled with them: "On the
live forecasts the share that fails the number test was [n_test_fail_live, claude-opus-5-5] for
`claude-opus-5-5` ([N_answers_diag_live, claude-opus-5-5] forecasts), [n_test_fail_live,
gpt-6.1-sol] for `gpt-6.1-sol` ([N_answers_diag_live, gpt-6.1-sol]) and [n_test_fail_live, official]
for the official forecast."

> Figure 5 describes the calibration of the count forecasts at M≥5, for each forecaster's
> nine quantiles rebuilt as in Supplement Section S7. The number test asks, cell by cell,
> whether the observed count falls in either 2.5% tail of the forecast distribution
> (Supplement Section S10): it does in [n_test_fail, gpt-5.1] of the primary model's
> [N_answers_diag, gpt-5.1] forecasts, [n_test_fail, official] of the official forecast's
> and [n_test_fail, generic RJ], [n_test_fail, RJ refit], [n_test_fail, ETAS refit] and
> [n_test_fail, rule of thumb] of the baselines', against a nominal 5%. The observed count
> lay above the forecaster's 97.5% quantile in [above_q975, gpt-5.1] of the primary model's
> forecasts and [above_q975, official] of the official ones. The probability integral
> transform (PIT), the forecast's cumulative probability at the observed count (randomized
> within the step at that count), is uniform for a calibrated forecaster; its largest
> distance from uniform is [pit_ks, gpt-5.1] for the primary model and [pit_ks, official]
> for the official forecast. Cells of one sequence are dependent and [share_zero_counts] of
> the observed counts are zero, so I give these as descriptions without a test. They concern
> the counts: the primary score reads the stated probability, and the two can disagree
> within one answer (Section 4.1).

**Patterns, number test (per forecaster).**

- failure share near 5%: "close to the nominal share."
- above: "above the nominal share: the observed counts fall outside the forecast's central
  95% range more often than a calibrated forecast's would."
- below: "below the nominal share; for counts, which are whole numbers{*only if most counts
  are zero:* and here mostly zero}, the test is conservative."

**Patterns, PIT histogram (per forecaster;** *chosen from the histogram***).**

- mass at both ends: "The histogram is U-shaped, the shape that distributions too narrow
  would give."
- mass in the middle: "The histogram is hump-shaped, the shape that distributions too wide
  would give."
- mass at the high end: "The histogram leans to high values, as when observed counts exceed
  the forecast."
- mass at the low end: "The histogram leans to low values, as when the forecast exceeds the
  observed counts."
- none of these: "The histogram shows no clear departure from uniform."

**Template, information gain per earthquake (labeled: descriptive).**

> The information gain per earthquake over the official forecast, the difference in count
> log score summed over cells and divided by the number of M≥5 earthquakes counted (an
> earthquake that falls in several cells counts once in each), is [ig_per_quake, gpt-5.1]
> nats for the primary model, [ig_per_quake, claude-opus-5-5] for `claude-opus-5-5`,
> [ig_per_quake, claude-opus-4-6] for `claude-opus-4-6`, and [ig_per_quake, generic RJ],
> [ig_per_quake, RJ refit], [ig_per_quake, ETAS refit] and [ig_per_quake, rule of thumb]
> for the baselines, over [N_quakes_diag, forecaster] earthquakes; positive values favor the
> forecaster. The score floor of 10⁻⁶ bound in [floor_binds, 1e-6, gpt-5.1] of the primary
> model's forecasts and [floor_binds, 1e-6, official] of the official ones.

- no M≥5 earthquake in the forecaster's scored cells: "No M≥5 earthquake fell in
  [forecaster]'s scored cells, so no gain per earthquake is defined for it."

(b) No abstract or conclusions sentence: descriptive only. (c) May not say: "calibrated",
"well calibrated" or "miscalibrated" as a tested result; a p-value from the distance to
uniform (the cells are dependent); that these describe the calibration of the probability
scored in (A); "information gain" without "over the official forecast" and "count score".

### 3.13 Invalid answers, failures and warnings

**What the protocol fixes.** "Invalid rates are reported per model and arm (retrospective
batches, prospective answers)"; by stratum and by whether an M≥5 earthquake occurred in the
cell; "Persistent failures are listed and left out"; inconsistent probabilities "are
warnings with reported rates, not invalid" (prereg 7). The table by stratum and event
holds both arms, one `arm` each.

**Template (labeled: reported rates).**

> An answer was invalid for the primary score in a window when it gave no usable probability
> of an M≥5 earthquake there (Section 2.5). That was the case for [N_invalid, model, arm] of
> [N_answer_windows, model, arm] forecasts of a window ([invalid_rate, model, arm]) (*one
> clause per model and arm, or Table [invalid table]*). By the stricter whole-answer rule
> the counts are [N_invalid_whole, model, arm]. For scale, an invalid rate of 3% alone would
> use up the margin (Section 2.5). [N_failures, model] requests of [model] were never
> answered after ten attempts; they are listed in Table [failures table] and left out, which
> removes [N_cells_lost_failures, model] cells from its estimate.

**Patterns.**

- no invalid answer for any model: "No forecast of a window by any model was invalid for
  the primary score{; by the whole-answer rule [N_invalid_whole, model, arm] were}."
- invalid answers, not concentrated: "The invalid answers are spread over the strata, and
  [N_invalid_event_cells] of the invalid answer-windows lie in cells where an M≥5
  earthquake occurred, [share_invalid_event_cells] of them against
  [share_event_cells, model] of all answer-windows (Table [invalid cells table])."
- concentrated in hard cells: "The invalid answers are concentrated where a wrong answer
  costs most: [share_invalid_event_cells] of the invalid answer-windows lie in cells where
  an M≥5 earthquake occurred, against [share_event_cells, model] of all answer-windows, and
  [share_invalid_day1] in the first day. There the fixed penalty of log 2 is milder than a
  valid answer that was badly wrong could have been, so it may flatter the model; the
  worst-case analysis bounds that (Section 3.x)."

**Template, warnings (labeled: reported rates).**

> Two kinds of inconsistency inside an answer were counted and not penalized, because each
> target is scored on its own numbers. The probability at a larger magnitude exceeded the
> one at a smaller magnitude in [warn_rate_prob_order, model] of [model]'s valid answers, and the
> stated probability lay outside the range that the same answer's nine quantiles leave for
> it in [warn_rate_prob_outside_quantiles, model] (*per model and arm, or a table*).

(b) No abstract or conclusions sentence. (c) May not say: that invalid answers "did not
affect the result" unless outcome W-0 or W-1 of 2.4 holds; an invalid answer described as
"excluded" (it is scored; only undelivered answers are left out).

### 3.14 Descriptive results (D): no test

**What the protocol fixes.** "D (descriptive) | Sonnet 4.6; retrospective gpt-6.1-sol; M3
and M4 targets; D1 behavioral probes; hindsight effect (ADR 0016) | as stated | no test"
(prereg 2). The descriptive table gives, for every model with answers on its own clean M≥5
set, the mean dS at M≥4 and at M≥3 for the count quantiles and for the probability, from
valid answers only, and the Brier score of P(M≥6) for the model, the official forecast and
the baselines on the same cells (prereg 6). The M≥3 target counts only where the catalog is
complete at M3 (prereg 4). "models outside the primary and secondary lists (Sonnet 4.6
among them) get no test row" (prereg 6): their row has a mean, a trimmed mean and a median,
and no bound.

**Template, the two descriptive models (labeled: descriptive, no test).**

> Two sets of forecasts are descriptive, as registered. `claude-sonnet-4-6`, on its
> [N_seq_desc, claude-sonnet-4-6] clean sequences, has a mean dS of
> [mean_desc, claude-sonnet-4-6] nats per cell (10% trimmed mean
> [trimmed, claude-sonnet-4-6], median [median, claude-sonnet-4-6]). `gpt-6.1-sol` on its
> [N_seq_desc, gpt-6.1-sol] clean retrospective sequences has [mean_desc, gpt-6.1-sol]
> ([trimmed, gpt-6.1-sol]; [median, gpt-6.1-sol]). No test or bound was registered for
> either.

**Template, M≥4 and M≥3 targets (labeled: descriptive, no test).**

> At lower magnitudes there are more earthquakes to score and no registered test. For the
> probability of at least one M≥4 earthquake, [model]'s mean difference from the official
> forecast is [dP_m4, model] nats per cell, and for the M≥4 count through nine quantiles
> [dS_m4, model] (*per model, or Table [descriptive table]*). The M≥3 target counts only
> where the catalog is complete at M3 for the whole window, which leaves
> [N_seq_m3, model] sequences and [N_cells_m3, model] cells for [model]: [dP_m3, model] and
> [dS_m3, model]. These means use valid answers only, because the penalty for an invalid
> answer was registered at M≥5. No completeness rule was registered at M4, so differences
> there can come from the catalog as well as from the forecasts.

- the M≥4 and M≥3 means have the sign of the M≥5 mean: "The sign is the same as at M≥5."
- they differ: "The sign differs from that at M≥5 for [models_sign_differ]."
- no M≥3 cell for a model: "No cell of [model]'s set meets the completeness rule at M3."

**Template, P(M≥6) (labeled: descriptive, no test).**

> For the probability of an M≥6 earthquake the Brier score is [brier_m6, model, model] for
> [model], [brier_m6, official, model] for the official forecast and [brier_m6, baseline,
> model] for the baselines on the same cells (*per model, or Table [descriptive table]*);
> the model's differs from the official one by [brier_m6_minus_official, model, model].
> [N_m6_events] M≥6 earthquakes fell in the scored windows, so these scores rest on {no
> event | one event | [N_m6_events] events}.

**Template, behavioral probes and hindsight (labeled: descriptive, development data; no
confirmatory outcome).**

> The behavioral probes changed one input of a development item at a time (Supplement
> Section S10) and use no outcome. [D1 result: for each of the four inputs, how far each of
> the three probed models' forecasts moved against how far the RJ model's did, with the
> registered D1 table's figures].

> Running the ETAS and RJ refits and the rule of thumb on today's catalog in place of the
> catalog as it stood changes the forecasts on [share_hindsight_changed] of the cells of the
> confirmatory sequences ([hindsight forecast change: the log ratio of median counts and the
> change in P(M≥6), per forecaster]). The change in score is reported on development data
> only: [hindsight score change, development, per forecaster with its interval].

(*The two probe and hindsight templates are deliberately left as one placeholder each: their
tables exist from development work, their figures are development results, and this file
holds none. Their wording is fixed by Supplement Section S10: what was changed, what moved,
no outcome, no test.*)

(b) No abstract or conclusions sentence: descriptive only. (c) May not say: any label for
`claude-sonnet-4-6` or the retrospective `gpt-6.1-sol` ("non-inferior", "better", "worse");
"`claude-sonnet-4-6` is the negative control" (it was dropped as one, prereg 2); that the
M≥4 or M≥3 results support or contradict (A) ("No secondary target [...] overturns a primary
result"); any pooling of the five models into one result; "hindsight inflates scores by
[...]" for confirmatory data (the score change is development-only).

### 3.15 Attrition of the retrospective sets

**What the protocol fixes.** "The counts quoted (89, 23, 7) are expected sizes. A sequence
with no valid official version or no primary cell drops out, and that attrition is
reported." (prereg 4)

**Template.**

> The sets were fixed before any outcome was scored, and their sizes at the freeze were
> expected sizes: 89 sequences for the primary model, 23 for `claude-opus-4-6` and 7, before
> the supplementary snapshot, for the retrospective part of test B, to which the
> supplementary snapshot added [N_seq_supp_M5] with a mainshock of M≥5. (*pattern sentence*)

- no attrition: "Every one of them had a valid official version and at least one scorable
  cell, so the analyses use all of them."
- some: "[N_seq_dropped, test] of [test]'s sequences dropped out
  ([N_seq_dropped_no_version, test] without a valid official version,
  [N_seq_dropped_no_cell, test] without a cell that had settled, had a published probability
  and had a delivered answer), leaving [N_seq_A], [N_seq_S1] and
  [N_seq_B_retro]. A cell had settled when its window closed at least 21 days before the end of
  its sequence's catalog (Section 2.7). The sequences that dropped out are listed in Table [attrition table]."

(b) None. (c) May not say: "all 89 sequences" (or 23, or 7) where the registered output
holds fewer; any reason for a drop-out that the listing does not give.

## 4 The prospective arm's own reporting

None of this has a verdict, and this file writes no sentence from it for the abstract or the
conclusions beyond the facts of the design (that a prospective arm ran, from when to when,
with how many sequences). Every count is a placeholder: no operational fact of the running
arm is in this file.

### 4.1 Size and stop

**What the protocol fixes.** "sequences stop entering at S = min(L + 182 days, the latest
origin among the first 26 eligible prospective M>=5 sequences in order of first
detection)"; "The 6-month clock does not pause for outages"; "There is no early stopping";
"One outcome snapshot for A and B is taken at S + 90 days" (prereg 5). "A sequence once
included is never removed." (prereg 4)

**Outcome P-a: the 26th eligible sequence came before *L* + 182 days.**

> The prospective arm ran from *L* to *S* = [S], the mainshock time of the latest among the
> first 26 eligible sequences in order of first detection; the limit of *L* + 182 days was
> not reached. [N_seq_pro_eligible] sequences with a mainshock in that period were included
> as primary sequences when first detected{, more than 26 because
> [N_seq_pro_detected_late] with a mainshock before *S* {was | were} detected after the
> 26th}, and [N_seq_pro_secondary] more were followed as secondary sequences (M4.0–4.9).
> Every confirmatory score was computed once, on the outcome snapshot taken at *S* + 90 days
> ([date_outcome_snapshot]).

**Both outcomes: sequences after *S*** (prereg 5: the detector refuses them only once *S* is in
its checkout).

> {No sequence with a mainshock after *S* was admitted. | [N_seq_pro_after_S] {sequence |
> sequences} with a mainshock after *S* {was | were} admitted before the stop was deployed;
> {it was | they were} forecast and released and {enters | enter} no test.}

**Outcome P-b: *L* + 182 days came first (the arm did not reach its registered size).**

> By *L* + 182 days, [N_seq_pro_eligible] eligible M≥5 sequences had been detected, fewer
> than the 26 at which the arm would have stopped earlier. As registered, *S* is then *L* +
> 182 days ([S]); the clock did not pause for outages, and nothing was scored before *S* +
> 90 days ([date_outcome_snapshot]). The prospective part of test B therefore has at most
> [N_seq_pro_eligible] sequences where 26 were planned. Test B as a whole has [N_seq_B],
> supplementary sequences included; the size of its bound was simulated at 33, where it is
> already above the nominal level (Section 2.8), and not again at the realized number. Test
> B stays what it was registered as, an estimate with an interval and no verdict.

(b) The abstract may give the arm's dates and the number of sequences as facts of the
design. No claim follows from the arm's size in either case. (c) May not say, under P-b:
"the prospective arm was underpowered" as if a power had been registered for it (B has no
test); that the arm was "stopped" (it ran to its registered end); any result from an
extension beyond *S*.

**Attrition inside the arm (both outcomes).**

> Of the [N_seq_pro_eligible] eligible sequences, [N_seq_B_pro] contribute at least one
> cell to test B. [N_seq_pro_no_on_time] had no matched item sealed on time,
> [N_seq_pro_no_issue] had no issue at all (Section 3.x), and [N_seq_pro_not_scorable] had
> no cell that could be scored at the outcome snapshot. Inclusion was decided once, at first
> detection: [N_seq_pro_mag_down] {sequence | sequences} whose mainshock was M≥5 when first
> detected and is below M5 in the outcome snapshot {stays | stay} in, and
> [N_seq_pro_mag_up] detected below M5 and later revised to M≥5 {stays | stay} secondary.

- no attrition: "All [N_seq_pro_eligible] eligible sequences contribute at least one cell
  to test B."

### 4.2 The on-time share by slot

**What the protocol fixes.** "a matched item enters test B only if its answer record's hash
reached the GitHub push receipt before the item's first window opened"; "Test B's
prospective part will therefore hold few first-day cells, where the official probability is
largest, and the paper says so and reports the on-time share by slot." (prereg 5) The text
gives (docs/adr/0019, reading 13) the primary sequences, which are the ones test B uses, and
the share over all issued versions beside it.

**Template (Figure 6a).**

> A matched item is on time when the push of its answers' record, as timed by GitHub,
> precedes the opening of its first window. Of the [N_matched, primary] matched items issued
> on primary sequences, [N_matched_on_time, primary] were on time
> ([on-time share, all slots]). By slot of the issue schedule the share was
> [on-time share, slot first] for first versions ([N_on_time, slot first] of
> [N_issued, slot first]), [on-time share, slot 1 d] at one day ([N_on_time, slot 1 d] of
> [N_issued, slot 1 d]), [on-time share, slot 3 d] at three days ([N_on_time, slot 3 d] of
> [N_issued, slot 3 d]), [on-time share, slot 7 d] at seven ([N_on_time, slot 7 d] of
> [N_issued, slot 7 d]), [on-time share, slot 14 d] at fourteen ([N_on_time, slot 14 d] of
> [N_issued, slot 14 d]) and [on-time share, slot 28 d] at twenty-eight
> ([N_on_time, slot 28 d] of [N_issued, slot 28 d]) (Figure 6a). With the secondary
> sequences included it was [on-time share, all slots, all sequences] of
> [N_matched, all sequences] items. In the dry run before the freeze it had been
> [dry-run on-time shares] (Section 2.9). Of the strict items, whose windows open at least
> 30 minutes after detection, [on-time share, strict] were on time.

**Patterns.**

- early versions mostly late: "Most early versions were late: the windows of an early
  official version have usually opened before a detector that polls every 10 minutes sees
  it. The prospective part of test B therefore holds few first-day cells
  ([N_cells_B_pro_day1] of [N_cells_B_pro]), where the official probability is largest, and
  compares the two forecasts mostly on later windows."
- no first-day cell at all: "No matched item issued in the first day after a mainshock was
  on time, so the prospective part of test B holds no first-day cell. It says nothing about
  the first day, where the official probability is largest."
- more early versions on time than in the dry run: "More early versions were on time than in
  the dry run. The prospective part of test B holds [N_cells_B_pro_day1] first-day cells of
  [N_cells_B_pro]."

(c) May not say: that on-time items are a random or representative sample of the scheduled
versions; that late items were "excluded for quality" (they were late against the official
windows, by the detector's design); any on-time share from the running arm before *S* + 90
days as a result.

### 4.3 On-time against late versions

**What the protocol fixes.** "On-time and late versions are compared on outcome-blind
covariates: magnitude, network or region, time since the mainshock, official model type."
(prereg 5)

**Template (labeled: a comparison that uses no outcome).**

> The on-time rule selects, so I compared on-time with late matched items on covariates that
> use no outcome (Table [timeliness table]). The median mainshock magnitude is
> [mag_median, on time] for the [N_matched_on_time, all sequences] on-time items and
> [mag_median, late] for the [N_matched_late, all sequences] late ones; the median time
> since the mainshock is [elapsed_median, on time] and [elapsed_median, late] days; the
> locating networks are [networks, on time] and [networks, late]; and the official model
> type is [official_models, on time] and [official_models, late].

- the two groups differ mainly in time since the mainshock: "The groups differ in time since
  the mainshock, as the rule makes them, and little otherwise."
- they differ in other covariates too: "The groups also differ in [covariates_differ]: the
  on-time items over-represent [what_on_time_over_represents]. The prospective part of test
  B describes those items, not the scheduled versions as a whole."

No test of these differences was registered. (c) May not say: that the selection "did not
bias" test B (the covariates are four, and none is an outcome).

### 4.4 Late, missed and failed items

**What the protocol fixes.** "Late, missed and failed items are listed with reasons and
never backfilled. Missed includes every scheduled version of an included prospective
sequence that was never issued (an outage, a ComCat delay)". "'Failed' means a pipeline or
transport failure: no answer was delivered [...]. A delivered invalid answer, even one
without text, is scored under section 7, never excluded." (prereg 5)

**Template.**

> Every scheduled version is accounted for (Tables [live items table] and [missed table]).
> The schedule picked [N_versions_scheduled] official versions of the included sequences.
> The detector issued forecasts for [N_versions_issued] of them and never issued
> [N_versions_unissued] ([unissued reasons, with counts]). Of the matched items issued,
> [N_matched_late, all sequences] were late. Of the answers due on the issued items,
> [N_failed_answers, claude-opus-5-5] of `claude-opus-5-5`'s and [N_failed_answers, gpt-6.1-sol] of
> `gpt-6.1-sol`'s were never delivered and [N_missed_budget, all] were not requested for
> lack of budget (Section 3.x). No missed version was forecast afterward. {*only if any:*
> [N_versions_late_built] {version | versions} whose first try failed {was | were} built and
> issued later, and {is | are} kept and scored (Supplement Section S3, entry 4).} {*only if any:*
> [N_extra] extra {forecast | forecasts} {is | are} listed and {enters | enter} no test
> (Supplement Section S3, entry 7).} A delivered
> answer that was invalid is not among these: it was scored with the registered penalty ([N_invalid,
> claude-opus-5-5, prospective] and [N_invalid, gpt-6.1-sol, prospective] forecasts of a
> window).

- nothing missed or failed: "The detector issued forecasts for every scheduled version, and
  every requested answer was delivered."
- versions never issued: add "The versions never issued fall in
  [unissued pattern: outage dates or slots]; the detector ran on one machine (Section 4.1)."

(c) May not say: "complete coverage" when any version is unissued; a failed answer
described as invalid, or an invalid one as failed.

### 4.5 Items missed for budget

**What the protocol fixes.** "a fixed live reserve. If the cap binds, the order is Opus 5.5
matched, then Opus 5.5 strict, then gpt-6.1-sol. Misses are listed as 'missed: budget'."
Secondary sequences use only the first half of each provider's monthly reserve (prereg 5,
decision 31). The reserves were doubled before *L* (deviations log, first entry of the
prereg-v2 section; Supplement Section S3); the order and the half-reserve rule stayed.

**Outcome M-0: no answer missed for budget on a primary sequence.**

> No answer on a primary sequence was missed for budget: each vendor's monthly reserve,
> doubled before the arm started (Supplement Section S3), covered every scheduled call on
> these sequences.

**Outcome M-1: some were.**

> [N_missed_budget, gpt-6.1-sol, matched] matched and [N_missed_budget, gpt-6.1-sol, strict]
> strict items of `gpt-6.1-sol` and [N_missed_budget, claude-opus-5-5, strict] strict and
> [N_missed_budget, claude-opus-5-5, matched] matched items of `claude-opus-5-5` on primary
> sequences were not answered because the worst-case cost of the call did not fit what was
> left of the vendor's monthly reserve, although the reserves had been doubled before the
> arm started (Supplement Section S3). Each vendor had its own reserve, and the registered
> order held within a vendor, so `claude-opus-5-5`'s strict item was missed before its
> matched one. The misses fall in [months_budget_bound]. They are listed as missed for
> budget and were not forecast later. They remove [N_cells_lost_budget, S2] cells from S2,
> [N_cells_lost_budget, S5] from S5 and [N_cells_lost_budget, B] from test B.

**Secondary sequences (either outcome).**

> On the secondary sequences, which could use only the first half of a month's reserve,
> [N_missed_budget, secondary] answers were not requested. These sequences enter no
> registered test.

(c) May not say: that the misses are random (no registered comparison shows it); that the
doubled reserve was a change to the analysis (it changed no test; it is a logged deviation
from the cost plan). A comparison of the missed with the issued versions on covariates is
not a registered output (Section 6).

### 4.6 The matched item late, the strict item on time

**What the protocol fixes.** One record of answers per issue and one push receipt (prereg
5); a matched item is on time against its own first window (prereg 5), a strict item
against its own, which opens "at the next full hour at least 30 minutes after detection";
"S5 contrasts the on-time strict items with each baseline" (prereg 6).

**Template.**

> The answers to both items of an issue were sealed in one record with one push time, and
> that time was compared with each item's own first window. A strict item's windows open at
> least 30 minutes after detection; a matched item's are the official version's and had
> {often | sometimes | seldom} opened before the version was detected. In
> [N_issues_both_on_time] issues both items were on time. In
> [N_issues_matched_late_strict_on_time] the matched item was late and the strict item on
> time: those issues enter S5 and neither test B nor S2. In [N_issues_both_late] both were
> late ([both late reasons]), and they enter no test. The answers to late items were still
> sealed and released with the others; like every released issue they are scored on the
> outcome snapshot and listed{*only if any:* , except a strict item without a baselines record,
> which is listed only}, and they enter no registered test.

- no issue with both late: drop the sentence on them.
- S5 and test B therefore differ in what they hold: "S5 therefore holds early issues that
  test B lacks: [N_cells_S5_day1] of its cells are from the first day after a mainshock,
  against [N_cells_B_pro_day1] in test B's prospective part."

(c) May not say: that S5 and test B's prospective part are "the same forecasts scored two
ways" (different windows, different issues, different reference); any estimate or interval
from the late matched items without the word "exploratory".

### 4.7 A live model withdrawn or changed

**What the protocol fixes.** "If a model is withdrawn or changes (shown by `response.model`),
its accrual stops then, and its tests use what accrued (decision 28). Live, the first answer
whose `response.model` is set and differs from the requested ID marks the change: that
model's answers from that issue on (in the order of the answers seals) are excluded from
scoring and listed as 'after a model change'; earlier answers stand. A batch is one point in
time, so there a mismatched answer is invalid." (prereg 3)

**Outcome V-0: no change.**

> Every delivered answer of the prospective arm named the model that was requested
> ([N_answers, claude-opus-5-5, prospective] answers of `claude-opus-5-5` and
> [N_answers, gpt-6.1-sol, prospective] of `gpt-6.1-sol`, which has no dated snapshot). The
> returned name would show a redirect to another model; it cannot show a silent update
> under the same name (Section 4.1).

**Outcome V-1: a live model changed.**

> On [date_model_change, model] an answer requested from [model] named another model,
> [model_reported, model]. As registered, [model]'s accrual stopped with that issue: its
> [N_after_change, model] answers from then on are listed as made after a model change and
> are not scored, its earlier answers stand, and {test B | S2}, S3, S4 and S5 use what had
> accrued for it: [N_seq_before_change, model] sequences. The other live model was not
> affected{, so from that date the two models no longer answer the same items}.

**Outcome V-2: a live model was withdrawn.**

> From [date_withdrawn, model] the vendor no longer served [model]. Calls after that date
> were not answered and are listed as failed; as registered, its accrual stopped then and
> its tests use what had accrued: [N_seq_before_change, model] sequences.

(*The protocol marks a change by a mismatched `response.model`. A withdrawal that shows only
as undelivered calls has no marker of its own in the registered software: those calls are
listed as failed. See Section 6.*)

**The batches (either outcome).**

- none: "In the retrospective batches every answer named the model requested."
- some: "In the retrospective batches [N_model_mismatch, model] answers of [model] named
  another model and were invalid, as registered."

(c) May not say: that the models "did not change" during the study (only a change of the
returned name is visible); any score of the answers made after a change as part of a
registered test.

### 4.8 The evidence of timeliness and the release

**What the protocol fixes.** "The push time is read from GitHub's activity record by this
machine and committed beside the seal; GitHub's own record may lapse. After that the
30-minute claim rests on a file the author archived, bounded from outside only by the
OpenTimestamps proof (hours). No third-party time stamp with finer resolution is taken."
A released file is "checked against the hash published on the branch (a mismatch is never
released)" (prereg 5).

**Template.**

> The evidence that an item was on time is the push time that GitHub recorded, read by the
> machine that ran the detector and committed beside each seal. {GitHub's own record of the
> pushes was still available when this was written | GitHub's own record of the earlier
> pushes had lapsed when this was written, so for them the claim rests on the archived
> receipt}. The OpenTimestamps proofs of the [N_seals] seals bound each record's existence
> from outside to within hours, not to within the 30 minutes that the rule turns on. Each
> of the [N_released] released issues was checked against the hash published when it was
> sealed{; all matched | ; [N_hash_mismatch] did not match and {was | were} not released
> ([hash mismatch reasons])}.

(c) May not say: "independently time-stamped to the minute", "tamper-proof", or that a
third party certifies the on-time status.

## 5 Figure captions

Every caption is written for the registered outputs. A panel that would show something
outside them is marked.

### Figure 4

> **Figure 4.** Score differences from the official forecast by time since the mainshock.
> Each panel is one tested model on its own sequences: `gpt-5.1` ([N_seq_A] sequences),
> `claude-opus-5-5` on the two parts of test B ([N_seq_B]) and
> `claude-opus-4-6` ([N_seq_S1]). Filled symbols: the mean over sequences of each sequence's
> mean dS, in nats per cell, in the three registered strata: under 1 day
> ([N_seq_sens, under 1 day, model] sequences with a cell there), 1 to 7 days
> ([N_seq_sens, 1 to 7 days, model]) and 7 days or more
> ([N_seq_sens, 7 days or more, model]) after the mainshock. Negative values favor the
> model. The bar ends at the one-sided 95% upper bound (bootstrap-*t* over sequences, 10,000
> resamples). Open symbols: the rule of thumb, generic RJ, the RJ refit and the ETAS refit
> on the same cells, each as its own difference from the official forecast. The line at 0
> marks equal scores. The margin of the primary test is not drawn: it was set for all cells
> together, the strata are estimates without a verdict, and no stratum is read against it.
> The official probability is largest in the first day (Section 2.10). Over all strata, the
> registered contrasts of each model with the rule of thumb (S3) and with generic RJ and the
> ETAS refit (S4) are in Table 2.

(*The baselines' values by stratum, the open symbols, are not rows of a registered table. If
they are drawn, add: "The baselines' values by stratum are exploratory." If they are not,
delete the sentence on open symbols. See Section 6.*)

### Figure 5

> **Figure 5.** Calibration of the count forecasts at M≥5; descriptive, without a test. (a)
> Histograms of the probability integral transform (PIT), the forecast's cumulative
> probability at the observed count, randomized within the step at that count because counts
> are whole numbers. A calibrated forecaster gives a flat histogram (dashed line); a U shape
> is what distributions that are too narrow would give, a hump what distributions that are
> too wide would give. The number in each panel is the largest distance of the PIT's
> distribution from uniform: [pit_ks, gpt-5.1] for `gpt-5.1`, [pit_ks, claude-opus-5-5] for
> `claude-opus-5-5`, [pit_ks, claude-opus-4-6] for `claude-opus-4-6`, [pit_ks, official] for
> the official forecast, and [pit_ks, generic RJ], [pit_ks, RJ refit], [pit_ks, ETAS refit]
> and [pit_ks, rule of thumb] for the baselines. (b) Number test: the share of forecasts
> whose observed count falls in either 2.5% tail of the forecast distribution
> ([n_test_fail, forecaster] for each forecaster, in the same order); dashed line, the
> nominal 5%. Each model's forecasts are its valid answers on its own test set
> ([N_answers_diag, forecaster] forecasts; three answers per item; for `claude-opus-5-5`,
> the retrospective part of test B), and the official forecast and the baselines are shown
> on the cells of all three sets. Every distribution is rebuilt from nine quantiles as in
> Supplement Section S7. Cells of one sequence are dependent, so no test is attached. The
> figure describes the counts; the primary score reads the probability stated in the same
> answer, which can disagree with them (Section 4.1).

### Figure 6

> **Figure 6.** The prospective arm, from *L* to *S* ([S]). (a) Timeliness. For each slot of
> the issue schedule (first version; 1, 3, 7, 14 and 28 days after the mainshock), the
> number of matched items issued on primary sequences ([N_issued, slot]) and the share
> sealed on time ([on-time share, slot]); an item is on time when the push of its answers'
> record, as timed by GitHub, precedes the opening of its first window. Hatched: scheduled
> versions that were never issued ([N_versions_unissued, slot]). Only on-time matched items
> enter test B and S2. (b) Results, in nats per cell; negative favors the model. Left:
> mean dS against the official forecast with its 90% interval for test B
> ([N_seq_B] sequences), for its retrospective ([N_seq_B_retro]) and prospective
> ([N_seq_B_pro]) parts alone, and for S2 ([N_seq_S2]). These are estimates without a
> verdict: the size of the bound is not controlled at these numbers of sequences (Section
> 2.8), and the margin of the primary test is not drawn. Right: S5, the mean difference of
> each live model from the rule of thumb, generic RJ and the ETAS refit on the on-time
> strict items ([N_seq_S5, claude-opus-5-5] and [N_seq_S5, gpt-6.1-sol] sequences), which
> have no official forecast; bars end at the one-sided 95% upper bound for the rule of
> thumb and generic RJ and span the 95% interval for the ETAS refit. All results in this
> figure are secondary.

(*If a part of test B or S2 has fewer than two sequences, its symbol is drawn without a bar
and the caption adds: "No interval can be computed from one sequence." If a model changed
during the arm, add: "[model]'s results use the issues before [date_model_change, model]."*)

## 6 Not covered by the protocol

The protocol has no rule for the following. No claim is written for any of them; where one
arises, the registered numbers are reported and the text says that the protocol is silent.

1. **A secondary estimate in the abstract.** Whether the abstract or the conclusions may
   state the estimate and interval of B, S1 or S2 neutrally, without a claim. The protocol
   forbids a headline claim from a secondary interval below 0 and pre-writes nothing else.
   This file assumes no such sentence.
2. **A model worse than a baseline.** S3, S4 and S5 test superiority only. There is no test,
   label or sentence for a model whose difference from the rule of thumb or from generic RJ
   lies above 0.
3. **The pair "generic RJ non-inferior to the official forecast" and "the model superior to
   generic RJ".** The generic-model check and S4 are each defined; how to read the two
   together is not.
4. **A difference between test B's two parts.** Each part is reported alone; no test or
   interval of their difference is registered.
5. **The simulated size at the realized sample.** Sizes were simulated at 33 sequences as
   one sample (B) and at 23 (S1). No rule says to simulate again at the realized numbers,
   for two parts, or for either part alone, and none for S2.
6. **A prospective arm smaller than 26 sequences.** *S* is defined for that case (*L* + 182
   days). No minimum size is set and nothing changes in how B, S2 or S5 is reported.
7. **A sensitivity row, other than the worst-case and cluster rows, whose bound lies on the
   other side of the margin** (the paraphrase, the clean rules, the subsets, the settling
   rule, the radius, valid answers only, the whole-answer rule). The protocol registers a
   "depending on" sentence for two rows only; for the others it says only that no row
   overturns the primary result.
8. **A difference between the prompts v3A and v3B.** The paraphrase is one row of the
   sensitivity table; no paired test or interval of the difference is registered.
9. **Calibration of the stated M≥5 probability.** The registered diagnostics (number test,
   PIT) concern the count quantiles. A reliability diagram of the probability that the
   primary score reads is not a registered analysis and would be exploratory.
10. **Baselines by stratum.** The registered strata rows are each tested model's dS. The
    baselines' scores by time since the mainshock (the open symbols of Figure 4) are not
    rows of a registered table and are exploratory if shown.
11. **The prospective secondary sequences (M4.0–4.9).** Their inclusion, their forecasts
    and their budget rule are registered; no analysis is named for them, and test B stays
    on M≥5. Any score of them is exploratory.
12. **Late matched items.** They are scored and listed with every released issue (prereg 6)
    and never enter test B or S2; no estimate from them is registered.
13. **Versions missed for budget, or never issued, compared with issued ones.** The
    registered comparison on covariates is on-time against late items only.
14. **A registered sensitivity batch that was never generated** (for the primary model,
    the paraphrase, the sensitivity set or the unbuffered extras, if not sent before the
    model's withdrawal). The protocol sets the deadline for test A's forecasts and does not
    say what the table reports for a missing batch; it would be a logged deviation.
15. **A withdrawal that shows only as undelivered calls.** The registered marker of a model
    change is a mismatched `response.model`. Calls to a model that is no longer served are
    listed as failed; nothing marks the date as a withdrawal.
16. **Any test between two models** (for example `claude-opus-5-5` against `gpt-6.1-sol`
    on the same prospective items). None is registered.
17. **How many sequences of the supplementary snapshot or of the prospective part were later
    followed by a larger earthquake nearby.** Decision 19 requires the limitation to be
    noted; no count is registered.
18. **How an invalid answer is scored in S3 and S4.** The protocol fixes its dS against the
    official forecast and its score on strict items, not its difference from a baseline. The
    frozen code gives it the official forecast's score plus log 2 (Supplement Section S5).

## 7 Open questions for the author

All are settled as this file follows them (docs/adr/0019, fixed before the analysis). Each
quotes the wording, gives the readings and says which one this file is written for: the one
that claims less, except in question 8 (the text follows reading 2) and questions 4 to 6, 9
and 10 (the text follows the registered output or the narrower set).

1. **Does the ban on headline claims cover S3, S4 and S5?** Wording: "The paper has no
   pre-written sentence for superiority over the official forecast or for a stratum or
   secondary interval below 0, and makes no headline claim from either in its title,
   abstract or conclusions" and "The paper then reports the estimate with its interval, the
   contrast S3 (the one analysis with power; its meaning is limited [...]) and the
   descriptive results." Reading 1 (written for): a supported superiority test in S3, S4 or
   S5 is a secondary interval below 0, so nothing from it appears in the title, abstract or
   conclusions. Reading 2: "secondary interval" means an interval against the official
   forecast (B, S1, S2, the strata), and the second line lets the abstract report S3 when
   (A) is inconclusive. No abstract sentence is offered: the protocol fixes what the
   abstract says when (A) is inconclusive (prereg 2, table) and adds nothing from S3, so
   reading 2 would need the author's decision and a deviations entry.
2. **Does the informative-sequence estimand carry a label for the primary model?** Wording:
   "Informative-sequence secondary estimand [...]: the primary estimand on the sequences
   where [...]" (prereg 2), with no decision rule named; the registered secondary table
   records for the primary model whether the bound is below the margin (its `noninferior`
   column). Reading 1 (written for): an estimate with its bound, no label. Reading 2: the
   bound is read against the margin as in (A), without the labels of section 2. Settled as
   reading 1 (docs/adr/0019).
3. **Where must the "depending on" sentence appear?** Wording: "the paper reports the
   result as depending on how invalid answers are handled" (prereg 7) and "the paper
   reports the primary result as depending on the independence of neighboring sequences"
   (prereg 6). Reading 1 (written for): wherever the primary result is stated, the
   abstract and the conclusions included. Reading 2: in the Results, beside the sensitivity
   analysis. The abstract is limited to 200 words, which makes the choice matter.
4. **What does "if the verdict differs" compare?** Wording as in question 3. The registered
   sensitivity rows record whether the upper bound is below the margin; they hold no lower
   bound. Reading 1 (written for, because the registered table decides it without a new
   computation): the verdict differs when the bound is below the margin under one rule and
   not under the other. Reading 2: it differs when the label of section 2 differs
   (supported, supported and worse inside the margin, inferior, inconclusive, inconclusive
   and worse), which needs a lower bound for the sensitivity row that the registered table
   does not hold. "The registered decision for A is its `noninferior` column at 0.05"
   (prereg 6) favors reading 1; "no verdict [...] so a label would claim more" (prereg 2)
   favors reading 2. Settled as reading 1 (docs/adr/0019). Reading 2 flags more cases;
   computing it would be an addition to the registered output and should be said to be one.
5. **Is the RJ refit a baseline of S5?** Wording: "against the pipeline's baselines on
   strict prospective items | [...] | as S3 and S4" (prereg 2) and "S5 contrasts the
   on-time strict items with each baseline" (prereg 6); four baselines are sealed per issue
   (prereg 5). Reading 1 (written for): the three contrasts of S3 and S4, two tested and
   the ETAS refit as an interval, which is what the registered software computes. Reading
   2: the RJ refit as a fourth. The RJ refit often equals generic RJ (Section 2.6).
6. **Which strict items does S5 use?** Wording: "prospective strict items" (prereg 2, table)
   and "the on-time strict items" (prereg 6). Reading 1 (written for): on-time strict items
   only. Reading 2: every strict item. Settled as reading 1 by the words of prereg 6.
7. **Over which versions is "the on-time share by slot" taken?** Wording: "the paper says so
   and reports the on-time share by slot" (prereg 5); the dry run's shares quoted in the
   same paragraph cover every issued version, secondary sequences included. Reading 1
   (written for): the matched items of primary sequences, which are the ones test B can
   use, with the share over all sequences beside it. Reading 2: all issued versions only.
8. **May the text say on which side of 0 a secondary interval lies?** Wording: "B, S1 and S2
   get no verdict [...] each is reported as its estimate with a 90% interval" and "no
   pre-written sentence for [...] a stratum or secondary interval below 0". Reading 1, the
   strictest: numbers only; any sentence on the interval's side is a label by another name.
   Reading 2: the side may be stated in the Results, without a label and with the caveat on
   the bound's size, since the protocol itself foresees a secondary interval below 0 and
   bars only a headline claim. The pattern sentences of 3.1 to 3.3 follow reading 2. Settled
   as reading 2 (docs/adr/0019).
9. **Does S5 hold strict items of the secondary (M4.0–4.9) sequences?** Wording: "prospective
   strict items" (prereg 2, table) and "the on-time strict items" (prereg 6), with no
   restriction, while test B is restricted to sequences "included as primary". Reading 1
   (written for): primary sequences only. Reading 2: all sequences. The registered software
   follows reading 1 (`confirmatory.py`, "the strict items of the same sequences" as test B).
10. **Does the worst-case sentence reach S3, S4 and S5?** "if the verdict differs between
    the two rules" (prereg 7) names no test. Reading 1 (written for): (A) only, since "the
    result" in prereg 7 follows the primary score's rule. Reading 2: also the superiority
    results of S3, S4 and S5, which have a decision at 0.05 (prereg 2).
11. **What makes a strict item on time?** The protocol defines it for a matched item; the
   manuscript (Section 2.9) applies the same rule to the strict item's own first window.

**Gaps between what the protocol lists and what the registered outputs hold.** None changes
a decision rule; each decides which placeholder can be filled without a new computation.

G1 to G4 were open when this file was written and have been closed since, before any
confirmatory outcome was opened, by code that Supplement Section S3 lists (entries 10, 12 and
13).

- G1 (closed). For `claude-opus-5-5` the live table's row `B` holds the trimmed mean, the median
  and the hierarchical model on test B's two parts, and the live sensitivity table the
  sensitivity and scoring rows on the two parts and for S2. The main, sensitivity and scoring
  tables still hold its retrospective part alone. The diagnostics are G6.
- G2 (closed). The invalid cells table has the prospective answers of B and S2 as an arm of its
  own.
- G3 (closed). The slot table gives the on-time share by slot, for the primary sequences and for
  all.
- G4 (closed). The invalid table has the two warning rates, over valid answers only.
- G5. S3, S4 and S5 superiority rows hold the mean, the one-sided upper bound and a p-value,
  and no lower bound, so they have no two-sided interval.
- G6 (closed for the prospective answers by Supplement Section S3, entry 14). The diagnostics
  table covers the three models tested on batches, the official forecast and the baselines; the
  live diagnostics table (`confirmatory_diagnostics_live_*`; `sensitivity.live_diagnostics`) covers
  `claude-opus-5-5` and `gpt-6.1-sol` on the prospective cells of test B and S2, with the official
  forecast and the baselines on the cells of either. There are none for `claude-sonnet-4-6` or for
  the retrospective `gpt-6.1-sol`.
- G7. Several counts in the templates are descriptive and have no named output: the
  sequences with an M≥5 earthquake in a scored window, the first-day cells of a prospective
  set, the share of stated probabilities at or below the clip, the number of M≥6
  earthquakes, and the cells lost to budget (the attrition tables say only that no answer was
  delivered).
  Section 8 marks each "no named output" with the table it can be counted from.
- G8. The manuscript's methods (Sections 2.7 to 2.10) differ from the protocol's text on an
  analysis written here in two places that I know of, both in Supplement Section S3, entry 4.
  Section 2.7 counts the 21 days of settling back from the end of the sequence's catalog, as the
  code does, where Section 4 of the protocol counts them from the outcome snapshot. Section 2.9
  keeps a version whose first try failed and that was issued late, where the protocol says
  "never backfilled".

## 8 Placeholders

"Table" names are the registered outputs of prereg 6 as `laf confirmatory` writes them:
the main table (`confirmatory_<snapshot>.csv`; `confirmatory.report` and
`confirmatory.hierarchical`), the secondary table (`confirmatory_secondary_*`;
`confirmatory.secondary`), the live table (`confirmatory_live_*`;
`confirmatory.live_report`), the sensitivity table (`confirmatory_sensitivity_*`;
`laf.sensitivity`), the scoring table (`confirmatory_scoring_*`;
`sensitivity.scoring_variants`), the diagnostics table (`confirmatory_diagnostics_<snapshot>.csv`;
`sensitivity.diagnostics`; for the live forecasts `confirmatory_diagnostics_live_*`), the influence table (`confirmatory_influence_*`;
`confirmatory.influence`), the invalid tables (`confirmatory_invalid_*` and
`confirmatory_invalid_cells_*`), the failures table (`confirmatory_failures_*`), the
timeliness table (`confirmatory_timeliness_*`; `live_scores.timeliness`), the live sensitivity
table (`confirmatory_sensitivity_live_*`; `sensitivity.prospective`), the slot table
(`live_on_time_by_slot_*`; `live_scores.on_time_by_slot`), the attrition tables
(`confirmatory_attrition_*` and `confirmatory_attrition_cells_*`; `laf.attrition`), the descriptive
table (`confirmatory_descriptive_*`; `laf.descriptive`), the live items listing
(`live_items_*`; `live_scores.live_items`) and the missed listing (`live_missed_*`;
`live_scores.unissued`). "No named output" means that prereg 6 names no table for the
quantity; the entry says what it can be counted from.

### 8.1 Shared with the primary test's file

| Placeholder | What it is | Supplied by |
|---|---|---|
| [N_seq_A], [mean_A], [upper_A] | sequences, mean dS and one-sided 95% upper bound of (A) | main table, row `gpt-5.1-2025-11-13` |
| [label_A] | (A)'s registered label | main table, `status` |

### 8.2 Generic indices

| Placeholder | What it is | Supplied by |
|---|---|---|
| [model], [baseline], [forecaster], [test], [group], [variant], [slot] | the index of a sentence that is repeated: a model, a baseline (the rule of thumb, generic RJ, the ETAS refit), a forecaster (a model, the official forecast or a baseline), a test (A, B, S1, S2), a stratum group, a scoring variant, a slot of the issue schedule | chosen by the author |
| [sensitivity table], [invalid table], [invalid cells table], [failures table], [descriptive table], [attrition table], [timeliness table], [slot table], [live items table], [missed table] | numbers of the supplement's tables | assigned when the supplement is assembled |
| "Section 3.x" | a cross-reference inside the Results | assigned when Section 3 is assembled |

### 8.3 Secondary tests with a rule (Section 2)

| Placeholder | What it is | Supplied by |
|---|---|---|
| [N_seq_S3, model], [mean_S3, model], [upper_S3, model], [p_S3, model] | S3 per model: sequences, mean of S(model) − S(rule of thumb), one-sided 95% upper bound, p-value of superiority | `gpt-5.1` and `claude-opus-4-6`: secondary table, rows `S3` (`sequences`, `mean`, `upper`, `p_sup`, `superior`); `claude-opus-5-5` and `gpt-6.1-sol`: live table, rows `S3` with `set` B and S2 |
| [N_superior_S3], [models_superior_S3] | how many and which of the four models have `superior` true in S3 | the same rows |
| [N_seq_S4, model], [mean_S4_RJ, model], [upper_S4_RJ, model], [p_S4_RJ, model] | S4 against generic RJ, as S3 | the same tables, rows `S4` with `reference` `generic_rj` |
| [N_superior_S4], [models_superior_S4] | as for S3 | the same rows |
| [mean_S4_ETAS, model], [lower95_S4_ETAS, model], [upper95_S4_ETAS, model] | S4 against the ETAS refit: mean and 95% interval | the same tables, rows `S4` with `reference` `etas` (`lower95`, `upper95`) |
| [N_seq_S5], [N_items_S5], [N_items_S5, model] | sequences and on-time strict items in S5, in all and answered by a model | sequences: live table, rows `S5`; items: live items listing (released strict items with `on_time`, of the primary sequences, whose `reason` names neither an extra forecast nor a missing baselines record), no named count |
| [N_seq_S5, model], [N_cells_S5, model] | S5 per model: sequences and cells | live table, rows `S5` (`sequences`); cells: no named output, counted from the on-time strict rows of `live_scores.live_samples` |
| [mean_S5, model, baseline], [upper_S5, model, baseline], [p_S5, model, baseline] | S5 per model and baseline (rule of thumb, generic RJ): mean difference, upper bound, p-value | live table, rows `S5` with `reference` `naive` or `generic_rj` |
| [mean_S5, model, ETAS refit], [lower95_S5_ETAS, model], [upper95_S5_ETAS, model] | S5 against the ETAS refit: mean and 95% interval | live table, rows `S5` with `reference` `etas` |
| [N_cells_S5_day1] | S5's cells from the first day after a mainshock | no named output; the on-time strict rows of `live_scores.live_samples` (`elapsed_days` under 1) |

### 8.4 Estimates without a verdict (Sections 3.1 to 3.6)

| Placeholder | What it is | Supplied by |
|---|---|---|
| [N_seq_B], [mean_B], [lower_B], [upper_B] | test B joined: sequences, mean dS, the two ends of its 90% interval | live table, row `B` (`sequences`, `mean`, `lower`, `upper`) |
| [N_seq_B_retro], [mean_B_retro], [lower_B_retro], [upper_B_retro] | the retrospective part alone | live table, row `B retrospective part` |
| [N_extra], [N_extra_B] | live forecasts left out as extra, in all; those of them that would enter test B (on-time matched items of its prospective sequences) | live items listing: distinct `issue` whose `reason` starts with "extra"; the second, of these the on-time matched items of primary sequences with a mainshock from *L* to *S* |
| [mean_B_extra], [lower_B_extra], [upper_B_extra] | test B with the extra forecasts | live table, row `B with extra forecasts` (there only if any) |
| [N_seq_B_pro], [mean_B_pro], [lower_B_pro], [upper_B_pro] | the prospective part alone | live table, row `B prospective part` |
| [N_seq_B_retro_cand], [N_seq_B_retro_supp] | retrospective sequences from the candidate list and from the supplementary snapshot | no named output; the sequences of the row above, split by the snapshot they come from |
| [N_cells_B_retro], [N_cells_B_pro], [N_cells_B_pro_day1] | cells in each part, and prospective cells from the first day | prospective: attrition table (`what` cells, `scored`); the retrospective part and the first day: no named output, the cells of `confirmatory.b_parts` (`part`, `stratum`) |
| [N_seq_B_event], [N_seq_S1_event], [N_seq_S2_event] | sequences of the test with an M≥5 earthquake in at least one scored window | no named output; the `m5_event` column of the per-sample tables (`d2.analyze`, `live_scores.live_samples`) |
| [size_B_sim] | simulated size of the bound at a nominal 0.05 and 33 sequences | not a result of this analysis: prereg 6, "Simulated size", the line "At N = 33"; as in Section 2.8 |
| [size_S1_sim] | the same at 23 sequences | prereg 6, same paragraph, the line "S1 (Opus 4.6-like effects, N = 23)"; as in Section 2.8 |
| [N_seq_S1], [N_cells_S1], [mean_S1], [lower_S1], [upper_S1] | S1: sequences, cells, mean dS, 90% interval | main table, row `claude-opus-4-6` (`sequences`, `mean`, `lower`, `upper`); cells: attrition table (`what` cells, `scored`) |
| [N_seq_S2], [N_cells_S2], [mean_S2], [lower_S2], [upper_S2] | S2: the same | live table, row `S2`; cells: attrition table (`what` cells, `scored`) |
| [N_seq_inf, test], [mean_inf, test], [upper_inf, test], [lower_inf, test] | informative-sequence estimand per test: sequences, mean dS, bounds (a lower bound exists for B and S2 only) | A and S1: secondary table, rows `informative`; B and S2: live table, rows `informative` |
| [mean_RJ, test], [lower_RJ, test], [upper_RJ, test] | generic RJ minus the official forecast on B's and S1's cells | B: live table, row `assay` for `claude-opus-5-5`; S1: secondary table, row `assay` for `claude-opus-4-6` (`generic_rj_mean`, `generic_rj_lower`, `generic_rj_upper`) |
| [mean, test], [trimmed, test], [trimmed_lo, test], [trimmed_hi, test], [median, test], [median_lo, test], [median_hi, test] | mean, 10% trimmed mean and median of the sequence effects, the last two with 95% bootstrap intervals; also used with a model's name in 3.14 | main table (`trimmed_mean`, `trimmed_lo`, `trimmed_hi`, `median`, `median_lo`, `median_hi`); for test B the live table, row `B`, the same columns |
| [mean_without_min, test], [mean_without_max, test], [seq_max_influence, test], [effect_max, test], [mean_without_top, test], [upper_without_top, test] | leave-one-sequence-out: the range of the mean, the sequence whose removal moves it most, that sequence's effect, and the mean and bound without it | influence table, `hypothesis` A or B (`sequence_id`, `effect`, `mean_without`, `upper_without`) |
| [N_seq_flip, A], [seqs_flip, A] | sequences whose removal moves (A)'s bound across the margin | influence table (`noninferior_without` against the main table's `noninferior`) |
| [hier_mu, test], [hier_se, test], [hier_upper, test], [hier_warnings, test], [hier_error, test] | hierarchical model: mean, standard error, one-sided 95% upper bound, warnings, error text | main table (`hier_mu`, `hier_se`, `hier_upper`, `hier_converged`, `hier_warnings`, `hier_error`); for test B the live table, row `B` |

### 8.5 Sensitivity, strata, contamination, scores (Sections 2.4 to 2.6, 3.7 to 3.11)

| Placeholder | What it is | Supplied by |
|---|---|---|
| [N_seq_sens, row, model], [mean_sens, row, model], [upper_sens, row, model] | a sensitivity row for a model: sequences, mean dS, one-sided 95% upper bound. Rows by short name: main, margin 0.05, margin 0.10, all clean, unbuffered, release-date rule, forward-excluded, non-overlapping, v3B, valid only, whole answer, worst case, exact match, 2-day settling, one-sided 0.025, cluster, under 1 day, 1 to 7 days, 7 days or more, shallow, deep, Alaska, Marianas, other regions | sensitivity table (`analysis`, `model`, `sequences`, `mean`, `upper`, `noninferior`); for `claude-opus-5-5` the live sensitivity table, rows with `hypothesis` B (no `noninferior`), except the rows that 3.7 names; the table in 3.7 maps short names to `analysis` |
| the same with rows clip 0.0001, clip 0.01, Brier, count (and its variants), radius 0.5, radius 1.5 | score and outcome variants | scoring table, same columns; for `claude-opus-5-5` the live sensitivity table |
| [N_rows_verdict], [N_rows_differ], [rows_differ] | rows that carry a verdict for the primary model, without `main`, `margin 0.05`, `margin 0.1` and `one-sided 0.025` (Section 2.6 reports the last three); those of them whose `noninferior` differs from the main row's | sensitivity and scoring tables, `noninferior` for `gpt-5.1-2025-11-13` |
| [mean_sens_min], [row_min], [mean_sens_max], [row_max] | smallest and largest mean dS among the verdict rows, and their rows | the same |
| [N_clusters, model] | clusters of neighboring mainshocks in a model's set | sensitivity table, row `cluster-block bootstrap` (`clusters`); for `claude-opus-5-5` the live sensitivity table |
| [N_before, model], [N_after, model], [mean_release, model], [lower_release, model], [upper_release, model] | release contrast: sequences before and after the model's release, difference of mean dS, 90% interval | sensitivity table, row `before minus after the model's release` (`mean`, `lower`, `upper`; the row gives the total, the two group sizes are counted from the sequences table and the release dates of prereg 6) |
| [share_p_at_clip, model] | share of a model's answer-windows with a stated M≥5 probability at or below 0.001 | no named output; the per-sample table of `d2.analyze` |
| [scores_sign_differ] | score variants whose mean has the other sign than the primary score's | scoring table |

### 8.6 Diagnostics, invalid answers, descriptive results, attrition (Sections 3.12 to 3.15)

| Placeholder | What it is | Supplied by |
|---|---|---|
| [n_test_fail, forecaster], [pit_ks, forecaster], [above_q975, forecaster], [ig_per_quake, forecaster], [floor_binds, 1e-6, forecaster], [N_answers_diag, forecaster] | per forecaster's M≥5 count quantiles: share failing the number test, largest distance of the PIT from uniform, forecasts with the observed count above the 97.5% quantile, information gain per earthquake over the official forecast, share where the floor binds, forecasts counted | diagnostics table (`n_test_fail`, `pit_ks`, `above_q975`, `ig_per_quake`, `floor_1e-06_binds`, `answers`) |
| [n_test_fail_live, forecaster], [N_answers_diag_live, forecaster] | the same for the live forecasts, on the prospective cells of test B and S2 | live diagnostics table (`confirmatory_diagnostics_live_*`), row by `forecaster` |
| [N_quakes_diag, forecaster] | M≥5 earthquakes counted in the gain per earthquake | no named output; computed inside `sensitivity.diagnostics` and not written |
| PIT histogram shape (the pattern chosen in 3.12) | read from Figure 5a | the per-cell PIT values of `sensitivity.diagnostics` (not written to the table) |
| [N_answers, model, arm]; [N_answer_windows, model, arm], [N_invalid, model, arm], [invalid_rate, model, arm], [N_invalid_whole, model, arm] | whole answers; then, in forecasts of a window (one answer, one window, so up to three per answer): all of them, those invalid for the primary score, their rate, and those invalid by the whole answer, per model and arm (retrospective, prospective; `v3B` as its own prompt) | invalid table (`sensitivity.invalid_rates`, counts by `status` and `invalid_rate`), which follows the whole-answer rule; for the primary score, invalid cells table (`invalid`, beside `invalid_whole_answer`, by `arm`) for the registered prompt on the cells of the tests; for `v3B` and for prospective answers outside those cells, no named output: the `valid5` column of the per-sample tables (`d2.analyze`, `live_scores.live_samples`) |
| [N_invalid_event_cells], [share_invalid_event_cells], [share_event_cells, model], [share_invalid_day1] | invalid answer-windows in cells with an M≥5 earthquake, their share, the share of all answer-windows in such cells, and the share of invalid ones in the first day | invalid cells table (`stratum`, `m5_event`, `answers`, `invalid`) |
| [N_failures, model], [N_cells_lost_failures, model] | requests never answered after the retries, and the cells they remove | failures table; cells: attrition cells table, `reason` `every answer failed` (batches) |
| [N_model_mismatch, model] | batch answers that named another model | invalid table, status `model_mismatch` |
| [warn_rate_prob_order, model], [warn_rate_prob_outside_quantiles, model] | share of answers with a probability at a larger magnitude above the one at a smaller, and with a probability outside the range of the same answer's quantiles | invalid table (`incoherent_probabilities_rate`, `probability_outside_quantiles_rate`), over the valid answers |
| [N_seq_desc, model], [mean_desc, model] | descriptive models (`claude-sonnet-4-6`, retrospective `gpt-6.1-sol`): sequences and mean dS at M≥5 | main table, the model's row (no bound, no status) |
| [dP_m4, model], [dS_m4, model], [dP_m3, model], [dS_m3, model], [N_seq_m3, model], [N_cells_m3, model] | mean difference from the official forecast at M≥4 and M≥3, for the probability and for the count quantiles; sequences and cells at M≥3 | descriptive table, measures `dP_m4`, `dS_m4`, `dP_m3`, `dS_m3` (`sequences`, `cells`, `mean`) |
| [models_sign_differ] | models whose M≥4 or M≥3 mean has the other sign than their M≥5 mean | descriptive table against the main table |
| [brier_m6, forecaster, model], [brier_m6_minus_official, forecaster, model] | Brier score of P(M≥6) for a forecaster on a model's cells, and its difference from the official forecast's | descriptive table, measures `brier_m6` and `brier_m6_minus_official` |
| [N_m6_events] | M≥6 earthquakes in the scored windows | no named output; the outcome snapshot's observed counts |
| [D1 result: ...] | the behavioral probes' registered summary | the D1 tables (`laf d1`), development items, no outcome |
| [share_hindsight_changed], [hindsight forecast change: ...], [hindsight score change, development, ...] | hindsight effect: share of cells whose forecast changes, the size of the change per forecaster, and the score change on development data | `laf hindsight` (ADR 0016): forecast differences on every sequence, score differences on development data only |
| [N_seq_supp_M5] | M≥5 sequences of the supplementary snapshot before any drop-out; drop-outs of test B's retrospective part are counted against 7 plus this number | no named output; the supplementary snapshot's sequences table |
| [N_seq_dropped, test], [N_seq_dropped_no_version, test], [N_seq_dropped_no_cell, test] | sequences of a registered set that contribute no cell, by reason | attrition table (`what`, `expected`, `scored`; whole sequences by reason) and attrition cells table (sequences of which every cell is listed as lost) |

### 8.7 Prospective arm (Section 4, Figure 6)

| Placeholder | What it is | Supplied by |
|---|---|---|
| [S], [date_outcome_snapshot] | the stop time and the date of the outcome snapshot (*S* + 90 days) | `config/live_stop.toml` at the tag `prereg-v2-stop`; `laf live-status` |
| [N_seq_pro_eligible], [N_seq_pro_detected_late], [N_seq_pro_secondary] | sequences with a mainshock from *L* to *S* included as primary at first detection; those of them detected after the 26th; sequences followed as secondary | `laf live-status`; the `inclusion.json` records of the `live` branch |
| [N_seq_pro_no_on_time], [N_seq_pro_no_issue], [N_seq_pro_not_scorable], [N_seq_pro_mag_down], [N_seq_pro_mag_up] | eligible sequences without an on-time matched item, without any issue, without a scorable cell; sequences whose magnitude crossed M5 after first detection | no named output; live items listing, missed listing, and the outcome snapshot's sequences table against `inclusion.json` |
| [N_matched, primary], [N_matched_on_time, primary], [N_matched, all sequences], [N_matched_on_time, all sequences], [N_matched_late, all sequences] | matched items issued, on time and late, on primary sequences and on all | live items listing (`on_time`); all sequences: timeliness table (`items` by `on_time`) |
| [on-time share, slot first], [on-time share, slot 1 d], [on-time share, slot 3 d], [on-time share, slot 7 d], [on-time share, slot 14 d], [on-time share, slot 28 d], [on-time share, all slots], [on-time share, all slots, all sequences], [on-time share, slot], [N_on_time, slot ...], [N_issued, slot ...] | share and counts of matched items sealed on time, by slot of the issue schedule | slot table (`primary_share`, `primary_on_time`, `primary_items`, and the same for `all`). A share over several rows is their summed `on_time` over their summed `items`. A version that fills two targets has a row of its own with both names (`first+1d`) and counts in both slots; `extra` and `other` have their own rows and belong to no slot |
| [on-time share, strict] | share of strict items sealed on time | live items listing |
| [dry-run on-time shares] | the dry run's shares by slot | not a result of this analysis: prereg 5, "What the rule selects"; as in Section 2.9 |
| [mag_median, on time], [mag_median, late], [elapsed_median, on time], [elapsed_median, late], [networks, on time], [networks, late], [official_models, on time], [official_models, late] | on-time against late matched items on covariates that use no outcome | timeliness table (`mag_median`, `elapsed_days_median`, `networks`, `official_models`) |
| [covariates_differ], [what_on_time_over_represents] | the author's reading of the timeliness table | timeliness table |
| [N_versions_scheduled], [N_versions_issued], [N_versions_unissued], [N_versions_unissued, slot], [unissued reasons, with counts], [unissued pattern: ...] | scheduled official versions of the included sequences; those issued; those never issued, by slot and reason | missed listing (`slot`, `reason`) and live items listing |
| [N_failed_answers, model], [N_missed_budget, model, item kind], [N_missed_budget, all], [N_missed_budget, secondary], [N_after_change, model] | answers never delivered; answers not requested for budget (per model and item kind, in all, on secondary sequences); answers made after a model change | live items listing (`failed`, `missed_budget`, `after_model_change`) |
| [N_versions_late_built] | versions whose first try failed and that were built and issued later (reading 2.3 of the log's entry of 2026-12-23T00:31Z) | no named output; the detector's log |
| [months_budget_bound], [N_cells_lost_budget, test] | months in which a reserve bound; cells a test loses to budget | no named output; the spend files published with the answers seals, and the live items listing |
| [N_seq_pro_after_S] | sequences admitted with a mainshock after *S* | no named output; `inclusion.json` on the live branch against *S* |
| [share_zero_counts] | share of the observed M≥5 counts equal to 0, over the cells of the three batch-tested models | no named output; the outcome tables |
| [N_issues_both_on_time], [N_issues_matched_late_strict_on_time], [N_issues_both_late], [both late reasons] | issues by the on-time status of their two items | live items listing (two rows per issue, `on_time`) |
| [date_model_change, model], [model_reported, model], [date_withdrawn, model], [N_seq_before_change, model] | the first issue at which a live model answered as another model, the name it returned, a withdrawal date, and the sequences accrued before | the answers records of the `live` branch (`live_scores.model_changes`); live table (`sequences` of the model's rows) |
| [N_seals], [N_released], [N_hash_mismatch], [hash mismatch reasons] | records sealed, issues released, records that failed the hash check at release | the `live` branch (seals, `NOTICE` files) and the detector's log |
