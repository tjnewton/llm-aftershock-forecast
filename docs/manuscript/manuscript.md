---
title: "Can general-purpose language models forecast aftershocks? A pre-registered comparison with the USGS operational aftershock forecast"
author: "Tyler Newton (independent researcher)"
bibliography: references.bib
link-citations: true
---

<!--
DRAFT. Working title. Target: Seismica, Research Article (docs/research/seismica-guidelines.md:
10,000 words and 10 display items in the main text, abstract of at most 200 words).

What is written: the introduction, the methods, the limitations that the design fixes, and the
statements. What waits: the abstract, results, discussion and conclusions, which need the
registered analyses (docs/preregistration-v2.md, both gates). Nothing here uses a confirmatory
outcome. Development numbers appear only where the pre-registration itself cites them to justify
the design (margin, power, size).

Every statement in the methods comes from docs/preregistration-v2.md (cited as "prereg" with its
section) or the ADR it names. The pre-registration was frozen on 3 December 2026 (tag
`prereg-v2`); every change since then is listed in Supplement Section S3. Quantities
known only later are marked [TBD: ...].

references.bib is the working reference list: every entry's metadata was fetched from doi.org
or the arXiv API, then corrected by hand where the record was incomplete. Entries not cited
are removed at submission. Render from this folder: pandoc manuscript.md --citeproc -o out.html

To read before the discussion is written (in references.bib, suggested by the mock review of the
design, docs/reviews/mock-review-design.md, finding 20): scoring rare events (Serafini_2022,
Brehmer_2023, Brehmer_2024, Nandan_2019); operational and pseudo-prospective evaluation
(Savran_2020, Mizrahi_2024, Omi_2013); three-arm non-inferiority designs (Pigeot_2003); LLM
forecasting and numerical distributions (Halawi_2024, Schoenegger_2024, Gruver_2023,
Requeima_2024, Paleka_2025). They are cited in the text only once read. The works added for
Supplement Section S12 are cited for what their abstracts state (docs/reviews/
referee-round-citations.md and literature-refresh.md); their full texts were not read.

The mock review's design findings were decided by the author (docs/preregistration-v2.md,
decisions 32 to 44: primary score, margin, negative controls, invalid-answer rule). Sections
2.5, 2.7, 2.8, 2.10 and 4.1 follow those decisions; Serafini_2022 and Brehmer_2023 have been
read and are cited; Nandan_2019 has been read in full in its arXiv version. What was read of
each paper on the list above is in docs/reviews/reading-notes-discussion.md (Pigeot_2003 and
Zhuang_2026: abstracts only).

A mock review of this draft (docs/reviews/mock-review-manuscript.md) was answered by decisions
45 to 50 of the protocol, and the text follows them: the reference's own effect, the bound at
0.025, the generic-model check, the depth and region strata, the cluster-block bootstrap, the
release contrast, the sixth gap in information parity, what the on-time rule selects, and
the design history (Table S1 in the supplement, docs/manuscript/supplement.md, with the
full list of prior exposures).
-->

## Abstract

