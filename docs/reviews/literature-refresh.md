# Literature refresh

Search date: 2026-12-25.

This note lists work that appeared, or changed status, from about 2026-11-01 to the search
date and that the manuscript should know about, plus older work that
`docs/manuscript/references.bib`, `docs/research/novelty-and-literature.md` and
`docs/reviews/referee-round-citations.md` do not hold. Works already in those three files are
not listed again unless their status changed. Line numbers refer to
`docs/manuscript/manuscript.md` as it stood on the search date. Nothing here was edited into
the manuscript or the bibliography.

Every entry was checked at the source named with it. "Abstract only" means I read the abstract
or the metadata record and not the full text; that holds for every entry in this file.
Abstracts taken from Crossref and DataCite records are given in my words, not as quotations.

## 1. Search log

"Index" is a literature index holding the metadata and abstracts of arXiv (complete to
2026-12-24), EarthArXiv (to 2026-12-24), medRxiv (to 2026-12-23) and PubMed (to 2026-12-25).
"Semantic" is a search by meaning over abstracts; "keyword" is a full-text match on abstracts.
Windows are dates of first posting.

| # | Source | Query (abridged) | Window | Hits | Nearest hits / note |
|---|---|---|---|---|---|
| I1 | Index, keyword (10 queries) | aftershock forecast; aftershock language model; earthquake forecasting large language model; ETAS neural point process; operational aftershock forecast; seismicity forecasting foundation model; earthquake forecast LLM; aftershock LLM; earthquake prediction ChatGPT; pseudo-prospective earthquake forecast | 2026-10-20 to 12-25 | 5 | arXiv 2611.37052, 2612.21959; EarthArXiv x52v6x, x59g01, x51n7x (known). No LLM forecaster |
| I2 | Index, semantic | prompting a general-purpose LLM to forecast aftershock counts or earthquake probabilities, scored against ETAS or the USGS operational forecast | 2026-06-01 to 12-25 | 30 | QuakeGen, QuakeGPT, Xiong et al., QuakeZero (all known). No LLM forecaster |
| I3 | Index, semantic | LLM asked to forecast earthquakes or aftershocks; evaluation of LLM earthquake forecasts | 2026-10-15 to 12-25 | 30 | none on topic; QuakeMind 2612.03154, EarthArXiv x5h248, tropical-cyclone LLM papers 2612.07644 and 2612.08120, 2611.05290 |
| I4 | Index, semantic | "Can ChatGPT, Claude or Gemini predict earthquakes?"; benchmark of LLM agents on statistical seismology | 2026-01-01 to 12-25 | 15 | none on topic; TRACE 2603.21152 |
| I5 | Index, keyword (second batch) | language model aftershock; LLM aftershock; chatbot earthquake prediction; and variants | 2026-06-01 to 12-25 | 39 | all false positives (the stem of "ETAS" matches unrelated words) |
| I6 | Index, semantic | ETAS; neural point process; pseudo-prospective earthquake forecast evaluation | 2026-10-15 to 12-25 | 40 | 2611.06348, 2612.21959, x52v6x, 2611.12890 |
| I7 | Index, semantic | evaluation of the USGS operational aftershock forecast; Reasenberg–Jones verification | 2026-06-01 to 12-25 | 15 | nothing new on the USGS forecast; 2611.12890, 2607.26918 |
| I8 | Index, semantic | LLM forecasters; prospective benchmark; temporal leakage; knowledge cutoff | 2026-10-15 to 12-25 | 50 | 2611.23045, 2612.23783, 2611.35160, 2611.21554, 2611.06808, 2611.37981, 2612.05165, 2612.33534, 2610.40940, medRxiv 2026.12.22.26371140 |
| I9 | Index, semantic | LLM calibration on numeric, quantile and rare-event forecasts | 2026-10-15 to 12-25 | 40 | 2612.19335, 2612.02538, 2611.27075 |
| I10 | Index, semantic | LLM stated probability inconsistent with its own quantiles; coherence of LLM probabilistic forecasts | 2026-10-15 to 12-25 | 12 | 2611.17735, 2610.31833 |
| I11 | Index, semantic | zero-shot LLM time-series and hazard forecasts against operational forecasts | 2026-10-15 to 12-25 | 40 | 2612.07644, 2612.08120, medRxiv 2026.11.24.26368762 |
| I12 | Index, semantic | non-inferiority and equivalence testing; pre-registration; bootstrap; scoring rules for rare events | 2026-10-15 to 12-25 | 40 | 2610.23700, 2612.07524, 2610.40366, 2612.38548 |
| I13 | Index, semantic | pre-registered evaluation of language models; inference with clustered or dependent items | 2026-10-15 to 12-25 | 12 | 2611.33622, 2612.40927 |
| A1 | arXiv API | abstract: (LLM OR "language model" OR ChatGPT) AND (aftershock OR earthquake OR seismicity) | submitted 2026-10-15 to 12-25 | 5 | 2612.35524, 2612.08456 (known), 2611.10390, 2611.06555, 2610.31096. None forecasts earthquakes |
| A2 | arXiv abstract pages | 2608.18791, 2607.24109, 2611.37981, 2611.12890 | n/a | 4 | version histories read for the status check and for two dates |
| O1 | OpenAlex, title and abstract | (LLM terms) AND (aftershock OR aftershocks) | from 2026-08-01 | 11 | the only works on topic are this study's own two registrations; the rest are unrelated |
| O2 | OpenAlex, title and abstract | ("language model" OR LLM OR ChatGPT) AND (earthquake OR seismicity) AND (forecast OR prediction) | from 2026-10-15 | 18 | none is an LLM forecaster; Zenodo 24709064 (phase picking) |
| O3 | OpenAlex, title and abstract | (aftershock OR ETAS) AND (forecast OR forecasting) | from 2026-10-20 | 74 | rs-12093596, Zenodo 24433726, 24446349, 24838678, 25127968, 25433518 |
| O4 | OpenAlex, title and abstract, articles | "earthquake forecasting" OR "earthquake forecast(s)" OR "seismicity forecast" OR "operational earthquake forecasting" OR CSEP OR "aftershock forecast(s)" OR "aftershock forecasting" | from 2026-10-20 | 27 | 10.1785/0220260326, 10.1785/0120260137, 10.1785/0120260163, 10.1785/0120260281, 10.1016/j.bdes.2026.100087; 6 hits are unrelated uses of "CSEP" |
| C1 | Crossref, Seismological Research Letters | aftershock forecast ETAS | from 2026-10-25 | 20 | 10.1785/0220260429 (preface, no forecast content), 10.1785/0220260130 (depths from InSAR, no magnitude revision), 10.1785/0220260232 (not opened) |
| C2 | Crossref, Seismica | all items | from 2026-10-25 | 15 | none on forecasting, ETAS or LLMs |
| C3 | Crossref, Bulletin of the Seismological Society of America | forecast forecasting aftershock ETAS predictability | from 2026-10-20 | 5 | 10.1785/0120260137, 10.1785/0120260163, 10.1785/0120260281, 10.1785/0120260057 |
| C4 | Crossref, single records and bibliographic search | the three status items; rs-10587358; rs-12093596; x52v6x; 10.1785/0220260326 | n/a | n/a | no journal version of Xiong et al. or of Zhu found |
| C5 | Crossref, bibliographic search | Schneider, evaluating forecasting performance, U.S. Geological Survey aftershock forecasts | from 2025-06-01 | 12 | no journal version of the 2025 posters on the performance of the USGS forecasts |
| D1 | DataCite, single records | Zenodo 24433726, 24446349, 24838678, 25127968, 25433518, 24709064; USGS 10.5066/P1NQMCXR, 10.5066/P13FAAPO | n/a | 8 | grey literature and software records |
| T1 | jmlr.org TMLR records | dIcNAg6ZuZ (EarthquakeNPP); x3qagPELrp (Temporal Leakage) | n/a | 2 | both are TMLR 2026 articles |
| G1 | GitHub repository search | aftershock llm; aftershock language model; earthquake forecast llm | all dates | 0 | no repository |
| R1 | OSF registrations, title filter | aftershock | all dates | 4 seen | this study's own two; 7tnp6 (aftershock shaking maps, no LLM); one unrelated. The listing was cut off before its end |
| W1 | Web search | large language model aftershock forecast evaluated against the USGS operational aftershock forecast or ETAS, 2026 | n/a | n/a | QuakeGen, Dervisi et al., QuakeGPT (all known). No LLM study |
| W2 | Web search | LLM / ChatGPT / Claude / Gemini aftershock forecast, Brier or log score, December 2026 | n/a | n/a | none |
| W3 | Web search | language model aftershock, AGU Fall Meeting 2026 / SSA 2027 / EGU | n/a | n/a | no abstract found |
| W4 | Web search | "can ChatGPT OR Claude OR Gemini forecast aftershocks?"; study compares chatbot earthquake forecasts with USGS | n/a | n/a | none |
| W5 | Web search | USGS operational aftershock forecast ETAS update 2026, announcement, system change | n/a | n/a | two USGS software releases dated 2026-08-04; no change notice |
| U1 | USGS pages | aftershock forecast overview; software release pages for 10.5066/P1NQMCXR and 10.5066/P13FAAPO | n/a | 3 | the overview says forecasts are made with either the Reasenberg–Jones model or ETAS; it shows no revision date |

