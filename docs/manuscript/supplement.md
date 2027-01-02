---
bibliography: references.bib
link-citations: true
---

# Supplement to "Can general-purpose language models forecast aftershocks?"

Section numbers without an S refer to the main text.

<!-- Draft. Section and table numbers are cited from docs/manuscript/manuscript.md. The
sensitivity, secondary and descriptive tables of the registered analysis join this file
after the analysis. -->

## S1 Prior exposure to confirmatory data before the freeze

Before the freeze, no confirmatory forecast was scored. The work on confirmatory sequences
was fetching data, rebuilding catalogs, building prompts and computing baseline forecasts,
with the six exceptions below, which the protocol lists as prior exposure.

1. The catalog check of Section 2.4 compared official observation counts across product
   versions, and a later version's count holds part of the outcome of an earlier window.
2. A dry run of the prospective detector tracked new official versions of some October 2026
   candidates; only its timing logs were read.
3. Two paid end-to-end checks of the prospective pipeline, on 2 and 12 November 2026, each
   produced 12 answers from the two live models for a dry-run version of one candidate: the
   first a candidate of test B's retrospective part, the second one of the primary test's set
   as well. Neither version is in the frozen data, and the answers were checked for form and
   never scored.
4. Of the foreshock and aftershock exclusions I viewed aggregate counts and, on 1 November
   2026, the identities of the three events excluded by the forward-looking half of the rule
   (Section 2.2): I know that a larger event followed each within a year, inside its circle,
   and nothing else about their outcomes.
5. The revision of the protocol on 11 November 2026 used counts on the candidates' forecast and
   sequence tables that involve no catalog, observed count or score: the distribution of the
   official probabilities and quantiles, the baselines' probabilities, the expected loss of
   simple forecasters if the official probability were the truth, the official model type by
   issue time, the median circle radius, how many mainshocks precede the primary model's
   release, and the mainshock magnitudes (61 of the primary test's 89 are M5.0 to 5.4, none
   M6.5 or larger). These counts set the choice of the primary score, the meaning of the margin and the
   informative-sequence threshold, and are quoted where they are used.
6. On 12 November 2026 a review of a draft of this paper, and my check of it, counted on the
   same tables the primary test's sequences by region, depth, network, magnitude type and
   completeness magnitude, the spread of the circle radii and of the first version's delay, and
   how many of its mainshocks have another within 20 to 100 km and 30 days. The reviewer's
   script loaded a table that also carries the official products' observation counts and
   reports that those columns were neither printed nor used.

**The freeze, the registration and the seal on outcomes.** The protocol for the confirmatory
stage was frozen as a pre-registration at the commit tagged `prereg-v2` (commit `ba1eced2`,
tagged at 15:55 UTC on 3 December 2026). The same day I registered three things on the Open
Science Framework [@Newton_2026]: the protocol, the manifest that lists the SHA-256 of the 33
frozen files with one hash over them, and three OpenTimestamps proofs of that manifest. The
registration became public when it was approved the next day and keeps its registration date.
The frozen material is the protocol, the prompt templates, the package versions, the analysis
code, the candidate sequences with their forecast items, the data manifest, and the baseline
forecasts, which were computed before any outcome was unsealed. The code
enforces the split. Outcome counts of confirmatory sequences are written as nulls until
two conditions hold: the freeze tag exists, and a second tag records the end of the prospective
arm and 90 days have passed since then (Section 2.9). No confirmatory score or test was
computed before that date, so no interim result could shape the analysis. Changes after the
freeze are listed with their time, reason and expected effect in Section S3 and in the
repository's deviations log.

## S2 Design decisions made after a development result

**Table S1.** Design decisions made after a development result, in order; all dates are in
2026. No confirmatory outcome was used for any of them (Section S1 lists what was seen of
the confirmatory data). Estimates are the primary model's mean $dS$ in development, in nats
per cell. Power is the share of simulated studies in which the primary hypothesis (A) is
supported.

| Date | Decision | Known at the time | Effect on the development estimate or power |
|---|------|------|-----|
| 30 Oct to 1 Nov | Reasoning settings (Table 1): the highest that answered reliably in a pilot. | Three pilot calls per setting on development items: validity, output tokens and cost. `gpt-5.1` at `high` was cut off in 3 of 3 at a limit of 16,000 output tokens, half the study's, and runs at `medium`. | Not measured. |
| 31 Oct | One-sided non-inferiority instead of two-sided equivalence. | The primary model's first development run (18 sequences, count score): at M≥4 it beat the official forecast by 0.062 nats per cell, which fails a two-sided test. | A model better than the official forecast no longer fails. |
| 31 Oct | A margin of 0.10 on the count score. | The same run. A factor-of-two error in the expected count cost 0.063 nats per cell on 39 development sequences and 0.30 on the registered ones. | Power for (A) at a level of 0.025, by a normal approximation: 0.12 at a margin of 0.05, 0.62 at 0.10, 0.95 at 0.15. |
| 31 Oct | The mean of sequence effects stays the estimand. | The same run: mean +0.042 per sequence, 10% trimmed mean −0.014. | The trimmed mean, which favored the model, is reported beside the mean. |
| 31 Oct | The bootstrap-*t* bound instead of the percentile bound. | A simulation from the same effects (one sequence in 18 at +1 nat), at a nominal 0.025: the percentile bound erred 0.15 of the time at 33 sequences and 0.05 at 88; the bootstrap-*t*, 0.15 and 0.02. | Power for (A) at 0.05: 0.42. |
| 31 Oct | Test (A) alone is primary, at one-sided 0.05. Test B, until then co-primary under a Holm correction (first step at 0.025) and described as the paper's thesis, becomes secondary. | The development effects of both models, and the size simulation: 0.14 at 33 sequences for any test. | Power 0.42 for (A) and 0.64 for B; a first 0.45 for (A) came from a run that no command recorded. |
| 11 Nov | Primary score: the stated probability, not the count through nine quantiles. The final prompt adds the probabilities. | A review of the design, and counts that use no outcome: all nine official quantiles are zero in 71% of cells. The development rerun (39 sequences) preceded the decision. | +0.017 on the new score. On the count score the new prompt moved three models by at most 0.005 and `claude-sonnet-4-6` by 0.14. |
| 11 Nov | Margin: 0.02 proposed, 0.05 adopted, 0.02 restored the same day. | The proposal came before any answer to the final prompt [TBD: whether the proposal made 0.02 conditional on the rerun; the protocol does not record its wording]. The other two steps came after the rerun, with +0.017 known. | (A) is supported in 23% to 55% of simulated studies at 0.05 and in 4% to 11% at 0.02 (95% to 99% at 0.10). Under the count score and a margin of 0.10 the power had been 0.42. |
| 11 Nov | Invalid answers: a fixed $\log 2$ instead of the worst baseline score in the cell; then, in the same sitting as the margin's restoration, invalid only without a usable M≥5 probability. | Under the first rule a forecaster that never answers scored +0.0975 in development. The rerun's three invalid answers, all the primary model's, each held a usable probability. | +0.019 to +0.017, against a margin of 0.02. |
| 11 Nov | Negative controls: `claude-sonnet-4-6` dropped; the rule of thumb, then a constant 0.041. | With the final prompt the first control's development result was no longer worse than the official forecast. The rule of thumb can hardly be supported. The constant is the development base rate (22 of 536 cells) and scores +0.021 (−0.030 to +0.099). | None on (A). The constant is supported in 8% of simulated studies. |
| 11 Nov | Informative sequences: selected by the generic RJ probability (at least 0.10), not by the official mean count (at least 0.5). | Counts that use no outcome: the earlier rule kept 5 of 89 sequences; the new one keeps 49. | None on (A). |
| 11 Nov | B, S1 and S2 are reported without a verdict. | Simulated sizes of 0.14 to 0.17 at 23 and 33 sequences. | None. |
| 12 Nov | After a review of this paper's draft the primary test stays. Added: the report on the reference's own effect, the bound at 0.025, the depth and region strata, the cluster-block bootstrap and the release contrast. | The development results above, and counts on mainshock metadata. | None. |