[TBD: at most 200 words, no references; written after the registered analysis, with the
deficit in nats per cell. The protocol fixes in advance what the abstract may say, by the
outcome of the primary test (A). If A is supported, the generic model is inferior or
inconclusive and neither control is supported: the primary model is non-inferior to the
official forecast at the margin, on moderate sequences. If A is supported, the generic model
is also non-inferior and neither control is supported: the model is within the margin of the
official forecast and so is the generic model, a forecaster as good as a calibrated generic
model, with no claim of skill specific to a sequence; the abstract carries that clause in
the same sentence. If A is supported and either control is supported: the test did not tell
forecasters apart, and there is no claim. If A is inconclusive, under either label: nothing
in either direction; the estimate and its interval are reported, and the abstract says the
comparison with the official forecast was inconclusive. If A is inferior: the model is worse
than the official forecast by more than the margin. If A is supported but the official
forecast is not shown to beat the constant control on the same cells (the lower bound of
that control's difference is not above 0): no claim rests on "supported", and the abstract
says so in the same sentence. The protocol has no pre-written sentence for superiority over
the official forecast or for a stratum or secondary interval below 0, and no claim is made
from either in the title, abstract or conclusions. How the open points of the protocol are
read, for the abstract too: docs/adr/0019.]

## Non-technical summary

After a large earthquake, people nearby want to know what comes next. The U.S. Geological
Survey answers with an official forecast of the chance of aftershocks over the coming days to a
year. Anyone can now put the same question to an AI chatbot, and I tested how such
general-purpose language models compare with the official forecast. The main test asks whether
one model's chances for an aftershock of magnitude 5 or larger are worse than the official ones
by no more than a small margin set in advance. Before scoring any forecast, I registered the
rules in public. Each model was tested only on earthquakes after the stated end of its training
data, so it probably never read what happened next, and it saw only the earthquake records the
official forecast had, as nearly as I could rebuild them. Two newer models also forecast
earthquakes as they happened, each forecast time-stamped in public. [TBD after the registered
analysis: the finding, at most 30 words, from the pre-written plain-language sentences in
outcome-paragraphs-test-a.md; the journal's checklist and template cap this summary at 200
words.] These are forecasts of chances, not predictions of individual earthquakes, and they are
not official forecasts.

## 1 Introduction

After a large earthquake, the question that matters most to the people nearby is what comes
next. The United States Geological Survey (USGS) answers it with an operational aftershock
forecast (OAF): for a region around the mainshock, the probability of at least one aftershock
above each of several magnitudes, and the range of their number, over the next day, week, month
and year [@Michael_2020; @Hardebeck_2024]. These forecasts rest on two families of statistical
models. The Reasenberg–Jones (RJ) model combines the Omori–Utsu decay of aftershock rate with
time and the Gutenberg–Richter distribution of magnitudes [@Reasenberg_1989; @Reasenberg_1994;
@Utsu_1995], with generic parameters by tectonic region that are updated as a sequence unfolds
[@Page_2016; @Hardebeck_2019]. The epidemic-type aftershock sequence (ETAS) model lets every
earthquake trigger its own aftershocks [@Ogata_1988], and USGS also issues ETAS-based forecasts
[@van_der_Elst_2022]; here the official forecast is almost always an RJ product (Section 4.1).
Both are simple, well understood and hard to beat. In a benchmark on California catalogs no
neural point process beat ETAS [@Stockman_2024], and a model with a single neuron reproduced a
well-known deep-learning result on aftershock locations [@DeVries_2018; @Mignan_2019]. Gains
over ETAS have been reported for models trained for the task since 2023
[@Dascher_Cousineau_2023; @Zlydenko_2023], and recent preprints report gains over ETAS
[@Xiong_2026; @Tian_2026], the second from authors of that benchmark, and over the operational
forecast [@Zhu_2026]; what such a gain means depends on how strong the ETAS benchmark was
[@Zhuang_2026].

General-purpose large language models (LLMs) are not trained on earthquake catalogs for this
task, yet they have read much of the seismological literature and can be asked for a forecast
in plain language. There is evidence that they hold quantitative knowledge about earthquakes:
they estimate shaking intensity from reports and descriptions of an event [@Mousavi_2024;
@Li_2025]. Outside seismology, they are now scored as probabilistic forecasters against human
forecasters and betting markets [@Karger_2024; @Ding_2026]. In early tests on tropical cyclones and
an epidemic they mostly did not beat simple or trained baselines [@Yu_2026; @Ghewari_2026;
@Schmid_2026]. A member of the public can consult
one within minutes of an earthquake, whether or not an official forecast exists for it. To my
knowledge, no study has scored the aftershock forecasts of a general-purpose LLM with proper
scoring rules against an operational forecast (the search is logged in the project repository).
Supplement Section S12 places the study among related work, including transformers trained on
earthquake catalogs, which are a different tool.

A fair test of that kind has to solve four problems, and each has undone evaluations before.

The first is contamination. An LLM asked about an earthquake that occurred before its training
data ended may recall what happened instead of forecasting it. The advantage of frontier models
shrinks on questions that resolve after their training cutoff [@Douven_2026], recall can be
detected directly [@Gao_2025], and comparing scores before and after the cutoff cannot by
itself detect the leak [@Zhang_2026]. The only complete remedy is to forecast events that had
not happened when the model was trained, best of all events that have not happened yet.

The second is hindsight in the data. Earthquake catalogs are revised for weeks after a large
event: events are added, magnitudes change. A retrospective test that shows a forecaster
today's catalog gives it information the operational forecast did not have when it was issued.

The third is statistical. Aftershock productivity varies widely between sequences
[@Page_2016], most moderate mainshocks have no large aftershock at all, and the
forecasts for one sequence at successive times and over nested windows are strongly dependent.
A few large sequences can therefore drive any pooled score, in either direction.

The fourth is the freedom of the analyst. With many models, prompts, magnitude thresholds,
windows and scores to choose from, some comparison will favor any conclusion. Earthquake
forecasting answered this problem with prospective testing under rules fixed in advance
[@Schorlemmer_2007; @Schorlemmer_2018; @Jordan_2011], and other fields with pre-registration
[@Nosek_2018].

This study is built around those four problems. I froze the protocol, the prompts, the code and
the list of candidate sequences before scoring any forecast in the confirmatory data (Section
2.1). Each model is scored only on sequences whose mainshock came at least three months after
the cutoff that its vendor documents, and a prospective arm forecasts new sequences in real
time, with every forecast sealed and its seal time-stamped (Section 2.9). Every forecaster is
given the catalog that the official forecast had, as closely as it can be rebuilt; six known
gaps remain (Section 2.4). The unit of analysis is the sequence, and the primary test is a
single one-sided test with a stated margin (Section 2.8).

The primary hypothesis is that the forecasts of one LLM, queried once with a fixed prompt and
no tools, are non-inferior to the official ones: that the mean logarithmic score of its stated
probability of at least one M≥5 aftershock is worse than that of the official probability by
less than 0.02 nats per cell (one forecast window at one issue time; the mean is taken over
sequences, of each sequence's mean). This test is retrospective; the prospective arm follows
two newer models and is reported without a verdict. Non-inferiority is a weaker claim than
equivalence in skill, and the design says so in four ways (Section 2.8). The same test is run
for the generic RJ forecast, which uses nothing about a sequence but its mainshock; if it also
passes, as I expect it to, I claim no sequence-specific skill. Two negative controls, a rule of
thumb and one constant probability, are predicted not to be supported. I claim nothing from a
supported result if the official forecast itself is not shown to beat that constant
probability. And the test is expected to be inconclusive at this sample size, in which case the
finding is the estimate with its interval.

These are probabilistic forecasts of aftershock counts in a stated region and time window.
Nothing in this paper predicts individual earthquakes, and the forecasts published by the
prospective arm are not official forecasts.

## 2 Data and methods

### 2.1 Pre-registration and data splits

The study has two stages. A first analysis of 11 sequences was registered and reported in
October 2026 [TBD: cite the archived write-up]. Those sequences, 39 more that I scored while
developing the methods, and the sequences whose outcomes were used in adaptation experiments
are *development* data: I scored them freely, and every design choice below that needed an
outcome was made on them. Forty-nine of them have an official forecast and are excluded from
the candidates in Section 2.2: 7 of the 11 registered sequences, the 39 and 3 from the
adaptation experiments. Every other sequence is *confirmatory*: exposure of outcomes, not of
inputs, makes a sequence development data.

The protocol for the confirmatory stage was frozen as a pre-registration at the commit
tagged `prereg-v2` (commit `ba1eced2`, 15:55 UTC on 3 December 2026) and registered the same
day on the Open Science Framework [@Newton_2026] (Supplement Section S1). The frozen
material includes the prompt templates, the analysis code, the candidate sequences with
their forecast items, and the baseline forecasts. Before the freeze, no confirmatory
forecast was scored; the protocol lists the prior exposures to confirmatory data, which
Supplement Section S1 gives in full. The code writes outcome counts of confirmatory
sequences as nulls until the freeze tag exists, a second tag records the end of the
prospective arm and 90 days have passed since then (Section 2.9). No confirmatory score or
test was computed before that date. Every change after the freeze is listed in Supplement
Section S3, in two groups: departures from the protocol or from what the frozen code would
have done, which this paper calls deviations, and readings of points that the protocol
leaves open.

### 2.2 Sequences

The retrospective candidates are all events in the USGS Comprehensive Earthquake Catalog
(ComCat) that carry an OAF product, from the start of that archive (14 November 2024) to 29
October 2026: 254 events. I excluded the 49 development sequences and 10 foreshocks or
aftershocks, defined as events within 365 days and within 1.5 subsurface rupture lengths
[@Wells_1994] (at least 10 km) of a larger event that has an OAF product or is of M≥6. That
leaves 195 candidates. The foreshock half of this rule uses information from after the event,
and three events were excluded for that reason alone; a sensitivity analysis adds them back
(Supplement Section S10). Prospective sequences are subject only to the backward-looking
(aftershock) half.

Sequences with a mainshock between 29 October 2026 and the start of the prospective arm
(*L*, Section 2.9) were fetched once, at least 7 days after *L*, into a supplementary
snapshot of 16 sequences built by the same outcome-blind procedure with the backward-looking
half of the rule. Its items and baselines were hashed and time-stamped, and the hash was
registered on the Open Science Framework, before any model saw them
[@Newton_2026_supplementary]. Those with a mainshock of M≥5 belong to the retrospective part
of test B (Section 2.8).

The primary set for each model is the candidates with a mainshock of M≥5 in that model's clean
period (Section 2.5); a secondary set holds M4.0–4.9 mainshocks located by United States
regional networks. Magnitudes are those of the frozen snapshot, or those at first detection in
the prospective arm. A sequence without a valid official forecast or a scorable cell drops out;
that attrition is reported. The primary model's set is narrow in region and magnitude
(Section 4.1).

### 2.3 Official forecasts, issue times and cells

Each OAF product version gives, for a circle around the mainshock and for windows of a day, a
week, a month and a year, the distribution of the number of aftershocks at or above M3, 4, 5, 6
and 7. I used the day, week and month windows. I rejected versions filed under the wrong event:
created before the mainshock, centered too far from the epicenter, or stating a mainshock
magnitude more than 0.25 from today's catalog.

USGS updates a forecast many times. From each sequence I took the first valid version and,
for each target time *t* of 1, 3, 7, 14 and 28 days after the mainshock, the earliest valid
version whose information cutoff falls in [*t*, *t* + max(1 day, *t*/4)). The information
cutoff is the earlier of a version's creation time and the start of its windows, because
many windows start before the forecast was created. An *issue* is one such version, and a
*cell* is one issue and one window; each magnitude target is scored on those cells
separately. Every forecast for a cell refers to the official circle and half-open window
[start, end).

### 2.4 Information available to the forecasters

Every forecaster is given what the official forecast had, as closely as it can be rebuilt: the
mainshock and the events in the forecast circle before the information cutoff. In the
retrospective arm that catalog is rebuilt from ComCat's version history (Supplement Section
S4); in the prospective arm it is the one fetched when the official version is detected. As a
check, on 194 of the 195 candidates the catalog rebuilt at each product's creation time, which
can be later than the cutoff, reproduces the event counts recorded in the official products
exactly in 99.05% of 23,264 checks, against 96.85% for the catalog as it stands today.

Six gaps remain and are not corrected. Events since deleted, revised below M3.0 or relocated
outside the catalog query cannot be rebuilt. The mainshock's location, depth, magnitude type
and place name in the prompt are those of the catalog snapshot; only its magnitude is the
official version's. An official version is matched to its event by today's mainshock magnitude
and location, which matters at about 1% of issue times. Settings that an analyst chose inside
an official product are not available to any other forecaster. In the prospective arm the
catalog can hold events and revisions indexed after the official forecast was computed. And the
prompt lists the catalog from M3 without saying where it is complete: the regional completeness
magnitude of the official model is above that for 86 of the primary set's 89 sequences, so for
them the absence of small events is not evidence of quiet, and the model is not told.

### 2.5 Language models, prompt and answers

**Table 1.** The models. *Cutoff*: the date each vendor documents, under its own term for it
("training data cutoff" for Anthropic, "knowledge cutoff" for OpenAI). *Clean from*: the
earliest mainshock date of a sequence that is clean for the model. Every request had an
output limit of 32,000 tokens.

| Model | Vendor | Cutoff | Clean from | Reasoning setting | Role |
|---|---|---|---|---|---|
| `gpt-5.1-2025-11-13` | OpenAI | 30 Sep 2024 | 1 Jan 2025 | effort `medium` | primary test (A) |
| `claude-opus-5-5` | Anthropic | Jun 2026 | 1 Oct 2026 | adaptive thinking (the default), effort `high` | test B, retrospective and prospective |
| `claude-opus-4-6` | Anthropic | Aug 2025 | 1 Dec 2025 | adaptive thinking, effort `medium` | S1 |
| `gpt-6.1-sol` | OpenAI | 30 Apr 2026 | 1 Aug 2026 | effort `high` | S2 (prospective); descriptive on the retrospective sequences |
| `claude-sonnet-4-6` | Anthropic | Jan 2026 | 1 May 2026 | adaptive thinking, effort `low` | descriptive |

`gpt-6.1-sol` has no dated snapshot; the model identifier returned with each of its answers
was logged.

Five models from two vendors were run (Table 1). A sequence is *clean* for a model when its
mainshock occurred at least three months after the end of the month of the cutoff that the
vendor documents, for which I use the vendor's own term. The primary model,
`gpt-5.1-2025-11-13`, is clean on almost the whole OAF archive. Models marked descriptive are
reported without a test. Reasoning settings were fixed before the freeze by pilots on
development items (Supplement Section S2).

The unit of the study is a single answer to a fixed request: a call to the vendor's programming
interface with a system prompt that casts the model as a statistical seismologist, a JSON
schema for the answer, a fixed reasoning setting and the catalog of Section 2.4. It is not a
conversation in a consumer chatbot, and it has no sampling parameters, tools, prefilled answers
or server-side fallbacks (Supplement Section S4). In the retrospective runs an answer from a
model other than the one requested was invalid.

The prompt states the mainshock, the forecast circle, the issue time and the windows, and
lists the M≥3 events (at most the 800 most recent; Supplement Section S4) in the circle from
7 days before the mainshock to the information cutoff. It asks, for each window, for nine
quantiles of the number of earthquakes of M≥5, M≥4 and M≥3, and for the probability of at
least one earthquake of M≥3, M≥4, M≥5 and M≥6. The model is told that its answers will be
scored with proper scoring rules, but not that probabilities are clipped before scoring
(Section 2.7). The wording was fixed on development items; a paraphrase is run as a
robustness check. Each item was sent three times, and a model's score in a cell is the mean
of its three answers' scores, which counts the spread between answers against the model.

For the primary score an answer is invalid in a window when it gives no usable probability of
an M≥5 earthquake there. It is not dropped: it counts as a score difference of $\log 2$ (0.69
nats), and an invalid rate of 3% would alone use up the margin of Section 2.8. Three registered
analyses vary that rule: the worst possible score in place of $\log 2$, invalid answers left
out, and the earlier rule, under which a defect anywhere in the answer makes it invalid
(Section 4.1). If the verdict differs between $\log 2$ and the worst possible score, I report
the result as depending on how invalid answers are handled. Invalid rates are reported per
model and arm, by time since the mainshock and by whether an M≥5 earthquake occurred in the
cell. Supplement Section S5 gives the full rule, the other targets and failed requests.

### 2.6 Baselines

Four statistical forecasts were computed for every cell from the same catalog the LLMs saw.

1. *Rule of thumb.* The number of M≥5 events in the circle since the mainshock (the
   mainshock not counted), extended with an Omori decay (*p* = 1, *c* = 0.05 days), Poisson
   counts and a Gutenberg–Richter *b* of 1.
2. *Generic RJ.* The RJ model with the USGS generic parameters for the tectonic regime of the
   epicenter [@Page_2016; @Garcia_2012]. It uses nothing about the sequence but the mainshock.
3. *RJ refit.* Maximum-likelihood Omori–Utsu parameters from the M≥4.95 events of the sequence;
   below 10 events it falls back to the generic forecast.
4. *ETAS refit.* A reimplementation of the Bayesian ETAS model in the USGS operational code
   [@Barall_2025; its public forecasts are evaluated in @van_der_Elst_2022], refitted at each
   issue on the as-of catalog. Its completeness magnitude and b-value are those of the official
   product where that is an ETAS product; where it is an RJ product (463 of the primary set's
   472 issue times) they are 4.95 and 1, so only events of M≥4.95 enter the fit.

All four were computed and their hashes frozen before any outcome was unsealed. The RJ refit
equaled generic RJ in every development cell. Supplement Section S6 gives the settings and the
checks of the ETAS refit against the USGS code.

### 2.7 Outcomes and scores

The outcome of a cell is whether at least one ComCat event of M≥5 occurred inside the
official circle and window, counted on one snapshot of the catalog taken after the
prospective arm ended (Section 2.9). A cell is scored once its window closed at least 21
days before the end of its sequence's catalog, because M≥5 counts are still revised for
weeks. That end is the snapshot or 90 days after the mainshock, whichever is earlier;
Section 4 of the protocol counts the 21 days from the snapshot alone (Supplement Section S3,
entry 4). For a mainshock below M5.5, as 61 of the primary set's 89 are, such an event is
about as large as the mainshock: a doublet or foreshock more than an aftershock.

The primary score is the logarithmic score [@Gneiting_2007] of the probability $p$ a
forecaster gives to that event: $S = -\log p$ if it occurred and $S = -\log(1 - p)$ if it
did not, in nats, with $p$ clipped to [0.001, 0.999]; lower is better. The probability of at
least one aftershock is the official product's headline number. The score is a proper one
recommended for binary earthquake forecasts with small probabilities [@Serafini_2022], and
comparing forecasts by a mean score is principled in general [@Brehmer_2023]. The LLM's $p$
is the probability stated in its answer, the official forecast's is the published one for
the M≥5 bin, and each baseline's comes from its own count distribution.

The count of aftershocks is a secondary target; it was the primary one in an earlier draft
of the protocol (Table S1). An LLM gives nine quantiles of the count, not a distribution, so
the scorer rebuilds one from nine quantiles in the same way for every forecaster, the
official forecast included (Supplement Section S7); this is not a proper score of the
reported quantiles alone. In 71% of the primary test's cells all nine M≥5 quantiles of the
official forecast are zero, and the reconstruction then gives every forecaster the same
distribution, whatever it believed. The count score is still reported, because a
distribution of counts holds more than the probability of at least one event, and scoring
the full distribution has favored ETAS models before [@Nandan_2019].

For a model and a cell, $dS = S_\mathrm{model} - S_\mathrm{official}$, so negative values
favor the model. The M≥4 and M≥3 targets are descriptive, the latter only where the catalog
is complete at M3 for the whole window, and the probability of an M≥6 event is reported with
its Brier score [@Brier_1950].

The clip decides part of the score. The official probability is at or below 0.001 in 15% of the
primary test's cells. In development the probability stated by the primary model was at or
below 0.001 in 49% of its answers; before the clip it was at or below the official probability
in 88% of answers, and a fifth of it at the median. The primary model's development mean is
+0.009, +0.017 and +0.022 nats per cell at clips of 0.01, 0.001 and 0.0001: it exceeds the
margin of Section 2.8 at the smallest. The other two clips are registered sensitivity analyses,
without a verdict because the margin is set for a clip of 0.001.

### 2.8 Hypotheses and tests

The estimand is the mean over sequences of each sequence's mean $dS$, in nats per cell. Cells
of one sequence are dependent, so uncertainty comes from a bootstrap that resamples whole
sequences (10,000 resamples, fixed seed). Sequences are resampled as independent, which some
are not: by a reviewer's count from locations and times alone, 23 of the primary set's 89
mainshocks have another within 20 to 100 km and 30 days. A registered sensitivity analysis
resamples clusters of neighbors instead (Supplement Section S10); if its verdict differs, I
report the primary result as depending on the independence of neighboring sequences.

**Primary hypothesis (A).** `gpt-5.1` is non-inferior to the official forecast on its clean M≥5
sequences (89): the upper bound of mean $dS$ is below $\delta = 0.02$ nats per cell, in a
one-sided non-inferiority test [@Piaggio_2012] at 0.05. That level matches the 90% interval of
equivalence testing and is looser than the one-sided 0.025 usual for non-inferiority; the power
available is the reason. The bound at 0.025 is reported beside it and changes no verdict. The
result is *supported* (upper bound below $\delta$), *inferior* (lower bound above $\delta$) or
*inconclusive*, and a result whose lower bound is above 0 says so on either side of the margin:
the model is then measurably worse than the official forecast. Superiority (upper bound below
0) is tested only if non-inferiority is supported, and is reported with the generic model's and
the constant control's results beside it. With one primary test there is no correction for
multiplicity, and no other analysis can overturn it.

**The margin.** The margin's meaning comes from the forecasts alone. If the official
probability were the truth, a forecaster stating half of it in every cell would lose 0.006 nats
per cell on the primary test's cells, one stating double 0.012, a third 0.014, a fifth 0.025, a
tenth 0.042, three times it 0.052, and one stating a single constant probability everywhere at
least 0.031. A margin of 0.02 therefore lets through a forecaster that is wrong by a factor of
two everywhere and keeps out one that knows nothing about the sequence. It admits a threefold
under-forecast and rejects a threefold over-forecast, and it is about two thirds of the
official forecast's expected advantage over that constant. It was fixed after development
results were known (Section 4.1; Supplement Section S2). Margins of 0.05 and 0.10 are
registered sensitivity analyses.

**Controls.** Four registered analyses say what a result on (A) can mean. The *generic-model
check* runs the same test for the generic RJ forecast on the same cells; if generic RJ is
also non-inferior, the result is reported as unable to separate the model from a generic
default. I expect that clause to apply (Supplement Section S8). Two *negative controls* are
tested exactly as a model would be and are predicted not to be supported, which an
inconclusive result also fulfills: the rule of thumb, and a constant probability of 0.041 in
every cell (the share of scored development cells with an M≥5 earthquake). If either is
supported, a supported (A) could not tell forecasters apart, and no claim rests on it. *The
reference's own effect*: on development data the official forecast is not shown to beat a
forecaster that knows nothing; the constant control's mean $dS$ is +0.021 (90% interval
−0.030 to +0.099). Whatever the result of (A), I report whether the lower bound of that
difference is above 0; if it is not, no claim rests on a supported (A). The
*informative-sequence* estimand gives the primary estimate and its bound, without a label,
on the 49 of the 89 sequences for which generic RJ gives at least a 10% chance of an M≥5
aftershock in the first month, a criterion that uses no outcome; that set is sensitive to
the threshold.