## 2. Ranked list

### 2.1 Direct competitors

None found.

I looked for any study that asks a general-purpose LLM for aftershock or earthquake-rate
forecasts and scores them against an operational or statistical forecast. The phrasings were:
LLM, large language model, language model, ChatGPT, GPT, Claude, Gemini, chatbot and agent,
each with aftershock, earthquake forecast, earthquake prediction, seismicity, ETAS,
Reasenberg–Jones and operational aftershock forecast (rows I1 to I5, A1, O1, O2, G1, R1 and W1
to W4 of the log). The channels were arXiv (all categories, through the index and through the
arXiv API), EarthArXiv, medRxiv, PubMed, OpenAlex (which also covers Zenodo, Research Square
and ESSOAr), Crossref for three seismology journals, GitHub, the OSF registry and web search.
The only works that match are this study's own two OSF registrations. The nearest neighbors
are the same as before the freeze: models trained on catalogs (QuakeGen, QuakeGPT, QuakeZero,
and the grey-literature item "Deprem GPT" in Section 2.4), and LLM agents for seismological
data processing that do not forecast (Section 2.4). The sentence at lines 117 to 119 ("To my
knowledge, no study has scored the aftershock forecasts of a general-purpose LLM with proper
scoring rules against an operational forecast") stands on this search. Conference abstract
databases were not searched directly (Section 5).

### 2.2 Works that change or threaten a sentence

**1. Tian, Stockman, Zhan, Zhang and Werner, "Flexible Seismology-Informed Neural Point
Processes Improve Earthquake Forecasting".**

- Authors: Weixi Tian, Samuel Stockman, Chengxiang Zhan, Yongxian Zhang, Maximilian J. Werner.
- Venue and date: Research Square preprint, posted 2026-12-21. Not peer reviewed.
- Identifier: DOI 10.21203/rs.3.rs-12093596/v1, <https://doi.org/10.21203/rs.3.rs-12093596/v1>.
  Verified at the Crossref record of that DOI.
- What the abstract reports (abstract only, in my words): a neural point process with
  seismological structure, Seis-DeepSTPP, is tested on five California catalogs. Against ETAS
  it has a higher temporal log-likelihood in four catalogs and a comparable spatial
  log-likelihood in four; the temporal gain is concentrated in aftershock sequences after
  mainshocks; and it is competitive with established operational models for next-day
  probability forecasts in California.
- Bears on: Introduction, lines 103 to 108.
- Rank: changes a sentence, and should be cited. The sentence at lines 103 to 104, "In a
  benchmark of neural point processes on California catalogs none beat ETAS
  [@Stockman_2024]", is still a true statement about that benchmark. Two of its three
  authors now report, on California catalogs, a neural point process ahead of ETAS in time.
  A referee who knows the new preprint will read the sentence as out of date unless the next
  sentence (lines 106 to 108, "Gains over ETAS have been reported for models trained for the
  task since 2023 [...], and recent preprints report gains over ETAS [@Xiong_2026] and over
  the operational forecast [@Zhu_2026]") names it. The argument of the paragraph (the
  baselines are hard to beat, and the gains come from models trained for the task) is not
  weakened; the new result is one more gain by a trained model.

**2. Zhuang, "Evaluating New Earthquake Forecasting Models: Against a Strong ETAS Benchmark,
Not an Underimplemented One".**

- Author: Jiancang Zhuang.
- Venue and date: Seismological Research Letters, published online 2026-10-21; no volume or
  pages in the record on the search date.
- Identifier: DOI 10.1785/0220260326, <https://doi.org/10.1785/0220260326>. Verified at the
  Crossref record of that DOI. It is a few days older than the window and was not in the
  three files.
- What the abstract reports (abstract only, in my words): a claim to have beaten ETAS means
  something only if the ETAS benchmark was built fairly. The paper names the
  "under-implemented ETAS" benchmark and proposes four conditions for a fair comparison
  (parity of information, optimization, generality, assessment).
- Bears on: Introduction, lines 106 to 108; the ETAS refit among the reference forecasts,
  lines 395 to 407.
- Rank: changes a sentence, and should be cited. The sentence at lines 106 to 108 lists
  reported gains over ETAS without a caution. A paper in the field's letters journal now
  says such gains depend on the strength of the ETAS benchmark. One clause with this
  citation would cover it. The same standard can be turned on this study. The primary
  comparator is the forecast USGS actually issued, which is not open to the objection. The
  study's own ETAS refit is: at lines 400 to 402 the text says "where it is an RJ product
  (463 of the primary set's 472 issue times) they are 4.95 and 1, so only events of M≥4.95
  enter the fit". A referee who has read this paper may call that an under-implemented ETAS.
  The text should say in what sense the refit is a faithful copy of the operational code and
  not the strongest ETAS that could be built. I did not read the full text, so I cannot say
  which of the four conditions the refit meets.

### 2.3 Works to cite

All are abstract only. Each bears on the place named and none changes a sentence.

**3. Mehrtens, Buettner and Stegle, "Flexible Intensities Matter: A Comprehensive
Re-evaluation of Hawkes Processes and Neural Temporal Point Processes".**

- Authors: Hendrik Mehrtens, Florian Buettner, Oliver Stegle.
- Venue and date: arXiv preprint, first posted 2026-11-04 (v2 2026-11-10); the arXiv comment
  says "Accepted at NeurIPS 2026".
- Identifier: arXiv 2611.06348, <https://arxiv.org/abs/2611.06348>. Verified in the index
  copy of the arXiv record.
- What the abstract reports: once Hawkes processes are given flexible, learnable baselines
  and kernels, most of the reported gap to neural temporal point processes closes on five
  established benchmarks.
- Bears on: Introduction, line 103 ("Both are simple, well understood and hard to beat").
  Supports it from outside seismology: the classical self-exciting model, of which ETAS is
  the seismological form, holds up against neural models when it is implemented well. It
  pairs with Zhuang (entry 2).

**4. Schmid, Volmer, Abbott, Funk and Hasenauer, "Prospective evaluation of outbreak
forecasting with large language models during the 2026 Bundibugyo epidemic".**

- Authors: N. Schmid, K. Volmer, S. Abbott, S. Funk, J. Hasenauer (the record gives initials
  only).
- Venue and date: medRxiv preprint, posted 2026-12-23.
- Identifier: DOI 10.64898/2026.12.22.26371140,
  <https://doi.org/10.64898/2026.12.22.26371140>. Verified in the index copy of the medRxiv
  record. The DOI did not yet resolve at doi.org or in Crossref on the search date.
- What the abstract reports: a workflow for the prospective evaluation of agentic LLM
  outbreak forecasts, applied during the outbreak. Forecast accuracy fell with horizon, and
  the abstract says persistence baselines remained "a competitive benchmark with only three
  out of 13 forecasting configurations exhibiting lower average WIS for one week ahead case
  forecasts".
- Bears on: Introduction, lines 114 to 116 ("Outside seismology, LLMs are now scored as
  probabilistic forecasters against human forecasters and betting markets"), and the
  prospective arm (Section 2.9). It is the closest design analog I found, in another field:
  LLM forecasts made before the outcome, a proper score for counts, a simple statistical
  baseline, and the baseline holding its own.

**5. Yu, Liu, Zhang, Huang and Li, "How Much Usable Scientific Knowledge Do Zero-Shot LLMs
Bring? A Controlled Evaluation Protocol Applied to Tropical Cyclones".**

- Authors: Xiaoning Yu, Lei Liu, Wuyang Zhang, Jiahui Huang, Bin Li.
- Venue and date: arXiv preprint, first posted 2026-12-04 (v2 2026-12-11); the arXiv comment
  says "Accepted at AAAI-27".
- Identifier: arXiv 2612.07644, <https://arxiv.org/abs/2612.07644>. Verified in the index
  copy of the arXiv record.
- What the abstract reports: on a frozen test set with static and supervised baselines,
  zero-shot LLMs of 7 to 120 billion parameters "add no measurable skill over static
  combinations" for tropical-cyclone forecasts.
- Bears on: Introduction, lines 110 to 116 (what a general-purpose model knows about a
  hazard), and the controls (the constant-probability control and the rule of thumb ask the
  same question: does the model add anything to a static rule).

**6. Ghewari and Tupsamudre, "Can Multimodal LLMs Predict Rapid Intensification? A
Leakage-Controlled Zero-Shot Benchmark for Tropical Cyclones".**

- Authors: Sukhada Ghewari, Harshal Tupsamudre.
- Venue and date: arXiv preprint, first posted 2026-11-28; the arXiv comment says "Accepted
  at the GeoCV Workshop, WACV 2027".
- Identifier: arXiv 2612.08120, <https://arxiv.org/abs/2612.08120>. Verified in the index
  copy of the arXiv record. The identifier is in the December series while the index gives
  a first posting in November; I did not resolve this, so treat the day as unconfirmed.
- What the abstract reports: six commercial LLMs, two Claude models among them, forecast a
  rare event (rapid intensification) zero-shot under leakage controls. Their precision-recall
  AUC is 0.22 to 0.34 and the best Brier skill score is 0.156, below a trained gradient-boosted
  baseline at 0.209.
- Bears on: Introduction, lines 114 to 116, and Section 4.1 "Small samples and rare events"
  (line 756). A second hazard in which prompted LLMs give some skill on a rare event and less
  than a model trained for the task.

**7. Fezzi, "Leakage, Recall and the Limits of Temporal Holdouts: Auditing LLM Forecasts of
Phase 3 Cancer Trial Completion".**

- Author: Camilla Fezzi.
- Venue and date: arXiv preprint (stat.AP). The arXiv abstract page gives v1 as 2026-10-21,
  while the identifier is in the November series; date unconfirmed.
- Identifier: arXiv 2611.37981, <https://arxiv.org/abs/2611.37981>. Verified at the arXiv
  abstract page.
- What the abstract reports: the models return the exact registry identifier for 43 to 69%
  of trials, so "A holdout stratified by when results were posted therefore cannot test
  memorisation"; discrimination falls to an AUC of 0.57 to 0.72 on the 136 trials completed
  after a model's cutoff. It recommends reporting skill on outcomes dated after each model's
  training cutoff. Claude Opus 5.5 is among the models.
- Bears on: Introduction, lines 123 to 128 (contamination), and Section 4.1 "Contamination"
  (lines 786 to 795), in particular "No recall probe was run on the confirmatory mainshocks".
  It supports the study's design (clean period after the cutoff) and shows what a recall
  probe finds when one is run.

**8. Qian and 14 others, "LLMs Don't Know What They Know: Benchmarking Temporal
Self-Knowledge for Financial Backtesting".**

- Authors: Lingfei Qian, Yan Wang, Xueqing Peng, Yupeng Cao, Yuechen Jiang, Zhuohan Xie, Anke
  Xu, Wenbo Cao, Jiarui Chen, Zehan Li, Jimin Huang, Alejandro Lopez-Lira, Yuehua Tang, Sophia
  Ananiadou, Jian-Yun Nie.
- Venue and date: arXiv preprint, posted 2026-11-04.
- Identifier: arXiv 2611.06808, <https://arxiv.org/abs/2611.06808>. Verified in the index
  copy of the arXiv record.
- What the abstract reports: models' knowledge claims persist beyond their measured knowledge
  boundary by up to seven quarters, and "Backtests inside a model's training window therefore
  cannot be certified leak-free by self-report, instruction or stated cutoff".
- Bears on: Section 4.1 "Contamination", lines 786 to 788 ("cleanliness rests on the cutoffs
  that the vendors document [...] and a three-month buffer, and a model's effective cutoff
  can differ from the documented one [@Cheng_2024]"). A second, newer source for that
  clause, and it speaks to whether three months is a long enough buffer.

**9. Arunkumar, Gangadharan and Senthilkumar, "Reading or Remembering? Measuring Temporal
Contamination in Language Models".**

- Authors as the record gives them: Arunkumar V, Gangadharan G. R., S. Senthilkumar.
- Venue and date: arXiv preprint, posted 2026-11-16.
- Identifier: arXiv 2611.21554, <https://arxiv.org/abs/2611.21554>. Verified in the index
  copy of the arXiv record.
- What the abstract reports: models built to hold no memory of the test period still reach
  an AUC of up to 0.64 from date priors alone, "so chance is the wrong baseline"; audits of
  lookahead should measure memory against memory-free models.
- Bears on: Introduction, lines 125 to 127 ("recall can be detected directly [@Gao_2025],
  and comparing scores before and after the cutoff cannot by itself detect the leak
  [@Zhang_2026]"), and the pre-release against post-release comparison at lines 789 to 794.

**10. Tao, Li and Fan, "ForecastGym: A Live, Controlled, and Replayable Benchmark for
Forecasting Agents".**

- Authors: Yicheng Tao, Yuante Li, Zipei Fan.
- Venue and date: arXiv preprint, first posted 2026-11-17 (v2 2026-12-04).
- Identifier: arXiv 2611.23045, <https://arxiv.org/abs/2611.23045>. Verified in the index
  copy of the arXiv record.
- What the abstract reports: rerunning a forecasting agent's searches after a question has
  settled leaks the outcome for up to 92% of questions, and every LLM tested trails the
  market.
- Bears on: Introduction, lines 130 to 132 (hindsight in the data: "A retrospective test that
  shows a forecaster today's catalog gives it information the operational forecast did not
  have"), and lines 114 to 116. The same problem as the revised catalog, measured for web
  search.

**11. Coelho, "Comparing tail forecasts: the number of exceedances is the sample size".**

- Author: Raphael Coelho.
- Venue and date: arXiv preprint, posted 2026-10-29.
- Identifier: arXiv 2610.40366, <https://arxiv.org/abs/2610.40366>. Verified in the index
  copy of the arXiv record. A few days older than the window.
- What the abstract reports: when two forecasts of a tail are compared, the effective sample
  size is the number of exceedances; with few of them the Diebold–Mariano test favors the
  less conservative forecaster, and a bootstrap-t test largely repairs this.
- Bears on: Section 4.1 "A few sequences decide" (lines 753 to 755) and "Small samples and
  rare events" (lines 756 to 759), and the power analysis. It gives a citation for the point
  that the number of sequences with an M≥5 aftershock, not the number of cells, is the
  sample size.

**12. Knopov and Shvai, "Equivalence testing and run-count design for stochastic
machine-learning experiments".**

- Authors: Dmytro Knopov, Nadiya Shvai.
- Venue and date: arXiv preprint, posted 2026-10-16.
- Identifier: arXiv 2610.23700, <https://arxiv.org/abs/2610.23700>. Verified in the index
  copy of the arXiv record. Two weeks older than the window.
- What the abstract reports: two one-sided tests with a margin fixed in advance, and the
  power theory to choose the number of runs, for comparisons of machine-learning methods.
- Bears on: Section 2.8 (the non-inferiority test and its margin). A methods citation from
  machine-learning evaluation for the choice of a pre-specified margin over a test of
  difference.

**13. Pohle, Resin, Lerch and Bracher, "Average first, then normalise: Pitfalls of relative
scores in forecast evaluation".**

- Authors: Marc-Oliver Pohle, Johannes Resin, Sebastian Lerch, Johannes Bracher.
- Venue and date: arXiv preprint (stat.ME), posted 2026-12-04.
- Identifier: arXiv 2612.07524, <https://arxiv.org/abs/2612.07524>. Verified in the index
  copy of the arXiv record.
- What the abstract reports: averaging scores that were first divided by a baseline's score
  favors the baseline and distorts incentives; the authors recommend the ratio of average
  scores.
- Bears on: Section 2.7 (scoring) and any table that reports a skill score. The study's
  primary quantity is a mean difference of log scores, which is not a mean of ratios; the
  paper is a citation for that choice and a check on any relative score in the supplement.

**14. Schneider and 12 others, "Tailor the Product for Its Use: Aftershock Forecast Graphics
and Maps Designed Around User Needs".**

- Authors: Max Schneider, Anne Wein, Bianca Artigas, Sara K. McBride, Nicholas van der Elst,
  Julia S. Becker, Raul Castro, Manuel Diaz, Hector Gonzalez-Huizar, Jeanne Hardebeck, Andrew
  J. Michael, Luis Mixco, Morgan Page.
- Venue and date: Bulletin of the Seismological Society of America 116(6), 2382–2405,
  published online 2026-11-16.
- Identifier: DOI 10.1785/0120260137, <https://doi.org/10.1785/0120260137>. Verified at the
  Crossref record of that DOI.
- What the abstract reports (in my words): graphics and maps for aftershock forecasts
  (expected numbers and probabilities, decay with time, shaking) designed from the stated
  needs of users. The abstract does not name the USGS product.
- Bears on: Introduction, first paragraph (what the operational forecast gives its users),
  and lines 116 to 117 ("what a member of the public can consult"). It is a different work
  from the two 2025 posters by the same first author in the referee-round file, which
  evaluate forecast performance; I found no journal version of those (row C5 of the log).

**15. Yuan, Alur, Raghavan and Shah, "Logically Consistent Accurate Forecasts".**

- Authors: Kate Yuan, Rohan Alur, Manish Raghavan, Devavrat Shah.
- Venue and date: arXiv preprint, posted 2026-11-13; the arXiv comment names the NeurIPS
  2026 Workshop on Foundation Models for Temporal Systems.
- Identifier: arXiv 2611.17735, <https://arxiv.org/abs/2611.17735>. Verified in the index
  copy of the arXiv record.
- What the abstract reports: LLM forecasting systems give forecasts of related events that
  "often fail to satisfy the axioms of probability"; projecting onto consistent forecasts can
  cost accuracy; a supervisory model that reads the reasoning improves a forecaster's Brier
  score on ForecastBench by 9.3% and cuts measures of inconsistency by 82 to 90%.
- Bears on: Section 4.1 "Two forecasts in one answer" (lines 824 to 828: "the stated
  probability lay outside the range its own quantiles allow"). That bullet has no citation;
  this shows the incoherence is a known property of LLM forecasters and not of this prompt.

### 2.4 Background

All are abstract or record only. None forecasts aftershocks with a general-purpose LLM.
"Index" in the last column means the index copy of the arXiv, EarthArXiv or medRxiv record.

**Earthquake and aftershock forecasting**

| # | Work | Venue, date, identifier | What the abstract or record reports | Bears on | Verified at |
|---|---|---|---|---|---|
| 16 | Shaheen Ahmed and Hakan Güneyli, "Rapid assessment of the December 2026 Muradiye earthquake doublet, Lake Van (eastern Türkiye): fault plane, stress transfer and short-term seismic hazard" | EarthArXiv preprint, 2026-12-21, DOI 10.31223/x52v6x | An ETAS forecast issued after the first shock gave an M≥5 event within one day a chance of 0.7% before the Mw 5.4 second shock; 4 of 42 comparable regional mainshocks since 1970 were followed by a similar shock within a week | Section 4.1 "Population", lines 778 to 780 ("a doublet or foreshock more than an aftershock"): a fresh case of the target event for moderate mainshocks, with an empirical base rate | <https://doi.org/10.31223/x52v6x> (Crossref record) and index |
| 17 | Ricardo Mansilla Sánchez and Ricardo Mansilla, "Pooling ETAS triggering parameters across subduction margins: forecast transfer, estimator stability and sequence-limited skill in Mexico" | arXiv 2611.12890; the arXiv page gives v1 as 2026-09-16 while the identifier is in the November series, date unconfirmed | Intervals from resampling clusters; two clusters carry 90% of the signed gain; the result is "neither conclusive superiority nor guaranteed noninferiority" | Section 4.1 "A few sequences decide", lines 753 to 755: the same finding, and the same vocabulary, in an ETAS comparison | <https://arxiv.org/abs/2611.12890> |
| 18 | Xiaofeng Shi, Qian Kou and Hua Zhou, "Auditing Rank-Based Evaluation with Finite Reference Banks" | arXiv 2612.21959, first posted 2026-12-14 (v3) | An audit of rank tests computed from a finite set of simulated catalogs: "On California ETAS (10,000 catalogs/day), pyCSEP invalidates 11/980 targets and flips 64/969 valid pairs against leave-one-out" | Any use of the CSEP consistency tests [@Savran_2022], and any rank of an outcome among simulated catalogs (the ETAS refit forecasts with 10,000 simulated catalogs, line 399) | <https://arxiv.org/abs/2612.21959> (index) |
| 19 | Zhuang and Sornette, "How to quantify earthquake predictability?" (title abridged) | arXiv 2607.26918, 2026-07-29; older than the window, not in the three files | A framework for predictability based on information gain | Section 2.7, the log score as information gain | <https://arxiv.org/abs/2607.26918> (index) |
| 20 | Xian Lu and others (last author Yanru An), "Deep Learning-Based Probabilistic Earthquake Forecasting Along the Tan-Lu Fault Zone Using Multiparameter Seismicity Features" | Bull. Seismol. Soc. Am. 116(6), 2441–2458, online 2026-11-02, DOI 10.1785/0120260163 | An LSTM forecaster whose standing against ETAS depends on the task | Introduction, lines 106 to 108, as one more trained model compared with ETAS | <https://doi.org/10.1785/0120260163> (Crossref record) |
| 21 | Davide Zaccagnino and Laura Gulia, "How fault interactions change large-earthquake probability during the seismic cycle" | arXiv 2611.37052, 2026-11-27 | "Most current seismic forecasts estimate variations in large-earthquake probability from the seismic rate alone"; the authors argue that the corner magnitude and the b-value change with stress, and report that at Ridgecrest and L'Aquila the corner magnitude rises slightly before the mainshocks and falls during the aftershocks | The M≥5 target: the ETAS refit takes a fixed b-value (lines 400 to 402) | <https://arxiv.org/abs/2611.37052> (index) |
| 22 | Yıldırım, "Deprem GPT" (title abridged) | Zenodo record, 2026-11-22, DOI 10.5281/zenodo.24433726; grey literature | A small decoder-only transformer trained on catalogs, not a general-purpose LLM. The record describes pre-registered prospective tests against regionally fitted ETAS on three sequences (Kahramanmaraş 2023, Noto 2024, Hualien 2024), says the study is submitted to a journal and reports that the model outperforms ETAS after large earthquakes | Introduction, lines 106 to 108. Watch item: if it is published it joins the list of gains over ETAS. It does not touch the novelty sentence | <https://doi.org/10.5281/zenodo.24433726> (DataCite record) |
| 23 | Zahoor, "Live real-time latency and aftershock-forecast test: logger, frozen models and pre-registrations" and a second record of 74 pre-registration files | Zenodo records, 2026-11-22 and 2026-12-04, DOI 10.5281/zenodo.24446349 and 10.5281/zenodo.24838678; grey literature | Live aftershock forecasts after each M≥6 earthquake, pre-registered with file hashes. No LLM | Introduction, lines 140 to 143, and Section 2.9: others now run pre-registered prospective aftershock tests of statistical models | <https://doi.org/10.5281/zenodo.24446349>, <https://doi.org/10.5281/zenodo.24838678> (DataCite records) |
| 24 | Hussain, "Aftershock Rate Audit" (title abridged) | Zenodo software record, 2026-12-12, DOI 10.5281/zenodo.25127968; grey literature | Out-of-sample tests of simple aftershock rate models on M6.5+ mainshocks, 2000 to 2023 | Reference forecasts | <https://doi.org/10.5281/zenodo.25127968> (DataCite record) |
| 25 | OSF registration 7tnp6, "Are probability maps of aftershock shaking calibrated? A worldwide test against shaking computed from the earthquakes that followed, with an application to Indonesia" (contributors not read) | OSF registry, registered 2026-12-25 | A registered test of maps of the chance of strong shaking within 7 and 30 days after shallow M≥6 earthquakes, issued 24 hours after each; six confirmatory tests; the description says much of the data had already been seen. No LLM, and the USGS forecast is not named | Introduction, lines 140 to 143; Section 4.1 "What the pre-registration covers", lines 801 to 805 (the same admission about outcomes that already existed) | <https://api.osf.io/v2/registrations/7tnp6/> |
| 26 | Michael Barall, "PDL Products for Operational Aftershock Forecasting" and "New Analyst GUI For Operational Aftershock Forecasting" | U.S. Geological Survey software releases, both 2026-08-04, DOI 10.5066/P1NQMCXR (code tag 1.6.1871) and 10.5066/P13FAAPO (code tag 1.5.1845); older than the window, not in the three files | The first documents the two products the forecasting system publishes: `oaf`, which holds the forecast, and `event-sequence`, which holds the definition of the sequence. The second is a desktop tool with which an analyst loads a catalog, fits parameters, makes a forecast and sends it out. Neither page names a model or announces a change of model | The description of the official product in Section 2; the ETAS refit, lines 395 to 396, cites the code as [@Barall_2025] (DOI 10.5066/P1FJSYVJ), and these are later releases of the same code base; lines 406 to 407 ("an analyst's non-default settings"). Worth checking which release the reimplementation followed | <https://www.usgs.gov/software/pdl-products-operational-aftershock-forecasting>, <https://www.usgs.gov/software/new-analyst-gui-operational-aftershock-forecasting>, and the DataCite records of both DOIs |

On the USGS system itself: I found no announcement of a change to the operational forecast
between 2026-11-01 and the search date. The overview page says forecasts are made with either
the Reasenberg–Jones model or ETAS, which agrees with lines 101 to 102. The code repository's
commit history could not be read (Section 5).

**LLMs and agents in seismology**

| # | Work | Venue, date, identifier | What the abstract or record reports | Bears on | Verified at |
|---|---|---|---|---|---|
| 27 | Chengping Chai, Youngkyu Kim, Avigyan Chatterjee, Derek Rose, Qingkai Kong, Jason Randal Van Tuinen, Scott Stewart and Daniel Merl, "QuakeMind" (title abridged) | arXiv 2612.03154, 2026-12-02 | A set of tools that lets an LLM agent run earthquake-catalog workflows. No forecasting | Introduction, lines 110 to 114 | <https://arxiv.org/abs/2612.03154> (index) |
| 28 | Zhang, Ni, Lyu and 11 others (last author Denolle), "Accelerating data-driven seismic discovery with artificial intelligence agents" | EarthArXiv preprint, 2026-12-05, DOI 10.31223/x5h248 | Agents build earthquake catalogs; a benchmark of seven tasks. No forecasting | Introduction, lines 110 to 114 | <https://doi.org/10.31223/x5h248> (index) |
| 29 | Liu and others, "TRACE" (title abridged) | arXiv 2603.21152, first posted 2026-03-22 (v4); older than the window, not in the three files | A multi-agent system for seismology tested on 104 tasks. No forecasting | Introduction, lines 110 to 114 | <https://arxiv.org/abs/2603.21152> (index) |
| 30 | Zhigang Peng, Xu Si, Chang Ding, Shixiang Zhu, Miguel Neves and Oluwaseyifunmi E. Adeboboye, "Artificial intelligence in source seismology: Potential issues and future directions" | Big Data and Earth System 2(4), 100087, online 2026-10-28, DOI 10.1016/j.bdes.2026.100087 | The record has no abstract. Its reference list includes an LLM for seismic monitoring and papers on machine-learning earthquake forecasting, so it may discuss both; content not verified | Introduction, lines 106 to 114, as a possible review citation after the full text is read | <https://doi.org/10.1016/j.bdes.2026.100087> (Crossref record) |
| 31 | Leng and Wang, reproducibility package for "Can a General-Purpose Multimodal Model Interpret Seismic Observations? Evidence From Phase Picking" | Zenodo record, 2026-12-01, DOI 10.5281/zenodo.24709064; the paper itself was not found | A general-purpose multimodal model tested on phase picking, not on forecasting | Introduction, lines 110 to 114: a second test of a general-purpose model on a seismological task | <https://doi.org/10.5281/zenodo.24709064> (DataCite record) |

**LLMs as forecasters**

| # | Work | Venue, date, identifier | What the abstract reports | Bears on | Verified at |
|---|---|---|---|---|---|
| 32 | Yuxuan Wang, Yishu Wang and Jiaqi Deng, "Benchmarking Forecasting Agents on Yesterday's Tomorrows" | arXiv 2610.40940, 2026-10-29 | A backtesting benchmark of 287 questions with an archive screened against temporal leakage; retrieval improves the Brier score of all eight agents, and the leading agents reach the market consensus on 54 linked questions | Lines 114 to 116; "One prompt, one answer", lines 808 to 810 (what tools add) | <https://arxiv.org/abs/2610.40940> (index) |
| 33 | Zhao and others, "FIELD" (title abridged) | arXiv 2612.23783, first posted 2026-12-15 (v2) | A prospective benchmark across sports: 7 systems, 232 events | Lines 114 to 116 | <https://arxiv.org/abs/2612.23783> (index) |
| 34 | Lee, Merrill, Rocha and Karger, "ForecastBench-Sim" (title abridged) | arXiv 2611.35160, 2026-11-25 | Forecasting questions set in simulated worlds, rare events among them | Lines 114 to 116; rare events | <https://arxiv.org/abs/2611.35160> (index) |
| 35 | Engelberg, He, Lv, Manela, Mullins, Vulicevic and Wu, "Lookahead Bias in Large Language Models: Measurement and Mitigation" | arXiv 2612.05165, 2026-12-03 | A survey of how lookahead bias is measured and reduced (masking of entities, models trained only on text before a date) | Lines 123 to 128; Section 4.1 "Contamination" | <https://arxiv.org/abs/2612.05165> (index) |
| 36 | Liv G. d'Aliberti, Lillio Mok, Kate Sieck and Manoel Horta Ribeiro, "Can language models forecast inductively?" | arXiv 2612.33534, 2026-12-20; the arXiv comment says accepted at ICLR 2027 | On prediction markets and synthetic tasks, models update on causally relevant evidence and infer predictive relationships from context "rather than relying on base rates or surface cues" | Lines 110 to 116; the controls (does the model do more than restate a base rate) | <https://arxiv.org/abs/2612.33534> (index) |
| 37 | Razin, Agmon-Nacht, Lipton and Ben-Shaul, "The Promises and Perils of Numerical Readouts for Language Model Forecasters" | arXiv 2612.19335, 2026-12-11 | Numerical forecasts read out of a model can disagree with the model's own reasoning | "Two forecasts in one answer", lines 824 to 828 | <https://arxiv.org/abs/2612.19335> (index) |
| 38 | Peter Potash, "Latent Coherence: Do Frontier Language Models' Probability Judgments Obey the Law of Total Probability?" | arXiv 2610.31833, 2026-10-22 | Across seven models the residual from the law of total probability is about 2 percentage points for the two most coherent, Claude Opus 5.5 among them, and larger and item-specific for three others; larger residuals go with larger errors | "Two forecasts in one answer", lines 824 to 828 | <https://arxiv.org/abs/2610.31833> (index) |
| 39 | Kevin Perez, "Language models as blind estimators of real-world health data" | arXiv 2612.02538, 2026-12-01 | On 150 unpublished quantities, the 90% intervals of the best model "contained the truth 89-91% of the time", and single runs varied by up to 16 points | The quantile forecasts (secondary score); "One prompt, one answer", lines 808 to 810 (run-to-run variation) | <https://arxiv.org/abs/2612.02538> (index) |
| 40 | Fadurudeen, "False Reassurance in LLM Severe-Weather Guidance" (title abridged) | arXiv 2611.05290, 2026-11-03 | An LLM asked for severe-weather guidance without the official alert gives false reassurance in 37.7% of cases | Lines 116 to 117 ("what a member of the public can consult [...] whether or not an official forecast exists for it") | <https://arxiv.org/abs/2611.05290> (index) |
| 41 | Fiandrino and others, "Are time series foundation models the new frontier for operational epidemic forecasting?" | medRxiv preprint, 2026-11-25, DOI 10.64898/2026.11.24.26368762 | Time-series foundation models scored prospectively against operational forecast hubs; the hub ensemble stays the most reliable | Lines 114 to 116: a general-purpose model against an operational forecast in another field | <https://doi.org/10.64898/2026.11.24.26368762> (index) |

**Methods**

| # | Work | Venue, date, identifier | What the abstract reports | Bears on | Verified at |
|---|---|---|---|---|---|
| 42 | Guang Qiu, "How Many Sources, Not Just How Many Problems: Planning the Precision of LLM Evaluations from Earlier Results" | arXiv 2611.33622, 2026-11-25 | When benchmark items share sources, the classical design effect, estimated from pilot data, predicts how much the standard deviation of the score grows; widening independent-sample intervals by its square root restores coverage in most cases | Section 2.8 (sequences, not cells, as the unit of resampling); "Neighboring sequences", lines 760 to 763 | <https://arxiv.org/abs/2611.33622> (index) |
| 43 | Hongfu Gao, Yiming Liu and Wang Zhou, "Higher-Order Confidence Intervals for Large Language Model Evaluation" | arXiv 2612.40927, 2026-12-24 | Intervals for the difference in mean score between models across repeated runs, from reruns of a small subset of items, with a correction for skewness | "One prompt, one answer", lines 808 to 810, and the replicate runs | <https://arxiv.org/abs/2612.40927> (index) |
| 44 | Masahiro Suzuki, "When Evaluation Controls Overturn a Registered Result: Cross-Crisis Transfer in Japanese Economic Text" | arXiv 2612.38548, 2026-12-23 | A registered hypothesis about text classifiers passed under the registered evaluation design, and "That advantage does not survive established controls" (matched sizes, the target event held out) | "The controls", lines 764 to 768; "What the pre-registration covers", lines 801 to 805 | <https://arxiv.org/abs/2612.38548> (index) |
| 45 | Schneider, Wein, McBride, Artigas, Castro, Gonzalez-Huizar, Page and van der Elst, "From User Needs to Design Choices: A Method for User-Centered Design of Natural Hazards Visualizations" | Natural Hazards Review 28(1), 04026056, published 2026-11-13, DOI 10.1061/nhrefo.nheng-2894 | The design method behind entry 14 | Introduction, first paragraph | <https://doi.org/10.1061/nhrefo.nheng-2894> (Crossref record) |

## 3. Status check

| Key | Status on the search date | Change against the three files | Checked at |
|---|---|---|---|
| `Stockman_2024` (EarthquakeNPP) | Published in Transactions on Machine Learning Research, 2026. The journal's record gives the authors as Samuel Stockman, Daniel John Lawson and Maximilian J. Werner, the year 2026 and no month or volume. arXiv v3 (2026-03-10) carries the comment "Accepted to Transactions on Machine Learning Research (TMLR), 2026" | None in status: `docs/research/novelty-and-literature.md` already notes the acceptance. `references.bib` still holds it as an arXiv `@misc` dated 2024; an `@article` entry is in Section 4 | <https://jmlr.org/tmlr/papers/bib/dIcNAg6ZuZ.bib>; index copy of arXiv 2410.08226 |
| `Xiong_2026` | Still an arXiv preprint; no journal reference and no publisher DOI. A second version was posted on 2026-11-05; its comment reads "Revised the Discussion section, added a Conclusions section, and improved the clarity of all figures". The v2 abstract still reports a gain over ETAS in temporal likelihood for Amatrice–Visso–Norcia and none in magnitude, and says that across five benchmark catalogs a neural model trained per catalog with a fixed ETAS prior has the highest temporal likelihood at the lowest magnitude cutoff tested | A second version, same status. "recent preprints report gains over ETAS [@Xiong_2026]" (lines 107 to 108) still holds | <https://arxiv.org/abs/2608.18791>; Crossref bibliographic search (no journal article) |
| `Zhu_2026` (QuakeGen) | Still a preprint. arXiv has v1 only (2026-07-27), with no journal reference. The same work is on Research Square as "Earthquake aftershock forecasting with conditional generative models", DOI 10.21203/rs.3.rs-10587358/v1, posted 2026-08-18, with no link to a published article | None. "over the operational forecast [@Zhu_2026]" (line 108) is still a preprint's claim | <https://arxiv.org/abs/2607.24109>; Crossref record of 10.21203/rs.3.rs-10587358/v1; Crossref bibliographic search (no journal article) |

One more entry of `references.bib` changed status, found while checking the others:

| Key | Status on the search date | Checked at |
|---|---|---|
| `Zhang_2026` (Temporal Leakage in LLM Backtesting) | **Published** in Transactions on Machine Learning Research. arXiv v2 (2026-11-13) carries the comment "Published in Transactions on Machine Learning Research (11/2026)" and the journal reference "Transactions on Machine Learning Research, 2026". `references.bib` holds it as an arXiv `@misc`; an `@article` entry is in Section 4. The citing sentence (lines 126 to 127) needs no change | <https://jmlr.org/tmlr/papers/bib/x3qagPELrp.bib>; index copy of arXiv 2608.02985 |

Three other preprints in `references.bib` were looked up in the index and show no journal
reference: `Ding_2026` (arXiv 2607.17765, v1), `Gao_2025` (arXiv 2512.23847, v2 of 2026-06)
and `Paleka_2025` (arXiv 2506.00723, v1).

## 4. BibTeX for the works to cite

Keys follow `references.bib`; none collides with a key there or in
`docs/reviews/referee-round-citations.md`. The first two entries replace existing entries
under their existing keys. Preprints are `@misc`. `Schmid_2026` has initials only because the
record gives no more. In `Arunkumar_2026` the names are braced as the record prints them,
since I could not tell given name from family name.

```bibtex
% ---- Status changes: replacements for existing entries ----

% source: https://jmlr.org/tmlr/papers/bib/dIcNAg6ZuZ.bib
@article{Stockman_2024,
  author = {Stockman, Samuel and Lawson, Daniel John and Werner, Maximilian J.},
  title = {{EarthquakeNPP}: A Benchmark for Earthquake Forecasting with Neural Point Processes},
  journal = {Transactions on Machine Learning Research},
  year = {2026},
  issn = {2835-8856},
  url = {https://openreview.net/forum?id=dIcNAg6ZuZ},
  eprint = {2410.08226},
  archiveprefix = {arXiv},
}

% source: https://jmlr.org/tmlr/papers/bib/x3qagPELrp.bib
@article{Zhang_2026,
  author = {Zhang, Zeyu and Stadie, Bradly C.},
  title = {Temporal Leakage in {LLM} Backtesting: Measurement, Validation, and Adjusted Scores},
  journal = {Transactions on Machine Learning Research},
  year = {2026},
  issn = {2835-8856},
  url = {https://openreview.net/forum?id=x3qagPELrp},
  eprint = {2608.02985},
  archiveprefix = {arXiv},
}

% ---- Section 2.2: works that change a sentence ----

% source: https://api.crossref.org/works/10.21203/rs.3.rs-12093596/v1
@misc{Tian_2026,
  author = {Weixi Tian and Samuel Stockman and Chengxiang Zhan and Yongxian Zhang and Maximilian J. Werner},
  title = {Flexible Seismology-Informed Neural Point Processes Improve Earthquake Forecasting},
  note = {Research Square preprint, posted 2026-12-21; not peer reviewed},
  year = {2026},
  doi = {10.21203/rs.3.rs-12093596/v1},
}

% source: https://api.crossref.org/works/10.1785/0220260326
@article{Zhuang_2026,
  author = {Zhuang, Jiancang},
  title = {Evaluating New Earthquake Forecasting Models: Against a Strong {ETAS} Benchmark, Not an Underimplemented One},
  journal = {Seismological Research Letters},
  year = {2026},
  note = {Published online 2026-10-21; the record gives no volume or pages yet},
  doi = {10.1785/0220260326},
}

% ---- Section 2.3: works to cite ----

% source: https://arxiv.org/abs/2611.06348
@misc{Mehrtens_2026,
  author = {Hendrik Mehrtens and Florian Buettner and Oliver Stegle},
  title = {Flexible Intensities Matter: A Comprehensive Re-evaluation of {Hawkes} Processes and Neural Temporal Point Processes},
  note = {Accepted at NeurIPS 2026 according to the arXiv comment},
  year = {2026},
  eprint = {2611.06348},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2611.06348},
}

% source: https://doi.org/10.64898/2026.12.22.26371140 (medRxiv record; the DOI did not yet resolve on the search date)
@misc{Schmid_2026,
  author = {Schmid, N. and Volmer, K. and Abbott, S. and Funk, S. and Hasenauer, J.},
  title = {Prospective evaluation of outbreak forecasting with large language models during the 2026 {Bundibugyo} epidemic},
  note = {medRxiv preprint, posted 2026-12-23; not peer reviewed},
  year = {2026},
  doi = {10.64898/2026.12.22.26371140},
}

% source: https://arxiv.org/abs/2612.07644
@misc{Yu_2026,
  author = {Xiaoning Yu and Lei Liu and Wuyang Zhang and Jiahui Huang and Bin Li},
  title = {How Much Usable Scientific Knowledge Do Zero-Shot {LLMs} Bring? {A} Controlled Evaluation Protocol Applied to Tropical Cyclones},
  note = {Accepted at AAAI-27 according to the arXiv comment},
  year = {2026},
  eprint = {2612.07644},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2612.07644},
}

% source: https://arxiv.org/abs/2612.08120
@misc{Ghewari_2026,
  author = {Sukhada Ghewari and Harshal Tupsamudre},
  title = {Can Multimodal {LLMs} Predict Rapid Intensification? {A} Leakage-Controlled Zero-Shot Benchmark for Tropical Cyclones},
  note = {Accepted at the GeoCV Workshop, WACV 2027, according to the arXiv comment},
  year = {2026},
  eprint = {2612.08120},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2612.08120},
}

% source: https://arxiv.org/abs/2611.37981
@misc{Fezzi_2026,
  author = {Camilla Fezzi},
  title = {Leakage, Recall and the Limits of Temporal Holdouts: Auditing {LLM} Forecasts of Phase 3 Cancer Trial Completion},
  year = {2026},
  eprint = {2611.37981},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2611.37981},
}

% source: https://arxiv.org/abs/2611.06808
@misc{Qian_2026,
  author = {Lingfei Qian and Yan Wang and Xueqing Peng and Yupeng Cao and Yuechen Jiang and Zhuohan Xie and Anke Xu and Wenbo Cao and Jiarui Chen and Zehan Li and Jimin Huang and Alejandro Lopez-Lira and Yuehua Tang and Sophia Ananiadou and Jian-Yun Nie},
  title = {{LLMs} Don't Know What They Know: Benchmarking Temporal Self-Knowledge for Financial Backtesting},
  year = {2026},
  eprint = {2611.06808},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2611.06808},
}

% source: https://arxiv.org/abs/2611.21554
@misc{Arunkumar_2026,
  author = {{Arunkumar V} and {Gangadharan G. R.} and {S. Senthilkumar}},
  title = {Reading or Remembering? {Measuring} Temporal Contamination in Language Models},
  year = {2026},
  eprint = {2611.21554},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2611.21554},
}

% source: https://arxiv.org/abs/2611.23045
@misc{Tao_2026,
  author = {Yicheng Tao and Yuante Li and Zipei Fan},
  title = {{ForecastGym}: A Live, Controlled, and Replayable Benchmark for Forecasting Agents},
  year = {2026},
  eprint = {2611.23045},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2611.23045},
}

% source: https://arxiv.org/abs/2610.40366
@misc{Coelho_2026,
  author = {Raphael Coelho},
  title = {Comparing tail forecasts: the number of exceedances is the sample size},
  year = {2026},
  eprint = {2610.40366},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2610.40366},
}

% source: https://arxiv.org/abs/2610.23700
@misc{Knopov_2026,
  author = {Dmytro Knopov and Nadiya Shvai},
  title = {Equivalence testing and run-count design for stochastic machine-learning experiments},
  year = {2026},
  eprint = {2610.23700},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2610.23700},
}

% source: https://arxiv.org/abs/2612.07524
@misc{Pohle_2026,
  author = {Marc-Oliver Pohle and Johannes Resin and Sebastian Lerch and Johannes Bracher},
  title = {Average first, then normalise: Pitfalls of relative scores in forecast evaluation},
  year = {2026},
  eprint = {2612.07524},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2612.07524},
}

% source: https://api.crossref.org/works/10.1785/0120260137
@article{Schneider_2026,
  author = {Schneider, Max and Wein, Anne and Artigas, Bianca and McBride, Sara K. and {van der Elst}, Nicholas and Becker, Julia S. and Castro, Raul and Diaz, Manuel and Gonzalez-Huizar, Hector and Hardebeck, Jeanne and Michael, Andrew J. and Mixco, Luis and Page, Morgan},
  title = {Tailor the Product for Its Use: Aftershock Forecast Graphics and Maps Designed Around User Needs},
  journal = {Bulletin of the Seismological Society of America},
  year = {2026},
  volume = {116},
  number = {6},
  pages = {2382--2405},
  doi = {10.1785/0120260137},
}

% source: https://arxiv.org/abs/2611.17735
@misc{Yuan_2026,
  author = {Kate Yuan and Rohan Alur and Manish Raghavan and Devavrat Shah},
  title = {Logically Consistent Accurate Forecasts},
  note = {NeurIPS 2026 Workshop on Foundation Models for Temporal Systems, according to the arXiv comment},
  year = {2026},
  eprint = {2611.17735},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2611.17735},
}
```

The arXiv DOIs are formed from the identifiers by arXiv's rule, as in `references.bib`; I did
not resolve each one. For the entries whose source line is an arXiv address, the record was
read in the index copy of arXiv's metadata, except `Fezzi_2026`, which was read at the arXiv
page.

## 5. What I did not check

- **Full texts.** I read no full text. Every description above rests on an abstract or a
  metadata record. Abstracts from Crossref and DataCite reached me as summaries, so they are
  paraphrased and not quoted.
- **Conference abstracts.** The abstract databases of the AGU Fall Meeting 2026, the SSA 2027
  meeting and EGU were not searched directly; a web search for LLM aftershock abstracts found
  none. A direct competitor that exists only as a meeting abstract would have been missed.
- **Search engines for scholarship.** Google Scholar, Semantic Scholar and OpenReview were not
  queried. The earlier novelty search did query OpenReview.
- **Journals.** Crossref was queried journal by journal only for Seismological Research
  Letters, Seismica and the Bulletin of the Seismological Society of America. Geophysical
  Journal International, JGR Solid Earth, Geophysical Research Letters, The Seismic Record,
  Earth's Future, Nature Communications and Science Advances were covered only by the OpenAlex
  queries (rows O1 to O4) and by PubMed through the index.
- **The USGS system.** The commit history of the USGS forecasting code could not be read (the
  repository's interface refused the request). I read the overview page and two software
  release pages; I did not read the other USGS documentation pages for changes, and the
  overview page carries no revision date, so I cannot say when it last changed.
- **Dates.** For three arXiv items the month in the identifier does not match the posting
  date in the record: 2611.37981 (the page gives 2026-10-21), 2611.12890 (the page gives
  2026-09-16) and 2612.08120 (the index gives 2026-11-28). These dates are marked
  unconfirmed. Other arXiv dates come from the index copy of the record, not from the arXiv
  page.
- **Records I could not open or complete.** The medRxiv DOI of entry 4 did not resolve at
  doi.org or in Crossref, so its authors' given names are unconfirmed. The OSF listing of
  registrations with "aftershock" in the title was cut off after four entries. The OpenReview
  pages of the two TMLR papers were not opened, and neither journal record gives a month or
  volume. For entries 19, 22, 24, 27, 29, 33, 34 and 40 the title is abridged because I did
  not keep the full title; take it from the address before citing.
- **Author lists.** In the background tables some entries give surnames only, or a first
  author, where I did not keep the full list.
- **Seen by title only and left out of the ranked list.** arXiv 2610.31096 and 2611.06555
  (agents for exploration seismics), 2612.35524 and 2611.10390 (matched the arXiv query in row
  A1; not forecasting), 2612.12443, 2612.17741, 2612.13003, 2611.27075, 2611.10325,
  2610.31237 ("Can We Trust Evaluations of AI Weather Forecasts for Extremes?"), 2610.38003
  ("Are Seismic Foundation Models More Than Glorified Feature Extractors?"), 2612.28138;
  EarthArXiv x59g01; Zenodo 25433518 ("Model simplicity improves early aftershock
  forecasts", a record with no description) and 24834463; DOI 10.3389/feart.2026.1952640
  (seismicity-based forecasting methods in Romania), 10.1785/0120260281 (introduction to a
  BSSA special section on earthquake physics and forecasting), 10.1785/0120260057,
  10.1785/0220260232, 10.1785/0220260299 (time-dependent forecasts in tsunami warning) and
  the ESSOAr preprint 10.22541/essoar.176967664.45251409 (elliptic ETAS kernels for Europe,
  v2 of 2026-08-18). None of these titles suggests an LLM forecaster of earthquakes.
- **Other entries of `references.bib`.** Apart from the three named items and the four in
  Section 3, I did not recheck whether preprints in the bibliography have since appeared in
  journals.
- **The 77 works of the referee-round file.** I did not recheck their status.