**The pilots.** Reasoning settings were fixed on development items before the freeze (Table 1)
by pilots; for `gpt-5.1` and `claude-sonnet-4-6` a higher setting used up the pilot's output
limit before giving an answer. For `gpt-5.1` that limit was 16,000 tokens, half the study's
(Table S1).

**The margin.** I report how the margin was reached, because part of it happened after
development results were known: 0.02 was proposed before any model had answered the final
prompt; after a development run a margin of 0.05 was adopted for a few hours, anchored on the
deficit of the rule of thumb; a second review of the same kind showed that anchor to be an
artifact of the clip and that 0.05 would admit the constant forecaster; and 0.02 was restored,
with the primary model's development estimate (+0.017) known. It replaced a margin of 0.10 on
the count score (Table S1).

## S3 Changes after the freeze

This section lists every entry in the part of the repository's deviations log that belongs to this
protocol (tag `prereg-v2`), once each, with its time (UTC) and expected effect; the log has the full
text and the reasons. Two later entries stand in the log's part for the earlier protocol (tag
`prereg-v1`) and are not numbered here: a security change to an automatic check of the repository
(13 December 2026), with no effect on any analysis, and the follow-up of the Panama sequence that
the earlier protocol sets (15 December 2026), reported apart from its registered results. In this
section S1 to S5 name the protocol's tests, not sections of this supplement. Numbers follow the
order of the log. Each entry was made before any confirmatory outcome was unsealed. No prompt, item
or sealed forecast was changed. The score, margin and bound of test A are as registered; two
readings in entry 4 and the outcome fetch in entry 10 can touch its cells or answers, and are marked
there. The entries are in two groups: departures from the protocol, which are what this paper calls
deviations, and readings of points that the protocol leaves open, among them the choices made in
programming an analysis that the protocol promises. A change to what the frozen code would have done
with a forecast, an answer or an outcome also counts as a departure, even where it follows the
protocol's text; code that only adds a promised analysis does not. An entry that holds matter of
both groups stands among the departures. One entry, a look at collected data that changed nothing,
stands by itself at the end.

**Departures from the protocol**

**Entry 1, 3 December 2026, 17:13, before *L*.** The monthly reserves of the live models were
doubled, from 20 to 40 USD for the Anthropic model and from 25 to 50 USD for the OpenAI model,
because the detector's dry run had issued 62 to 70 versions a month against the 42 the plan assumed.
Effect: fewer answers missed for budget, so more cells for S2, S5 and the secondary sequences; test
B's definition is unchanged. The entry first said that test A's batches still fit under the caps; a
correction the next day showed that this had used the wrong estimate, which led to entry 2. *Here
because the protocol's cost plan states the smaller amounts.*

**Entry 2, 4 December 2026, 12:33.** The OpenAI cap for February 2027 was raised from 100 to 150
USD. With the reserve doubled by entry 1, the registered caps left 250 USD for batches estimated at
274 USD, so part of test A's batches might not have been sent before the primary model's 1 March
2027 deadline. Effect: by the runners' estimates, all of test A's batches can be sent in time; their
items and analyses are unchanged. *Here because the protocol states the cap.*

**Entry 3, 7 December 2026, 10:25.** Two OpenAI batches that are not test A's were sent before test
A's remaining parts, because the monthly caps would have left them no room later. Effect: none on
any result. *Here because the protocol says "test A's batches first".*

**Entry 4, 23 December 2026, 00:31.** An audit compared the protocol with the code at the freeze. It
found test A's primary path built as registered, apart from the settling rule below, and eight
places where text and code differ or the text leaves a case open; the entry fixes one reading for
each and lists eight promised pieces without code. Four readings keep the code, the last of them in
part, against a registered text:

- the 21 days after which a window counts as settled run back from the end of the sequence's
  catalog, at most 90 days after the mainshock, and not from the outcome snapshot as Section 4 of
  the protocol says (its Section 5 agrees with the code). A first official version issued later than
  about 38 to 41 days after its mainshock loses its month window, then its week window (from about
  day 62) and its day window (from day 68), for every forecaster alike. This decides cells of every
  test, test A included;
- a live forecast that the detector builds late, after a failed first try, is kept and scored,
  although the protocol says that missed items are "never backfilled". By the date of the entry it
  had not happened;
- the live ETAS refit always takes its minimum magnitude from the date rule, where the registered
  design takes it from the official version; this touches only the comparisons with ETAS and, in the
  count-score rows, the penalty of an invalid answer;
- of a live forecast without a baselines record, which the frozen code would have skipped whole, the
  forecast on our own windows is still not scored, although the protocol says that every released
  forecast is. Its forecast on the official windows is scored (entry 9).

The other four say how to treat a live forecast whose official version is rejected later, a decision
to exclude made twice, a revised origin time, and an OpenAI response with the status `failed`. The
last also covers the retrospective batches, test A's included: such a response is sent again and is
not an invalid answer. Effect: none on any number so far, because no confirmatory score had been
computed. *Here because of the four readings that keep the code against a registered text.*

**Entry 5, 25 December 2026, 20:30.** An outage stopped the detector for almost four hours, in which
the catalog was not polled every 10 minutes as the protocol says, and emptied its local state file.
The file was rebuilt from the detector's own log and the published inclusion decisions; one line of
that log is lost. No scheduled forecast was missed. Other gaps in polling are reported with the
results. *Here because the gap in polling departs from the letter of the protocol, although no rule,
code or analysis changed.*

**Entry 7, 30 December 2026, 11:18.** After the catalog magnitude of one live mainshock was revised
from M5.6 to M5.3, the detector issued a second "first" forecast on day 10 (the cause is inferred
from its log and the code). Such an extra forecast does not count in test B or S2 to S5; it is
listed, and an added row gives test B with it included. The rule holds for every later case of the
kind. Effect: one live forecast that was on time, and that the frozen code would have counted, is
left out. *Here because it leaves out a forecast that the frozen code would have counted, a choice
made after the forecast was issued and knowing that it was on time, although no answer, score or
outcome was looked at.*