**The bound and its power.** The sequence effects are heavy-tailed, and a percentile
bootstrap bound then claims non-inferiority too often, so the registered bound is
studentized (bootstrap-*t*) [@Efron_1994]. In simulations before the freeze with the true
mean at $\delta$ (Supplement Section S8), its size at a nominal 0.05 is 0.034 with effects
like the primary model's and 0.083 with effects like the constant control's; at a nominal
0.025 it is above that level in every case simulated. Its power is low: with the primary
model's development effects, (A) is supported in 4% of simulated studies if the true mean is
the development estimate (+0.017) and in 11% if it is 0. The protocol therefore states in
advance that the primary test is expected to be inconclusive, that an inconclusive result is
evidence in neither direction, and that the finding is then the estimate with its 90%
interval, read against the scale given under "The margin" above.

**Secondary analyses.** (B) `claude-opus-5-5` against the official forecast on its clean
retrospective M≥5 sequences (mainshocks from 1 October 2026 to *L*) together with the
prospective ones, the two parts resampled separately and also reported alone. (S1, S2) The
same for `claude-opus-4-6` on its clean sequences and for `gpt-6.1-sol` on the prospective
items. These three are estimates with 90% intervals and no verdict: the bound's simulated
size at a nominal 0.05 is 0.14 to 0.17 for B, at about 33 sequences, and 0.14 for S1, at 23,
because a sample that small can miss the rare event altogether; for S2 it was not simulated
(Supplement Section S8). (S3, S4) Superiority of each of the four tested models over the
rule of thumb and over generic RJ, each at 0.05 without correction, and each model's
difference from the ETAS refit with a 95% interval. The contrast with the rule of thumb is
the one analysis with power, but the rule of thumb states a probability of zero in almost
every cell. (S5) The same three contrasts for the prospective models, on the on-time strict
items (Section 2.9) of the primary sequences.

