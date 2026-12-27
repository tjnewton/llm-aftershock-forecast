# Referee report 1 (statistics and study design)

Manuscript: "Can general-purpose language models forecast aftershocks? A pre-registered
comparison with the USGS operational aftershock forecast" (`docs/manuscript/manuscript.md`,
with `supplement.md` and `references.bib`).

Line references: `manuscript.md:N`, `supplement.md:N`, `preregistration-v2.md:N`,
`deviations.md:N`, `src/laf/<file>:N`, and `size.csv:N` for
`results/confirmatory_size_d3_20261021T2300Z.csv`, the file the preregistration cites for its
size and power figures (`preregistration-v2.md:231-232`).

Fix types used below: **T** = text only; **N** = a new analysis that the preregistration
allows (it is either free of outcomes, or reported as exploratory under the rule at
`manuscript.md:607-608`, "anything else in this paper is labeled exploratory"); **D** = a
change that would be a deviation from the frozen protocol.

The results placeholders are not criticized. Everything below concerns what is already fixed.

## 1. Summary and recommendation

The submission compares probability forecasts of at least one M>=5 earthquake, stated by five
language models through their programming interfaces, with the USGS operational forecast, on
sequences after each model's documented cutoff, plus a prospective arm for two newer models.
One primary hypothesis is registered: non-inferiority of one model within 0.02 nats per cell,
tested with a studentized sequence bootstrap at one-sided 0.05 on 89 sequences.
The protocol, code and inputs were frozen before any confirmatory score; the disclosure of
prior exposure and of design changes made after development results is unusually complete.
The design's own simulations give the primary test a power of 4% to 11%, and the text says so.
The secondary comparisons carry no verdict.

**Recommendation: major revision of the text before the outcomes are unsealed.** The data
handling, the blinding and the disclosure are of a standard I rarely see. The statistical
frame is the weak part. As written, the paper presents a confirmatory non-inferiority test
that cannot, in practice, return anything but "inconclusive"; whose error rate is not set by
its level; whose margin is justified by an assumption that the study's own development data
do not support; and several of whose pre-written sentences say more than the tests behind
them show. None of this needs a change to the frozen analysis. It needs (a) the paper to be
framed as an estimation study with a pre-specified reading scale, (b) a small number of
outcome-free design calculations done before unsealing, (c) a few analyses added and labeled
exploratory, and (d) the corrections to the text listed in Sections 4 and 5.

## 2. Major concerns

### M1. The primary test is not able to deliver the claim it is built for, and the paper is still framed around it

What the manuscript says:
- `manuscript.md:508-510`: "Its power is low: with the primary model's development effects,
  (A) is supported in 4% of simulated studies if the true mean is the development estimate
  (+0.017) and in 11% if it is 0."
- `manuscript.md:62-65`: "If A is supported but the official forecast is not shown to beat the
  constant control on the same cells (the lower bound of that control's difference is not
  above 0): no claim rests on "supported""
- `manuscript.md:444-446`: "That level matches the 90% interval of equivalence testing and is
  looser than the one-sided 0.025 usual for non-inferiority; the power available is the
  reason."

Why it is a problem:
1. A forecaster exactly as good as the official forecast (true mean 0) passes 11% of the
   time. The "power at the development estimate" is not a power in the useful sense: +0.017
   is 0.003 below the margin, so that scenario is the null boundary shifted by 0.003, and its
   4% is the size (`size.csv:8`: size 0.034, power 0.038, power at zero 0.112). The manuscript
   does not say what true mean the test could detect with 50% or 80% probability. From the
   reported figures it must be a model clearly better than the official forecast, so the
   registered non-inferiority test works as a superiority test with a small head start.
2. A claim needs two things at once: (A) supported, and the constant control's lower bound
   above 0. The probability of the second is reported nowhere, in the manuscript or in the
   cited table. Scaling the development interval for that control (+0.021, 90% interval -0.030
   to +0.099 on 39 sequences) to 89 sequences with a normal approximation, I get a probability
   between about one quarter and one half that its lower bound exceeds 0. This is my rough
   calculation, not a simulation. The joint probability that the paper may make its registered
   positive statement is therefore a few percent under the design's own assumptions.
3. The reason given for the looser level no longer holds. The level was chosen when the
   simulated power was 0.42 (`supplement.md:55-56`). At the final score and margin, the cited
   table gives, for the primary model's effects, 3.4% and 7.1% at 0.025 (`size.csv:6`) against
   3.8% and 11.2% at 0.05 (`size.csv:8`). The departure from the conventional level buys
   between 0.4 and 4 points of power.