**Entry 8, 30 December 2026, 11:34.** The code for entry 7 and for one reading of entry 4. A live
cell whose official version is rejected later by the event check is now scored against the
probability which that version published; the frozen code would have dropped it without listing it.
If that version's own product cannot be read, the cell is still left out, now listed with that
reason. A forecast is extra if the registered schedule, applied to the sequence's own forecasts,
does not pick it and an earlier one had another mainshock magnitude; a first forecast that came
late, or one after a revision that fills an empty target day, counts. Effect: no number has been
computed, but the first rule already bears on the four earlier forecasts of entry 7's sequence,
which the frozen code would drop. *Here because it changes which live cells the frozen code would
have scored.*

**Entry 9, 30 December 2026, 22:21.** The code for three readings of entry 4. A released live
forecast without its baselines record counts in test B if it was on time, where the frozen code
would have skipped it; its forecast on our own windows is not scored, although the protocol says
that every released forecast is, and it is absent from S3 and S4. The origin time at first detection
decides whether a sequence is prospective; the protocol does not say which origin time, and the
frozen code used the one in the first scored forecast. An OpenAI response with the status `failed`
is a failed delivery, where the frozen code would have scored it as an invalid answer. Effect: none
on any number so far. *Here because of the unscored forecast and because it changes what the frozen
code would have done.*