Beside the mean I report the 10% trimmed mean and the median of the sequence effects, the
influence of each sequence, and a hierarchical model (Supplement Section S10). The median
discounts the rare sequences with a large aftershock, which matter for hazard: in
development it favored the primary model (−0.013) and the mean did not (+0.017).

### 2.9 Prospective arm

The prospective arm started at a time *L*, 17:58:32 UTC on 3 December 2026, and admitted only
sequences with a mainshock at or after *L*. A detector polled ComCat every 10 minutes for new
OAF versions of new M≥5 events (and of the secondary M4.0–4.9 events) and applied the
aftershock exclusion and the issue schedule of Section 2.3 in real time. For each scheduled
version it built a *matched* item on the official version's own windows, for the comparison
with the official forecast, and a *strict* item whose windows open at the next full hour at
least 30 minutes after detection, for the comparison with the baselines.

The live models (`claude-opus-5-5` and `gpt-6.1-sol`) gave three answers each, and the hash
of the record that holds them was pushed to a public branch at once (Supplement Section S9).
An item counts as *on time*, and a matched item enters test B, only if the push of its
answers, at the time recorded by GitHub, preceded the opening of its first window. Late,
failed and missed items are listed with their reasons, and a missed version was never
forecast afterward. A version whose first try failed could still be issued late; it is kept
and reported as issued late (Supplement Section S3, entry 4; [TBD: the number]). On-time and
late versions are compared on covariates that use no outcome. The full forecasts were
published after their windows closed, with a notice that they are not official forecasts.