4. The limitation "Power" (`manuscript.md:677-680`) says the right thing, but the title, the
   introduction (`manuscript.md:139-144`, "The primary hypothesis is that the forecasts of one
   LLM [...] are non-inferior to the USGS operational forecast") and the whole of Section 2.8
   are still organized around a verdict that the author expects not to get.

What would answer it:
- **T**: State in the introduction and in the future abstract that this is an estimation
  study: the registered finding is the mean score difference with its 90% interval, read
  against the scale of Section 2.8, and the registered test is reported with it. The protocol
  already allows this (`preregistration-v2.md:182-185`), so it is not a deviation.
- **N (outcome-free, do it before unsealing)**: one table of operating characteristics from
  the same development simulation: for true means of -0.02, 0, +0.017, +0.02 and +0.05, the
  probability of each of the five labels, and the probability that the constant control's
  lower bound exceeds 0; and the true mean at which (A) is supported with probability 0.5 and
  0.8.
- **T**: Replace "the power available is the reason" by what is true now (Section 5, fix 8).
- Changing the level, the margin or the primary analysis would be **D**; I do not ask for it.

### M2. The error rate of the registered bound is not controlled by its level, and the size simulation does not show that it is

What the manuscript says: `manuscript.md:504-508`: "Its size was simulated before the freeze in
1,000 studies of 89 sequences, drawn from development effects shifted so that the true mean
equals δ. At a nominal 0.05 it is 0.034 with effects like the primary model's, 0.047 with
effects like `claude-opus-5-5`'s and 0.083, above the nominal level, with effects like the
constant control's."

Why it is a problem:
1. The same table at a nominal 0.025 gives 0.031, 0.030 and 0.062 (`size.csv:6`, `size.csv:38`,
   `size.csv:98`; the first two are in `preregistration-v2.md:543`, the manuscript gives none).
   All three exceed 0.025, and halving the level moves the error rate from 0.034 to 0.031 and
   from 0.083 to 0.062. An error rate that does not respond to the level is not produced by
   the level. It is produced by samples that hold too few of the rare sequences with a large
   aftershock: at 33 sequences the simulated size, the power and the power at zero are all
   0.165 for the primary model's effects (`size.csv:4`), which is close to the probability,
   (37/39)^33 = 0.18 by my calculation, that a resample of 33 contains neither of the two
   development sequences that carry the mean (`manuscript.md:501-503`).
2. The simulated population is 39 development effects of which two form the tail. Every
   size and power figure in the paper is therefore a statement about how often those two
   points are drawn. The manuscript itself says the development sequences are a different
   population: `manuscript.md:726-727`, "the largest recent sequences were all used for
   development".
3. With 1,000 simulated studies the Monte Carlo standard error of 0.047 is about 0.007, so
   "0.047" does not show a size below 0.05. Each simulated study also used 2,000 resamples,
   not the registered 10,000 (`src/laf/confirmatory.py:194-196`, called without `b` at
   `src/laf/cli.py:965`; `--sims` default 1000 at `src/laf/cli.py:262`); the manuscript
   does not say so.
4. The sentence at `manuscript.md:446-447`, "The bound at 0.025 is reported beside it and
   changes no verdict", offers the conventional level as reassurance, while the design's own
   simulation says the bound at 0.025 errs above 0.025 in all three cases examined.

What would answer it:
- **N (outcome-free, before unsealing)**: simulate the test on the actual 89 sequences and
  their 1,415 cells. Draw outcomes from the official probabilities (with a dependence model
  for nested windows and successive issues, for instance events drawn from a rate fitted to
  the official week and month probabilities), and score forecasters whose true mean is known
  by construction: the official probability divided by 3 (0.014, inside the margin), by 5
  (0.025, outside), by 10 (0.042), the best constant (0.031), the registered constant 0.041,
  generic RJ, and the rule of thumb. This gives size and power on the real population, with
  the real number of cells per sequence and the real rarity of events, and it uses no
  observed count. It also gives the operating characteristics asked for in M1.
- **T**: report the sizes at 0.025 beside those at 0.05 and say plainly that the error rate
  is set by the chance of an event-poor sample (Section 5, fix 9).
- **N (descriptive, fix the wording now)**: beside the primary result, report the number of
  sequences with at least one M>=5 event in a scored cell and compare it with the number the
  official forecast expects (about 11, `manuscript.md:733-734`). Write into the draft, before
  unsealing, that a supported result with clearly fewer event sequences than expected is read
  as a sample that missed the rare event, as the manuscript already argues for 23 and 33
  sequences (`manuscript.md:712-715`).
- The rule-of-thumb control already guards against this failure: it states zero almost
  everywhere, so it is supported exactly when the sample holds almost no event. The
  manuscript presents it as a weak control (`manuscript.md:720-724`). Its real function should
  be stated: it is the check that the sample contained enough events for the test to mean
  anything.

### M3. The margin and the check on the reference do not establish what a "supported" result needs

What the manuscript says:
- `manuscript.md:457-459`: "Its meaning here comes from the forecasts alone. If the official
  probability were the truth, a forecaster stating half of it in every cell would lose 0.006
  nats per cell"
- `manuscript.md:462-467`: "A margin of 0.02 therefore lets through a forecaster that is wrong
  by a factor of two everywhere and keeps out a forecaster that knows nothing about the
  sequence. [...] And it is about two thirds of the official forecast's expected advantage
  over that constant, so a forecaster just inside the margin has kept about a third of that
  advantage."
- `manuscript.md:490-494`: "a non-inferiority result means something only if the reference is
  itself better than a forecaster that knows nothing, and on development data that is not
  shown: the constant control's mean $dS$ is +0.021 (90% interval −0.030 to +0.099). Whatever
  the result of (A), I therefore report whether the lower bound of that difference is above 0;
  if it is not, no claim rests on a supported (A)."

Why it is a problem:
1. The scale that gives the margin its meaning assumes that the official probability is the
   truth. The only empirical evidence in the paper on the official forecast's advantage is the
   development interval above, which includes zero and whose point estimate (+0.021) is
   two thirds of the assumed advantage (0.031; the two figures are on different cells and constants, so the comparison is loose). In the fixed-margin practice the manuscript
   cites (ICH E10, the CONSORT extension), the reference's effect is taken at its conservative
   bound from earlier data and the margin preserves a stated fraction of that, usually at
   least half. Here the conservative bound is negative, and the margin gives away two thirds
   of an assumed effect.
2. The check on the reference does not close the gap. "Lower bound of constant minus official
   above 0" shows that the official forecast beats the constant by something. It does not show
   that it beats it by more than 0.02. A model can be supported at +0.018 while the reference's
   advantage over the constant is +0.010 with a lower bound just above 0: every registered
   condition for the first row of the outcome table is then met, and the model is worse than
   a constant. What the reader needs is the direct paired comparison of the model with the
   constant on the same cells. It is not among the registered contrasts: `CONTRASTS` holds the
   rule of thumb, generic RJ and the ETAS refit only (`src/laf/confirmatory.py:550-551`).
3. The check and the test fail together. An event-poor sample helps a model that states less
   than the official forecast, and it also helps the official forecast against a constant of
   0.041. The gate therefore tends to open in the samples in which a supported (A) is least
   trustworthy.
4. The constant is not the strongest forecaster that knows nothing. It is the development
   base rate, 0.041 (`manuscript.md:487-488`), while the best constant on the primary cells is
   2.9% (`preregistration-v2.md:163-164`), and it is the same number for a day window and a
   month window. Anyone who knows nothing about the sequence still knows the window length.
5. "keeps out a forecaster that knows nothing about the sequence" overstates. In simulation
   the constant is supported 8% of the time and its development estimate sits at the margin.
   And the generic RJ forecast, which by `manuscript.md:146-148` "uses nothing about a sequence
   but its mainshock", is expected to pass. The two statements use "knows nothing about the
   sequence" in two senses, and the text should separate them.
6. The error rate of the check is unknown. The bootstrap-t bound's simulated size for effects
   like the constant's is 0.083 on the upper side (`manuscript.md:506-508`). The lower bound,
   which is what the check uses (`src/laf/confirmatory.py:608-612`), was not simulated.

What would answer it:
- **N (exploratory)**: the paired contrast model minus constant on the primary cells, with
  its 90% interval, reported beside (A); and the same for a constant per window length (three
  development base rates). This is the retention-of-effect comparison in its direct form.
  The protocol declined a three-arm design as the primary analysis
  (`preregistration-v2.md:1045-1048`); reported as exploratory it changes nothing registered.
- **T**: say in Section 2.8 and in limitation "What non-inferiority means" that the scale is
  conditional on the official forecast being calibrated, that the check on the reference shows
  an advantage above 0 and not above the margin, and that a supported (A) with the check
  passed still does not show that the model beats a constant. State the precedence of the
  last row of the outcome table over the first two.
- **N (outcome-free)**: the simulated probability and error rate of the check, in the table
  asked for in M1.
- **T**: replace "keeps out" (Section 5, fix 1).

### M4. The mean hides where the loss is, the manuscript omits the registered facts that show it, and the calibration of the primary quantity is never examined

What the manuscript says:
- `manuscript.md:430-432`: "The estimand is the mean over sequences of each sequence's mean
  $dS$, in nats per cell. It gives a sequence with one cell the weight of a sequence with
  many, and it counts the first day after an issue in each of that issue's three nested
  windows."
- `manuscript.md:539-541`: "in development the primary model's median (−0.013) favors it and its
  mean (+0.017) does not."
- `manuscript.md:630-632`: "Diagnostics per forecaster: the number test of the Collaboratory for
  the Study of Earthquake Predictability (CSEP) [...], probability integral transform
  histograms for counts [...], and the information gain per earthquake"

Why it is a problem:
1. In a cell without an event the score difference is close to the model's probability minus
   the official one. A forecaster that states less than the official forecast therefore earns
   a small gain in most cells and pays in the few cells with an event. The mean nets the two.
   A "non-inferior" mean can describe a forecaster that is much worse exactly where a forecast
   matters. The manuscript touches this (`manuscript.md:464-465`, the asymmetry;
   `manuscript.md:709-711`) but never states the mechanism.
2. The preregistration records that this is how the primary model behaved in development:
   `preregistration-v2.md:251-253`, "its stated probability is at or below the official one in
   88% of answers and a fifth of it at the median (both before the clip)", and it gives the
   scale point for that behavior: `preregistration-v2.md:162`, "0.014 at one third, 0.025 at
   one fifth, 0.042 at one tenth, 0.052 at three times". The manuscript lists every scale
   point except one fifth (`manuscript.md:458-462`) and does not report the model's ratio to
   the official probability. By the paper's own scale the primary model, at its development
   median, sits outside the margin if the official forecast is calibrated. A reader needs both
   numbers to read the result.
3. The primary score was changed from counts to a probability, but the registered diagnostics
   stayed with counts (number test, PIT for counts, information gain per earthquake). Nothing
   planned shows whether the stated probabilities are calibrated: no observed against expected
   number of cells with an event per forecaster, no reliability diagram, no decomposition of
   the score. For a paper whose question is whether a language model can forecast, this is
   the most informative display, and it is more robust to the rare-event problem than the
   test.
4. One M>=5 event enters several cells of its sequence (nested windows of one issue,
   overlapping windows of successive issues), so its weight in the sequence mean depends on
   how many versions USGS issued in the schedule's tolerance windows. The registered subset
   that is called non-overlapping still overlaps (Section 4, row 1).

What would answer it:
- **T**: add the one-fifth scale point and the development ratio (Section 5, fix 2); state
  the mechanism in Section 2.8.
- **N (exploratory)**: for the model, the official forecast, generic RJ and the constant: the
  sum of stated probabilities against the number of cells with an event, by window and by
  time stratum, with sequence-bootstrap intervals; a reliability diagram on a logarithmic
  probability axis; and the mean $dS$ split into cells with and without an event (a
  description of where the score comes from, not an estimand).
- **N (outcome-free, can be shown now)**: the distribution of log(model probability /
  official probability) per model on the confirmatory cells. It uses no outcome and tells the
  reader before any score whether the model is a systematic under-forecaster.

### M5. Several pre-written sentences say more than the tests behind them show

1. `manuscript.md:54-57`: "the model is within the margin of the official forecast and so is the
   generic model, a forecaster as good as a calibrated generic model, with no claim of skill
   specific to a sequence"; again at `manuscript.md:688-690`. Two forecasters each within 0.02
   of a common reference are not thereby "as good as" each other: on the development interval
   quoted at `manuscript.md:480` (−0.155 to +0.014) generic RJ can be better than the official
   forecast by far more than the margin while the model is worse by 0.019. And no test in the
   paper shows that the generic model is "calibrated". The sentence is permitted by the
   protocol (`preregistration-v2.md:124`, under "The paper may say"); it is not required. The
   licensed statement is that the test does not separate the two, and the registered contrast
   S4 (model against generic RJ) gives the direct comparison. **T** (Section 5, fix 3).
2. `manuscript.md:59-61`: "If A is inconclusive, under either label: nothing in either
   direction" contradicts `manuscript.md:449-450`: "a result whose lower bound is above 0 says so
   on either side of the margin: the model is then measurably worse than the official
   forecast." Under the label "inconclusive, worse than the official forecast" the interval
   excludes 0, which is something in one direction. The same contradiction is in the protocol
   (`preregistration-v2.md:105-106` against `preregistration-v2.md:126`). The manuscript has to
   choose, and the label is the more specific rule. **T** (Section 5, fix 4).
3. The outcome table has no row for "supported, worse inside the margin"
   (`preregistration-v2.md:102-103`). The planned abstract (`manuscript.md:50-67`) does not say
   what it states in that case. **T**: one clause.
4. `manuscript.md:531-533`: "The contrast with the rule of thumb is the one analysis with power,
   and its meaning is limited, because the rule of thumb states a probability of zero in
   almost every cell." This is honest. But under the most likely outcome the paper's only
   result with a verdict is this one (`manuscript.md:513-516`), and beating a forecaster whose
   score is set by the clip in 96% of cells is close to content-free. The contrast should not
   appear in the abstract or conclusions as evidence of skill, and the text should commit to
   that now, as it does for strata and superiority (`manuscript.md:65-67`). **T**.
5. Row 1 of the table drops the generic-model clause when the generic check is inconclusive.
   An inconclusive check does not show that the test separates the model from the generic
   forecast. **T**: always print the generic model's estimate and interval beside (A).

### M6. The primary test has no prospective component, and the text lets a reader believe it has

What the manuscript says:
- `manuscript.md:110-111`: "The only complete remedy is to forecast events that had not happened
  when the model was trained, and best of all events that have not happened yet."
- `manuscript.md:130-133`: "Each model is scored only on sequences whose mainshock came at least
  three months after the cutoff that its vendor documents, and a prospective arm forecasts new
  sequences in real time"
- `manuscript.md:558-559`: "For each issue the answers of the live models (`claude-opus-5-5`
  and `gpt-6.1-sol`, three answers each)"

