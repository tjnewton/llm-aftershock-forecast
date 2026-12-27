# Referee 3 report: the language-model side of the study

Manuscript: "Can general-purpose language models forecast aftershocks? A pre-registered
comparison with the USGS operational aftershock forecast" (`docs/manuscript/manuscript.md`,
with `supplement.md` and `references.bib`).

Scope of this report: how the language models are selected, queried, controlled for
contamination and reported. I leave the seismology and the test statistics to the other
referees, except where they meet model behavior.

Who wrote this: an LLM agent asked to act as an independent referee. I read the manuscript,
the supplement, the reference list, the frozen protocol, the registered prompt and schema, and
the request code. I did not read anything under `docs/reviews/` or `docs/proposals/`, and I
opened nothing under `runs/` or `data/`. By the manuscript's own standard
(`manuscript.md:789-792`) a review by an LLM agent is not independent of the project, and that
applies to this one.

Paths: `manuscript.md` and `supplement.md` are in `docs/manuscript/`; `preregistration-v2.md`
is in `docs/`; ADRs are in `docs/adr/`. Quotes that span lines are joined with a space.

## 1 Summary and recommendation

The study asks whether one fixed request to a language model gives aftershock probabilities
that are not much worse than the USGS operational forecast. The design is unusually careful
for an LLM evaluation: a frozen protocol and prompt, no tools, a prospective arm with sealed
forecasts, negative controls, a generic-model check, and a stated expectation that the
primary test will be inconclusive. The description of the requests matches the code in every
point I could check, with three small exceptions (Section 5).

My recommendation is **major revision before submission**. Nothing below asks to change the
registered primary analysis. The concerns are of three kinds:

- **Claims wider than the evidence.** The title and introduction speak of "general-purpose
  language models". The confirmatory test is one model from one vendor at one reasoning
  setting with one prompt, and the models that did badly in the first stage are not in the
  paper (concern 2).
- **Controls that the text presents as stronger than they are.** The contamination control for
  the primary model rests on a vendor's "knowledge cutoff" for a model released 13 months
  after that date, and the one registered check is of a kind the introduction itself says
  cannot detect a leak (concern 1). The robustness prompt is a close copy of the registered
  one (concern 3).
- **Evidence that can only be collected now.** The primary model is withdrawn on 1 April 2027,
  before the outcomes are unsealed. A recall probe, a mainshock-only arm, a format variant
  and an open-weight arm can be run on sealed data as added exploratory analyses, each logged
  as a deviation. After the withdrawal they cannot be run at all (concerns 1, 3, 6).

The most useful single addition is an open-weight model run on the primary set: it would give
the paper one arm that any reader can regenerate.

## 2 Major concerns

### 1. The contamination control for the primary model is weaker than "clean" suggests

**What the manuscript says.** "A sequence is *clean* for a model when its mainshock occurred
at least three months after the end of the month of the cutoff that the model's vendor
documents." (`manuscript.md:292-294`). The primary model "is clean on almost the whole OAF
archive" (`manuscript.md:296-297`). "No recall probe was run on confirmatory mainshocks."
(`manuscript.md:613`). The limitation: "In the retrospective arm, cleanliness rests on the
cutoffs that the vendors document (for the primary model a "knowledge cutoff") and a
three-month buffer, and a model's effective cutoff can differ from the documented one
[@Cheng_2024]." (`manuscript.md:742-744`).

**Why it is a problem.**

1. *The primary model has by far the longest gap between documented cutoff and release.* From
   Table 1 (`manuscript.md:283-287`) and the release dates in `preregistration-v2.md:679-680`:
   `gpt-5.1` has a cutoff of 30 September 2024 and a release of 10 November 2025, about 13
   months. The other four models have gaps of about one to five months. That long gap is why
   the model is "clean on almost the whole OAF archive", and it is also where a documented
   cutoff is least safe: 62 of the 89 primary sequences (`manuscript.md:745-746`) fall between
   the documented cutoff and the release, the period in which later training stages of a
   model can add data.
2. *The two vendors' dates are not the same quantity.* The design note says: "I use the
   training-data cutoff where a vendor gives both it and a "reliable knowledge" cutoff,
   because it is the later one." (`0014-seismica-model-set.md:15-16`). For the OpenAI models
   only a "knowledge cutoff" is documented. If that date is the counterpart of the "reliable
   knowledge" date, the primary model's clean period starts from the earlier kind of date,
   the kind the rule avoids for the other vendor. I could not verify what OpenAI means by the
   term; the manuscript should say that it could not either, or cite the vendor's definition.
3. *The registered check is one the introduction says cannot work.* The introduction:
   "comparing scores before and after the cutoff cannot by itself detect the leak
   [@Zhang_2026]" (`manuscript.md:109-110`). The registered contamination analysis is "the
   mean $dS$ on a model's sequences before its release minus that on the sequences after it,
   with a 90% interval (for the primary model, 62 sequences before and 27 after)"
   (`manuscript.md:611-613`). That is a before-and-after comparison of scores, on 27
   sequences, with effects so heavy-tailed that two sequences carried the development mean
   (`manuscript.md:501-503`). An interval that covers zero will show nothing about leakage,
   and the text should say so in the same sentence.
4. *The prompt shows what a model needs to recognize an event.* The template gives the
   origin time in UTC, the place name and the coordinates
   (`prompts/user_context.txt:2-3`), and every catalog row has a UTC time. The prompt design
   note is explicit: "**Place names and dates are shown** because USGS forecasts use them and
   a user would give them. This makes recall possible, which is what the pre/post-cutoff
   contrast and the recall probe measure. An anonymized variant (no names, relative dates) is
   a stretch goal." (`prompts/README.md:21-23`). In the confirmatory study the probe is
   dropped and the anonymized variant was not built, so neither of the two instruments that
   note relies on is left. The manuscript's description of the prompt
   (`manuscript.md:315-320`) does not say that absolute dates and place names are shown.
5. *The primary model disappears before the outcomes are opened.* "`gpt-5.1` is withdrawn by
   its vendor on 1 April 2027" (`manuscript.md:599-600`), and the outcomes are unsealed 90
   days after the prospective arm stops. Any evidence about what this model remembers has to
   be collected before the withdrawal.

There is a fair argument on the author's side that the text does not make. Most primary
sequences are M5.0 to 5.4 mainshocks in Alaska and the Marianas region
(`manuscript.md:727-729`). Whether such an event was followed by an M≥5 earthquake inside a
10 km circle is not the kind of fact that is written about much. The practical risk of recall
is probably small. But "probably small" is an argument, and the paper has the means to
replace it with a measurement.

**What would answer it.**

- (a) A closed-book recall probe for `gpt-5.1` on its 89 primary mainshocks, with the existing
  template (`prompts/probe_recall.txt`), sent before the withdrawal. To keep the author blind,
  the answers are hashed and stored unread and are scored with the confirmatory data. Report
  the rate of `knows_event = true` and the accuracy of recalled values, before and after the
  release date.
- (b) A probe of the model's effective cutoff that uses no study data: questions about dated
  public events (large earthquakes included) by month through 2025, in the manner of the
  cutoff-tracing literature (Section 4, rows B5 and B6).
- (c) An anonymized variant of the registered prompt (times relative to the mainshock only, no
  place name, coordinates rounded) for `gpt-5.1` on the primary set. The difference between
  it and the registered prompt mixes recall with legitimate regional knowledge, so it bounds
  the effect of recognition from above.