The on-time rule selects, because many first versions are detected after their first window
has opened: in a dry run 11 of 24 versions were on time: none of 3 first versions, none of 3
at one day, 2 of 3 at three days, 3 of 5 at seven, 3 of 4 at fourteen and 3 of 6 at
twenty-eight (Supplement Section S9). The prospective part of test B therefore holds few
first-day cells, where the official probability is largest (Section 2.10), and I report the
on-time share by slot [TBD: the study's shares].

The evidence of timeliness is the push time, which my own machine read from GitHub's
activity record and committed beside the seal, because that record may lapse. After that the
claim rests on a file that I archived, bounded from outside only by an OpenTimestamps proof
(a public time stamp that is accurate to hours).

Answers not requested because their worst-case cost did not fit what was left of a vendor's
monthly reserve are listed as missed for budget (Supplement Section S9).

Sequences stopped entering at a time *S* [TBD]: the latest origin among the first 26 eligible
M≥5 sequences in order of first detection (Supplement Section S9), or *L* + 182 days if
earlier. The rule was fixed in advance and there was no early stopping. One snapshot of
outcomes was taken at *S* + 90 days, and all confirmatory scores were computed once, on that
snapshot.

`gpt-5.1`'s answers to the primary prompt on the primary set were generated on 4 December 2026
[TBD: the dates of the remaining batches]. If a live model had been withdrawn or changed, its
accrual would have stopped at the first answer reporting a different model [TBD: whether this
occurred].

### 2.10 Sensitivity and descriptive analyses

The registered sensitivity, diagnostic and descriptive analyses are defined in Supplement
Section S10 and are reported whatever their result, the sensitivity analyses in one table
[TBD: Supplemental Table]; anything else in this paper is labeled exploratory. Only analyses
on the primary score at its registered clip carry a verdict. Strata by time since the
mainshock (the official probability has a median of 8.4% in the first day and 0.3% after day
7), by mainshock depth and by region are estimates without a verdict, and no claim is made
from any of them in the title, abstract or conclusions. The descriptive results carry no
test.

### 2.11 Use of AI tools

[Draft for the author's approval; the journal asks for this in the Methods when AI contributed
code.] The software for this study (data retrieval, catalog reconstruction, baselines, scoring
and analysis) was written with an LLM coding assistant ([TBD: tool and versions]) under my
direction, and changes to it were checked by automated tests and [TBD: the review process the
author wants to state]. The same assistant helped draft this manuscript. I am responsible for
all of its content. [TBD: N; three if the assistant is Anthropic's, two if OpenAI's] of the
five models evaluated here come from the vendor of that assistant. Freezing the protocol, the
prompts and the code, and sealing the forecasts, fixed the analysis before any confirmatory
score existed and lets others repeat the scoring from the archived answers. It does not show
that the code is correct, and it does not make the evaluation independent of the tool that
built it: the reviews of the protocol and of this paper's draft were also made by LLM agents
(Section 4.1). What I verified myself: [TBD: what the author personally checked, for example
a sample of cells scored by hand against the code].

## 3 Results

[TBD: after the registered analysis. Planned display items within the limit of 10: Table 1
(models); Figure 1 (design: timeline of cutoffs, clean periods, retrospective and prospective
arms); Figure 2 (map and magnitude–time plot of the sequences); Table 2 (primary and secondary
tests); Figure 3 (sequence effects with the bound and the margin); Figure 4 (scores against
baselines by time since the mainshock); Figure 5 (calibration: PIT and number test); Figure 6
(prospective arm: timeliness and results). The sensitivity table and the descriptive tables go
in the supplement.]

## 4 Discussion

[TBD after the results.]

### 4.1 Limitations fixed by the design

These hold whatever the results are.

- **Power.** The primary test is expected to be inconclusive. Its simulated power is 4% to 11%
  with the primary model's development effects, and 39% to 45% with effects shaped like another
  model's. The size of the study is set by the archive of official forecasts, not by the
  margin.
- **What non-inferiority means.** The margin is more lenient to under-forecasting than to
  over-forecasting, and it gives away about two thirds of the official forecast's expected
  advantage over one constant probability (Section 2.8). The generic model is expected to pass
  the same test, so support would show a forecaster as good as a calibrated generic model, not
  skill specific to a sequence (Supplement Section S11).
- **The reference's own effect.** On development data the official forecast is not shown to
  beat one constant probability (Section 2.8). Unless the confirmatory data show it, being
  within the margin of the official forecast says nothing about skill, and I claim nothing
  from a supported result.
- **The margin's history.** The margin was fixed before the freeze and before any confirmatory
  score, but after development results. A value of 0.02 was proposed first, 0.05 was adopted
  for a few hours after a development run, and 0.02 was restored, with the primary model's
  development estimate (+0.017) known, when a review showed that 0.05 would admit a forecaster
  with no information. The kind of test, the primary model, the level, the score and the
  controls were also settled after development results; Table S1 lists each change.
- **The invalid-answer rule's history.** The rule of Section 2.5 was also chosen after the
  development run. Under the earlier rule, a defect anywhere in an answer made it invalid; it
  touched three answers of the primary model, whose development mean was +0.019 nats per cell,
  against +0.017 under the adopted rule. The earlier rule is a registered sensitivity analysis.
- **A few sequences decide.** The result turns on the sequences with M≥5 aftershocks. In
  development two of 39 sequences carried the primary model's mean, and without them it was
  negative. Likewise, when forecasts of a tail are
  compared, the effective sample size is the number of exceedances [@Coelho_2026].
- **Small samples and rare events.** The secondary comparisons on about 33 and 23 sequences
  carry no verdict: there the bound's size is not controlled (Section 2.8), and a sample that
  small cannot rule out a deficit that shows only when a rare large aftershock occurs.
- **Neighboring sequences.** Some sequences are neighbors in space and time (Section 2.8), and
  the exclusion rule can leave an aftershock of an event below M6 without an OAF product in the
  set as a mainshock.
- **The controls.** The rule of thumb is a weak control: it states a probability of zero in 96%
  of the primary test's cells, so its predicted result can hardly not happen (Supplement
  Section S11).