Why it is a problem: the only test with a verdict is run on a model that is not in the
prospective arm. Its protection against contamination is a vendor's documented date plus
three months, and 62 of its 89 sequences predate its release (`manuscript.md:745-746`). The
prospective arm, the part of the design that the introduction presents as the complete
remedy, carries two other models and no verdict. A reader of the title, the introduction and
the hypothesis paragraph (`manuscript.md:139-144`) will not learn this before Section 2.9.
The manuscript also never says how a difference between the two parts of test B will be
read. The parts differ in at least four ways besides contamination: the slots that survive
the on-time rule (`manuscript.md:574-576`), the magnitude definition (`manuscript.md:225-226`),
the catalog (rebuilt against fetched at detection, where the fifth gap of Section 2.4 favors
the forecasters) and the calendar period. The pooled B weights sequences equally across two
parts whose cells are different kinds of cells, so the pooled number has no population it
describes.

What would answer it:
- **T**: one sentence in the introduction and one in the abstract: the primary test is
  retrospective; the prospective arm tests other models without a verdict (Section 5, fix 5).
- **T**: state before unsealing that a difference between the retrospective and prospective
  parts of B cannot be attributed to contamination, and list the four confounders.
- **N (exploratory)**: B's retrospective part restricted to the slots that were on time in
  the prospective part (or both parts within the registered time strata), so that the two
  parts are compared on the same kind of cell.