- (d) Text: state the cutoff-to-release gap per model in Table 1, say that the two vendors'
  dates may not be the same quantity, say that the prompt shows dates and place names, and
  say that the release contrast cannot detect a leak when its interval covers zero.

**Kind of fix.** (d) is text only. (a) to (c) are new analyses on sealed data: added,
exploratory, logged as deviations after the freeze, with no change to a registered analysis.
They cost model calls and must be sent before 1 April 2027. The protocol decided against a
recall probe (`preregistration-v2.md:1057`: "49. No recall probe on confirmatory
mainshocks."); the reason is not recorded there, and the manuscript should give it if the
decision stands.

### 2. The title and framing claim more than one model at one setting can support, and the model set was chosen after results

**What the manuscript says.** The title: "Can general-purpose language models forecast
aftershocks? A pre-registered comparison with the USGS operational aftershock forecast"
(`manuscript.md:2`). The motivation: "They are also what a member of the public can consult
within minutes of an earthquake, whether or not an official forecast exists for it."
(`manuscript.md:99-100`). The method: "The request is a call to the vendor's programming
interface with a system prompt that casts the model as a statistical seismologist, a JSON
schema for the answer, a fixed reasoning setting and the catalog of Section 2.4; it is not a
conversation in a consumer chatbot." (`manuscript.md:307-310`).

**Why it is a problem.**

1. *One model carries the only test.* The confirmatory verdict is about
   `gpt-5.1-2025-11-13` at effort `medium`. The other four models are reported as estimates
   without a verdict or as descriptive. The model was chosen because its documented cutoff is
   old, and it will no longer exist when the paper appears. A reader of the title will
   expect a statement about language models as a class, and a reader in 2027 will ask what
   the result says about the models then in use. The manuscript does not answer either.
2. *The models that did badly in the first stage are not in the paper.* The design note for
   the model set says: "One other-vendor frontier model, and open models from several labs,
   test whether the results are about Claude or about LLMs in general."
   (`0014-seismica-model-set.md:9-11`). The first stage ran two open-weight models and two
   smaller models of the Claude 5.5 family (`docs/model-registry.md:11-15`). Their development
   results on the count score: "The open models are far from the official forecast on E3:
   gpt-oss-20b +0.35 nats, and Olmo-3.1-32B +0.94 (+0.66 valid only; 277 of its 630 answers
   are non-monotone)." (`0018-analysis-and-power.md:116-118`). None of these four is in the
   confirmatory set, and the manuscript does not mention them. The record I read does not say
   why the open-weight models were left out. Table S1 lists design decisions made after a
   development result (`supplement.md:43-63`) and has no row for the model set. The answer to
   "can language models forecast aftershocks" that the first stage gave for two of its models
   was a clear no, and a reader of this paper cannot learn that.
3. *The motivation is a use the study does not test.* A member of the public uses a chat
   product, usually with web search on, without a catalog in CSV and without a schema. The
   study tests none of that, and says so in Section 2.5, but the introduction keeps the
   motivation.
4. *Comparisons between models are confounded three ways.* The limitation "Each model is
   tested on its own clean period, so the models are compared with the official forecast, not
   with each other." (`manuscript.md:762-763`) covers one. Reasoning settings also differ by
   model (`low`, `medium`, `high`; Table 1), and they were chosen by pilots of three calls
   each (`supplement.md:51`). A "model" in this paper is a triple of model, effort and output
   limit, and each result should be named that way.

**What would answer it.**

- Title and abstract name what was tested. A working alternative: "Can a general-purpose
  language model forecast aftershocks? A pre-registered comparison of five models, one of
  them confirmatory, with the USGS operational aftershock forecast". The pre-written
  sentences of the protocol already name the model ("gpt-5.1 is non-inferior to the official
  forecast at the margin, on moderate sequences", `preregistration-v2.md:123`); the
  manuscript's abstract placeholder replaced the name with "the primary model"
  (`manuscript.md:53`). Put the name and the effort back.
- A row in Table S1 for the model set: which models the first stage ran, their development
  results, and which were carried forward and why.
- An open-weight arm on the primary set (see concern 4 for the reproducibility reason). The
  design note records that "every candidate is clean for gpt-oss-20b, Phi-4 and gpt-4.1"
  (`0014-seismica-model-set.md:60-61`) and that "Open models never retire."
  (`0014-seismica-model-set.md:67`), and the local runner exists (`src/laf/llamacpp.py`). The
  outcomes are still sealed, so this arm can be added now as exploratory.
- Replace the "member of the public" sentence (Section 5, T2), and state in the limitations
  that no human forecaster answered the same items (the reference list holds
  `Schneider_2024`, a study that elicited aftershock priors from human experts, uncited).

**Kind of fix.** Text only for the title, abstract, Table S1 row and limitations. The
open-weight arm is a new analysis (a logged deviation, exploratory, no paid API).

### 3. One prompt, and a robustness prompt that varies almost nothing

**What the manuscript says.** "The wording was fixed on development items; a paraphrase of it
is run as a robustness check." (`manuscript.md:326-327`). "Adding the probabilities to the
prompt changed the count forecasts of one of the four models run with both prompts in
development by 0.14 nats per cell and left the other three unchanged. The paraphrase check
runs for two models only." (`manuscript.md:785-788`). "in development the stated probability
lay outside the range its own quantiles allow, at some magnitude, in 17% of the primary
model's answers and in 85% of two other models'." (`manuscript.md:780-784`).

**Why it is a problem.**

1. *The paraphrase is a rewording, not a second elicitation.* I compared
   `prompts/v3/system_A.txt` and `task_direct_A.txt` with `system_B.txt` and
   `task_direct_B.txt`. Both give the same role, the same five rules in the same order, the
   same statement about proper scoring rules, the same user context and catalog format, the
   same order of requested quantities, and the same schema file. The check can show
   sensitivity to wording. It cannot show sensitivity to the things that the literature on
   prompt sensitivity finds to matter (Section 4, rows F1 to F3): the order in which
   quantities are elicited, the output format, the role, and what the model is told about
   scoring.
2. *The primary number is produced after 27 integers and two other probabilities.* In the
   schema each window lists `m5_count_quantiles`, `m4_count_quantiles`,
   `m3_count_quantiles`, then `p_m3_at_least_one`, `p_m4_at_least_one`, `p_m5_at_least_one`,
   `p_m6_at_least_one` (`prompts/v3/schema_direct.json:51-71`). With structured output a
   model usually writes fields in schema order (not verified for these two vendors), so the
   scored probability is conditioned on the model's own earlier numbers. The quantiles are whole numbers, and nine zeros say only
   that the probability is at most 2.5% (`manuscript.md:409-410`), so the earlier numbers
   give the model no anchor in the range where the score is decided.
3. *The development evidence says format matters at several times the margin.* A change of
   three lines moved one model's count score by 0.14 nats per cell, seven times the margin of
   0.02. Two models contradicted their own quantiles in 85% of answers. These are the
   manuscript's own numbers. They mean that the estimate is a property of the pair of model
   and prompt, and that for some models the pair is unstable.
4. *One of the paraphrase's sentences is wrong for most of the primary set.* Prompt B begins
   "The message below describes a large earthquake (the mainshock)"
   (`prompts/v3/system_B.txt:1-2`); 61 of the 89 primary mainshocks are below M5.5
   (`manuscript.md:728`).

**What would answer it.**

- Text: describe prompt B as a rewording with the same structure and schema, and state the
  conclusion as conditional on this elicitation format. Add the verbatim system and task text
  of both prompts, one rendered example and one example answer to the supplement; they total
  about 40 lines.
- One format variant for `gpt-5.1` on the primary set before its withdrawal, for instance the
  same prompt with the four probabilities asked and listed before the quantiles, or the M≥5
  probability asked alone. It is a third prompt, exploratory, and it turns "we tested one
  rewording" into "we tested one rewording and one change of format".
- Report, per model, the rate at which the stated probability contradicts the answer's own
  quantiles in the confirmatory answers (the protocol already counts it as a warning), and
  the score on the consistent and inconsistent answers separately.

**Kind of fix.** Text only for the first item. The variant is a new analysis (deviation,
exploratory, paid, before 1 April 2027). The third item is a new descriptive analysis of
data already collected.

### 4. "The same model" over six months, and a primary result nobody can regenerate

**What the manuscript says.** "The primary model is withdrawn by its vendor in April 2027.
Its answers are archived, but they cannot be regenerated. Only the primary model's identifier
carries a date. For the others the model name returned with each answer was logged: it shows
a redirect to another model, not a silent update under the same name. Reasoning settings
differ between models." (`manuscript.md:801-804`).

**Why it is a problem.** The limitation is stated honestly, and I checked that the code does
what it says: a returned name that differs from the requested one makes a batch answer
invalid (`src/laf/d2.py:38-39`) and stops a live model's accrual
(`preregistration-v2.md:316-321`). Three gaps remain.

1. *The live arm cannot see a change under an unchanged name.* `claude-opus-5-5` and
   `gpt-6.1-sol` have undated identifiers and are queried for up to 182 days. A change in
   weights, in the serving stack or in a default would leave the returned name as it was. A
   recent pre-registered audit of shared endpoints concludes: "On a shared endpoint, a model
   name is not a frozen instrument; a preregistered evaluation must measure its instrument
   before freezing any gate on it." (Section 4, row D2). The study has no measurement of its
   instrument over time.
2. *Test B joins two access paths.* Its retrospective part is sent through the batch
   interfaces (`src/laf/runner.py:425-427`, `src/laf/openai_runner.py:285`) and its
   prospective part through synchronous calls, streamed for the Anthropic model
   (`src/laf/prospective.py:125`). The manuscript does not mention either path. The two are
   meant to serve the same model; the paper should say that this is assumed and not checked.
3. *No arm of the study is reproducible by a reader.* Every model is a paid, vendor-hosted
   service; the primary one will be gone. A reader can re-score archived answers and cannot
   re-run a single forecast. For a paper whose subject is a forecasting method, that is a
   real limit on what a reader can check, and it has a known remedy.

**What would answer it.**

- A sentinel set: a fixed handful of development items sent to both live models at a fixed
  interval (monthly would do) for the rest of the prospective arm, through the live path,
  with the stated probabilities reported over time. It uses no outcome. The arm has started,
  so the first weeks are not covered; say so.
- The same items once through the batch path, to check that the two paths agree within
  sampling noise.
- An open-weight model on the primary set with its weights' hash, the server build and the
  sampling settings reported, as the first stage did (`docs/model-registry.md:32-62`).
- Text: report per model the interface (batch or synchronous), the SDK versions, the dates of
  the calls, the input and output tokens per answer (reasoning tokens included) and the cost
  per forecast. The manuscript gives none of these. The protocol has the figures (for
  instance 8,383 output tokens per answer for `gpt-5.1` in development,
  `preregistration-v2.md:790`).

**Kind of fix.** Text only for the last item. The sentinel set and the open-weight arm are
new analyses (deviations, exploratory).

### 5. The primary model's known habit of stating near-zero probabilities is under-reported, and the clip protects it

**What the manuscript says.** "The official probability is at or below 0.001 in 15% of the
primary test's cells. In development the probability stated by the primary model was at or
below 0.001 in 49% of its answers." (`manuscript.md:420-422`).

**Why it is a problem.** The protocol holds a sharper statement that the manuscript leaves
out: "its stated probability is at or below the official one in 88% of answers and a fifth of
it at the median (both before the clip)" (`preregistration-v2.md:251-253`). So the model that
carries the only test is known to state a probability about a fifth of the official one at
the median, and in half of its answers it states a value at or below the clip, which the
scorer reads as 0.001. My arithmetic on what that means, with the official median of 0.8%
(`manuscript.md:411`): in a cell without an event the clipped answer scores 0.001 against
0.008, a gain of 0.007 nats; in a cell with an event it scores 6.91 against 4.83, a loss of
2.08 nats. The model collects a small gain in most cells and pays rarely. That is what the
development median (−0.013) and mean (+0.017) show (`manuscript.md:540-541`).

Three consequences for how the result is read:

1. In up to half its answers the primary model is, after the clip, the same forecaster as the
   rule of thumb, which states zero in 96% of cells (`manuscript.md:720`). The contrast with
   the rule of thumb is "the one analysis with power" (`manuscript.md:531-532`). The paper
   should report in what share of cells the two clipped probabilities are equal, because in
   those cells the contrast compares a forecaster with itself.
2. A habit of very small stated probabilities is a known trait of verbalized probabilities
   from language models, tied to how the question is asked (Section 4, rows C5 to C7). It may
   be a property of this elicitation and not of the model's knowledge. That is a second
   reason for the format variant of concern 3.
3. For a hazard product, a forecaster that says "less than one in a thousand" where the
   official forecast says one in a hundred is not close to it in any practical sense, even
   where the score difference is inside the margin. The limitation on the clip
   (`manuscript.md:775-779`) says the mean moves with the clip; it does not say which way the
   model errs.

**What would answer it.** State the factor-of-five and the 88% in Section 2.7 and in the clip
limitation (Section 5, T7). Report for every model the distribution of stated M≥5
probabilities (a histogram on a logarithmic axis and the most frequent values), the share at
or below the clip, the share of cells where the clipped value equals the rule of thumb's,
and after unsealing a reliability table for the stated probability (forecast bins against
observed frequency) beside the count-based diagnostics already registered.

**Kind of fix.** Text only for the first item; the rest are new descriptive analyses of data
already collected, computed with the registered ones.

### 6. Nothing shows what the model does with the catalog, and the behavioral probes skip the primary model

**What the manuscript says.** "The probes change one input of a development item at a time
(the mainshock magnitude, the time since it, the number of earthquakes in the catalog and
their pattern in time) and compare how far the forecasts of `claude-opus-4-6`,
`claude-sonnet-4-6` and `claude-opus-5-5` move with how far the RJ model's does; they use no
outcome." (`manuscript.md:635-639`).

**Why it is a problem.** I checked the prompt for the answer in disguise and found none: it
holds no official number, no model parameter, no worked example and no base rate
(`prompts/user_context.txt`, `prompts/catalog_section.txt`, `prompts/v3/task_direct_A.txt`).
What it does hold is the count of M≥5 events so far (the rule of thumb's only input) and the
mainshock's magnitude and region (the generic model's only inputs). A model that had learned
the generic parameters from the literature could answer from the mainshock line alone. That
is not a flaw; it is what the generic-model check is for. But the paper then needs to show
which of the two the language model is doing, and for the primary model it has nothing:

1. The probes run on three Claude models (`src/laf/d1.py:43`), not on `gpt-5.1` or
   `gpt-6.1-sol`.
2. The first stage had a mainshock-only arm (`prompts/catalog_none.txt`: "No list of
   earthquakes is provided for this forecast. Base it on the mainshock alone."). The
   confirmatory blocks send only the arm with the catalog (`src/laf/runner.py:119-145`). So
   the study cannot say whether the catalog changes the primary model's forecast at all.
3. The under-forecast of concern 5 suggests that the model is not reproducing the generic
   model either. What it is doing is the most interesting open question about the model, and
   the design has no arm that addresses it.

**What would answer it.** The mainshock-only arm for `gpt-5.1` on the primary set, and the
behavioral probes for `gpt-5.1` with the registered prompt, both before the withdrawal. The
mainshock-only arm is the language-model counterpart of the generic-model check: if the
model scores the same with and without the catalog, the paper can say that it used nothing
about the sequence.

**Kind of fix.** New analyses (deviations, exploratory, paid, before 1 April 2027).

### 7. Three samples with no control of sampling: say what was not controllable, and report the spread

**What the manuscript says.** "Each item was sent three times, and a model's score in a cell
is the mean over its three answers, which estimates the expected score of a single answer."
(`manuscript.md:327-328`). "All requests were made without sampling parameters"
(`manuscript.md:310-311`).

**Why it is a problem.** The estimand is well defined and I have no objection to it. Three
things are missing.

1. *Why there is no temperature.* A reader from the LLM field will ask why temperature was
   not fixed. If these models at these reasoning settings do not accept sampling parameters,
   say so and cite the vendor pages; if they do, give the reason for leaving the defaults. I
   did not verify the vendors' rules.
2. *The spread between the three answers.* How far the three stated probabilities of one item
   differ decides how much of the result is sampling noise. The manuscript gives no figure
   for it, from development or otherwise. Report, per model, the spread of the three answers
   on the log-odds scale and how often they fall on different sides of the clip.
3. *The pooled forecast.* The logarithmic score is convex, so the score of the mean of three
   probabilities is never worse than the mean of the three scores, whatever the outcome. The
   per-answer estimand is therefore the least favorable way to use three answers, and pooling
   several answers is standard in the literature the reference list already holds
   (`Schoenegger_2024`, `Halawi_2024`, both uncited). The mean-probability forecast from the
   same three answers costs nothing and shows how much of any deficit is noise. The
   limitation "One prompt, one answer" (`manuscript.md:764-766`) names tools, fine-tuning and
   a better prompt, and not pooling.

**Kind of fix.** Text only for item 1. Items 2 and 3 are new analyses of data already
collected (exploratory, no model call).

### 8. Reasoning settings were fixed by pilots of three calls, and the primary model's setting by a pilot at half the output limit

**What the manuscript says.** "Reasoning settings were fixed on development items before the
freeze (Table 1) by pilots; for `gpt-5.1` and `claude-sonnet-4-6` a higher setting used up
the pilot's output limit before giving an answer. For `gpt-5.1` that limit was 16,000 tokens,
half the study's (Table S1)." (`manuscript.md:302-305`).

**Why it is a problem.** The disclosure is exact, and it means that `gpt-5.1` at `high` was
never tried at the study's limit of 32,000 tokens. The primary result is for `medium`, chosen
because `high` failed three of three calls under a limit the study does not use. A reader
cannot tell whether the model's best available setting was tested. The effect of reasoning
effort on forecasts of this kind is not known in either direction (Section 4, row C8 holds a
paper whose title reports that extra reasoning does not always help elicitation; I read only
the title).

The output limit also interacts with the invalid-answer rule. An answer cut off at the limit
costs $\log 2$. Long catalogs belong to active sequences, which are the sequences where an
M≥5 aftershock is likely, so cut-off answers need not be spread evenly over outcomes. The
registered report by outcome (`manuscript.md:343-344`) covers that. It does not separate the
reasons.

**What would answer it.** Text: state in Section 2.5 and in the abstract that the result is
for effort `medium`. Report invalid answers by reason (refusal, cut off at the limit,
unparseable, probability missing or out of range, other model) and by prompt length. If the
budget allows, `gpt-5.1` at `high` with the 32,000 limit on the primary set as an exploratory
arm before the withdrawal.

**Kind of fix.** Text only, plus a breakdown of data already collected; the `high` arm is a
new analysis (deviation, exploratory, paid).

### 9. The "Use of AI tools" section leaves open what a referee needs to assess it

**What the manuscript says.** The software "was written with an LLM coding assistant ([TBD:
tool and versions]) under my direction, and changes to it were checked by automated tests and
[TBD: the review process the author wants to state]." (`manuscript.md:647-649`). "[TBD: N;
three if the assistant is Anthropic's, two if OpenAI's] of the five models evaluated here come
from the vendor of that assistant." (`manuscript.md:650-651`). "What I verified myself: [TBD:
what the author personally checked, for example a sample of cells scored by hand against the
code]." (`manuscript.md:656-657`).

**Why it is a problem.** The section is candid, and its last sentences ("It does not show
that the code is correct, and it does not make the evaluation independent of the tool that
built it") are the right ones. Four things are missing.

1. *What the assistant could see.* The prior-exposure list (`supplement.md:7-39`) describes
   what the author saw. An assistant with a shell on the machine that holds the sealed
   outcomes, and with network access to a public catalog, is a second observer. The software
   lock binds the analysis code, not an agent that can run its own commands. The one place
   where the supplement meets this is item 6: "The reviewer's script loaded a table that also
   carries the official products' observation counts and reports that those columns were
   neither printed nor used." (`supplement.md:37-39`). The paper should state what the
   assistant's sessions could read, what kept them from the outcomes, whether the session
   records are kept, and that the claim of blindness for the assistant rests on those
   records.
2. *The assistant shaped the design, not only the code.* Table S1 shows that reviews by LLM
   agents led to the change of the primary score, the margin's restoration, the controls and
   the added sensitivity analyses (`supplement.md:57-63`). The manuscript says who the
   reviewers were in kind ("LLM agents instructed to act as hostile referees",
   `manuscript.md:790-791`) and not which models. If a reviewing model is also an evaluated
   model, a model helped design the test that scores it, and the reader should be told. It
   helps the author's case that the only test with a verdict is on the other vendor's model,
   if the assistant is from the vendor the placeholder suggests; say that too.
3. *The author's own verification.* The journal's policy, as the project's notes quote it:
   "We ask the authors to always verify any results coming out of any interactions with AI."
   (`docs/research/seismica-guidelines.md:126`). The sentence that would meet it is still a
   placeholder. I suggest fixing now, before the outcomes are opened, what will be checked by
   hand: a random sample of cells, drawn by a seed registered in the deviations log, scored
   with a calculator from the archived answer and the published official probability.
4. *The benchmark's future.* The repository, the items and, after publication, the outcomes
   are public text that later models will be trained on. For the five models here that
   changes nothing. For anyone who reuses these sequences on a later model it matters. State
   it in the data availability section, and consider the usual marker string in the released
   files so that training pipelines can exclude them.

**Kind of fix.** Text only. The hand check is a new verification step to fix before
unsealing.

## 3 Minor concerns

1. **Retries.** `manuscript.md:345-347` reads as a rule for all runs. It is the rule for the
   retrospective batches (Section 5, discrepancy 1).
2. **The `notes` field.** Every answer carries a required free-text field
   (`prompts/v3/schema_direct.json:95-98`: "At most two sentences on the main
   considerations."). The manuscript does not mention it. It is the only visible trace of the
   model's reasoning (the reasoning tokens are not returned as text) and a cheap source for a
   qualitative look: how often the notes name the Omori law or Båth's law, a regional rate,
   or a remembered event. Say that the field exists and whether it is analyzed.
3. **"Clean".** The word carries more than the rule delivers. "After the documented cutoff"
   says the same without the claim.
4. **The protocol calls the unit "a single chatbot answer"** (`preregistration-v2.md:83`);
   the manuscript says the request "is not a conversation in a consumer chatbot"
   (`manuscript.md:310`). The manuscript is right about the code. Note the protocol's wording
   as loose, so that a reader who compares the two is not misled.
5. **Dates after the cutoff.** The models are shown issue times one to two years after their
   documented cutoffs and told "Treat the issue time as the present."
   (`prompts/v3/system_A.txt:9`). Some models respond to a date beyond their training with
   doubt or with outdated assumptions. The notes field would show it; a sentence would do.
6. **Version timing as information.** Not verified: whether USGS issues an updated version
   sooner or later depending on activity. If it does, the issue time in the prompt
   (`prompts/user_context.txt:9-10`) carries information that only a forecaster reading the
   prompt as text can use. The author will know; one sentence either way.
7. **Table 1** should carry the release date of each model, since two sensitivity analyses
   use it, and the interface used.
8. **Structured output.** Say which mechanism enforced the schema (strict mode for OpenAI,
   `src/laf/openai_runner.py:64`; the output format field for Anthropic,
   `src/laf/providers.py:77`), and that the schema enforces types and field names but not
   ranges or order, which is why out-of-range and non-monotone answers can occur
   (`prompts/README.md:28-30`). Forcing a format can itself change answers (Section 4, row
   F2).
9. **The first stage's models** are not named where the first stage is introduced
   (`manuscript.md:164-165`).
10. **Cost.** Seismica readers will want to know that a forecast costs cents and how long it
    takes, next to the cost of the statistical baselines.
11. **The journal's rule on reviewers and language models.** The project's notes quote the
    journal: reviewers "may not paste text from submitted manuscripts into ChatGPT or similar
    AI language models" (`docs/research/seismica-guidelines.md:134-135`). The LLM-agent
    reviews here are the author's own, before submission, so the rule does not apply to them.
    The cover letter could say that these reviews exist and are in the repository.

## 4 Related work

"Verified" means that a search in this review returned the record with this title and
identifier; I read abstracts where the row says so and no full text. "From memory, not
verified" means no search result confirmed it. "In bib, uncited" means the entry is in
`references.bib` and the text does not cite it yet (the header comment at
`manuscript.md:27-32` lists some of these as still to be read).

### 4.1 Missing or uncited papers

**A. Language models and learned models in seismology and earthquake forecasting**

| # | Paper | Why it matters here, and where it belongs | Status |
|---|---|---|---|
| A1 | Rundle, Fox, Donnellan, Ludwig (2024). Nowcasting Earthquakes with QuakeGPT: Methods and First Results. arXiv [2406.09471](https://arxiv.org/abs/2406.09471) | A transformer trained on simulated catalogs. Its name will make readers think it is prior work on the same question. Introduction, second paragraph: one sentence that sets it apart from a general-purpose model. The project's own search log lists it; the reference list does not. | Verified |
| A2 | Nanjo et al. (2026). Nowcasting earthquakes with QuakeGPT off Hokkaido and Tohoku, Japan. arXiv [2611.40228](https://arxiv.org/abs/2611.40228) | A recent application of A1; cite with it if space allows. | Verified (title only) |
| A3 | Jafari, Fox, Rundle et al. (2024). Time Series Foundation Models and Deep Learning Architectures for Earthquake Temporal and Spatial Nowcasting. arXiv [2408.11990](https://arxiv.org/abs/2408.11990) | Pretrained time-series models applied to seismicity: the nearest "foundation model forecasts earthquakes" work. Same sentence as A1. | Verified |
| A4 | Wang et al. (2025). SeisMoLLM: Advancing Seismic Monitoring via Cross-modal Transfer with Pre-trained Large Language Model. arXiv [2502.19960](https://arxiv.org/abs/2502.19960) | A pretrained language model used as the backbone for waveform tasks. A reader may take "LLM in seismology" to mean this. Introduction, with the shaking-intensity citations. | Verified |
| A5 | Liu et al. (2024). SeisLM: a Foundation Model for Seismic Waveforms. arXiv [2410.15765](https://arxiv.org/abs/2410.15765) | The best-known waveform foundation model; one clause to say that it is not a language model and does not forecast. | Verified |
| A6 | Blanco, Liu, Mousavi (2026). Chatting with the Earth: Seismic Data Processing via Multimodal Time-Series Language Models. arXiv [2612.08456](https://arxiv.org/abs/2612.08456) | A language model that reads seismic time series. Same clause as A4. | Verified (title only) |
| A7 | Hill et al. (2026). TREMORS: An Agentic Assistant for Multi-Datacenter Seismic Data Acquisition. arXiv [2609.01777](https://arxiv.org/abs/2609.01777). Vemula et al. (2026). An Agentic Interface for End-to-End Probabilistic Seismic Hazard and Risk Analysis. doi [10.1038/s44304-026-00262-z](https://doi.org/10.1038/s44304-026-00262-z) | Language-model agents as tools in seismology: none forecasts. One sentence in the introduction supports the novelty claim better than silence does. Both are in the project's search log. | Verified (titles) |
| A8 | Dascher-Cousineau, Shchur, Brodsky, Günnemann (2023). Using Deep Learning for Flexible and Scalable Earthquake Forecasting. Geophys. Res. Lett. 50(17). doi [10.1029/2023GL103909](https://doi.org/10.1029/2023GL103909) | A neural point process reported to improve on ETAS for catalogs above about 10,000 events. It contradicts "only now" in the introduction (Section 4.2). | Verified (web search) |
| A9 | Zlydenko et al. (2023). A neural encoder for earthquake rate forecasting. Sci. Rep. doi [10.1038/s41598-023-38033-9](https://doi.org/10.1038/s41598-023-38033-9) | A second 2023 learned model compared with ETAS. Same sentence as A8. | Verified |
| A10 | Igilik (2026). Evaluating Neural Probabilistic Forecasts of Sparse Earthquake Counts: What Survives a Careful Evaluation. arXiv [2605.21437](https://arxiv.org/abs/2605.21437) | Sparse earthquake counts, a learned model whose gain came from one cell-week, and a list of evaluation traps (single seed, too few resamples). Supports the introduction's third problem and the "few sequences decide" limitation. | Verified (abstract read) |
| A11 | Selberg (2026). QuakeZero: Fast Global Aftershock Forecasting via Amortized Bayesian ETAS. EarthArXiv. doi [10.31223/x51n7x](https://doi.org/10.31223/x51n7x) | A recent trained aftershock forecaster on 249 sequences; belongs with `Zhu_2026` and `Xiong_2026` if that sentence stays. | Verified (abstract read) |
| A12 | `Stockman_2023`, `Schneider_2024` | In bib, uncited. The first is a neural point process on a real sequence; the second is the human-expert counterpart of asking a model for aftershock parameters. | In bib, uncited |

**B. Forecasting benchmarks for language models and their contamination controls**

| # | Paper | Why it matters here, and where it belongs | Status |
|---|---|---|---|
| B1 | `Paleka_2025` (Pitfalls in Evaluating Language Model Forecasters) | The standard list of what goes wrong in this kind of evaluation: leakage, and benchmark results that do not carry over. Introduction (first problem) and Section 4.1. | In bib, uncited; verified |
| B2 | `Halawi_2024`, `Schoenegger_2024` | Retrieval and pooling of several answers are what the strongest language-model forecasters use; this study uses neither. "One prompt, one answer" limitation. | In bib, uncited |
| B3 | Li et al. (2026). Simulated Ignorance Fails: A Systematic Study of LLM Behaviors on Forecasting Problems Before Model Knowledge Cutoff. arXiv [2601.13717](https://arxiv.org/abs/2601.13717) | Shows that telling a model to ignore what it knows does not work. Direct support for "The only complete remedy is to forecast events that had not happened when the model was trained" (`manuscript.md:110-111`). | Verified (abstract read) |
| B4 | Zhang, Chen, Stadie (2026). All Leaks Count, Some Count More: Interpretable Temporal Contamination Detection and Mitigation in LLM Backtesting. arXiv [2602.17234](https://arxiv.org/abs/2602.17234) | Companion of `Zhang_2026` on detecting leakage in retrospective tests; Section 4.1, contamination. | Verified (title only) |
| B5 | Pęzik et al. (2025). LLMLagBench: Identifying Temporal Training Boundaries in Large Language Models. arXiv [2511.12116](https://arxiv.org/abs/2511.12116) | A method to estimate a model's real knowledge boundary from questions about dated events, for models with declared and undeclared cutoffs. It is the template for probe (b) of concern 1. Beside `Cheng_2024`. | Verified (abstract read) |
| B6 | Bhaskara, Gupta, Yeon (2026). Approximate Recall, Approximate Forecasts: Recall as a Diagnostic for LLM Forecasting Errors. arXiv [2611.10891](https://arxiv.org/abs/2611.10891) | Recall of past events as a measured diagnostic of forecasting error. Supports running a recall probe; beside `Gao_2025`. | Verified (abstract read) |
| B7 | Gao et al. (2025). Can Prompts Rewind Time for LLMs? Evaluating the Effectiveness of Prompted Knowledge Cutoffs. arXiv [2510.02340](https://arxiv.org/abs/2510.02340) | Same point as B3 from another group; optional. | Verified (title only) |
| B8 | Dai, Teehan, Ren (2024). Are LLMs Prescient? A Continuous Evaluation using Daily News as the Oracle. arXiv [2411.08324](https://arxiv.org/abs/2411.08324). Yang et al. (2025). LLM-as-a-Prophet: Understanding Predictive Intelligence with Prophet Arena. arXiv [2510.17638](https://arxiv.org/abs/2510.17638) | Prospective, continuously updated evaluations: the general-domain counterparts of the prospective arm. Introduction, with `Karger_2024`. | Verified (titles) |
| B9 | Schoenegger, Park (2023). Large Language Model Prediction Capabilities: Evidence from a Real-World Forecasting Tournament. arXiv [2310.13014](https://arxiv.org/abs/2310.13014) | An early prospective test of a language model against human forecasters in a live tournament. Introduction, "scored as probabilistic forecasters against human forecasters". | Verified (title only) |
| B10 | Paleka et al. (2024). Consistency Checks for Language Model Forecasters. arXiv [2412.18544](https://arxiv.org/abs/2412.18544) | Scoring forecasters by the consistency of related forecasts, which needs no outcome. The probability-against-quantiles contradiction is such a check. "Two forecasts in one answer" limitation. | Verified (title only) |
| B11 | Qin, Andriushchenko (2026). QuantSightBench: Evaluating LLM Quantitative Forecasting with Prediction Intervals. arXiv [2604.15859](https://arxiv.org/abs/2604.15859) | Language models asked for intervals of numerical quantities: the nearest work to the nine-quantile elicitation. Section 2.7. In the project's search log, not in the reference list. | Verified (title only) |
| B12 | Ma et al. (2026). OracleProto. arXiv [2605.03762](https://arxiv.org/abs/2605.03762). Ye et al. (2026). Hindcast: Replaying Prediction Markets to Evaluate LLM Forecasters. arXiv [2607.14051](https://arxiv.org/abs/2607.14051) | Retrospective frameworks built on knowledge cutoffs; optional context for the retrospective arm. | Verified (titles) |

**C. Language models on time series, rare events and stated probabilities**

| # | Paper | Why it matters here, and where it belongs | Status |
|---|---|---|---|
| C1 | `Gruver_2023`, `Requeima_2024` | Language models as numerical forecasters and as sources of predictive distributions. Introduction and Section 2.7. | In bib, uncited; verified |
| C2 | Tan et al. (2024). Are Language Models Actually Useful for Time Series Forecasting? arXiv [2406.16964](https://arxiv.org/abs/2406.16964) | The skeptical counterweight to C1: simple baselines match language-model forecasters. It is the general form of this study's generic-model check. Introduction. | Verified (title only) |
| C3 | Park et al. (2025). Revisiting LLMs as Zero-Shot Time-Series Forecasters: Small Noise Can Break Large Models. arXiv [2506.00457](https://arxiv.org/abs/2506.00457) | Fragility of prompted forecasts to small input changes; prompt-sensitivity limitation. | Verified (title only) |
| C4 | Du et al. (2025). Advancing real-time infectious disease forecasting using large language models. Nat. Comput. Sci. doi [10.1038/s43588-025-00798-6](https://doi.org/10.1038/s43588-025-00798-6) | The nearest analog in another hazard field: a language model compared with operational forecasts in real time. As I recall, that model is fine-tuned (not verified), which would sharpen what "general-purpose" means here. Introduction. | Verified (title only) |
| C5 | Tian et al. (2023). Just Ask for Calibration: Strategies for Eliciting Calibrated Confidence Scores from Language Models Fine-Tuned with Human Feedback. arXiv [2305.14975](https://arxiv.org/abs/2305.14975) | Stated probabilities depend on how they are asked for. Sections 2.5 and 2.7 (the 49% at or below 0.001). | Verified (title only) |
| C6 | Kim, Kang (2026). Same Answer, Different Confidence: Protocol Sensitivity in LLM Confidence Calibration. arXiv [2605.27752](https://arxiv.org/abs/2605.27752) | The elicitation protocol changes the stated confidence for the same answer. Concern 3. | Verified (title only) |
| C7 | Zhu, Griffiths (2024). Incoherent Probability Judgments in Large Language Models. arXiv [2401.16646](https://arxiv.org/abs/2401.16646) | Language models give probability judgments that break the rules of probability. The 85% contradiction rate is an instance. "Two forecasts in one answer". | Verified (title only) |
| C8 | Selby et al. (2025). Had enough of experts? Quantitative knowledge retrieval from large language models. Stat. doi [10.1002/sta4.70054](https://doi.org/10.1002/sta4.70054). Capstick et al. (2024). AutoElicit. arXiv [2411.17284](https://arxiv.org/abs/2411.17284). Hobor et al. (2026). Bayesian Elicitation with LLMs: Model Size Helps, Extra "Reasoning" Doesn't Always. arXiv [2604.01896](https://arxiv.org/abs/2604.01896) | A language model treated as an elicited expert, and a result on reasoning effort in elicitation. Pair with `Schneider_2024`; concern 8. The first two are in the project's search log. | Verified (titles) |

**D. Pre-registration of evaluations of AI systems**

| # | Paper | Why it matters here, and where it belongs | Status |
|---|---|---|---|
| D1 | Thomas, Gligorić, Shah (2026). Mitigating LLM-based p-Hacking by Preregistering for the Next LLM. arXiv [2606.27687](https://arxiv.org/abs/2606.27687) | Argues that tuning prompts and settings on a model is a route to p-hacking, and proposes running the confirmatory analysis on a model that did not exist at registration. In this study the primary model, its effort and the prompt were all fixed on development results from that same model (Table S1). The paper should cite this and say that its protection is the split of sequences, not of models. Sections 2.1 and 4.1. | Verified (abstract read) |
| D2 | Zhu, Zhang (2026). Clean Engineering, Unstable Measurement: A Preregistered Reliability Failure of Black-Box LLM Observers on Shared Endpoints. arXiv [2609.04198](https://arxiv.org/abs/2609.04198) | Two pre-registered campaigns that failed because the same request to the same model name did not return stable results across days. Concern 4; "Reproducibility of the models" limitation. | Verified (abstract read) |
| D3 | Vaccaro (2026). Preregistration for Experiments with AI Agents. arXiv [2606.11217](https://arxiv.org/abs/2606.11217) | Pre-registration when AI agents take part in the research; Section 2.11. | Verified (title only) |
| D4 | Hofman et al. (2023). Pre-registration for Predictive Modeling. arXiv [2311.18807](https://arxiv.org/abs/2311.18807). van Miltenburg, van der Lee, Krahmer (2021). Preregistering NLP Research. arXiv [2103.06944](https://arxiv.org/abs/2103.06944) | Pre-registration in machine learning and in language-technology research; beside `Nosek_2018` in the introduction's fourth problem. | Verified (titles) |

**E. Reproducibility of results from vendor-hosted models**

| # | Paper | Why it matters here, and where it belongs | Status |
|---|---|---|---|
| E1 | Chen, Zaharia, Zou (2023). How is ChatGPT's behavior changing over time? arXiv [2307.09009](https://arxiv.org/abs/2307.09009) | The standard citation for behavior that changed under one model name. "Reproducibility of the models" limitation. | Verified |
| E2 | Pozzobon et al. (2023). On the Challenges of Using Black-Box APIs for Toxicity Evaluation in Research. arXiv [2304.12397](https://arxiv.org/abs/2304.12397). La Malfa et al. (2023). Language Models as a Service: Overview of a New Paradigm and its Challenges. arXiv [2309.16573](https://arxiv.org/abs/2309.16573) | Research built on hosted interfaces loses reproducibility when the service changes or ends. Same limitation. | Verified (titles) |
| E3 | Dong et al. (2026). Critical Model Lifecycle Dependency for Scientific Progress. arXiv [2611.37612](https://arxiv.org/abs/2611.37612). Queen, Zou (2026). The Shelf Life of LLM Findings. arXiv [2612.14811](https://arxiv.org/abs/2612.14811) | Model retirement and how long a finding about one model stays true: the question a reader will ask about a primary model withdrawn before publication. Discussion. | Verified (titles only) |
| E4 | Chauvin, Le Merrer, Taïani (2025). Log Probability Tracking of LLM APIs. arXiv [2512.03816](https://arxiv.org/abs/2512.03816) | A method to detect changes in a hosted model; context for the sentinel set of concern 4. | Verified (title only) |
| E5 | Palmer, Smith, Spirling, "Using proprietary language models in academic research requires explicit justification", Nat. Comput. Sci.; Ollion et al., "The dangers of using proprietary LLMs for research", Nat. Mach. Intell.; Rogers, "Closed AI models make bad baselines" | The argument that a study should include an open model or justify its absence. Concern 2. | From memory, not verified |
| E6 | Miller, "Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations", arXiv 2411.00640 | Clustered standard errors and repeated sampling in evaluations of language models; Section 2.8 and concern 7. | From memory, not verified (a title search returned nothing) |

**F. Prompt sensitivity and output format**

| # | Paper | Why it matters here, and where it belongs | Status |
|---|---|---|---|
| F1 | Sclar et al. (2023). Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design or: How I learned to start worrying about prompt formatting. arXiv [2310.11324](https://arxiv.org/abs/2310.11324) | Formatting choices with no meaning change results by large amounts. Concern 3; "Wording" limitation. | Verified |
| F2 | Tam et al. (2024). Let Me Speak Freely? A Study on the Impact of Format Restrictions on Performance of Large Language Models. arXiv [2408.02442](https://arxiv.org/abs/2408.02442) | Forcing a structured format can lower performance. Every answer in this study is forced into a schema. Section 2.5. | Verified |
| F3 | Mizrahi et al., "State of What Art? A Call for Multi-Prompt LLM Evaluation", TACL | The case against conclusions from a single prompt. Concern 3. | From memory, not verified |

### 4.2 Novelty claims checked against the search

1. **The main claim holds against what I found.** "To my knowledge, no study has scored the
   aftershock forecasts of a general-purpose LLM with proper scoring rules against an
   operational forecast (the search is logged in the project repository)."
   (`manuscript.md:100-102`). My searches (semantic and keyword search of a preprint and
   journal corpus, and one web search) found no such study, including among records posted
   after the project's own search log. The limits of that statement are in Section 6. The
   claim would be safer with the search's coverage and end date in the sentence, and with
   A1, A3 and A4 cited beside it so that the reader sees what the nearest work is.
2. **Contradicted: "only now".** "gains over ETAS or the operational forecast are only now
   being reported for models trained for the task [@Xiong_2026; @Zhu_2026]"
   (`manuscript.md:90-91`). RECAST (A8) reported an improvement over ETAS on Southern
   California catalogs in 2023, and A9 is a second comparison from the same year. The
   reference list itself holds `Stockman_2023`. Replace the sentence (Section 5, T1).
3. **In tension with the paper's own design.** "comparing scores before and after the cutoff
   cannot by itself detect the leak [@Zhang_2026]" (`manuscript.md:109-110`) against the
   registered release contrast (concern 1, point 3).
4. **Needs a definition.** "General-purpose large language models (LLMs) are a different kind
   of forecaster. They are not trained on earthquake catalogs for this task"
   (`manuscript.md:93-94`). With A1, A3, A4 and C4 in view, "general-purpose" should be
   defined in one sentence: a model trained on general text, used as served, with no training
   or fine-tuning on catalogs and no task-specific component.
5. **Supported.** "The only complete remedy is to forecast events that had not happened when
   the model was trained" (`manuscript.md:110-111`) is what B3 and B7 find; cite one.

## 5 Manuscript against code and prompt files, and text fixes

### 5.1 What I checked and found to match

- No sampling parameters, tools, prefill or fallbacks; endpoints pinned
  (`src/laf/providers.py:62-81`, `src/laf/openai_runner.py:55-68`).
- Reasoning settings of Table 1: `claude-opus-5-5` sent without a `thinking` field at effort
  `high`; the two 4.6 models with adaptive thinking at `medium` and `low`
  (`src/laf/providers.py:31-41`, `:69-81`); the OpenAI models with an explicit effort
  (`src/laf/openai_runner.py:62`).
- Output limit 32,000 tokens in batches and live (`src/laf/runner.py:21`,
  `src/laf/openai_runner.py:42`, `src/laf/prospective.py:32`).
- Three answers per item (`src/laf/runner.py:119-127`, `src/laf/prospective.py:29`).
- What the prompt asks for (`prompts/v3/task_direct_A.txt:2-10`) and what the system prompt
  says about scoring, tools and the issue time (`prompts/v3/system_A.txt:7-14`).
- The catalog from M3, 7 days before the mainshock, at most 800 rows with daily counts beyond
  (`prompts/catalog_section.txt:1-4`, `src/laf/items.py:15`, `src/laf/prompts.py:48-59`).
- The invalid-answer rule for the primary score (`src/laf/schemas.py:89-108`) and the
  treatment of an answer from another model (`src/laf/d2.py:38-39`).

### 5.2 Where they differ

1. **Retries.** Manuscript: "Only a failure to deliver any answer counts as a transport
   error. Such a request was sent up to ten times in all; persistent failures are listed and
   left out of the estimate, so a cell with no delivered answer drops out."
   (`manuscript.md:345-347`). Protocol: "Retrospective transport errors are retried, up to 10
   attempts." (`preregistration-v2.md:745`). Code: `MAX_ATTEMPTS = 10  # retrospective
   transport errors (prereg v2 section 7)` (`src/laf/runner.py:335`); the live calls use
   `attempts: int = 4` inside one call (`src/laf/providers.py:111`,
   `src/laf/openai_runner.py:206`) and are not sent again later. The manuscript drops
   "retrospective".
2. **"At most 800 events".** Manuscript: "(at most 800 events, with daily counts beyond
   that)" (`manuscript.md:317`). Code: "Only the {len(item.catalog)} most recent events are
   listed." (`src/laf/prompts.py:50`). The manuscript does not say that the kept rows are the
   most recent ones. For an early, very active sequence this decides what the model sees.
3. **The request is described without its interface or its fourth output.** The manuscript
   lists "a system prompt …, a JSON schema for the answer, a fixed reasoning setting and the
   catalog" (`manuscript.md:308-310`). The code sends retrospective requests through batch
   interfaces and live ones synchronously (concern 4), and the schema requires a `notes`
   string (`prompts/v3/schema_direct.json:100-105`). Neither is in the text. This is an
   omission, not a contradiction.
4. **The protocol's "chatbot".** `preregistration-v2.md:83`: "**Unit of answer:** a single
   chatbot answer to a fixed prompt." against `manuscript.md:310`: "it is not a conversation
   in a consumer chatbot". The manuscript matches the code.

### 5.3 Text fixes, verbatim

Each uses only facts already in the manuscript, the protocol or the code. None changes an
analysis.

**T1** (`manuscript.md:90-91`)
Old: "and gains over ETAS or the operational forecast are only now being reported for models
trained for the task [@Xiong_2026; @Zhu_2026]."
New: "and the gains over ETAS or the operational forecast that have been reported come from
models trained for the task [RECAST; @Xiong_2026; @Zhu_2026]." (RECAST is row A8; add it to
the reference list.)

**T2** (`manuscript.md:99-100`)
Old: "They are also what a member of the public can consult within minutes of an earthquake,
whether or not an official forecast exists for it."
New: "They are also available within minutes of an earthquake, whether or not an official
forecast exists for it. This study does not test what a member of the public would get from a
chat product: it tests one fixed request through the vendor's programming interface, with a
catalog supplied and no tools (Section 2.5)."

**T3** (`manuscript.md:345-347`)
Old: "Such a request was sent up to ten times in all; persistent failures are listed and left
out of the estimate, so a cell with no delivered answer drops out."
New: "In the retrospective runs such a request was sent up to ten times in all. In the
prospective arm a call was attempted up to four times in a row, and a call that still failed
was not sent again. Persistent failures are listed and left out of the estimate, so a cell
with no delivered answer drops out."

**T4** (`manuscript.md:316-317`)
Old: "lists the catalog of M≥3 events in the circle from 7 days before the mainshock to the
information cutoff (at most 800 events, with daily counts beyond that)."
New: "lists the catalog of M≥3 events in the circle from 7 days before the mainshock to the
information cutoff (the 800 most recent events, with daily counts for the whole period when
there are more). The mainshock's place name and coordinates and all times are given as they
are, in UTC, so a model that had seen the sequence could recognize it (Section 4.1)."

**T5** (`manuscript.md:311-313`, after "to the vendors' own endpoints.")
Add: "Retrospective requests went through each vendor's batch interface and prospective ones
through synchronous calls, streamed for the Anthropic model. The answer schema also holds a
free-text note, asked to be at most two sentences, which is not scored."

**T6** (`manuscript.md:327-328`)
Old: "Each item was sent three times, and a model's score in a cell is the mean over its three
answers, which estimates the expected score of a single answer."
New: "Each item was sent three times, and a model's score in a cell is the mean over its three
answers, which estimates the expected score of a single answer. It is not the score of a
forecast pooled from the three: because the logarithmic score is convex, the mean of the
three probabilities never scores worse than this."

**T7** (`manuscript.md:421-422`)
Old: "In development the probability stated by the primary model was at or below 0.001 in 49%
of its answers."
New: "In development the probability stated by the primary model was at or below 0.001 in 49%
of its answers; before the clip it was at or below the official probability in 88% of
answers, and a fifth of it at the median."

**T8** (`manuscript.md:747-748`)
Old: "The difference between the two groups is reported with its 90% interval,"
New: "The difference between the two groups is reported with its 90% interval; with 27
sequences in the later group, an interval that covers zero does not show that there was no
leak [@Zhang_2026],"

**T9** (`manuscript.md:764-766`)
Old: "The result describes a single answer to a fixed prompt without tools. It bounds neither
what a model could do with tools, fine-tuning or a better prompt, nor what a user would get
with a different question."
New: "The result describes a single answer to a fixed prompt, in one answer format and at one
reasoning setting per model, without tools. It bounds neither what a model could do with
tools, fine-tuning, a better prompt, another answer format or several pooled answers, nor
what a user would get with a different question."

**T10** (`manuscript.md:787-788`)
Old: "The paraphrase check runs for two models only."
New: "The paraphrase check runs for two models only, and the paraphrase keeps the structure,
the order of the requested numbers and the answer schema of the registered prompt, so it
tests the wording and nothing else."

I do not propose verbatim text for the title, the abstract, Section 2.11 or a new row of
Table S1: the first two are fixed by the protocol's outcome table, and the others need facts
that only the author has.

## 6 What I did not cover

- **Blind data.** I opened nothing under `runs/` or `data/`. Every statement here about
  answers already collected comes from the manuscript, the supplement or the protocol.
- **Running anything.** I ran no code and no test. "Matches the code" means that I read the
  code and the prompt files, not that I executed a request or rendered a prompt.
- **Vendor facts.** I did not check the vendors' pages for cutoffs, release and withdrawal
  dates, whether sampling parameters are accepted, what "knowledge cutoff" means, or whether
  an undated identifier is a fixed snapshot. Where a concern depends on one of these I say
  so.
- **The first-stage record.** I read the model registry and three ADRs (0014, 0018 in part,
  0015 in part), not the first-stage write-up or its results files. The development figures I
  quote for the models that were not carried forward are from `0018-analysis-and-power.md`
  and concern an earlier score and prompt.
- **Papers.** I read titles and, where the tables say so, abstracts as returned by the
  search tools. I read no full text. Three rows are from memory and marked. The search
  covered a preprint and journal corpus and one general web search; it did not cover
  conference abstracts (AGU, SSA, EGU), non-English venues or workshop papers, so "found no
  such study" in Section 4.2 is bounded by that.
- **Other referees' ground.** The ETAS reimplementation, the rebuilt catalogs, the bootstrap
  and its size, the margin, the exclusion rule and the timeliness evidence of the prospective
  arm. I touch the clip and the controls only where they meet model behavior.
- **Earlier reviews.** I did not read `docs/reviews/` or `docs/proposals/`, so some of these
  points may repeat or contradict what earlier reviews said and what the author already
  decided. Decision 49 of the protocol (no recall probe) is one I know I am arguing against.
- **The live service.** I did not read the deployed service's worktree or its logs. What I
  say about the prospective arm's calls comes from `src/laf/prospective.py` at the frozen
  commit.