- **Population.** The sequences are those for which USGS published a forecast between
  November 2024 and the end of the study, less the ones used for development, and the
  largest recent sequences were all used for development. In the primary set as it stood at
  the freeze, no mainshock is M6.5 or larger and 61 of 89 are below M5.5; 71 of the 89 are
  in Alaska or the Marianas region; the official forecast is a Reasenberg–Jones product at
  463 of 472 issue times and the generic one at the first issue of 76 sequences; and it
  expects only about 11 of the 89 sequences to have any M≥5 aftershock in the first month.
  The primary test therefore speaks to automatic forecasts for moderate mainshocks with
  mostly empty windows, not to the large sequences for which an aftershock forecast matters
  most, and results need not carry over to other regions, other catalogs or mainshocks
  without an operational forecast. Supplement Section S11 gives the counts by region, depth,
  network and magnitude type; they use no outcome.
- **Contamination.** In the retrospective arm, cleanliness rests on the cutoffs that the
  vendors document (for the primary model a "knowledge cutoff") and a three-month buffer, and a
  model's effective cutoff can differ from the documented one [@Cheng_2024], and a
  stated cutoff does not certify a test as free of leaks [@Qian_2026]. No recall probe
  was run on the confirmatory mainshocks. Of the primary model's 89 sequences, only the 62 that
  predate its public release can have been in material published before the model existed. The
  difference between them and the 27 after the release is reported with its 90% interval; the
  analysis of the 27 alone is at a sample size where the bound's size is not controlled.
  Contamination would favor the model, the direction that a non-inferiority test rewards. Only
  the prospective arm excludes it by construction.