- **T**: lead the report of B with the two parts and give the pooled figure second.

### M7. The on-time rule selects on the pipeline's and the models' own speed, and the planned comparison of on-time and late versions cannot see it

What the manuscript says:
- `manuscript.md:562-563`: "A matched item counts as *on time*, and enters test B, only if that
  recorded push preceded the opening of the item's first window."
- `manuscript.md:570-571`: "The on-time rule selects. With polling every 10 minutes, many first
  versions are detected after their first window has opened."
- `manuscript.md:565-567`: "On-time and late versions are compared on covariates that use no
  outcome: magnitude, network or region, time since the mainshock and official model type."

Why it is a problem:
1. The manuscript attributes lateness to detection. The code shows a second cause. All
   answers of an issue, for both models and both items, are collected in one pool and sealed
   in one record (`src/laf/prospective.py:132-134`; `preregistration-v2.md:400`), and on time
   is one comparison of that record's push receipt with the first window
   (`src/laf/live_scores.py:143`). A matched item of `claude-opus-5-5` is therefore late when
   any of up to twelve calls is slow, including the other vendor's model and the strict item.
   Response time at a high reasoning setting plausibly grows with the length of the catalog,
   that is with the activity of the sequence, which is related to the outcome. Items dropped
   for this reason are dropped by the forecaster's own behavior, and they are not scored as
   invalid.
2. The registered covariates do not include the cause of lateness, the catalog size or the
   answer time, so the comparison cannot show this selection.
3. The stopping rule counts eligible sequences (`manuscript.md:593-594`), not sequences with at
   least one on-time matched cell. In the dry run 11 of 24 versions were on time
   (`manuscript.md:571-574`). The prospective part of B will hold fewer than 26 sequences, and
   B fewer than the "about 33" at which its size was simulated (`manuscript.md:523-526`), so
   the stated 0.14 to 0.17 is optimistic for the study as run.
4. A live call that fails to deliver is left out, not penalized (`manuscript.md:345-347`;
   `src/laf/confirmatory.py:499`). For the batches this is harmless after ten attempts. Live,
   there is no second attempt, so a failure that depends on the item is informative.

What would answer it:
- **T + N (outcome-free)**: split late matched items into "detected after the window opened"
  and "detected before, sealed after", per model and slot, with the time from detection to
  seal and the number of catalog rows in the item. All of it is in the sealed records and
  logs and uses no outcome.