**Entry 10, 30 December 2026, 23:51.** Six of the eight pieces named in entry 4: the trimmed mean,
median and hierarchical model for test B's two parts; invalid answers by stratum and event for the
prospective answers; the rates of two probability warnings, over valid answers only; the on-time
share by slot; an outcome fetch that accepts a sequence whose catalog ID changed, where the frozen
code stopped (this can concern a sequence of any test, test A included); and a check by which the
recall probe refuses confirmatory mainshocks. Among the choices that are ours: the intervals of the
trimmed mean and the median resample the two parts separately (the protocol says only "with
bootstrap intervals"), or all sequences together if a part has fewer than two; the hierarchical
model has no term for the part; and in the table by slot an official version rejected later keeps
its slot and an extra forecast has a row of its own. Effect: none on any number so far. *Here
because the new outcome fetch does what the protocol says but changes what the frozen code would
have done; the rest are promised pieces with choices that the protocol leaves open.*

**Entry 13, 31 December 2026, 12:29.** Four sensitivity analyses of test B's prospective part, for
which the protocol does not say how they apply to a live forecast. In the non-overlapping subset a
live forecast is named by the scheduled slot it fills; one that fills no slot keeps only its day
window. The match with the official count uses the catalog the model was shown. In the row that
resamples neighboring mainshocks together, clusters are formed over both parts of test B. The
protocol says that test B resamples its two parts separately; in this row they are not. In one of
the six rows of the count score, the one with full distributions, nine quantiles of the live ETAS
refit stand in for the simulated histogram that the protocol names; this can change only the penalty
of an invalid answer. A forecast without its baselines record is left out of all six. Effect: none
on any number so far. *Here because of the last two analyses; the first two are readings.*

**Readings of the protocol**

**Entry 11, 31 December 2026, 00:59.** The counts of sequences and cells that dropped out, with the
reason for each; scheduled forecasts never issued are listed apart, and a live cell counts as lost
also when its forecast was not on time or was an extra one. Effect: none on any score. *Here because
the protocol asks that the attrition of sequences be reported and that late, missed and failed live
items be listed, but does not say how lost cells are counted.*

**Entry 12, 31 December 2026, 12:20.** The sensitivity and scoring rows with the prospective answers
of test B and S2, with four readings (for example, the margins of 0.05 and 0.10 have no row, because
test B carries no verdict). The diagnostics of the count quantiles, which the entry names as not
built for the prospective answers, are entry 14. Effect: none on any number so far. *Here because it
only adds promised analyses, with choices that the protocol leaves open. It stood among the
departures until entry 14.*

**Entry 14, 31 December 2026, 18:55.** The diagnostics of the count quantiles for the prospective
answers, which the protocol lists (how often the log floor binds, the cells above the 97.5%
quantile, N-test, PIT, information gain). Three choices are ours: the live forecasts have a table of
their own and are not pooled with the batches; the cells are those of test B's prospective part and
of S2, each model on its own, the official forecast and the baselines once per cell of either; and
an issue published without its baselines record keeps the model's and the official forecasts.
Effect: none on any number so far. *Here because it only adds a promised analysis, with choices that
the protocol leaves open.*

**Neither a change nor a reading**

**Entry 6, 27 December 2026, 20:00.** Four counts, made once, on the eleven batches collected by
then and the frozen input tables; test A's last three steps and the live arm are not covered. Every
request has one result, no answer has an unexpected stop reason (complete, cut off and refused all
count as expected, and how the answers divide among them was not looked at), and every answer names
the requested model. The check of official versions rejected 1.0% of them in the main snapshot and
8.2% in the supplementary one, where the protocol gives about 1% of issue times. No official version
revealed a minimum magnitude for the ETAS refit, so every row used the date rule. No answer text and
no outcome was read. *By itself because it is a look at collected, unscored data that the protocol
does not mention; it changes no analysis.*

## S4 Catalog reconstruction, prompt and requests

This section holds in full the paragraphs that Sections 2.4 and 2.5 give in short.

**The rebuilt catalog.**

Every forecaster is given what the official forecast had, as closely as it can be rebuilt: the
mainshock and the catalog of events in the forecast circle with origin time before the
information cutoff. In the retrospective arm that catalog is rebuilt as it stood at the cutoff.
ComCat keeps every version of every origin with the time at which it was indexed; for each
event I kept the versions indexed by the cutoff and took the preferred origin among them. As a
check, each official ETAS and RJ product records how many events above several magnitudes it
had fetched. On 194 of the 195 candidates the catalog rebuilt at each product's creation time
reproduces those counts exactly in 99.05% of 23,264 checks, against 96.85% for the catalog as
it stands today. The forecasters' catalog is rebuilt at the information cutoff, which is
earlier than the creation time where a product's first window starts before the product was
created; the check does not cover that difference. The observation counts of a later version
hold part of the outcome of an earlier version's windows, so this check is listed among the
prior exposures (Section S1). In the prospective arm the catalog is the one fetched when the
official version is detected.

Six gaps remain and are not corrected. Events that existed at the time and were later deleted
cannot be rebuilt, and neither can events that have since been revised below M3.0 or relocated
outside the catalog query, which reaches at least 1.5 times the circle's radius. The
mainshock's location, depth, magnitude type and place name in the prompt are those of the
catalog snapshot; only its magnitude is the official version's. An official version is matched
to its event by today's mainshock magnitude and location, which matters at about 1% of issue
times. Settings that an analyst chose inside an official product are not available to any other
forecaster. In the prospective arm the catalog fetched at detection can hold events and
revisions indexed after the official forecast was computed. And the prompt lists the catalog
from M3 without saying where it is complete: the regional completeness magnitude of the
official model is 3.5 for 47 of the primary set's 89 sequences, 4.6 for 39 and 3.0 for 3, so
for 86 of them the absence of small events from the list is not evidence of quiet, and the
model is not told.

**The request.**

The unit of the study is a single answer to a fixed request. The request is a call to the
vendor's programming interface with a system prompt that casts the model as a statistical
seismologist, a JSON schema for the answer, a fixed reasoning setting and the catalog of
Section 2.4; it is not a conversation in a consumer chatbot. All requests were made without
sampling parameters, tools, prefilled answers or server-side fallbacks, to the vendors' own
endpoints. Retrospective requests went through each vendor's batch interface and prospective
ones through synchronous calls, streamed for the Anthropic model. The answer schema also holds
a free-text note, asked to be at most two sentences, which is not scored. The model identifier
returned with each answer was logged; in the retrospective runs an answer from a model other
than the one requested was invalid.

**The prompt.**

The prompt states the mainshock, the forecast circle, the issue time and the windows, and lists
the catalog of M≥3 events in the circle from 7 days before the mainshock to the information
cutoff (the 800 most recent events, with daily counts for the whole period when there are
more). It asks, for each window, for nine quantiles (2.5, 5, 10, 25, 50, 75, 90, 95 and 97.5%)
of the number of earthquakes of M≥5, M≥4 and M≥3, and for the probability of at least one
earthquake of M≥3, M≥4, M≥5 and M≥6. The system prompt tells the model that its probabilities
and quantiles will be scored with proper scoring rules, that it has no tools, and that nothing
after the issue time is known. For the quantiles that statement refers to the log-scale
quantile score registered for the first stage, a sensitivity analysis here; the count score of
Section 2.7 is not a proper score of the reported quantiles alone. The model is told neither
where the catalog is complete (Section 2.4) nor that probabilities are clipped before scoring
(Section 2.7). The wording was fixed on development items; a paraphrase of it is run as a
robustness check. Each item was sent three times, and a model's score in a cell is the mean of
its three answers' scores (not the score of their mean probability), which estimates the
expected score of a single answer and so counts the spread between answers against the model.

## S5 Invalid answers and failed requests: the full rule

For the primary score an answer is invalid in a window when it gives no usable probability of
an M≥5 earthquake there: a refusal, an answer cut off at the output limit (32,000 tokens), text
that cannot be parsed, a probability that is missing or outside [0, 1] or, in the retrospective
runs, an answer from another model. An invalid answer is not dropped. It counts as a score
difference of $\log 2$ (0.69 nats), the loss of a coin flip against a certain outcome; an
invalid rate of 3% would alone use up the margin of Section 2.8. No fixed penalty is both mild
and unable to help a model, so three registered analyses vary it: the worst possible score in
place of $\log 2$, invalid answers left out, and a stricter rule under which a defect anywhere
in the answer makes it invalid. That stricter rule was the registered one until the development
run with this prompt; the change and its effect are stated in Section 4.1 and Section S11. If
the verdict differs between $\log 2$ and the worst possible score, I report the result as
depending on how invalid answers are handled. For every other target the whole answer must be
valid. In the count-score analyses an invalid answer takes the worst score in its cell among
the official forecast and the four baselines. In the Brier-score analysis an invalid answer
takes the worst Brier score, 1. On the strict items of Section 2.9, which have no official
forecast, it scores $\log 2$ itself. In the comparisons with the baselines (S3 and
S4) it is given the official forecast's score plus $\log 2$; the protocol does not state this,
and the frozen code does it. Invalid rates are
reported per model and arm, by time since the mainshock and by whether an M≥5 earthquake
occurred in the cell. Only a failure to deliver any answer counts as a transport error. In the
retrospective runs such a request was sent up to ten times in all. In the prospective arm a
call was attempted up to four times in a row, and a call that still failed was not sent again.
Persistent failures are listed and left out of the estimate, so a cell with no delivered answer
drops out.

## S6 The baselines, the ETAS refit and its checks

1. *Rule of thumb.* The number of M≥5 events in the circle since the mainshock, the mainshock
   itself not counted, extended with an Omori decay with *p* = 1 and *c* = 0.05 days, Poisson
   counts, and a Gutenberg–Richter *b* of 1 for the other magnitudes.
2. *Generic RJ.* The RJ model with the USGS generic parameters for the tectonic regime of the
   epicenter [@Page_2016; @Garcia_2012], taken from the operational code, including the
   between-sequence spread of productivity. It uses nothing about the sequence but the
   mainshock.
3. *RJ refit.* Maximum-likelihood Omori–Utsu parameters from the M≥4.95 events of the sequence,
   starting when the catalog is complete at that magnitude under the time-dependent
   completeness model of @Page_2016, with the generic forecast as the fallback below 10 events.
4. *ETAS refit.* A reimplementation of the Bayesian ETAS model in the USGS operational code
   [@Barall_2025; its public forecasts are evaluated in @van_der_Elst_2022]. I found no paper
   that describes this model's fitting in full, so the reimplementation follows the code; the
   formulas, each with the source file and line it comes from, are in the repository. It is
   refitted at each issue on the as-of catalog and forecast with 10,000 simulated catalogs. Its
   completeness magnitude and b-value are those of the official product where that is an ETAS
   product; where it is an RJ product (463 of the primary set's 472 issue times) they are 4.95
   and 1, so only events of M≥4.95 enter the fit. On identical inputs the reimplementation
   reaches the same posterior mode as the USGS code in 5 of 5 test issues, with forecast
   quantiles within that code's own run-to-run noise. I also ran it on the catalog as it stood
   at each official issue. Its forecasts then agree with the published products within
   simulation noise for three of five development sequences. The other two were issued with an
   analyst's non-default settings, and with those settings they agree as well.

All four were computed and their hashes frozen before any outcome was unsealed. The RJ refit is
seldom a forecast of its own. It falls back to generic RJ where the as-of catalog holds fewer
than 10 events of M≥4.95, and it equaled generic RJ in every development cell; where that
holds, the four forecasts are three distinct ones.

## S7 The count score through nine quantiles, and the clip

The count of aftershocks was the primary target in an earlier draft of the protocol and is now
a secondary one. An LLM gives nine quantiles of the count, not a distribution, so a
distribution has to be built from them: I interpolate the cumulative distribution of a
continuous latent count monotonically [@Fritsch_1980] through the quantiles on a logarithmic
scale, with a power-law upper tail, and every forecaster, the official forecast included, is
reduced to the same nine quantiles and rebuilt the same way. The probability that the rebuilt
distribution gives to the observed count is floored at $10^{-6}$ before the logarithm is taken.
The reconstruction is the scorer's, so this is not a proper score of the reported quantiles
alone. A review of the design before the freeze, by an LLM agent instructed to act as a hostile
referee (Section 4.1), showed what it costs on moderate sequences: in 71% of the primary test's
cells all nine M≥5 quantiles of the official forecast are zero, and the reconstruction then
gives every forecaster the same distribution, whatever it believed. Nine zero quantiles can say
no more than that the probability is at most 2.5%, and the official probability in the primary
test's cells has a median of 0.8%. The count score is still reported, because a distribution of
counts holds more than the probability of at least one event; in earlier tests on California
seismicity, ETAS models scored on their full count distribution did better than the same models
reduced to a mean and a Poisson assumption [@Nandan_2019].

**The clip.** The clip decides part of the score, and I state how much. The official
probability is at or below 0.001 in 15% of the primary test's cells. In development the
probability stated by the primary model was at or below 0.001 in 49% of its answers; before the
clip it was at or below the official probability in 88% of answers, and a fifth of it at the
median. In those cells the scorer uses 0.001, and the models are not told that it does. Clips
of 0.0001 and 0.01 are registered sensitivity analyses, without a verdict because the margin is
set for a clip of 0.001. The primary model's development mean is +0.009, +0.017 and +0.022 nats
per cell at clips of 0.01, 0.001 and 0.0001: it moves with the clip and exceeds the margin of
Section 2.8 at the smallest.

## S8 Simulated size and power

**Controls.** Four registered analyses say what a result on (A) can mean. The *generic-model
check* runs the same non-inferiority test for the generic RJ forecast on the same cells; if
generic RJ is also non-inferior, the result is reported as unable to separate the model from
a generic default. I expect that clause to apply: on development data the generic RJ
forecast's mean $dS$ is −0.009 (90% interval −0.155 to +0.014), and it is supported in 99%
of simulated studies of 89 sequences if that is its true difference and in 70% if the true
difference is 0. Earlier drafts called this check assay sensitivity, which it is not: in the
trial literature that term means a trial's ability to distinguish an effective treatment
from a less effective or ineffective one [@ICH_2000, section 1.5]. Two *negative controls*
are tested exactly as a model would be and are predicted not to be supported, which an
inconclusive result also fulfills: the rule of thumb, and a constant probability of 0.041 in
every cell (the share of scored development cells with an M≥5 earthquake). If either is
supported, a supported (A) could not tell forecasters apart, and no claim rests on it. *The
reference's own effect*: a non-inferiority result means something only if the reference is
itself better than a forecaster that knows nothing, and on development data that is not
shown: the constant control's mean $dS$ is +0.021 (90% interval −0.030 to +0.099). Whatever
the result of (A), I therefore report whether the lower bound of that difference is above 0;
if it is not, no claim rests on a supported (A). The *informative-sequence* estimand gives
the primary estimate and its bound, without a label, on the sequences for which the generic
RJ forecast gives at least a 10% chance of an M≥5 aftershock in the first month, a criterion
that uses no outcome and neither of the two forecasts under comparison. Of the primary set's
89 sequences 49 qualify, and seven lie between 0.101 and 0.103, so the set is sensitive to
the threshold.

Section S11 (The controls) gives the simulated shares of the two negative controls.

**The bound and its power.** The sequence effects are heavy-tailed: in development two of 39
sequences, each with an M≥5 aftershock that the primary model had judged unlikely, carried its
mean. A percentile bootstrap bound then claims non-inferiority too often, so the registered
bound is studentized (bootstrap-*t*) [@Efron_1994]. Its size was simulated before the freeze in
1,000 studies of 89 sequences, drawn from development effects shifted so that the true mean
equals $\delta$. At a nominal 0.05 it is 0.034 with effects like the primary model's, 0.047
with effects like `claude-opus-5-5`'s and 0.083, above the nominal level, with effects like the
constant control's. At a nominal 0.025 the three figures are 0.031, 0.030 and 0.062, all above
that level: the error rate hardly responds to the level, because it comes from samples that
hold too few of the rare sequences with a large aftershock. Each simulated study used 2,000
resamples. Its power is low: with the primary model's development effects, (A) is supported in
4% of simulated studies if the true mean is the development estimate (+0.017) and in 11% if it
is 0. The protocol therefore states in advance that the primary test is expected to be
inconclusive, that an inconclusive result is evidence in neither direction, and that the
finding is then the estimate with its 90% interval, read against the scale given under "The
margin" in Section 2.8. In simulation from development effects the most likely joint outcome is
an inconclusive (A), controls that are not supported and a non-inferior generic model; I then
report the estimate with its interval, the contrast with the rule of thumb and the descriptive
results, and do not present (A) as support.

**Secondary analyses.** (B) `claude-opus-5-5` against the official forecast on its clean
retrospective M≥5 sequences (mainshocks from 1 October 2026 to *L*, from the candidate list and
the supplementary snapshot of Section 2.2) together with the prospective ones, the two parts
resampled separately; B is also reported for each part alone. (S1, S2) The same for
`claude-opus-4-6` on its clean sequences and for `gpt-6.1-sol` on the prospective items. These
three are reported as estimates with 90% intervals and no verdict. For B, at about 33
sequences, the simulated size of the bound at a nominal 0.05 is 0.14 to 0.17 (0.144 with
effects like `claude-opus-5-5`'s and 0.165 with effects like the primary model's; B was
simulated as one sample, not as its two parts), and for S1, at 23, it is 0.14, because a sample
that small can miss the rare event altogether; for S2 it was not simulated, because that
model's development sequences held no M≥5 aftershock. (S3, S4) Superiority of each of the four
tested models over the rule of thumb and over generic RJ, each test at 0.05 with no correction
across models or baselines, and each model's difference from the ETAS refit with a 95%
interval. The contrast with the rule of thumb is the one analysis with power, and its meaning
is limited, because the rule of thumb states a probability of zero in almost every cell. (S5)
The prospective models against the baselines on the on-time strict items of Section 2.9, at the
same level.

## S9 Prospective arm: sealing, budget order, calendar and the dry run

The prospective arm started at a time *L*, 17:58:32 UTC on 3 December 2026, when the detector
was started after the freeze; it committed that time to a public branch of the repository
before its first poll and admitted only sequences with a mainshock at or after *L*. The
detector polled ComCat every 10 minutes for new OAF versions of new M≥5 events (and of the
secondary M4.0–4.9 events), applied the aftershock exclusion and the issue schedule of Section
2.3 in real time, and for each scheduled version built two forecast items: a *matched* item on
the official version's own windows, and a *strict* item whose windows open at the next full
hour at least 30 minutes after detection. The matched item allows a comparison with the
official forecast. The strict item's windows open after detection by design; it is compared
with the baselines, and the on-time rule below is applied to it as well.

For each issue the answers of the live models (`claude-opus-5-5` and `gpt-6.1-sol`, three answers
each) were written to one record and the baseline forecasts to a second. The SHA-256 hash of each
record was pushed to the public branch at once, the push time recorded by GitHub was saved beside
it, and an OpenTimestamps proof was requested for each record. A matched item counts as *on time*,
and enters test B, only if that recorded push preceded the opening of the item's first window. Late,
failed and missed items (a scheduled version that was never forecast, for instance during an outage)
are listed with their reasons, and a missed version was never forecast afterward. A version whose
first try failed could still be built and issued late; it is kept and reported as issued late
(Section S3, entry 4; [TBD: the number]). On-time and late versions are compared on covariates that
use no outcome: magnitude, network or region, time since the mainshock and official model type. The
full forecasts were published after their windows closed, with a notice that they are not official
forecasts.

**The dry run's on-time shares by slot.** In a dry run of the detector from 1 to 12 November
2026 (24 issued versions on 14 sequences, 13 of the versions on secondary sequences), 11
versions were on time: none of 3 first versions, none of 3 at one day, 2 of 3 at three days, 3
of 5 at seven, 3 of 4 at fourteen and 3 of 6 at twenty-eight.

**The evidence of timeliness.** The evidence of timeliness is the push time. The OpenTimestamps
proofs show that a record existed, not when to within the 30-minute margin. The push time was
read from GitHub's activity record by the machine that ran the detector and committed beside
the seal, because GitHub's own record may lapse. After that the claim rests on a file that I
archived, bounded from outside only by the OpenTimestamps proof, to within hours. No
third-party time stamp with finer resolution was taken.

**The budget order.** The live models spent only a fixed monthly reserve per vendor (doubled
before *L*; Section S3). A group of three answers ran only if its worst-case cost fit what was
left of that vendor's reserve, in a registered order: `claude-opus-5-5` on the matched item,
then on the strict item, then `gpt-6.1-sol`. Answers not made for that reason are listed as
missed for budget. Secondary sequences (M4.0–4.9) could use only the first half of each
reserve, so that many small events could not exhaust a month's reserve before an M≥5 sequence
arrived.

**The stop and the outcome snapshot.** An eligible sequence, in the stopping rule of Section
2.9, is one included as a primary sequence at its first detection. The snapshot at *S* + 90
days covers the last 28-day issue, a month window and the settling time.

**The calendar.** Two constraints on the calendar came from the models. `gpt-5.1` is withdrawn
by its vendor on 1 April 2027, and the protocol required all forecasts of the primary test to
be generated by 1 March 2027.

## S10 The registered sensitivity, diagnostic and descriptive analyses

All of the following were registered and are reported whatever their result, the sensitivity
analyses in one table (the table named in Section 2.10); anything else in this paper is
labeled exploratory.

Sequences: all of the primary model's clean candidates including M<5 mainshocks; the three
forward-excluded events; a clean period without the three-month buffer; a clean period that
starts at the model's release date; and the mean $dS$ on a model's sequences before its release
minus that on the sequences after it, with a 90% interval (for the primary model, 62 sequences
before and 27 after). No recall probe was run on confirmatory mainshocks.

Strata, all reported as estimates without a verdict, and from none of which a claim is made in
the title, abstract or conclusions: time since the mainshock (under 1 day, 1–7 days, later; the
official probability has a median of 8.4% in the first day and 0.3% after day 7); mainshock
depth (under 70 km; 70 km or more) and region (Alaska; the Marianas region; elsewhere).

Dependence: the cluster-block bootstrap described below.

Cells: a subset of windows with less overlap (every day window, the week windows of the first,
7-day, 14-day and 28-day issues and the month window of the first issue; the first issue keeps
its three nested windows); the cells where the rebuilt catalog matches the official event count
exactly; settling of 2 days instead of 21; forecast circles of half and 1.5 times the radius.

Answers: the paraphrased prompt; valid answers only; an invalid answer at the worst possible
score; an answer invalid when anything in it is defective.

Margins and level: 0.05 and 0.10; the bound at one-sided 0.025.

Scores: the probability clipped at 0.0001 and at 0.01; its Brier score; and the count score
through nine quantiles (Section S7) with its own variants, namely the log-scale quantile score
registered for the first stage [@Bracher_2021; @Bosse_2023], full distributions for the
official and ETAS forecasts, a negative-binomial upper tail, and score floors of $10^{-4}$ and
$10^{-8}$ with the rate at which each binds.

Only analyses on the primary score at its registered clip carry a verdict; the others give an
estimate and a bound.

Diagnostics per forecaster: the number test of the Collaboratory for the Study of Earthquake
Predictability (CSEP) [@Zechar_2010; @Savran_2022] applied cell by cell, reported as the share
of forecasts whose observed count falls in either 2.5% tail of the count distribution,
probability integral transform histograms for counts [@Czado_2009], and the information gain
per earthquake over the official forecast [@Rhoades_2011], in which an earthquake that falls in
several cells is counted once in each.

Registered as descriptive, without a test: `claude-sonnet-4-6`, the retrospective
`gpt-6.1-sol`, the M≥4 and M≥3 targets, behavioral probes of the models and the effect of
hindsight in the catalog on the forecasts.

The probes change one input of a development item at a time (the mainshock magnitude, the time
since it, the number of earthquakes in the catalog and their pattern in time) and compare how
far the forecasts of `claude-opus-4-6`, `claude-sonnet-4-6` and `claude-opus-5-5` move with how
far the RJ model's does; they use no outcome.

For hindsight, the ETAS and RJ refits and the rule of thumb are run again on today's catalog:
the change in each forecast is reported on every sequence, the change in its score on
development data only.

**The exclusion rule and the forward-excluded events.** I excluded the 49 development sequences
and 10 events that are foreshocks or aftershocks of a larger event, defined as lying within 365
days and within 1.5 subsurface rupture lengths [@Wells_1994] (at least 10 km) of a larger
event. The larger events considered are those with an OAF product and all ComCat events of M≥6
since 1 November 2023, so an aftershock of a smaller event without an OAF product stays in as a
mainshock. That leaves 195 candidates. The foreshock half of this rule uses information from
after the event, since a later, larger earthquake can fall inside the event's own forecast
windows; three events were excluded for that reason alone. The candidate list was kept as
built, and prospective sequences are subject only to the backward-looking (aftershock) half of
the rule. The three are added back in a sensitivity analysis, which adds one sequence to the
primary test: only one of them (M5.5) is an M≥5 mainshock in a tested model's clean period.

**The estimand and the clusters.** The estimand is the mean over sequences of each sequence's
mean $dS$, in nats per cell. It gives a sequence with one cell the weight of a sequence with
many, and it counts the first day after an issue in each of that issue's three nested windows.
Cells of one sequence are dependent (nested windows, successive issues sharing aftershocks), so
the sequence is the unit, and uncertainty comes from a bootstrap that resamples whole sequences
(10,000 resamples, fixed seed). Sequences are resampled as independent, which some are not: by
a reviewer's count from locations and times alone, 23 of the primary set's 89 mainshocks have
another within 20 to 100 km and 30 days. A registered sensitivity analysis resamples clusters
instead (mainshocks of a model's set within 100 km and 30 days of each other, and their
neighbors' neighbors); if its verdict differs, I report the primary result as depending on the
independence of neighboring sequences.

**Beside the mean.** Beside the mean I report the 10% trimmed mean and the median of the
sequence effects with 95% percentile bootstrap intervals, the influence of each sequence on the
result, and a hierarchical model with random effects for sequence and issue and fixed effects
for window and time since the mainshock. The trimmed mean and the median discount the rare
sequences with a large aftershock, which are what matters for hazard: in development the
primary model's median (−0.013) favors it and its mean (+0.017) does not. The hierarchical
model is a robustness check that estimates an unweighted mean over windows and strata, not the
mean of sequence means.

## S11 Limitations fixed by the design, in full

This is the full text of the limitations that Section 4.1 shortens; those not repeated here stand
in full there. They hold whatever the results are.

- **Power.** The primary test is expected to be inconclusive. Its simulated power is 4% to 11%
  with the primary model's development effects, and 39% to 45% with effects shaped like another
  model's. The size of the study is set by the archive of official forecasts, not by the
  margin. The registered finding is then the estimate with its interval.
- **What non-inferiority means.** A supported primary hypothesis says that the model's stated
  probabilities cost less than 0.02 nats per cell against the official ones on this population:
  more than the cost of stating double the official probability everywhere (0.012) or a third
  of it (0.014), and less than the cost of using one constant probability (0.031) or of stating
  three times the official probability (0.052). The margin is thus more lenient to
  under-forecasting than to over-forecasting, it gives away about two thirds of the official
  forecast's expected advantage over that constant, and its level is looser than the usual
  one-sided 0.025 (Section 2.8). On these sequences the generic model is expected to pass the
  same test, so support would show a forecaster as good as a calibrated generic model, not
  skill specific to a sequence.
- **The margin's history.** The margin was fixed before the freeze and before any confirmatory
  score, but after development results. A value of 0.02 was proposed first, 0.05 was adopted
  for a few hours after a development run, and 0.02 was restored when a review showed that 0.05
  would admit a forecaster with no information. The primary model's development estimate
  (+0.017) was known when 0.02 was restored. Results at 0.05 and 0.10 are in the sensitivity
  table. The kind of test, the primary model, the level, the score and the controls were also
  settled after development results; Table S1 lists each change.
- **The invalid-answer rule's history.** The rule that an answer is invalid for the primary
  score only when it gives no usable probability of an M≥5 earthquake was also chosen after the
  development run. Under the earlier rule, a defect anywhere in an answer made it invalid. In
  development that rule touched three answers of the primary model, each with quantiles out of
  order and a usable probability, and the model's mean was +0.019 nats per cell; under the
  adopted rule all three are scored and the mean is +0.017. The earlier rule is a registered
  sensitivity analysis.
- **Small samples and rare events.** The secondary comparisons on about 33 and 23 sequences are
  reported as estimates without a verdict: there the bound's simulated size is 0.14 to 0.17 at
  a nominal 0.05, and a sample that small cannot rule out a deficit that shows only when a rare
  large aftershock occurs.
- **Neighboring sequences.** The primary analysis resamples sequences as independent, and some
  are neighbors in space and time (Section 2.8); the exclusion rule can leave an aftershock of
  an event below M6 without an OAF product in the set as a mainshock. The cluster-block
  bootstrap is a sensitivity analysis and cannot overturn the primary result.
- **The controls.** The rule of thumb states a probability of zero in 96% of the primary test's
  cells, so its score is set by the clip and its predicted result can hardly not happen: in
  simulation it is never supported at this margin, inferior in about 63% of studies and
  inconclusive in about 37%, the label the primary model is also expected to get. The
  constant-probability control is supported in about 8% of simulated studies.
- **Population.** The sequences are those for which USGS published a forecast between November
  2024 and the end of the study, less the ones used for development, and the largest recent
  sequences were all used for development. In the primary set as it stood at the freeze, no
  mainshock is M6.5 or larger and 61 of 89 are below M5.5; 36 are in Alaska, 35 in the Marianas
  region (place names with Guam, Mariana or Micronesia) and 18 elsewhere, 6 of them in or off
  Oregon; 20 are at 70 km or deeper (35 at 35 km or deeper, the deepest at 247 km); 72 were
  located by the global network (`us`) and 19 have a body-wave magnitude (mb); the official
  forecast is a Reasenberg–Jones product at 463 of 472 issue times and the generic one at the
  first issue of 76 sequences; and the official forecast itself expects only about 11 of the 89
  sequences to have any M≥5 aftershock in the first month. For the 61 mainshocks below M5.5 the
  target is an event about as large as the mainshock, a doublet or foreshock more than an
  aftershock. The primary test therefore speaks to automatic forecasts for moderate mainshocks
  with mostly empty windows, 71 of the 89 in two regions, not to the large sequences for which
  an aftershock forecast matters most. Results by depth and by region are registered as
  estimates without a verdict (Section 2.10). Results need not carry over to other regions,
  other catalogs or mainshocks without an operational forecast. These counts use no outcome.
- **Contamination.** In the retrospective arm, cleanliness rests on the cutoffs that the
  vendors document (for the primary model a "knowledge cutoff") and a three-month buffer, and a
  model's effective cutoff can differ from the documented one [@Cheng_2024]. No recall probe
  was run on the confirmatory mainshocks. Of the primary model's 89 sequences, 62 predate its
  public release, and only those can have been in material published before the model existed.
  The difference between the two groups is reported with its 90% interval, and the analysis
  restricted to the 27 after the release is in the sensitivity table, at a sample size where
  the bound's size is not controlled (compare 0.14 to 0.17 at 23 and 33 sequences).
  Contamination would favor the model, the direction that a non-inferiority test rewards. Only
  the prospective arm excludes contamination by construction.
- **Late detection.** The on-time rule removes most early versions from the prospective
  comparison with the official forecast (Section 2.9), so the prospective part of test B holds
  few first-day cells, where the official probability is largest. The evidence of timeliness is
  a push time that my own machine read from GitHub and archived; no third party stamps it more
  finely than hours.
- **Counts in a circle.** The targets are numbers of events in the official circle. The study
  does not test spatial forecasts or magnitudes beyond the thresholds. Almost all circles in
  the primary set have a radius of 10 km (448 of its 472 issue times; the largest is 100 km),
  the order of the location uncertainty of events located teleseismically, and M5.0 is a
  threshold across mixed magnitude types, so whether an aftershock counts can turn on a small
  difference in location or magnitude. Every forecaster is scored on the same outcome, so this
  adds noise, which the radius analyses bound.
- **The clip.** Probabilities are clipped to [0.001, 0.999] before scoring. That replaces the
  official probability in 15% of the primary test's cells and replaced the primary model's
  stated probability in 49% of its development answers. The models are not told of the clip,
  and the primary model's development mean lies on either side of the margin according to it
  (Section 2.7). Clips of 0.0001 and 0.01 are in the sensitivity table.
- **Two forecasts in one answer.** An answer holds a probability of at least one M≥5 event and
  nine quantiles of the same count, and the two can disagree: in development the stated
  probability lay outside the range its own quantiles allow, at some magnitude, in 17% of the
  primary model's answers and in 85% of two other models'. The primary score reads the
  probability and the secondary score the quantiles.
- **Wording.** Adding the probabilities to the prompt changed the count forecasts of one of the
  four models run with both prompts in development by 0.14 nats per cell and left the other
  three unchanged. The paraphrase check runs for two models only, and the paraphrase keeps the
  structure, the order of the requested numbers and the answer schema of the registered prompt.
- **The catalog as it stood.** The rebuilt catalog matches the official event counts in 99% of
  checks, not all; deleted events are missing, and event identities are those of today's
  catalog. USGS analysts may also have had information that never reached ComCat. The prompt
  lists events from M3 and does not say where the catalog is complete, so for 86 of the primary
  set's 89 sequences a model may read missing small events as quiet (Section 2.4).
- **Reproducibility of the models.** The primary model is withdrawn by its vendor in April
  2027. Its answers are archived, but they cannot be regenerated. Only the primary model's
  identifier carries a date. For the others the model name returned with each answer was
  logged: it shows a redirect to another model, not a silent update under the same name.
  Reasoning settings differ between models.
- **One host.** The prospective arm ran on a single machine. Forecasts missed during outages
  are listed and were not backfilled, and each vendor's monthly reserve was spent in a fixed
  order (for `claude-opus-5-5` the matched item before the strict one), so forecasts missed for
  budget fall in busy months (their count is in Section 4.1).

## S12 Related work

The introduction names the work this study rests on. This section places it among its neighbors.
Several of the works cited are preprints.

**Forecasting aftershocks.** Public forecasts of aftershocks are older than the operational system
tested here: daily maps of the chance of shaking were computed for California two decades ago
[@Gerstenberger_2005], and automatic aftershock forecasts have been tested on real-time data in
Japan [@Omi_2016]. The chance that an earthquake is followed by a larger one was estimated for
southern California by @Jones_1985, and @Reasenberg_1999 measured worldwide how often large
earthquakes have foreshocks. Forecasts need no model of triggering at all: one alternative takes the
outcomes of similar past sequences as the forecast [@van_der_Elst_2018]. ETAS models have been run
during a sequence [@Milner_2020], and prospective tests exist for Italy [@Taroni_2018] and, over a
decade of next-day forecasts, for California [@Bayona_2026]. USGS scientists
have evaluated their public ETAS forecasts for one sequence [@van_der_Elst_2022] and, in a meeting
abstract, simulated forecasts from a prototype ETAS system [@Schneider_2025_SSA]. Two known difficulties matter here. Small events are missing from the catalog
in the first hours after a large shock, which hampers early forecasts [@Lippiello_2019], and errors
in magnitudes carry over into rate estimates, forecasts and their evaluation [@Werner_2008]. How
many aftershocks a mainshock has varies with its depth and tectonic setting
[@Dascher_Cousineau_2020]; the primary test's set comes mostly from two regions (Section 4.1). My
rule for leaving out foreshocks and aftershocks of larger events is a simple window in time and
distance; methods that link events by their distance in space, time and magnitude exist
[@Zaliapin_2013].

**Models trained on earthquake catalogs.** Neural models that learn from catalogs are a separate
line of work from this study, and their names can mislead. QuakeGPT is a transformer trained on
simulated catalogs, not a general-purpose language model [@Rundle_2024; @Nanjo_2026]. Pretrained
models for time series have been applied to earthquake activity in Southern California
[@Jafari_2024], and QuakeZero is a network trained on earthquake sequences from other regions to
estimate ETAS parameters [@Selberg_2026]. Whether such models beat ETAS depends on the data and on
the benchmark. One neural model and ETAS did about equally well above M3, and the neural model did
better when smaller events were included [@Stockman_2023]. Outside seismology, much of the reported
lead of neural models over classical self-exciting ones, the family ETAS belongs to, closes once the
classical models are made flexible [@Mehrtens_2026]. In one careful re-evaluation of sparse
earthquake counts, the network's remaining gain over a linear model came from a single cell and week
out of 4,420 [@Igilik_2026], the same dependence on a few events that limits the present study.

**Language models in seismology.** Language models have been adapted to read seismic waveforms
[@Wang_2025; @Blanco_2026] and built into agents that fetch seismic data [@Hill_2026] or run hazard
calculations [@Vemula_2026]. SeisLM, despite its name, is trained on waveforms and not on text
[@Liu_2024]. None of these works forecasts aftershocks.

**Language models as forecasters.** In an early tournament, GPT-4 was clearly less accurate than the
median of the human crowd [@Schoenegger_2023]; later systems with retrieval came close to the crowd
[@Halawi_2024], and so did the combined forecasts of several models [@Schoenegger_2024]. Benchmarks
now draw on news and open questions as they arise [@Dai_2024; @Yang_2025]. Where a simple or a
trained baseline is at hand, the results are more sober. Prompted models did worse than simple
models built for the task on time series [@Park_2025], and in three published methods built around a
language model, removing or replacing it did no harm [@Tan_2024]. For tropical cyclones, models
without task-specific training added no measurable skill to fixed combinations of the available
guidance [@Yu_2026], and for the rapid strengthening of storms they had some skill, but less than a
trained model [@Ghewari_2026]. In a prospective evaluation during an epidemic, 3 of 13
configurations beat a forecast of no change one week ahead [@Schmid_2026]. A model trained on
epidemic data did better than existing models [@Du_2025], but that is a model trained for its task.
The present study asks the same question for aftershocks, and its baselines play the same part.

**Stated probabilities and ranges.** Language models can express a numerical forecast in text
[@Gruver_2023; @Requeima_2024], but the ranges they state tend to be too narrow: none of 11 models
reached the stated coverage in one benchmark [@Qin_2026], and in another study 95% intervals held
the true value 9% to 44% of the time [@Hobor_2026]. Their probabilities for related events are often
incoherent [@Zhu_2024; @Yuan_2026], such incoherence goes with worse forecasts [@Paleka_2024], and
simple ways of forcing them to agree can cost accuracy [@Yuan_2026]. In this study the stated
probability and the nine quantiles are scored separately, and how often they disagree is reported
(Section 4.1). Answers also depend on formatting [@Sclar_2023], on a required output format
[@Tam_2024] and on the one prompt chosen [@Mizrahi_2024_multiprompt].

**Contamination.** Several ways of testing a model on past events have been examined. Telling a
model to ignore what it learned after a date does not work reliably [@Li_2026_ignorance;
@Gao_2025_rewind]. Better recall of similar past events goes with lower errors on prediction markets
that have been resolved [@Bhaskara_2026]. Models built to hold no memory of the test period can
still score above chance from dates alone, so chance is the wrong yardstick for a leak
[@Arunkumar_2026]. The documented cutoff is itself uncertain: it can be estimated from a model's
answers [@Pezik_2025], and a model's own account of what it knows is unreliable, in both directions
[@Qian_2026]. Running an agent's web searches again after a question has closed can leak the answer
[@Tao_2026], the counterpart of showing a forecaster today's catalog. @Paleka_2025 review these and
other pitfalls. An audit of forecasts for Phase 3 cancer trials recommends probing recall directly
and reporting skill on outcomes dated after each model's cutoff [@Fezzi_2026]. This study does the
second, with a buffer (Section 2.5), but no recall probe was run on its confirmatory mainshocks
(Section 4.1); only the prospective arm needs neither.

**Registration, error bars and reproducibility.** Pre-registration has been proposed for natural
language processing [@van_Miltenburg_2021] and for predictive modeling [@Hofman_2023]. One proposal
is to run the registered analysis on the first eligible model released afterward [@Thomas_2026]; my
prospective arm fixes the models and waits for new earthquakes instead. Calls for error bars on
evaluations of language models [@Miller_2024], and for equivalence tests with a margin set in
advance when training methods are compared [@Knopov_2026], point the same way as Section 2.8. So
does the finding that, when forecasts of a tail are compared, the number of exceedances is the
effective sample size [@Coelho_2026]. Models served by a vendor change [@Chen_2023] and are
withdrawn: among papers in computational linguistics that used closed models, 71.6% used at least
one version that has since been deprecated, and a third used one already shut down [@Dong_2026]. In
one registered study, identical requests repeated the next day agreed in 78% of cases
[@Zhu_2026_unstable], and of 50 findings tested again on later models, 22 no longer held
[@Queen_2026]. Others have argued against closed models in research for such reasons, or asked that
their use be justified [@Ollion_2024; @Palmer_2023]. My justification is that closed models, asked
without tools, are the closest I can test to what the public consults. The cost is that the result
belongs to the models as they were served, and the archived answers are the only record of them
(Section 4.1).

## References