- **Late detection.** The on-time rule removes most early versions from the prospective
  comparison, and the evidence of timeliness is a push time that my own machine archived
  (Section 2.9).
- **What the pre-registration covers.** The outcomes of the retrospective arm existed, and
  were public, when the protocol was frozen. For that arm the pre-registration is an analysis
  plan fixed before any confirmatory score was computed, backed by a software lock and a list
  of prior exposures; it is not proof that no outcome could have been seen. The prospective
  arm is blind by construction.
- **Different sequences for different models.** Each model is tested on its own clean period,
  so the models are compared with the official forecast, not with each other.
- **One prompt, one answer.** The result describes a single answer to a fixed prompt without
  tools. It bounds neither what a model could do with tools, fine-tuning or a better prompt,
  nor what a user would get with a different question.
- **Counts in a circle.** The study does not test spatial forecasts or magnitudes beyond the
  thresholds. Almost all circles in the primary set have a radius of 10 km, the order of the
  location uncertainty of events located teleseismically, and M5.0 is a threshold across mixed
  magnitude types, so whether an aftershock counts can turn on a small difference in location
  or magnitude (Supplement Section S11).
- **The clip.** Probabilities are clipped before scoring, the models are not told, and the
  primary model's development mean lies on either side of the margin according to the clip
  (Section 2.7).