- **N (exploratory)**: B's prospective part with the second kind of late item counted at the
  invalid-answer penalty.
- **T**: give the expected number of sequences in B from the on-time shares, and say that the
  simulated size at 33 is a lower bound on the problem.
- **T**: report the live delivery failures per model and slot.

## 3. Minor concerns

1. **Secondary tests with verdicts on samples where the main comparison has none.**
   `manuscript.md:528-531`: "Superiority of each of the four tested models over the rule of
   thumb and over generic RJ, each test at 0.05 with no correction across models or baselines".
   B, S1 and S2 get no verdict because the bound's size is not controlled at 23 and 33
   sequences, yet S3, S4 and S5 run tests with verdicts on the same sets. The protocol
   simulated the size for the rule-of-thumb contrast with the primary model's effects only
   (`preregistration-v2.md:254-257`); I found no simulation for the generic RJ contrast or for
   S5. That is at least eight tests at 0.05 plus S5. **T**: say why these keep a verdict, give
   the simulated sizes that exist, state the number of tests where any is cited. **N**: a Holm
   column beside the registered uncorrected results.
2. **The clip.** `manuscript.md:390-392`. With the clip the score is proper but not strictly
   proper: all statements at or below 0.001 score alike. The clip also caps the loss of an
   under-forecaster in an event cell at 6.9 nats, and the development mean crosses the margin
   as the clip moves (`manuscript.md:423-426`), so the verdict depends on a scorer setting the
   forecasters were not told. The manuscript states the facts; it should state the direction
   (a tighter floor favors the model that states very small probabilities). **T**.
3. **The invalid-answer penalty.** `manuscript.md:333-335`: "the loss of a coin flip against a
   certain outcome; an invalid rate of 3% would alone use up the margin of Section 2.8." The
   penalty is a difference added to the official score, whatever the outcome; the wording
   suggests the answer is scored as 0.5. It is lenient in event cells and severe in empty
   ones, which the text half says (`manuscript.md:335-336`). Not stated: how an invalid answer
   enters S3 to S5. In the code it keeps its difference of log 2 from the official forecast
   and the baseline's difference is subtracted (`src/laf/confirmatory.py:513-515`), so in an
   event cell where the rule of thumb states zero an invalid answer beats the rule of thumb
   by several nats. Also not stated: the count score keeps the earlier rule, the worst
   baseline score in the cell (`preregistration-v2.md:728-731`; `src/laf/sensitivity.py:240-241`).
   **T**.
4. **k = 3.** `manuscript.md:327-328`. The cell value is the mean of the three answers' scores
   (`src/laf/d2.py:336-337`; `src/laf/confirmatory.py:528-532`), which is the right estimate
   for a single answer and penalizes the spread between answers. The bootstrap carries that
   spread only through the sequence means. Nothing planned reports it. **N (outcome-free)**:
   the within-cell spread of the three stated probabilities (for instance the standard
   deviation of their logarithms) per model. **N (exploratory)**: the score of the mean of the
   three probabilities beside the mean of the three scores. **T**: Section 5, fix 6.
5. **Interval levels are mixed and partly unstated.** (A), B, S1, S2 and the release contrast
   use 90% bootstrap-t intervals; the ETAS contrast a 95% one (`manuscript.md:530-531`); the
   trimmed mean and the median a 95% percentile interval that the text does not specify
   (`manuscript.md:536-537`; `src/laf/confirmatory.py:234-250`). The "10% trimmed mean" removes
   a tenth at each end (`src/laf/confirmatory.py:240-243`). **T**.
6. **The methods cannot be reproduced from the text alone in these places.** (a) The
   bootstrap-t is named, not defined: the statistic, the standard error, that the bound is an
   order statistic without interpolation, that the lower bound is the upper bound of the
   negated effects (`src/laf/confirmatory.py:76-88`, `:263`), and the seed. (b) The stratified
   standard error for B and the fallback when a part has fewer than two sequences
   (`src/laf/confirmatory.py:42-45`). (c) The standard error of the cluster bootstrap
   (`preregistration-v2.md:607-608`). (d) The count score: Section 2.7 describes the
   reconstruction but never says that the score is the log score of the reconstructed
   distribution at the observed count, floored at 1e-6 (`preregistration-v2.md:78-79`). (e) The
   rule of thumb (`manuscript.md:353-355`): the formula for the rate, and whether the mainshock
   is counted among "M≥5 events so far" (it must not be, since the forecast is zero in 96% of
   cells; say so). (f) The number of cells and issue times of the primary test (1,415 and 472)
   appears only in the limitations or not at all. (g) Baselines are "computed for every cell
   from the same catalog the LLMs saw" (`manuscript.md:351`), while the prompt lists at most
   800 events with daily counts beyond (`manuscript.md:317`): say which of the two the
   baselines used. **T** for all; a short supplement section with the formulas is enough.
7. **Dependence.** The cluster rule (100 km and 30 days) addresses neighbors. It does not
   address that 71 of 89 sequences lie in two regions (`manuscript.md:736-737`) and may share
   one regional bias of the generic parameters. That is heterogeneity of the population and
   belongs with the region strata; say so. Also, a differing verdict changes the wording of
   the primary result for two sensitivity analyses only (invalid answers,
   `manuscript.md:339-340`; clusters, `manuscript.md:437-440`). For the paraphrased prompt, the
   radius, the settling time and the exact-match subset the reader is not told what a
   differing verdict does. **T**: one uniform rule, for instance that every row of the
   sensitivity table whose verdict differs is named in the paragraph that reports (A).
8. **Design choices made after development results.** Disclosed in Table S1, which is to the
   author's credit. The text should add the direction of each choice relative to the primary
   model's development estimate (level loosened, invalid rule relaxed: toward passing; margin
   tightened, studentized bound: away), and state that the choice of the primary model was
   made with its development result known. **T**.