- **Two forecasts in one answer.** An answer's stated probability and its nine quantiles can
  disagree, and in development they did, at some magnitude, in 17% of the primary model's
  answers and in 85% of two other models' (Supplement Section S11). Language
  models' probabilities for related events are often incoherent too [@Zhu_2024; @Yuan_2026]. The
  primary score reads the probability.
- **Wording.** A change of prompt moved one model's count forecasts in development (Supplement
  Section S11). The paraphrase check runs for two models only and keeps the structure, the
  order of the requested numbers and the answer schema.
- **Review of the protocol.** No outside review of the protocol took place before the freeze.
  Two reviews of the protocol and one of a draft of this paper, by LLM agents instructed to
  act as hostile referees, were made and are in the repository; they are not independent of
  the project.
- **The catalog as it stood.** The rebuilt catalog is not exact, and its gaps are not corrected
  (Section 2.4). USGS analysts may also have had information that never reached ComCat.
- **Selection by the future.** Three events were excluded by a rule that looks forward in
  time. For sequences added after the candidate list was built, only the backward-looking half
  of the rule applies, so a sequence later followed by a larger event nearby stays in.
- **Reproducibility of the models.** The primary model is withdrawn by its vendor in April
  2027; its answers are archived, but they cannot be regenerated, a common fate of studies that use
  closed models [@Dong_2026]. Only its identifier carries a
  date: for the others the logged model name shows a redirect to another model, not a silent
  update under the same name. Reasoning settings differ between models.
- **One host.** The prospective arm ran on a single machine. Forecasts missed during outages
  are listed and were not backfilled, and each vendor's monthly reserve was spent in a fixed
  order, so forecasts missed for budget fall in busy months [TBD: the count].



## 5 Conclusions

[TBD after the results.]

## Data and code availability

[TBD at submission: Zenodo DOI of the archived repository snapshot (code, frozen protocol,
prompts, forecast items, sealed records and their time stamps, model answers, scores) beside
the repository URL and the tagged version; license. Earthquake data are from the USGS ComCat
and its OAF products, retrieved through the public FDSN event service; the data manifest lists
every file with its hash. The journal does not accept GitHub alone.]

## Author contributions

[TBD: CRediT roles.]

## Competing interests

[TBD: the author's statement, including any vendor credits or funding.]

## Acknowledgments

[TBD.]

## References