9. **The contamination contrast.** `manuscript.md:745-751`. The 62 sequences before release and
   the 27 after also differ in calendar time, in the mix of regions and possibly in the
   official model, so the contrast cannot isolate contamination. The sentence "only those can
   have been in material published before the model existed" is correct and should be
   followed by that caveat. **T**.
10. **Terms and tense.** "nats" is never defined. "clean period" is used at
    `manuscript.md:213` before its definition at `manuscript.md:292`. "the 30-minute margin" at
    `manuscript.md:579` refers to the strict item's lead and is undefined for the matched item
    the paragraph is about. Section 2.9 reports in the past tense things that have not
    happened ("were computed once, on that snapshot", `manuscript.md:596-597`); correct in the
    final paper, to be checked against what was done. For the journal's readers, give the
    margin once in their unit: 0.02 nats per cell is about 0.7 nats per cell with an event if
    about 3% of cells hold one and the whole difference came from those cells, a probability ratio of about two. **T**.
11. **Scope of the title and the opening.** The title asks whether language models can
    forecast aftershocks. The primary population is M5.0 to 6.4 mainshocks, 71 of 89 in two
    regions, with a target that for 61 of 89 is "a doublet or foreshock probability more than
    an aftershock one" (`manuscript.md:387-388`) and a median official probability of 0.8%.
    The opening paragraph motivates with what "matters most to the people nearby"
    (`manuscript.md:75-76`) and with what "a member of the public can consult"
    (`manuscript.md:99-100`), while the object tested is a programming-interface call with a
    system prompt, a schema and a supplied catalog, on a model withdrawn before publication
    (`manuscript.md:801-802`). The limitations say all of this. The title and the first page
    should not promise more than the limitations concede. **T**.
12. **Length.** Introduction, methods and limitations already hold about 9,300 words (my
    count of `manuscript.md:73-808`), against the journal's limit of 10,000 for the main text
    (`docs/research/seismica-guidelines.md:15`), with results, discussion and conclusions
    still to come. The margin's history, the prior exposures, the timeliness evidence and
    about half of Section 4.1 can move to the supplement. **T**.
13. **The informative-sequence set.** Seven of 49 sequences lie within 0.003 of the threshold
    (`manuscript.md:498-499`). Stated; the result on 42 and on 49 could both be shown. **N
    (exploratory)**.
14. **The stopping rule.** Stopping on a count of sequences is independent of outcomes and is
    sound. The manuscript does not say where 26 comes from or that sequences are counted in
    order of first detection (Section 4, row 11). **T**.

## 4. Manuscript against preregistration and code

| # | Manuscript | Preregistration or code | Which is right |
|---|---|---|---|
| 1 | `manuscript.md:618`: "Cells: a subset of windows that do not overlap;" | `preregistration-v2.md:567-569`: "every day window, the week windows of the first, 7-day, 14-day and 28-day issues, and the month window of the first issue; the first issue keeps its three nested windows"; `src/laf/sensitivity.py:17` | The preregistration and the code. The subset still overlaps: the first issue's three windows are nested, and later day and week windows lie inside the first month window. |
| 2 | `manuscript.md:806-807`: "when a monthly budget reserve was exhausted the second live model was dropped first, so its missing forecasts cluster in busy months" | `preregistration-v2.md:500-502`: "Each provider has its own reserve, so the order binds within a provider."; `src/laf/prospective.py:98-107` | The preregistration and the code, and `manuscript.md:586-589` agrees with them. The two live models draw on different reserves; within the first vendor's reserve the strict item is dropped before the matched one. |
| 3 | `supplement.md:67-69`: "Every change after the tag `prereg-v2` [...] as the repository's deviations log records it. [...] None changes code, a prompt, an item, a baseline or an analysis." followed by two entries | `deviations.md:160`, `deviations.md:182`, `deviations.md:194`: three entries; the third, "2026-12-07T10:25Z", records two batches sent against the registered order "test A's batches first" | The log. The supplement lacks the third entry. |
| 4 | `manuscript.md:613-617`: "Strata, from none of which a claim is made [...]: time since the mainshock [...]; and, as estimates without a verdict, mainshock depth [...] and region" | `preregistration-v2.md:141`: "a stratum is an estimate without a verdict (section 6)"; `src/laf/sensitivity.py:153` (`verdict=False` for the time strata) | The preregistration and the code. The manuscript reads as if the time strata carried a verdict. |
| 5 | `manuscript.md:59-61`: "If A is inconclusive, under either label: nothing in either direction" against `manuscript.md:449-450`: "the model is then measurably worse than the official forecast" | `preregistration-v2.md:126`: "inconclusive (either label) [...] Nothing in either direction." against `preregistration-v2.md:105-106`: "**inconclusive, worse than the official forecast** if the lower bound is above 0" | Both documents contradict themselves in the same way. The label is the more specific rule; see M5.2. |
| 6 | `manuscript.md:307-310`: "The unit of the study is a single answer to a fixed request. [...] it is not a conversation in a consumer chatbot." | `preregistration-v2.md:83`: "**Unit of answer:** a single chatbot answer to a fixed prompt." | The manuscript describes what was built. The difference in wording should be noted, since `manuscript.md:99-100` motivates the study with what the public can consult. |
| 7 | `manuscript.md:458-462`: scale points at one half, double, one third, three times, one tenth and the constant | `preregistration-v2.md:162`: "0.014 at one third, 0.025 at one fifth, 0.042 at one tenth, 0.052 at three times"; `preregistration-v2.md:251-253`: "a fifth of it at the median" | Omission in the manuscript. One fifth is the only registered scale point left out, and it is the primary model's development median. |
| 8 | `manuscript.md:506-508`: sizes at a nominal 0.05 only | `preregistration-v2.md:543`: "(At nominal 0.025: 0.031 and 0.030.)"; `size.csv:98`: 0.062 | Omission in the manuscript, which also reports the bound at 0.025 (`manuscript.md:446-447`). |
| 9 | `manuscript.md:504-505`: "simulated before the freeze in 1,000 studies of 89 sequences" | `src/laf/confirmatory.py:194-196`: each simulated study uses 2,000 resamples; the registered test uses 10,000 (`manuscript.md:434-435`) | Omission in the manuscript; unlikely to matter. |
| 10 | `manuscript.md:536-537`: "with bootstrap intervals" | `preregistration-v2.md:555`: "with bootstrap intervals"; `src/laf/confirmatory.py:245-250`: 95% percentile intervals | Neither text gives the level or the kind; the code decides. |
| 11 | `manuscript.md:593-594`: "the latest origin among the first 26 eligible M≥5 sequences, or *L* + 182 days if earlier" | `preregistration-v2.md:470-472`: "in order of first detection); eligible means included as primary at its first detection" | Omission in the manuscript: the order and the meaning of "eligible". |
| 12 | `manuscript.md:341`: "For every other target the whole answer must be valid." | `preregistration-v2.md:728-731`: the worst-baseline penalty "is kept for the count score, the secondary analysis" | Omission in the manuscript: the count score's penalty for an invalid answer is not described. |
| 13 | `manuscript.md:399-405`: the count score, no floor given | `preregistration-v2.md:78-79`: "latent-PCHIP reconstruction, power-law upper tail, floor 1e-6" | Omission in the manuscript; the variants at `manuscript.md:626-627` name floors of 1e-4 and 1e-8 without the registered value. |
| 14 | `manuscript.md:446`: "the power available is the reason" | `preregistration-v2.md:534-535`: "the power available justifies it"; `size.csv:6`, `size.csv:8` | Both texts keep a reason that the registered simulation no longer supports (M1.3). |

Not verified:
- `manuscript.md:769-770`, "448 of its 472 issue times; the largest is 100 km": the
  preregistration gives only the median radius (`preregistration-v2.md:837`); I did not find
  448 or the maximum in the documents I may read.
- `manuscript.md:601-602`, "generated on 4 December 2026": it rests on the run folders, which I
  did not open.
- `manuscript.md:217`, "a supplementary snapshot of 16 sequences": later than the
  preregistration; consistent with the subject line of commit `c543910f`, not checked further.
- `manuscript.md:369-374`, the ETAS agreement figures: I only confirmed that
  `docs/adr/0010-etas-refit.md` reports agreement with the analysts' settings for all five
  sequences; I did not check "5 of 5 test issues".
- Table S1 (`supplement.md:49-63`): spot-checked against `docs/adr/0018-analysis-and-power.md`
  (the 0.062, 0.063 and 0.30 figures, the powers 0.12, 0.62 and 0.95, the Holm design); not
  checked row by row.

Checked and consistent (no row needed): the counts 254, 49, 10, 195 and the exclusion rule;
the three forward-excluded events; the issue schedule and information cutoff; the 99.05% and
96.85% catalog checks; the six gaps; Table 1, the clean dates and the pilot claims (against
`docs/adr/0014-seismica-model-set.md:100-108`, `:120-122`); the prompt contents and the system
prompt's statement on proper scoring (`prompts/v3/system_A.txt`); the definition of an invalid
answer (`src/laf/schemas.py:89-108`); the score, the clip and the differences
(`src/laf/scoring.py:52-54`, `src/laf/d2.py:300-337`); the constant 0.041
(`src/laf/d2.py:16`); the decision labels (`src/laf/confirmatory.py:276-284`); the margin's
scale and history; the controls' development figures and simulated shares (`size.csv:100`,
`size.csv:116` for generic RJ: 0.992 and 0.702); the informative-sequence rule
(`src/laf/confirmatory.py:617-639`); the sizes 0.034, 0.047, 0.083, 0.144, 0.165, 0.142; the
cluster rule (`src/laf/confirmatory.py:135-161`); the release contrast
(`src/laf/sensitivity.py:66-85`); the dry-run timeliness counts; the on-time rule; the
stopping rule and the 90 days; the tag time (15:55:01 UTC, from the tag object) and commit;
*L* (`ops/deploys.md:11`); the 33 files of `results/freeze_manifest.json`; the six prior
exposures; the two deviations that the supplement does list.

## 5. Text fixes proposed verbatim

Each changes wording only and no registered content.

1. `manuscript.md:462-464`
   - Old: "A margin of 0.02 therefore lets through a forecaster that is wrong by a factor of
     two everywhere and keeps out a forecaster that knows nothing about the sequence."
   - New: "If the official probabilities are the truth, a margin of 0.02 is therefore larger
     than the expected loss of a forecaster that is wrong by a factor of two everywhere and
     smaller than that of a forecaster that states one constant probability. That is a
     statement about expected losses under an assumption, not about what the test does: in
     simulation the test supports the constant forecaster in about 8% of studies (Section
     4.1), and the generic RJ forecast, which knows the mainshock and nothing else, is
     expected to pass."

2. `manuscript.md:460-462`
   - Old: "one stating double 0.012, one stating a third 0.014, one stating three times it
     0.052, one stating a tenth 0.042,"
   - New: "one stating double 0.012, one stating a third 0.014, one stating a fifth 0.025, one
     stating three times it 0.052, one stating a tenth 0.042,"
   - And add after the sentence that ends "at least 0.031." : "In development the primary
     model's stated probability was at or below the official one in 88% of its answers and a
     fifth of it at the median, before the clip."

3. `manuscript.md:55-57` and `manuscript.md:688-690`
   - Old (first): "the model is within the margin of the official forecast and so is the
     generic model, a forecaster as good as a calibrated generic model, with no claim of skill
     specific to a sequence;"
   - New: "the model is within the margin of the official forecast and so is the generic
     model: the test does not separate the two, and there is no claim of skill specific to a
     sequence;"
   - Old (second): "so support would show a forecaster as good as a calibrated generic model,
     not skill specific to a sequence."
   - New: "so support would show a forecaster that this test cannot separate from the generic
     model, not skill specific to a sequence; the direct comparison of the two is contrast
     S4."

4. `manuscript.md:59-61`
   - Old: "If A is inconclusive, under either label: nothing in either direction; the estimate
     and its interval are reported, and the abstract says the comparison with the official
     forecast was inconclusive."
   - New: "If A is inconclusive: no statement about the margin in either direction; the
     estimate and its interval are reported, and the abstract says the comparison with the
     official forecast was inconclusive. If the label is "inconclusive, worse than the
     official forecast", the abstract adds that the interval lies above 0."

5. `manuscript.md:144`, after "that the model's vendor documents."
   - Add: "This test is retrospective. The primary model is not part of the prospective arm,
     which follows two newer models and is reported without a verdict."

6. `manuscript.md:327-328`
   - Old: "Each item was sent three times, and a model's score in a cell is the mean over its
     three answers, which estimates the expected score of a single answer."
   - New: "Each item was sent three times, and a model's score in a cell is the mean of the
     three answers' scores (not the score of their mean probability), which estimates the
     expected score of a single answer and so counts the spread between answers against the
     model."

7. `manuscript.md:333-334`
   - Old: "the loss of a coin flip against a certain outcome;"
   - New: "what a forecaster stating one half loses against one that states the outcome with
     certainty; it is added to the official forecast's score in that cell whatever the
     outcome, so it is severe in a cell without an event and mild in a cell with one;"

8. `manuscript.md:446`
   - Old: "the power available is the reason."
   - New: "the level was chosen when the simulated power was 0.42 (count score, margin 0.10;
     Table S1). At the final score and margin it buys little: with the primary model's
     development effects the simulated power is 3% to 7% at 0.025 and 4% to 11% at 0.05."

9. `manuscript.md:508`, after "with effects like the constant control's."
   - Add: "At a nominal 0.025 the three figures are 0.031, 0.030 and 0.062, all above the
     nominal level. The error rate hardly responds to the level: it comes from samples that
     hold too few of the rare sequences with a large aftershock."

10. `manuscript.md:618`
    - Old: "Cells: a subset of windows that do not overlap;"
    - New: "Cells: a subset of windows with less overlap (every day window, the week windows of
      the first, 7-day, 14-day and 28-day issues and the month window of the first issue; the
      first issue keeps its three nested windows);"

11. `manuscript.md:613-617`
    - Old: "Strata, from none of which a claim is made in the title, abstract or conclusions:
      time since the mainshock (under 1 day, 1–7 days, later; [...]); and, as estimates without
      a verdict, mainshock depth"
    - New: "Strata, all reported as estimates without a verdict, and from none of which a claim
      is made in the title, abstract or conclusions: time since the mainshock (under 1 day, 1–7
      days, later; [...]); mainshock depth"

12. `manuscript.md:805-807`
    - Old: "and when a monthly budget reserve was exhausted the second live model was dropped
      first, so its missing forecasts cluster in busy months"
    - New: "and each vendor's monthly reserve was spent in a fixed order (for
      `claude-opus-5-5` the matched item before the strict one), so forecasts missed for
      budget fall in busy months"

13. `manuscript.md:536-537`
    - Old: "Beside the mean I report the 10% trimmed mean and the median of the sequence
      effects with bootstrap intervals,"
    - New: "Beside the mean I report the 10% trimmed mean (a tenth of the sequences removed at
      each end) and the median of the sequence effects with 95% percentile bootstrap
      intervals,"

14. `manuscript.md:578-579`
    - Old: "The OpenTimestamps proofs show that a record existed, not when to within the
      30-minute margin."
    - New: "The OpenTimestamps proofs show that a record existed, not when to within minutes."

15. `supplement.md`, after entry 2 of Section S3
    - Add: "3. **7 December 2026, 10:25.** Two OpenAI batches that are not test A's, the
      primary model on the forward-excluded candidates and `gpt-6.1-sol`'s descriptive batch,
      were sent before test A's remaining parts, against the protocol's order (test A's
      batches first). The month's remaining OpenAI room could not hold test A's next part, and
      from March 2027 these two would have had no room. No code, prompt, item or analysis
      changed, and the answers stay unscored until both gates open."

## 6. What I did not cover

- Nothing under `runs/` or `data/` was opened, and nothing was executed: no number in this
  report is recomputed from data. The figures I add myself are marked as my calculation
  (the 0.18 in M2, the range for the check on the reference in M1, the word count).
- The size and power simulations were read from the cited table, not rerun.
- `references.bib` was not checked entry by entry, and no literature search was made. My
  remarks on non-inferiority practice rest on the two sources the manuscript already cites
  and on general knowledge.
- The seismology: the ETAS reimplementation, the generic RJ parameters, the catalog rebuild,
  the choice of regions and of the M>=5 target were not reviewed beyond their statistical role.
- The prospective pipeline's code was read only for sealing, the on-time rule and the budget
  order. The detector, publication, the time stamps and the OSF registrations were not
  examined.
- The hierarchical model, the count-score reconstruction (`src/laf/countdist.py`) and the
  diagnostics code were not read.
- Table S1 was spot-checked only (Section 4).
- I did not read anything under `docs/proposals/` or `docs/reviews/`. A directory listing
  showed me the names of three files in `docs/reviews/`; I opened none. The preregistration
  itself summarizes what earlier reviews proposed (for instance
  `preregistration-v2.md:1045-1048`), so I know that a retention-of-effect design and an
  estimate-only primary analysis were raised before and declined; my M1 and M3 were reached
  from the manuscript and the simulation table, and they ask for text and exploratory
  additions, not for that change.
