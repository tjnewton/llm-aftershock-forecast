# Reading notes for the Discussion

Reading date: 2026-12-25.

Scope: the papers in the manuscript's header comment that are "cited in the text only once
read" (docs/manuscript/manuscript.md, lines 27 to 38), and two works flagged by
docs/reviews/literature-refresh.md, section 2.2. Each note says how much of the paper was read.
"Read" means the text extracted from the named open copy (PDF converted to plain text, or the
repository's full-text record); figures were not seen, so nothing here describes a figure except
through its caption or the sentences about it. Equations lost symbols in the extraction, so no
formula is quoted. Section and line references to the manuscript are to the draft as it stood on
the reading date. Quotations from the papers are verbatim from the copy named; page numbers are
those of that copy, not the journal's, unless said otherwise.

Where a note says a present use "goes beyond" the paper, that is a statement about the sentence
in the manuscript, not about the paper.

---

## 1 Scoring rare events and count forecasts

### Serafini_2022: Serafini, Naylor, Lindgren, Werner and Main (2022), ranking forecasts with proper scores, binary events at low probability

- **What I read:** the arXiv preprint, version 2 (stamped 10 Sep 2021), <https://arxiv.org/abs/2105.12065>,
  not the typeset article in Geophysical Journal International. Read: abstract, Section 1,
  Sections 2.2 and 2.3, the opening paragraphs of Sections 4.2, 4.3 and 4.4, Section 5
  (Discussion), Section 6 (Conclusion), first paragraph of Appendix A. Not read: Section 2.1
  (Brier score), Section 3 (the proof that the parimutuel gambling score is improper), the rest
  of Section 4 (the simulations and their figures), the rest of Appendix A.
- **Question, data, method, result:** The paper asks whether the parimutuel gambling score,
  used by CSEP to rank forecasts, is a sound way to rank probabilistic forecasts of binary
  events ("observing at least one earthquake in a specified space-time-magnitude bin",
  Section 1) when probabilities are small. It works analytically and with simulated data from
  a known model, not with an observed catalog; the realistic case uses "the time-independent
  5 year adaptively-smoothed forecast for Italy" as the data-generating model (Section 1). It
  proves that the gambling score is proper only when two forecasts are compared directly and
  improper otherwise (Sections 5 and 6), and recommends the Brier and logarithmic scores
  instead: "The Brier and log scores are both proper" (Section 6). Its illustration of the two
  proper scores uses a true probability of 0.001, "chosen to be comparable to the estimated
  probability of having an event with magnitude greater than 5.5 calculated the days before
  the L'Aquila earthquake" (Section 2.3). On how the scores differ: "The log score is
  asymmetric and takes into account the relative differences between the forecasts", "the log
  score heavily penalizes overconfidence in the forecast", and "The choice of score, and
  consequently the style of penalty, should reflect the task at hand" (Section 2.3). It
  expresses a preference between two forecasts with a confidence interval for the expected
  score difference, and keeps "no preference" as an outcome: "If the interval contains the
  value zero we conclude that the observed sample does not contain enough information to
  express a preference" (Section 4.2). It warns that its intervals treat the score differences
  per bin as independent and identically distributed: "This assumption is false, especially
  when considering space-time bins which depend on each other both in time and space due to
  clustering of earthquakes", and suggests a Diebold-Mariano test as one remedy (Section 5).
  It also says of information gains and likelihood ratios that they "are unbounded and
  sensitive to low-probability events, meaning that they can be unduly influenced by a few
  observations" (Section 1, citing others).
- **For this manuscript:**
  - Supports Section 2.7: "scoring binary events with small probabilities by a proper score
    is established in earthquake forecasting [@Serafini_2022; @Brehmer_2023]". The paper's
    forecast format is the manuscript's (probability of at least one event in a bin), its
    probabilities are of the manuscript's order (0.001, the manuscript's clip), and it
    recommends the log score by name. Note the orientation: the paper's scores are positively
    oriented (higher is better), the manuscript's negatively.
  - Supports Section 2.8 ("The result is labeled *supported* ... *inferior* ... or
    *inconclusive*") and the sentence "an inconclusive result is evidence in neither
    direction": the paper argues for reporting an interval and for "no preference" as a
    legitimate outcome that means more data are needed or the forecasts perform alike.
  - Supports Section 2.8, "Cells of one sequence are dependent ..., so the sequence is the
    unit": the paper names dependence between bins as the reason its own intervals can fail.
    It proposes Diebold-Mariano, not a bootstrap over sequences; the manuscript's remedy is a
    different one for the same problem.
  - Bears on Section 2.8, "It is not symmetric: it admits a threefold under-forecast and
    rejects a threefold over-forecast", and on Section 4.1, "The clip" and "A few sequences
    decide": the asymmetry and the weight of rare events are properties of the log score that
    the paper states.
  - Discussion sentences the paper supports: "The logarithmic score is proper for the
    probability of at least one event and penalizes overconfidence heavily [@Serafini_2022],
    which is why a few sequences with an unexpected large aftershock can carry the mean." And:
    "An interval for the expected score difference that includes zero is an outcome in its
    own right, a statement that the data cannot separate the forecasts [@Serafini_2022]."
- **Present use in the manuscript:** one use, Section 2.7 (line 428). It does not go beyond
  the paper, with one caution on the word "established": the paper recommends proper scores
  and shows that a score then in use by CSEP was improper, so it is evidence that the practice
  is argued for and adopted in recent work more than that it was long-standing. The paper's
  results come from theory and simulation, with a time-independent five-year forecast as the
  example, not from aftershock forecasts.

### Brehmer_2023: Brehmer, Gneiting, Herrmann, Marzocchi, Schlather and Strokorb, comparative evaluation of point process forecasts

- **What I read:** the arXiv preprint, version 2 (stamped 14 Jul 2023), <https://arxiv.org/abs/2103.11884>,
  not the typeset article in Annals of the Institute of Statistical Mathematics (the
  publisher's PDF link returned a web page, not the PDF). Read: abstract, Section 1,
  Section 5.1, Section 5.2, the first page of Section 5.3, Section 6 (Discussion). Not read:
  Sections 2 to 4 (theory of consistent scoring functions for point patterns, simulation
  study), the rest of Section 5.3, the supplement.
- **Question, data, method, result:** The paper adapts consistent scoring functions and proper
  scoring rules to point process forecasts and asks what that says about earthquake likelihood
  model testing. Its subject is forecasts of the expected number of events per cell: "The main
  article concentrates on scoring functions for the intensity" (Section 1). The case study
  uses M4+ earthquakes in the Italian CSEP region "between April 2005 and May 2020 (5520
  days)", 8993 grid cells, and four models of the Italian operational system (LM, FMC, LG and
  the ensemble SMA) that each day forecast the expected number of M4+ events in the next seven
  days per cell; 5514 days are evaluated (Section 5.1). Forecasts are compared with the
  Poisson scoring function and the quadratic score; mean scores are LM 2.68, FMC 2.76, LG
  2.98, SMA 2.70 under the Poisson score, with LM lowest under both (Table 1, Section 5.2).
  The main conclusion is that "the Poisson log-likelihood can be used for theoretically
  principled comparative forecast evaluation in terms of cell expectations", and that for
  such a comparison "Neither the forecasting models, nor the data, need to follow any Poisson
  or independence assumption" (Section 6). The link to binary events is one sentence: "When
  one ignores the possibility of multiple events in a cell, the cell expectation equals the
  probability of an event, and we are in the setting studied by Serafini et al. (2022)"
  (Section 6). The paper says the R-test of CSEP "is not really a comparative test, but rather
  a goodness-of-fit test" (Section 5.3, citing Rhoades et al. 2011), and it names
  full-distribution forecasts as future work: "The choice and implementation of consistent
  scoring functions in settings of this type pose challenges for future work" (Section 6).
- **For this manuscript:**
  - Qualifies Section 2.7, "scoring binary events with small probabilities by a proper score
    is established in earthquake forecasting [@Serafini_2022; @Brehmer_2023]": this paper is
    about expected counts, and reaches binary events only through the sentence quoted above.
    It supports a broader statement: that comparing earthquake forecasts by consistent scoring
    functions is theoretically principled, and that the comparison does not need the forecasts
    or the data to be Poisson or independent.
  - Supports the design choice in Section 2.8 of comparing forecasters by a mean score
    difference, and the remark in Section 2.7 that the count reconstruction "is not a proper
    score of the reported quantiles alone": the paper's whole point is that the score must be
    consistent for the quantity actually forecast.
  - Supports the Introduction's "prospective testing under rules fixed in advance": "The
    prospective approach uses only forecasts submitted in real time before the respective
    outcomes are realized, which guarantees independence of the forecasts from actual
    observations" (Section 5.1).
  - Discussion sentence the paper supports: "Comparing forecasts by the mean difference of a
    consistent score needs no assumption that counts are Poisson or independent; those
    assumptions enter only when uncertainty is attached to the difference [@Brehmer_2023]."
    (The second clause is the manuscript's own inference; the paper says "additional
    procedures" are needed for inference in time series, Section 5.2, and gives them in its
    supplement, which I did not read.)
- **Present use in the manuscript:** one use, Section 2.7 (line 428), and it goes somewhat
  beyond the paper. Cited alone, this paper would not support "scoring binary events with
  small probabilities"; it supports "proper scores and consistent scoring functions for
  earthquake forecasts". Suggested repair without changing the claim: keep Serafini_2022 for
  the binary, low-probability case and cite Brehmer_2023 for the general framework, in two
  clauses. Two metadata points to check at the publisher, both seen in the reference list of
  Brehmer_2024's postprint and not verified elsewhere: that list gives this article as
  "(2024) ... Annals of the Institute of Statistical Mathematics, 76, 47-71" and under the
  title "Using scoring functions to evaluate point process forecasts", while references.bib
  has year 2023 and the title of the arXiv version.

### Brehmer_2024: Brehmer, Kraus, Gneiting, Herrmann and Marzocchi, enhancing the statistical evaluation of earthquake forecasts, Italy

- **What I read:** the arXiv postprint, version 2 (stamped 2 Feb 2026; its first page says it
  "corrects a minor typographic error in Algorithm 1 of the published version"),
  <https://arxiv.org/abs/2405.10712>, not the typeset article in Seismological Research
  Letters. Read: abstract, Section 1 (first two pages), the opening of Section 2, Section 2.1,
  the opening of Section 2.2 and its passage on the Poisson scoring function and Murphy
  diagrams, Section 2.3 (the test statistic, Table 2 and the simulation on test validity),
  Section 2.4, the opening of Section 3, the passage of Section 3.3 that defines the score
  decomposition, Section 3.4, Section 4 (Conclusion). Not read: Sections 3.1 and 3.2
  (conditional calibration, mean-reliability curves), most of Section 3.3, the appendices.
- **Question, data, method, result:** The paper proposes additions to CSEP testing and applies
  them to five models for Italy (LM, FCM, LG and the ensembles SMA and LRWA) that issue
  "weekly overlapping forecasts for the expected number of M4+ earthquakes in a collection of
  grid cells" (abstract): 8993 cells and 5514 test days (Section 2); the observed cell counts
  summed over all test days come to 1834 (Section 2.4; the weekly windows overlap, so this is
  not a number of distinct earthquakes). Forecasts are compared by consistent scoring functions for the mean; the authors argue
  that "in the setting of earthquake forecasting, the Poisson scoring function with its
  emphasis on small positive decision thresholds is more relevant than the quadratic scoring
  function" (Section 2.2). Significance comes from a Diebold-Mariano test on daily, spatially
  aggregated scores, with a variance estimate that includes autocovariances up to lag 6 "due
  to the overlap of the seven-day test periods" (Section 2.3); total Poisson scores are LRWA
  2.69, LM 2.71, SMA 2.73, FCM 2.80, LG 3.02, and the test does not separate LRWA from LM, LM
  from SMA, or LM from FCM (Table 2). The information gain per earthquake is kept: it "equals
  (up to a factor) the difference in the average Poisson score" and "its use does not depend
  on any parametric assumptions" (Section 4), but the CSEP T-test built on it "has
  shortcomings in the form of an incorrectly specified variance estimate" and should be
  replaced by the Diebold-Mariano test (Section 2.4). On consistency tests: "the CSEP L-test,
  CL-test, and N-test operate under the (questionable) joint hypothesis that the modeled
  expected cell counts are correct, and that each observed count has a Poisson distribution",
  so that "a model might pass the test, and yet be inferior to competitors that fail the
  test" (Section 3.4). The results show "a substantial lack of calibration for various
  models" (abstract). The authors limit their own claim: "our results hold only in terms of
  mean-forecasts" (Section 4), and they repeat that full-distribution forecasts would be best,
  citing Nandan et al. (2019).
- **For this manuscript:**
  - Supports Section 2.8, "Cells of one sequence are dependent (nested windows, successive
    issues sharing aftershocks), so the sequence is the unit": overlapping forecast windows
    are here treated as a dependence that the uncertainty estimate must carry. The paper's
    tool is an autocovariance correction on thousands of daily scores, with validity "in
    sufficiently large samples" ("typically, values of T in the low thousands suffice",
    footnote 9); the manuscript has 89 sequences and resamples them, so the paper supports the
    concern and not the manuscript's particular method.
  - Bears on Section 2.10, "Diagnostics per forecaster: the number test of ... CSEP ...
    applied cell by cell ... and the information gain per earthquake over the official
    forecast [@Rhoades_2011]". The paper endorses the information gain per earthquake as a
    comparison of expected-count forecasts and rejects the T-test that usually accompanies
    it; the manuscript reports the gain without that test, which is consistent with the
    paper. The paper's objection to the N-test is to its Poisson assumption; the manuscript
    applies the number test to each forecaster's "count distribution", so the Discussion
    should say whether that distribution is Poisson for any forecaster (Section 2.6 gives
    "Poisson counts" for one baseline), because for those the paper's objection applies in
    full.
  - Bears on Section 4.1, "A few sequences decide": "spatial-temporal clustering and heavy
    tailed distributions affect the intrinsic variability in these methods" (Section 4).
    Brehmer_2023 has the plainer statement, of its daily scores: "the values are much larger
    on days when events occur, in comparison to days without events" (its Section 5.2).
  - Discussion sentences the paper supports: "A forecaster can pass a consistency test and
    still be worse than one that fails it [@Brehmer_2024], which is why the number test is
    reported here as a diagnostic and the verdict rests on a score difference." And:
    "Overlapping forecast windows make scores dependent, and the uncertainty of a score
    difference has to account for it [@Brehmer_2024]."
- **Present use in the manuscript:** not cited in the text yet (header comment only). Risk in
  the planned use: the paper evaluates forecasts of expected counts with the Poisson score;
  it does not study the log score of a stated probability, quantile forecasts or
  non-inferiority, and should not be cited for any of those.

### Nandan_2019: Nandan, Ouillon, Sornette and Wiemer (2019), forecasting the full distribution of earthquake numbers

- **What I read:** the arXiv preprint, <https://arxiv.org/abs/1903.07079> (the extracted text
  carries no version stamp), not the typeset article in Seismological Research Letters. Read
  in full: the main text, from the abstract through Section 6 (Conclusion), Data and
  Resources. Not read: the supplementary texts S1 to S3 (headings only), the reference list.
  Figures 1 to 3 and Table 1 were not seen; what is said of them below comes from the
  sentences that describe them.
- **Question, data, method, result:** The paper asks whether a model that forecasts the full
  distribution of the number of earthquakes in each bin scores better than the same model
  reduced to its expected number and scored as a Poisson distribution, which is what CSEP's
  likelihood scoring assumes (Section 1). It runs pseudo-prospective experiments on a
  synthetic ETAS catalog (1000 experiments: 20 testing periods, two durations, five magnitude
  thresholds, five spatial resolutions; Section 4.1) and on the ANSS catalog for California,
  "earthquakes with magnitude larger than 2.95 that occurred between the period 1971-2016"
  (abstract, Section 3.2), with five experiments that combine testing periods of 1 or 5 years
  and thresholds of 2.95, 3.95 or 4.95 on the CSEP grid of 7682 cells; there are no one-year
  experiments at 4.95 "as there is not enough earthquakes in many of the testing periods to
  compute reliable statistics" (Section 4.1). Model 1 takes the distribution of counts in each
  cell from about 5,000,000 simulated catalogs and smooths it, because an unsmoothed empirical
  distribution has holes and finite support and an observation there would give a
  log-likelihood of minus infinity (Section 4.2); Model 2 keeps only the mean and assumes a
  Poisson distribution. The measure is the mean information gain, "the difference in the Log
  Likelihoods of the two models divided by the total number of earthquakes that are observed
  during the testing period" (Section 5.1). On synthetic data Model 1 gains over Model 2 "in
  nearly all the 20 time periods considered", for every threshold and resolution (Section
  5.1). On California, the full-distribution model (SVETAS 1) "constantly and significantly
  outperforms not only D-HKJ, but also SVETAS 2 during all testing periods and for all
  magnitude thresholds", where D-HKJ is a smoothed-seismicity Poisson model; in 1999 and 2010,
  the years of the Mw 7.1 Hector Mine and Mw 7.2 El Mayor-Cucapah earthquakes, SVETAS 1
  obtains "exceptionally high MIGs of ~4.5 and ~5.2" over a homogeneous Poisson null model
  (Section 5.2). The authors conclude that the Poisson assumption "tends to favour models that
  adhere to it" and that full distributions make a model "resilient to the occurrence of
  'surprise' large earthquakes" (Section 6), and they state the limit of their evidence:
  "our results have been derived for ETAS type models" (abstract, Section 6). One sentence in
  Section 5.2 names the wrong variant ("when the forecasts of the SVETAS model are forced to
  assume a Poissonian distribution (i.e. when using the SVETAS1 model)"; by the definitions in
  Section 4.2 that is Model 2), so quote around it.
- **For this manuscript:**
  - The paper's comparison is full distribution of counts against mean count with a Poisson
    assumption. It does not compare a count distribution with the probability of at least one
    event, and it says nothing about that reduction: a search of the whole extracted text,
    supplement included, finds neither "at least one" nor "binary".
  - Supports, in Section 2.7, the decision to score a count distribution at all, and the
    choice not to rebuild one from a mean: heavy-tailed count distributions are badly
    described by a Poisson distribution with the same mean ("the Poisson distribution, with
    its thin tail, is an extremely poor choice for their description", Section 4.2).
  - Bears on Section 2.7, "The probability that the rebuilt distribution gives to the
    observed count is floored at $10^{-6}$ before the logarithm is taken": the paper meets
    the same problem (an observed count where the forecast distribution has no mass) and
    answers it by smoothing the forecast distribution before scoring, not by a floor in the
    scorer.
  - Bears on Section 4.1, "A few sequences decide" and "Population": the paper's own
    experiments stop where large events are too few ("not enough earthquakes ... to compute
    reliable statistics" for one-year windows at M 4.95), and its strongest gains are in the
    periods with large earthquakes.
  - Bears on Section 2.6 and Section 2.10 wherever a baseline's count distribution is Poisson
    (Section 2.6 gives "Poisson counts" for one baseline): by this paper's argument a
    Poisson count distribution handicaps a forecaster on the count score in windows where
    many events occur.
  - Discussion sentences the paper supports: "A forecast of the full distribution of the
    number of earthquakes scored better than the same model reduced to its mean and a Poisson
    assumption, in pseudo-prospective tests on California seismicity with ETAS-type models
    [@Nandan_2019]; the count score is reported for that reason, although on these sequences
    nine quantiles carry little of that distribution (Section 2.7)." And: "The gain from a
    full distribution was largest in periods with large earthquakes [@Nandan_2019], the
    periods that this study's population holds least of."
- **Present use in the manuscript:** one use, Section 2.7 (lines 446 to 447): "The count
  score is still reported, because counts carry information that the probability of at least
  one event discards [@Nandan_2019]." This goes beyond the paper. The clause is true as
  arithmetic (a distribution over counts determines the probability of at least one event,
  and not the reverse), but the paper neither states nor tests it: its comparison is a full
  count distribution against a mean with a Poisson assumption. As written, the citation
  reads as if the paper had shown that a probability of at least one event loses information
  that matters, which it did not examine. A wording the paper supports: "The count score is
  still reported: a forecast of the full distribution of counts carries more than any
  one-number summary of it, and a model scored on its full distribution did better than the
  same model scored on its mean with a Poisson assumption [@Nandan_2019]." (The paper also
  reports a change of ranking: on the mean with a Poisson assumption its ETAS model was
  matched or slightly beaten by a smoothed-seismicity model "during years 2000, 2001 and
  2014" in the one-year experiments at thresholds 3.95 and 2.95, and on the full distribution
  it was ahead in every testing period; Section 5.2.) The paper's test is
  pseudo-prospective and its models are ETAS variants in California with thresholds from
  M 2.95, so it should not be cited as evidence about M≥5 aftershock counts in single
  sequences. references.bib has no volume or pages for this entry; the reference list of
  Brehmer_2024's postprint gives "Seismological Research Letters, 90, 1650-1659" (seen there
  only, and that list attaches a DOI of another journal to the entry, so check at the
  publisher).

---

## 2 Operational and pseudo-prospective evaluation

### Savran_2020: Savran, Werner, Marzocchi, Rhoades, Jackson, Milner, Field and Michael (2020), pseudo-prospective evaluation of UCERF3-ETAS during Ridgecrest

- **What I read:** the authors' accepted manuscript (Zenodo record 4270198, file csep2_accepted.pdf, <https://zenodo.org/records/4270198>), not the typeset BSSA version; line numbers below are the accepted manuscript's own. Read in full: Abstract, Introduction (lines 11 to 115), "Methods: Pseudo-Prospective Experiment Design" and "Data" (lines 329 to 360), the Results subsections on seismicity rates, magnitude distribution and spatial/pseudo-likelihood tests (lines 441 to 565), Discussion (566 to 671) and Conclusions (672 to 710). Read only the first part of "Methods: Evaluations" (number test, start of magnitude test, lines 116 to 209). Not read: the rest of the test definitions (lines 210 to 328), the model description after line 384, the tables and figure captions (I saw three footnote lines of Table 1 in a search, no more), the references.
- **Question, data, method, result:** The paper asks how the forecasts of UCERF3-ETAS, "a candidate model for Operational Earthquake Forecasting (OEF) issued by the US Geological Survey" (Introduction, lines 49 to 51), and of a version without faults (NoFaults) compare with what was observed in the 2019 Ridgecrest sequence. The forecasts are sets of simulated catalogs, and the authors introduce tests that compare statistics of those catalogs with the observation and so drop the assumption of independent Poisson counts in bins (Introduction, lines 97 to 107). The design is called pseudo-prospective: it "preserves the time-dependent causality of the data set by partitioning the dataset into a training set and a testing set", which "happened naturally as these forecasts were computed in near real-time"; "most" forecasts were computed in near real time from real-time data products, "with the exceptions listed in Table 1" (lines 330 to 335). The evaluation catalog is ComCat, accessed "approximately 60 days following the date of the final forecast", used as provided ("do not attempt to standardize magnitude types or manually relocate events"), with a time-dependent magnitude of completeness applied to forecasts and observations alike; it lists 1,362 events of M≥2.5 in 77 days (Data, lines 341 to 355). Eleven week-long forecasts after the Mw 7.1 mainshock are evaluated. Both models overpredict: in 10 of 11 periods by the modal ratio, on average by about 50%, with 5 of 11 within ±20% of the observed count (Discussion, lines 578 to 582), and Kolmogorov–Smirnov tests reject uniformity of the number-test quantile scores at both magnitude cutoffs (lines 468 to 473). The authors attribute the overprediction to productivity that departs from the state-wide average and conclude that "accurate forecasting of aftershock rates requires proper treatment of intersequence variability or obtaining sequence specific parameters" (lines 640 to 648). They still conclude that the models are, "to first order", informative (Conclusions, lines 687 to 695), and note that the two models would differ substantially "about once in 20 earthquake sequences" (lines 666 to 670).
- **For this manuscript:**
  - Supports the vocabulary for the retrospective arm. Section 4.1, "What the pre-registration covers": "The outcomes of the retrospective arm existed, and were public, when the protocol was frozen. For that arm the pre-registration is an analysis plan fixed before any confirmatory score was computed". Savran's "pseudo-prospective" is a design in which the forecasts used only data available at the time, and here they were in fact mostly computed in near real time. The manuscript's retrospective arm is weaker than that on one point (its forecasts were made after the outcomes existed, from a rebuilt as-of catalog) and should not borrow the word without saying so.
  - Supports the settling delay. Section 2.7: "A cell is scored once its window closed at least 21 days before that snapshot, because M≥5 counts are still revised for weeks." Savran took the evaluation catalog about 60 days after the last forecast (the paper gives no reason for the 60 days in the passages I read).
  - Supports "Counts in a circle" (Section 4.1): "M5.0 is a threshold across mixed magnitude types, so whether an aftershock counts can turn on a small difference in location or magnitude." Savran also used ComCat magnitudes as provided and wrote that "we should consider explicitly accounting for uncertainties in observed magnitudes when evaluating earthquake forecasts" (lines 610 to 611).
  - Supports the Introduction's third problem ("Aftershock productivity varies widely between sequences [@Page_2016]") and "A few sequences decide": generic state-wide parameters overpredicted one sequence by about 50%, and the feature that separates the two models is expected about once in 20 sequences.
  - Sentences the Discussion could use: "An evaluation of a candidate operational model on one sequence, with forecasts computed mostly in near real time, found that generic state-wide parameters overpredicted the number of aftershocks by about half and that the forecasts were not calibrated, while still judging them informative [@Savran_2020]." "As there, the outcome catalog was used as ComCat provides it, without standardizing magnitude types [@Savran_2020]."
- **Present use in the manuscript:** not cited in the text yet (header comment only). Risks in the planned use: (1) the paper evaluates UCERF3-ETAS, a candidate model, not the Reasenberg–Jones product that USGS issues and that this study uses as reference; it should not be cited as an evaluation of "the USGS operational forecast". (2) It is one sequence (M7.1) with thousands of small events and tests of consistency (calibration), not a comparison of two forecasters by a proper score; it does not support any statement about relative skill. (3) The 60-day figure is their practice, not a recommendation.

### Mizrahi_2024: Mizrahi, Dallo, van der Elst and others (2024), developing, testing and communicating earthquake forecasts (Reviews of Geophysics)

- **What I read:** parts of the publisher's PDF (70 pages) from the GFZ repository (<https://gfzpublic.gfz.de/pubman/item/item_5028991>): the Abstract and Plain Language Summary; Section 2.2 from its start through 2.2.2.5 (testing concepts and methods, pp. 10 to 15); Section 3.2.3 (testing in the United States, p. 26); Section 4.2.2 (expert views on model testing, pp. 44 to 46); the key insights and first paragraphs of Section 4.3.2 (p. 51); Section 5.2.2 (outlook on testing, p. 58) and most of 5.3 (Conclusions, p. 59). Not read: Section 1, Section 2.1 (models), 2.3, Section 3 apart from 3.2.3 (so not the descriptions of the Italian, New Zealand and US systems, nor the US model description in 3.1.3), the elicitation method and its limitations (4.1), the elicitation results on model development and communication, Section 5.1, the figures and tables. Wiley's page refused the request; one university repository link returned nothing.
- **Question, data, method, result:** The review describes operational earthquake forecasting (OEF) in Italy, New Zealand and the United States and reports an elicitation of "a non-representative group of 20 international earthquake forecasting experts" (Abstract). It defines the modes of testing (Section 2.2.1, pp. 11 to 13): prospective testing is evaluation "against future, yet-to-be-collected seismic data" and "provides the most objective view of the forecast skill of a model due to excluding even unconscious biases of modelers"; it can be done "in a delayed manner" if the model is isolated from later data and "the test data set is fully specified before the forecast issue time"; pseudo-prospective testing is the subset of retrospective testing that preserves time-dependent causality, in which "modeling and/or testing choices may still be consciously or unconsciously influenced by the testing data"; and "a rule of thumb is that retrospective performance will provide an upper bound to truly prospective performance". Testability requires a defined region, magnitude range and time window, a defined target quantity and "a pre-specified authoritative, independent source of target/test data" (2.2.1.2 and 2.2.1.3, p. 11). On the United States (3.2.3, p. 26): "The Reasenberg and Jones forecasts have been compared to observations for the 2018 M7.1 Anchorage earthquake (Michael et al., 2020) but have not been comprehensively tested, and the USGS is unlikely to do so, because of the known shortcomings of the Reasenberg and Jones approach"; retrospective tests show the model "performs fairly well at capturing the probability of having at least one earthquake of a given magnitude, but fails to adequately predict the 95% confidence range on the aftershock numbers, because secondary aftershocks are ignored"; and "All of the USGS public aftershock forecasts are archived in the ANSS Comprehensive Earthquake Catalog (ComCat) ... and are available for prospective testing". In the elicitation (4.2.2, pp. 45 to 46), 100% agreed that operationally issued forecasts should be archived and 90% that the archive should be public; after rewording, 93% recommended pseudo-prospective testing, 73% truly prospective testing and 53% retrospective testing; no CSEP test reached consensus as a strict requirement (42% to 45%); as a peer reviewer, 79% would weigh "comparison to a benchmark model" (the only item with consensus; 12 to 13 responses per option) and 34% "specific metrics for the forecasting of rare events"; some experts asked to "test the tests (Show that the power of the tests is sufficiently high)". The conclusions (p. 59) say ETAS "is identified as the preferred simple default model and therefore makes a good benchmark" and that "a truly standardized benchmark version of the ETAS model is currently lacking".
- **For this manuscript:**
  - Supports the Introduction: "Earthquake forecasting answered this problem with prospective testing under rules fixed in advance [@Schorlemmer_2007; @Schorlemmer_2018; @Jordan_2011]". The review is a current statement of that norm and of its reason (unconscious bias of modelers), and its testability conditions (region, window, target quantity, test data source named in advance) are what the protocol fixes.
  - Gives the vocabulary for Section 4.1, "What the pre-registration covers": "The outcomes of the retrospective arm existed, and were public, when the protocol was frozen ... it is not proof that no outcome could have been seen. The prospective arm is blind by construction." In the review's terms the retrospective arm is pseudo-prospective for the model (cutoff before the mainshock, as-of catalog) with the stated weakness that analysis choices may have been influenced by test data, and the live arm is prospective in real time with a time-stamped archive, which the review notes is often missing ("no time-stamped archived record of the forecast might exist", 2.2.1.7, p. 13).
  - Qualifies the Introduction's "Both are simple, well understood and hard to beat" as far as the reference forecast goes, and supports Section 4.1, "The reference's own effect" ("On development data the official forecast is not shown to beat one constant probability"): a review with USGS co-authors says the Reasenberg–Jones forecasts "have not been comprehensively tested". That makes this study's test of the reference against a constant a gap it fills in a small way, not a peculiarity.
  - Supports the choice in Section 2.7 ("The probability of at least one aftershock is the headline number of the official product ... The count of aftershocks ... is now a secondary one"): the review says the Reasenberg–Jones model does "fairly well" on the probability of at least one event and fails on the 95% range of counts. The comparison on the probability is therefore on the reference's stronger side, and the count score on its weaker side.
  - Supports Section 4.1, "Power": "The size of the study is set by the archive of official forecasts". The review states that the archive in ComCat exists for testing.
  - Sentences the Discussion could use: "A recent review, with USGS authors, notes that the Reasenberg–Jones forecasts have not been comprehensively tested, and that in retrospective tests they capture the probability of at least one aftershock fairly well and the range of counts poorly [@Mizrahi_2024]; the present comparison scores the first of these." "In that review's terms, the retrospective arm is a pseudo-prospective test, in which choices of analysis can still be influenced by the test data, and only the live arm is prospective [@Mizrahi_2024]."
- **Present use in the manuscript:** not cited in the text yet (header comment only). Risks in the planned use: (1) the elicitation percentages come from 20 experts, described by the authors as non-representative, some items with 12 to 13 responses; cite them as views of that panel, not of the field. (2) "Fairly well" for the probability of at least one event rests on van der Elst and Page (2017) and van der Elst et al. (2022) as cited by the review; I did not read those for this note, and the review does not say at which magnitudes or mainshock sizes. (3) I did not read Section 3.1.3, so nothing here should be used to describe how the USGS system works. (4) The review does not use the word "pre-registration"; the link between prospective testing and pre-registration is the manuscript's own.

### Omi_2013: Omi, Ogata, Hirata and Aihara (2013), forecasting large aftershocks within one day after the main shock

- **What I read:** full main text (introduction, Results, Discussion, Methods, figure captions, Tables 1 and 2) from the Europe PMC full-text XML of PMC3715793 (<https://europepmc.org/article/PMC/PMC3715793>); equations were lost in the text extraction, so I did not read them. Not read: the Supplementary Information (Sections S1 to S3, Figures S1 to S4, Tables S1 and S2). nature.com refused the request.
- **Question, data, method, result:** The paper asks how to forecast aftershock rates within the first day, when "operational forecasting has been very difficult ... due to incomplete recording of early aftershocks" (abstract). The introduction states that in the first 24 h "more than a half of the strong aftershocks that occur in the first months after the main shock, in fact, occur", and that operational forecasts of the Japan Meteorological Agency "start after more than 24 hours of the main shock", mainly because many early aftershocks are missing from the records. The method models the observed magnitude distribution as the Gutenberg–Richter law times a detection-rate function (a normal cumulative distribution whose 50% magnitude μ(t) varies in time, estimated with a state-space model and a prior on b), then fits the Omori–Utsu parameters of the underlying aftershocks, i.e. the Reasenberg–Jones model, to the incompletely detected events (Results, first subsection; Methods). Data: the NEIC PDE catalog for the 2011 M9.0 Tohoku-Oki earthquake, and the Hi-net real-time and JMA preliminary catalogs for an M6.3 earthquake at Nikko in 2013 (Methods, "Data"). For Tohoku, forecasts of M≥5.0 and M≥6.0 rates from the first day "agree well with the empirical occurrence rates of the observed aftershocks in the following 30 days", and rates within 24 h were "forecasted very well on the basis of the observations in the first 3 h period and longer"; a direct Omori–Utsu fit that ignores detection fits the learning period and then "clearly deviate[s]" (Results, second subsection, Figure 4). For Nikko, the real-time catalog gave an appropriate forecast within 24 h, but its one-month forecast "slightly deviates" (Results, third subsection). The Discussion says a generic model cannot replace the fit because the productivity K varies: aftershock numbers in the first 30 days differ "in the order of 10 times even for the main shocks of similar magnitude of M7 class", and "we have to wait a couple of days to assess a suitable K-value for a generic model". The paper reports no skill score and no comparison across many sequences: the evidence is two sequences, judged by agreement of rates in figures.
- **For this manuscript:**
  - Supports and sharpens Section 4.1, "The catalog as it stood": "The prompt lists events from M3 and does not say where the catalog is complete, so for 86 of the primary set's 89 sequences a model may read missing small events as quiet (Section 2.4)." Omi shows, for two sequences, that a fit which ignores early incompleteness under-forecasts later activity, which is the error a forecaster that reads the early catalog at face value would make.
  - Bears on Section 4.1, "Late detection": "the prospective part of test B holds few first-day cells, where the official probability is largest". Omi's introduction gives the reason the first day matters (more than half of the strong aftershocks of the first months occur in it) and the reason it is the hardest period to forecast.
  - Supports the Introduction's third problem ("Aftershock productivity varies widely between sequences [@Page_2016]") with the factor of about 10 at M7 class, which Omi takes from an earlier report (its reference 2), not from its own data.
  - Sentence the Discussion could use: "The first day is where most strong aftershocks occur and where the catalog is least complete; a fit that ignores the missing events has been shown, for two Japanese sequences, to under-forecast what follows [@Omi_2013], and a language model given the same early list without a statement of completeness is exposed to the same error."
- **Present use in the manuscript:** not cited in the text yet (header comment only). Risks in the planned use: the paper is a method demonstration on two sequences (M9.0 and M6.3), retrospective for Tohoku; it does not establish a general size of the early-incompleteness bias, says nothing about M5-class mainshocks located teleseismically (most of this study's set), and gives no completeness magnitudes in the main text that I could quote. The "more than a half" and "10 times" statements are cited by Omi from JMA reports, so they should be attributed as "as cited by" if used as facts.


---

## 3 Three-arm non-inferiority designs

### Pigeot_2003: Pigeot, Schäfer, Röhmel and Hauschke (2003), non-inferiority in a three-arm trial including a placebo

- **What I read:** abstract only, from the Europe PMC record of DOI 10.1002/sim.1450 (<https://europepmc.org/search?query=DOI:10.1002/sim.1450>), which marks the article as not open access. Tried for the full text: the Wiley page (refused), Europe PMC (no full text), one web search for a repository copy (none found). Nothing below comes from the body of the paper.
- **Question, data, method, result (from the abstract):** The paper concerns non-inferiority trials of a new drug against an active control in which "it may be advisable to use an additional placebo group for internal validation if ethically justifiable". "Assuming normality and homogeneity of variances" the authors derive a test "which turns out to be equivalent to the assessment based on Fieller's confidence interval". From the power function of that test they compute sample sizes for a given power and derive "the optimal allocation of the total sample size". "As an alternative to this parametric procedure, the bootstrap percentile interval is discussed and finally compared with Fieller's confidence interval in a study on mildly asthmatic patients." The abstract gives no numbers, does not state the hypothesis in symbols, and does not say what the comparison of the two intervals showed. Fieller's interval is an interval for a ratio, so the test is presumably on a ratio of effects, but the abstract does not say "retention of effect" or name a fraction; that has to be checked in the paper.
- **For this manuscript:**
  - Supports the logic of Section 2.8, "The reference's own effect": "a non-inferiority result means something only if the reference is itself better than a forecaster that knows nothing ... Whatever the result of (A), I therefore report whether the lower bound of that difference is above 0; if it is not, no claim rests on a supported (A)." The abstract's phrase for the purpose of the third arm is "internal validation". In the manuscript the official forecast stands where the active control does and the constant probability where the placebo does.
  - Qualifies it in three ways that the Discussion should state if the analogy is drawn. (1) The manuscript tests a fixed absolute margin (0.02 nats per cell) and reports separately that this is "about two thirds of the official forecast's expected advantage over that constant"; it does not test a ratio of effects, which is what a Fieller-type procedure does. (2) The paper's test assumes normal data with equal variances in independent groups; the manuscript's effects are paired on the same cells and heavy-tailed. (3) The paper offers the bootstrap percentile interval as its nonparametric alternative, while Section 2.8 says "A percentile bootstrap bound then claims non-inferiority too often, so the registered bound is studentized (bootstrap-*t*)". The two statements are about different data and need not conflict, but the citation cannot be used in support of the manuscript's bootstrap.
  - Sentence the Discussion could use, from the abstract alone: "Adding a constant-probability control to the comparison with the official forecast follows the idea of a three-arm non-inferiority trial, in which a placebo arm is included for internal validation [@Pigeot_2003]; unlike that design, the margin here is an absolute difference in score, not a fraction of the reference's effect, and the forecasters are scored on the same cells."
- **Present use in the manuscript:** not cited in the text yet (header comment only). The manuscript's rule is that a paper is cited once read; this one has been read in abstract only, so by that rule it is not yet citable for anything beyond what the abstract says. Any statement about a retention fraction, a required pretest of reference against placebo, or the paper's sample-size or allocation results would be from memory or from secondary sources and must wait for the full text.


---

## 4 LLM forecasting and numerical distributions

### Halawi_2024: Halawi, Zhang, Chen Yueh-Han and Steinhardt (2024), Approaching Human-Level Forecasting with Language Models

- **What I read:** the arXiv PDF, version 1 (https://arxiv.org/abs/2402.18563), as extracted text: abstract, Section 1 (pp. 1-2), Section 2 (pp. 2-3), Section 3 complete (3.1 to 3.4, pp. 3-5, with Table 2), Section 6 complete (6.1 to 6.4, pp. 9-12, with Tables 4 and 5 and the caption of Figure 4), Section 7 (pp. 12-13) and the first half of Section 8 (p. 13). Not read: Sections 4 and 5 (the system and its tuning, pp. 5-9), the rest of Section 8, the references and all appendices (A to F). Table 3 is cited by the text I read but I did not read the table itself.
- **Question, data, method, result:** The question is whether language models can forecast at the level of competitive human forecasters (abstract). The data are binary questions from five platforms (Metaculus, Good Judgment Open, INFER, Polymarket, Manifold): 5,516 after curation, of which 914 form the test set (Section 3.1 and Table 2a, pp. 3-4). The test set holds only questions opened on or after June 1, 2023, "after the knowledge cut-off date of our models", and the train and validation questions all resolved before that date (Section 1, p. 2; Table 2 caption, p. 4); one sentence in Section 3.1 (p. 4) gives the date as "June 1, 2024", which contradicts the rest of the paper and reads as a typo. The system retrieves news articles, has a fine-tuned model reason over summaries, and aggregates several forecasts with a trimmed mean (Section 1 and Figure 1, pp. 1-2); the score is the Brier score, averaged over up to five retrieval dates per question and then over questions, and the authors say their standard errors assume independent data and "likely" underestimate the true error (Section 3.2, p. 5). Without retrieval, most of the 14 models tested score around or worse than the 0.25 of an uninformed 0.5 forecast; the best, GPT-4-1106-Preview, scores 0.208 against the human crowd's 0.149 (Section 3.4 and Table 2b, pp. 4-5). The full system scores 0.179 against the crowd's 0.149, and 71.5% accuracy against 77.0% (Section 6.1 and Table 4, pp. 9-10). The system does better than the crowd where the crowd is unsure (crowd between 0.3 and 0.7: 0.199 against 0.246 on the validation set) and worse where the crowd is confident, "likely because it rarely outputs low probabilities", which the authors put down, as a hypothesis, to a tendency to hedge from safety training; where the crowd is within 0.05 of 0 or 1 the system's Brier score is worse by 0.04 (Section 6.2, p. 10). Without fine-tuning and without retrieval the system scores 0.206, the level of the bare model (Section 7, p. 13).
- **For this manuscript:** (a) It supports the Introduction's sentence "Outside seismology, LLMs are now scored as probabilistic forecasters against human forecasters and betting markets [@Karger_2024; @Ding_2026]" as an early case: a proper score, a crowd aggregate as the reference, and a test set dated after the models' cutoff. (b) It qualifies Section 4.1, "**One prompt, one answer.** The result describes a single answer to a fixed prompt without tools. It bounds neither what a model could do with tools, fine-tuning or a better prompt, nor what a user would get with a different question": in this paper the bare model is far from the reference (0.208 against 0.149) and retrieval, fine-tuning and aggregation close about half the gap (0.179; the fraction is my arithmetic), so the manuscript's single-answer design is the setting this paper found weakest. (c) It bears on the clip (Section 2.7, "In development the probability stated by the primary model was at or below 0.001 in 49% of its answers"): this paper's system erred the other way, rarely stating low probabilities. The two are different models, years and tasks, so this is a contrast to note, not a contradiction. (d) Its remark on standard errors (Section 3.2) is in line with the manuscript's choice of the sequence as the unit (Section 2.8). Sentences the Discussion could use: "In judgmental forecasting, language models queried without retrieval scored close to an uninformed forecast, and a system with news retrieval, a fine-tuned model and aggregation of several forecasts came within 0.03 in Brier score of the human crowd [@Halawi_2024]; my test is of the first kind, one answer without tools." And: "That system rarely stated low probabilities and lost to the crowd where the crowd was confident [@Halawi_2024]; the primary model here did the opposite in development, stating probabilities at or below 0.001 in 49% of its answers."
- **Present use in the manuscript:** not cited in the text yet (header comment only). Risks in the planned use: the headline is "nears", not "matches": the system is 0.03 worse than the crowd on the full test set and beats it only in a selective setting chosen from the validation set (Section 6.3). The hedging explanation is the authors' hypothesis, not a tested result. Leakage is handled by the test-set date against the models' cutoff, with no buffer stated in the sections I read; I did not read Appendix A, which covers model details. Paleka_2025 (Section 2.1, p. 3, read for the note below) reports that at least 3.8% of this paper's dataset are questions that resolved "early", where no forecasting is needed; a sentence citing this paper's headline should know that criticism exists.

### Schoenegger_2024: Schoenegger, Tuminauskaite, Park and Tetlock (2024), Wisdom of the silicon crowd

- **What I read:** the arXiv preprint, version 6 by its first-page stamp (https://arxiv.org/abs/2402.19379), as extracted text; this is not the Science Advances version that references.bib points to (doi 10.1126/sciadv.adp1528), which I did not open. Read: abstract (p. 1), the first paragraphs of Section 1, Section 2 complete (Methods, pp. 5-8, with both prompts), Section 3.1 (Study 1, pp. 8-13: the prose and Table 3; Tables 1 and 2 and the figures did not extract cleanly and I did not use them), Section 3.2 (Study 2, pp. 14-15) and Section 4 complete (Discussion, pp. 15-16). Not read: most of Section 1 (pp. 2-4), the references and the appendix. The preprint's first page names four authors; the bib entry has a fifth (Bastos), whose name does not occur anywhere in the preprint text, so the author list should be checked against the journal page before submission.
- **Question, data, method, result:** Study 1 asks whether the median of a "crowd" of twelve LLMs forecasts as accurately as a human crowd. The data are 31 binary questions from a Metaculus tournament that ran from October 2023 to January 2024 with 925 human forecasters; each model was queried three times through a web interface at default settings within 48 hours of a question opening, and the human reference is the public median at the end of the same day (Section 2.1, pp. 5-7). The analyses were preregistered, and exploratory ones are labeled (Section 2, p. 5). The LLM crowd's mean Brier score is 0.20 (SD 0.12), better than the 0.25 of a constant 50% (t(30) = -2.35, p = 0.026), and not significantly different from the human crowd's 0.19 (SD 0.19; p = 0.850) (Section 3.1). The equivalence claim is a non-preregistered test with bounds of Cohen's d = 0.5, which is 0.081 in Brier score; both one-sided tests are significant (p = 0.017 and 0.040), and the authors add "though note that the bounds are quite wide" (Section 3.1). Model forecasts lean above 50% (mean 57.35%, median 60%) although 14 of 31 questions resolved positively, which the authors call an acquiescence effect, and "both the aggregate and the individual models were badly calibrated, with most models showing overconfidence" (Section 3.1, pp. 8-9; Section 4, p. 16). In Study 2, GPT-4 and Claude 2 improved after being shown the human median (Brier 0.17 to 0.14 and 0.22 to 0.15) but stayed less accurate than a simple average of the model's and the humans' forecasts (Section 3.2, pp. 14-15). Because the models were queried in real time, no answer can have been in the training data (Section 4, p. 16).
- **For this manuscript:** (a) It supports the Introduction's "Outside seismology, LLMs are now scored as probabilistic forecasters against human forecasters and betting markets [@Karger_2024; @Ding_2026]", and it is a prospective, preregistered case of the remedy the Introduction names for contamination: "The only complete remedy is to forecast events that had not happened when the model was trained, and best of all events that have not happened yet." (b) It is a precedent to set beside Section 2.8's "**The margin.** A margin has to be fixed in advance and to mean something": here the bounds were chosen after the data, by a conventional effect size, and at 0.081 they are wider than the LLM crowd's own advantage over the constant 50% benchmark (0.25 minus 0.20, that is 0.05; the comparison is my arithmetic from the paper's numbers); the authors themselves call them wide. Section 2.8 makes the same kind of statement about its own margin ("it is about two thirds of the official forecast's expected advantage over that constant"). The manuscript can contrast its own margin, fixed before confirmatory scoring and given a meaning in the forecasts' own terms, without claiming more. (c) It qualifies Section 4.1's "**One prompt, one answer.** The result describes a single answer to a fixed prompt without tools": this paper's result is for the median of up to 36 answers from twelve models, and its Discussion says single models had underperformed the human crowd in earlier work. (d) Its acquiescence finding (forecasts above 50%) is the opposite direction from Section 2.7's "the probability stated by the primary model was at or below 0.001 in 49% of its answers"; the question sets differ (base rate near 45% there, a few percent here), so it shows only that the direction of miscalibration is not fixed across tasks. Sentences the Discussion could use: "An ensemble of twelve language models was not statistically different from a human forecasting crowd on 31 questions asked in real time, and equivalent only within bounds the authors call quite wide (0.081 in Brier score, chosen after the data) [@Schoenegger_2024]; no such result exists for one answer from one model." And: "There the models leaned toward probabilities above 50% and were poorly calibrated [@Schoenegger_2024]; here the direction is the reverse, toward probabilities below the official ones."
- **Present use in the manuscript:** not cited in the text yet (header comment only). Risks in the planned use: "rival" in the title rests on a non-significant difference at n = 31 and an exploratory equivalence test, so the Discussion should not write "match" or "equal" without the bounds. The notes are from the preprint; any number quoted in the manuscript should be checked against the journal version, which may differ.

### Gruver_2023: Gruver, Finzi, Qiu and Wilson (2023), Large Language Models Are Zero-Shot Time Series Forecasters

- **What I read:** the arXiv PDF, version 3 by its first-page stamp, which carries the NeurIPS 2023 footer (https://arxiv.org/abs/2310.07820), as extracted text: abstract and Section 1 (pp. 1-2), Section 3 (the method, pp. 4-5), Section 4 (experiments, pp. 5-7), Section 6 (special properties, pp. 8-10), Section 7 (discussion, p. 10) and Appendix B (memorization, pp. 16-17). Not read: Section 2 (background), Section 5 (origins of zero-shot performance), Appendices A and C to F. The results are in figures, which do not survive text extraction, so I have the captions and the prose and none of the plotted values.
- **Question, data, method, result:** The question is whether a pretrained LLM can forecast numerical time series with no training on the task. The method (LLMTime) writes the series as a string of digits and treats forecasting as next-token prediction; a forecast is built from many sampled continuations ("e.g. 20"), with the median as the point forecast and sample quantiles as the probabilistic one, and sampling is controlled with temperature, logit bias and nucleus sampling (Section 3, p. 4). Where token probabilities are available, the digit-by-digit distribution is turned into a continuous density with a uniform in each bin, which gives a log-likelihood (Section 3, pp. 4-5). On the Darts, Monash and Informer benchmarks, 29 datasets in all, LLMTime with GPT-3 or LLaMA-2 70B has "the best or second best" aggregate MAE, and on Darts it outperforms the baselines on NLL and CRPS "in aggregate and on almost every individual dataset" (Section 4 and the captions of Figures 4 and 5, pp. 5-7). A competing method that asks the model an explicit question about future values (PromptCast) does significantly worse on the same models (Section 4, p. 7). GPT-4 has a larger CRPS than GPT-3 on Darts; the authors attribute it to tokenization, to an API that gives no likelihoods, and to calibration "much worse than GPT-3's on stochastic data, likely as a result of ... RLHF", and they report that LLaMA-2 chat models "tend to have markedly worse forecasting error than their non-chat counterparts" (Section 6, p. 9). On leakage, three series recorded after GPT-3's cutoff (September 2021) give results that "compete with or even surpass" the baselines (Appendix B, pp. 16-17).
- **For this manuscript:** It qualifies Section 2.7, "An LLM gives nine quantiles of the count, not a distribution, so a distribution has to be built from them", and Section 4.1, "**Two forecasts in one answer.** An answer holds a probability of at least one M≥5 event and nine quantiles of the same count, and the two can disagree". This paper gets a predictive distribution from the model's own token probabilities or from many sampled completions; the manuscript asks one chat-tuned model, once, to state quantiles and a probability in words. Those are different measurements, and this paper gives two reasons not to assume they agree: the question-answering formulation did worse than direct continuation, and chat-tuned models were worse calibrated than base models. Both findings are for GPT-3, GPT-4 and LLaMA-2 on time-series benchmarks, not for stated probabilities of rare events, so they motivate the caveat and do not establish it for the manuscript's models. It also bears on "**One prompt, one answer.**" (Section 4.1): the method here depends on about 20 samples per forecast. Sentences the Discussion could use: "Language models can give well-scored predictive distributions for numerical series when the distribution is read from token probabilities or from many sampled continuations [@Gruver_2023]; I score something else, the quantiles and the probability a model states in a single answer." And: "In that work chat-tuned models were less well calibrated than base models, which the authors attribute tentatively to alignment training [@Gruver_2023]; whether stated probabilities inherit that weakness is not tested here."
- **Present use in the manuscript:** not cited in the text yet (header comment only). Risks in the planned use: the RLHF explanation is hedged by the authors ("likely") and confounded, by their own account, with tokenization and the missing likelihoods; it should not be cited as shown. The paper says nothing about counts, rare events or elicited quantiles, so it cannot be cited for the size or direction of any error in the manuscript's reconstruction. The memorization check is three series in an appendix.

### Requeima_2024: Requeima, Bronskill, Choi, Turner and Duvenaud (2024), LLM Processes

- **What I read:** the arXiv PDF, version 5 by its first-page stamp (https://arxiv.org/abs/2405.12856), as extracted text: abstract and Section 1 (pp. 1-2), Section 2 (the method, pp. 3-4), Section 3 in part (the experiment details, the bullets on scaling of the values and on top-p and temperature, and the comparison of autoregressive with independent predictions, pp. 4-5; not the bullets on prompt format and ordering), Section 4 (numerical experiments, pp. 5-7, prose and captions), the first paragraph of Section 5 (p. 7), Section 7 (discussion and limitations, p. 10), Appendix E (data leakage, p. 19) and Appendix G.1 (sampling against logits, p. 22). Not read: the rest of Section 5 (conditioning on text, the paper's second half), Section 6 (related work) and the other appendices. Tables and figures did not extract, so I have no values from Table 1 beyond what the prose states.
- **Question, data, method, result:** The aim is a regression model that takes numerical data and makes probabilistic predictions "guided by natural language text which describes a user's prior knowledge" (abstract). A predictive distribution is elicited from an LLM in one of two ways: by sampling numbers from the model repeatedly (50 samples per target location unless stated; Section 3, p. 4), or, because sampling is costly, from the token probabilities, by treating successive digits as nested bins and a uniform density within the finest bin, "similar to the method used in Gruver et al." (Section 2, p. 3). The experiments use six open-source models (Mixtral 8x7B, Mixtral-8x7B-Instruct, Llama-2 7B and 70B, Llama-3 8B and 70B; Section 3, p. 4), never fine-tuned, on synthetic functions, a weather dataset, image pixels and black-box optimization (Sections 3 and 4). Against a Gaussian process with an RBF kernel, the Mixtral-8x7B version has the lowest negative log-likelihood on 10 of 12 synthetic functions and equal or better MAE on 8 (Section 4, p. 5), and it has lower MAE and NLL than LLMTime on the weather forecasting task with Llama-2-7B (Section 4, p. 6). Performance degrades as the range of the values widens or includes negative numbers, and is "surprisingly insensitive" to top-p and temperature (Section 3, p. 5). The logit-based density is "visually similar" to a histogram of 1,000 samples (Appendix G.1, p. 22). The stated limitations are context size, cost, and that all experiments used open-source models "smaller and generally less capable compared to proprietary LLMs" (Section 7, p. 10); on leakage, the authors say exposure of some real-world data in training is "likely", that data were altered, and that the weather dataset was chosen to postdate the models' release (Appendix E, p. 19).
- **For this manuscript:** (a) It supports, outside seismology, the premise of the Introduction's "they can be given a catalog and asked for a forecast in plain language": numerical predictive distributions conditioned on data and text can be elicited from an LLM and scored by log-likelihood. (b) It qualifies Section 2.7, "An LLM gives nine quantiles of the count, not a distribution, so a distribution has to be built from them: I interpolate the cumulative distribution ... The reconstruction is the scorer's, so this is not a proper score of the reported quantiles alone." Here the distribution is the model's own, read from token probabilities or from 50 samples, so no reconstruction by the scorer is needed; that route requires logits or many calls and was shown for open-weight models only, which is why it is not the manuscript's design, but it is the alternative a referee will name. (c) It bears on Section 4.1, "**Two forecasts in one answer.** ... the two can disagree": a distribution elicited this way yields the probability of at least one event and the quantiles from one object, so they cannot disagree. Sentences the Discussion could use: "A model's predictive distribution can instead be read from its token probabilities or from repeated sampling, which on regression tasks with open-weight models was competitive with a Gaussian process [@Requeima_2024; @Gruver_2023]; that elicitation would remove both the scorer's reconstruction and the disagreement between the stated probability and the stated quantiles, and I did not test it." And: "Whether a distribution elicited that way would score better than stated quantiles on rare counts is open; the cited work does not study counts or rare events."
- **Present use in the manuscript:** not cited in the text yet (header comment only). Risks in the planned use: the paper claims "well-calibrated uncertainty" (Section 1, p. 2), and what I read supports it by NLL against a Gaussian process, not by a calibration diagnostic; cite it for competitive log-likelihood, not for calibration, unless the unread parts are checked. Its results are for small open-weight models on synthetic and weather data; nothing in it concerns proprietary chat models, stated quantiles, counts or probabilities of a few percent.

### Paleka_2025: Paleka, Goel, Geiping and Tramèr (2025), Pitfalls in Evaluating Language Model Forecasters

- **What I read:** the arXiv PDF, version 1 (https://arxiv.org/abs/2506.00723), as extracted text: the whole main text, Sections 1 to 5 (pp. 1-10), Appendix B (few backtesting questions, pp. 15-16) and the opening and setup of Appendix D (clamping under label noise, pp. 17-18, not the derivation or its result beyond what Section 3.4 states). Not read: the references, Appendices A, C, E and F, and the rest of D. Figures and Table 1 did not extract; I have their captions.
- **Question, data, method, result:** This is an argument paper with examples, not a new benchmark. It names two groups of problems in evaluating LLM forecasters: results that cannot be trusted because of temporal leakage, and results that do not carry over to real forecasting (abstract; Section 1, pp. 1-2). Under leakage: (1) the choice of backtest questions can reveal the answer; at least 3.8% of the Halawi et al. dataset are questions that resolved "early", and at least 10% of another dataset are trivial given their resolution date (Section 2.1, p. 3); (2) date-restricted search leaks, through wrong dates and through rankings learned later (Section 2.2, pp. 4-5), with a parallel from finance where historical data were revised afterward and the original values are no longer served (p. 5); (3) cutoff dates: "Knowledge cutoff dates are unreliable", stated for users and not as a train/test guarantee; one example suggests a model with a stated cutoff of October 2023 knew of a meeting held on 15 November 2023, which a footnote says the authors "cannot ... confirm" as leakage; the release date is "a strict upper bound" on the cutoff, and "a few-month buffer is prudent and might resolve this issue in practice" (Section 2.3, pp. 5-6). Under extrapolation: human forecasts available to the model make a comparison with the crowd circular (3.1, p. 6); correlated questions mean a benchmark can reward a confident bet on one latent event, so the top of a ranking of many models is likely overestimated, and the remedy proposed is several disjoint backtesting periods (3.2, p. 7); question sets are skewed (3.3, pp. 7-8); and metrics mislead: on rare-event questions a base-rate forecaster is perfectly calibrated while a more useful one is not, Brier scores "are not comparable across different base rates" and "over-emphasize performance on questions with a high base rate" (p. 2), so that skill on rare events counts for little beside skill on coin-flip questions, accuracy is not proper, and with label noise "clamping" probabilities can give a better logarithmic score than the true probability (3.4, pp. 8-9; Appendix D). The stated gold standard is to forecast unresolved questions and score them when they resolve (Section 1, p. 1; Section 2, p. 2). The authors add that they "do not have proof that the benchmark issues we uncover would lower the performance claims" (Section 5, p. 10).
- **For this manuscript:** (a) It supports the Introduction's first problem and its remedy, "The only complete remedy is to forecast events that had not happened when the model was trained, and best of all events that have not happened yet", and Section 4.1's "Only the prospective arm excludes contamination by construction": the paper calls prospective scoring the gold standard and treats backtests as a substitute with specific failure modes. (b) It supports and qualifies Section 4.1, "**Contamination.** In the retrospective arm, cleanliness rests on the cutoffs that the vendors document ... and a three-month buffer, and a model's effective cutoff can differ from the documented one [@Cheng_2024]": the paper endorses a buffer of a few months, with "might", and names the release date as the stricter bound, which is what the manuscript's split of 62 sequences before release and 27 after provides. (c) It supports the Introduction's second problem, "A retrospective test that shows a forecaster today's catalog gives it information the operational forecast did not have when it was issued", by analogy only: its example is revised financial data and search results, not earthquake catalogs. (d) Its Section 3.2 is the general form of Section 4.1's "**A few sequences decide.**" and a reason for "**Different sequences for different models.** ... the models are compared with the official forecast, not with each other": with correlated outcomes and many models, the best-ranked is likely overestimated. (e) Its Section 3.4 bears on Section 2.7 and on "**The reference's own effect**" and "**The clip**": on rare events a constant base-rate forecast is hard to distinguish by calibration, Brier scores hide skill on rare events (a reason the primary score is logarithmic), and the logarithmic score with noisy labels rewards clamping, which is relevant because Section 4.1 says "whether an aftershock counts can turn on a small difference in location or magnitude" and the scorer clips at 0.001. Which pitfalls the design addresses, by the manuscript text I read: prospective arm (gold standard); buffer and release-date analysis (cutoffs); no tools, so no retrieval leakage; a cell is scored only once its fixed window has closed (Section 2.7), so, as I read it, a cell's presence in the set does not depend on its outcome, with the one forward-looking exclusion rule disclosed ("**Selection by the future.**"); one primary model, named before any confirmatory score though after development results (Section 2.8), so no winner picked among many. Met in part: the paper recommends Brier score, calibration and logarithmic score together; the manuscript's primary score is logarithmic, its Brier score is for M≥6 only, and calibration is a planned figure in the Results placeholder. Not addressed: no recall probe on the confirmatory mainshocks (the manuscript says so); one retrospective period per model, not several disjoint ones; the skew of the population (the manuscript's "**Population**" limitation states it). Sentences the Discussion could use: "Vendor cutoffs are stated for users, not as a guarantee for held-out testing, and a buffer of a few months is a prudent but unproven remedy [@Paleka_2025]; the release date is the firmer bound, and I report the 27 sequences after it separately." And: "With noisy outcome labels the logarithmic score can favor clamped probabilities over true ones [@Paleka_2025], one more reason to read the result at three clips."
- **Present use in the manuscript:** not cited in the text yet (header comment only). Risks in the planned use: the paper argues from examples and says itself that it has not shown the pitfalls change any published result, so it should be cited for the existence of the pitfalls, not for their size. Its evidence that a model knows events past its cutoff is one example that the authors do not confirm. Its "few-month buffer" sentence is hedged ("might resolve this issue in practice") and should not be cited as establishing that three months is enough. The Appendix D result is a toy model (constant symmetric label noise, uniformly distributed true probabilities) whose derivation I did not read.


---

## 5 Works flagged by the literature refresh (docs/reviews/literature-refresh.md, section 2.2)

### Tian_2026: Tian, Stockman, Zhan, Zhang and Werner (2026, preprint), seismology-informed neural point processes

- **What I read:** the preprint PDF from Research Square (<https://www.researchsquare.com/article/rs-12093596/v1>, not peer reviewed; line numbers below are the preprint's own). Read in full: Abstract, Introduction (lines 37 to 148), Section 2.1 (next-event results, lines 160 to 212), Section 2.4 (next-day forecasts for California, lines 343 to 407), the opening of the Discussion and Section 3.1 (lines 408 to 474), the last two paragraphs of Section 3.3 (lines 539 to 556) and Methods 4.3.3 (next-day baselines, lines 834 to 861). Not read: Sections 2.2 and 2.3, Section 3.2 and most of 3.3, the rest of the Methods, the supplementary tables and figures (so not Tables S1, S2 or S5). Figure values are not quoted because the figure text did not extract cleanly.
- **Question, data, method, result:** The preprint asks whether a neural point process built with ETAS-like structure (background plus triggering, magnitude-dependent productivity, Omori-type decay, power-law spatial kernels, parameters that vary by event) forecasts better than generic neural point processes and than ETAS. Its Introduction grants the starting point: "existing NPPs evaluated on the EarthquakeNPP benchmark remain substantially worse than ETAS at forecasting where the next earthquake will occur, and perform poorly in the fixed-horizon format used by operational forecasting" (lines 100 to 103). On five California catalogs of that benchmark (ComCat, SCEDC, SanJac, SaltonSea, WHITE), the 95% bootstrap intervals of the temporal information gain per event over full-history ETAS "lie entirely above zero for ComCat, SCEDC, SanJac, and WHITE" and include zero for SaltonSea; the spatial intervals span zero in four catalogs and are entirely below zero for WHITE (Section 2.1, lines 174 to 189). The sizes of the gains over ETAS are in a figure and a supplementary table that I did not read. The generic model DeepSTPP is worse than ETAS by 0.048 to 0.140 nats per event in time and 0.455 to 0.845 in space (lines 190 to 192). For next-day gridded forecasts in California, tested pseudo-prospectively, the model's cumulative expected count is 578.35 against 579 observed (lines 365 to 366); its mean daily Poisson information gain over the ETAS reference (ETAS-SMOOTHING-V0) is 0.280, 0.160 and 0.021 nats per day in three periods, and relative to the ETAS-ADAPTIVE and ETAS-HW-KERNEL models of the CSEP California experiment it is −0.036 to −0.020 nats per day, which the authors call comparable (lines 393 to 398). The authors suggest the temporal gains, concentrated after mainshocks, may come partly from adapting to "short-term catalog incompleteness after large earthquakes" (lines 427 to 431), report mixed performance in swarms (lines 440 to 445), and name prospective CSEP testing as the next step (lines 555 to 556).
- **For this manuscript:**
  - Qualifies the Introduction: "In a benchmark of neural point processes on California catalogs none beat ETAS [@Stockman_2024]". The sentence stays true of that benchmark's models, and this preprint repeats it; but two of that benchmark's authors now report a neural model ahead of ETAS in time on four of the same five catalogs and level with it in space on four. The following sentence ("Gains over ETAS have been reported for models trained for the task since 2023 [...], and recent preprints report gains over ETAS [@Xiong_2026] and over the operational forecast [@Zhu_2026]") is where it belongs, as one more gain by a model trained for the task, and one that works by building ETAS's structure in.
  - Supports "Both are simple, well understood and hard to beat" in one respect: the generic neural model loses to ETAS on every catalog, and the gain comes only with seismological structure added.
  - Touches Section 4.1, "The catalog as it stood" (a model "may read missing small events as quiet"): the preprint attributes part of its gain to handling early incompleteness, as a suggestion, not a demonstrated mechanism ("these mechanisms cannot be fully disentangled", line 436).
  - Sentences the Discussion or Introduction could use: "A recent preprint reports that a neural point process given ETAS-like structure has a higher temporal likelihood than ETAS on four of five California catalogs and next-day forecasts comparable to the leading models of the CSEP California experiment, in pseudo-prospective tests [@Tian_2026]; a generic neural model on the same catalogs does not."
- **Present use in the manuscript:** not cited in the text yet (it is proposed in docs/reviews/literature-refresh.md, Section 2.2). Risks in the planned use: (1) "operational" in the abstract ("well-established operational earthquake forecasting models") means models of the CSEP California daily experiment (ETAS variants, and STEP, whose aftershock component is based on Reasenberg–Jones); it is not the USGS aftershock forecast, so the preprint must not be grouped with "gains ... over the operational forecast". (2) Against the leading CSEP models the reported difference is slightly negative, so "competitive" or "comparable" is the limit; "improves on operational models" would overstate it. (3) It is a preprint, tested pseudo-prospectively, and the likelihood results are for the next event in M-threshold catalogs of small earthquakes, not for the probability of an M≥5 aftershock.

### Zhuang_2026: Zhuang (2026), evaluating new models against a strong ETAS benchmark

- **What I read:** abstract only, from the Crossref record of DOI 10.1785/0220260326 (<https://api.crossref.org/works/10.1785/0220260326>). Tried for the full text: the journal page at GeoScienceWorld (refused), one web search for a preprint (none found). Nothing below comes from the body of the paper.
- **Question, data, method, result (from the abstract):** The abstract starts from the observation that "New earthquake forecasting models are increasingly reported to outperform established models such as the epidemic-type aftershock sequence (ETAS) model", and argues that "the scientific meaning of such improvements depends critically on how the benchmark is constructed". It defines an "under-implemented ETAS" as "a benchmark that is unnecessarily restricted, weakly optimized, or otherwise disadvantaged", and proposes "the Parity of information, Optimization, Generality, and Assessment (POGA) test as a simple framework for assessing model comparisons". The stated purpose "is not to protect ETAS from competition, but to ensure that improvements over established models are scientifically interpretable". The abstract names the four conditions and does not define them; it reports no data, no example of an under-implemented benchmark and no re-analysis. Whether the paper is a full article or a short opinion piece is not stated in the record I read.
- **For this manuscript:**
  - Qualifies the Introduction: "Gains over ETAS have been reported for models trained for the task since 2023 [@Dascher_Cousineau_2023; @Zlydenko_2023], and recent preprints report gains over ETAS [@Xiong_2026] and over the operational forecast [@Zhu_2026]." A clause with this citation would say that what such gains mean depends on how strong the ETAS benchmark was. The abstract does not say that any of the papers the manuscript cites used a weak benchmark, and the note must not imply it.
  - Bears on Section 2.6, the ETAS refit: "where it is an RJ product (463 of the primary set's 472 issue times) they are 4.95 and 1, so only events of M≥4.95 enter the fit", and on Section 2.8 (S3, S4): "each model's difference from the ETAS refit with a 95% interval". By the abstract's definition a benchmark that is "unnecessarily restricted" is under-implemented, and an ETAS fitted only to events of M≥4.95 is restricted; the manuscript's defense is that the refit copies the operational code and the official product's settings (Section 2.6: "On identical inputs the reimplementation reaches the same posterior mode as the USGS code in 5 of 5 test issues"), which makes it a faithful copy and not a strong benchmark. The primary comparison is with the forecast USGS issued, to which the objection does not apply.
  - Sentences the Discussion could use, from the abstract alone: "A difference from the ETAS refit is a difference from the operational code run at the official product's settings, in most cells on events of M≥4.95 only; it is not a comparison with the strongest ETAS that could be built, which is the benchmark a claim of improvement needs [@Zhuang_2026]." "The models here had the same catalog as the refit, so the two had the same information, which is the first of that paper's four conditions by name; I have not checked the comparison against the paper's definitions."
- **Present use in the manuscript:** not cited in the text yet (it is proposed in docs/reviews/literature-refresh.md, Section 2.2). The manuscript's rule is that a paper is cited once read; this one has been read in abstract only. Until the full text is read, the four POGA conditions can be named but not applied, and the manuscript cannot say that its refit passes or fails the test.

---

## 6 Summary across the notes

### 6.1 Present uses in the manuscript that go beyond a source

Only three of the keys above are cited in the text today (Section 2.7, lines 428 and 447).

1. **Nandan_2019, Section 2.7:** "The count score is still reported, because counts carry
   information that the probability of at least one event discards [@Nandan_2019]." The paper
   compares a full distribution of counts with a mean count under a Poisson assumption. It does
   not mention the probability of at least one event. The clause is true as arithmetic and is
   not the paper's finding; reword so that the citation carries what the paper shows (a wording
   is in the note).
2. **Brehmer_2023, Section 2.7:** "scoring binary events with small probabilities by a proper
   score is established in earthquake forecasting [@Serafini_2022; @Brehmer_2023]." The paper is
   about consistent scoring functions for expected counts per cell and reaches binary events in
   one sentence of its Discussion. Serafini_2022 carries the binary, low-probability claim;
   Brehmer_2023 carries the general framework. Two clauses would fit both.
3. **Serafini_2022, same sentence:** within what the paper says. "Established" is the one word
   to weigh: the paper argues for proper scores and shows that a score CSEP used was improper.

The header comment (lines 36 to 38) says Nandan_2019 "is cited from its abstract only". After
this reading: main text of the arXiv preprint read in full; supplement and the typeset SRL
version not read.

### 6.2 Sentences in the manuscript that these readings put under pressure, without a citation being wrong

- Introduction, "Both are simple, well understood and hard to beat": Mizrahi_2024 says the
  Reasenberg-Jones forecasts "have not been comprehensively tested". "Hard to beat" is
  supported for ETAS by the works the Introduction cites; for the RJ product the manuscript's
  own Section 4.1 ("The reference's own effect") is closer to the review than this sentence is.
- Introduction, "In a benchmark of neural point processes on California catalogs none beat
  ETAS [@Stockman_2024]": still true of that benchmark, and Tian_2026 (preprint, two of the
  same authors) reports a structured neural model ahead of ETAS in time on four of its five
  catalogs. Tian_2026 must not be grouped with gains "over the operational forecast": its
  "operational" models are those of the CSEP California experiment.
- Section 2.6, the ETAS refit on events of M≥4.95: by the definition in the abstract of
  Zhuang_2026 this is a restricted benchmark. The text already says it copies the operational
  code; it does not yet say that it is therefore not a strong ETAS benchmark.
- Section 2.10, the number test: Brehmer_2024's objection to that test is its Poisson
  assumption, which applies in full to the rule of thumb (Section 2.6, "Poisson counts").

### 6.3 Metadata to check in references.bib (not edited)

- Brehmer_2023: the reference list of Brehmer_2024's postprint gives year 2024 and the title
  "Using scoring functions to evaluate point process forecasts" for volume 76, pages 47 to 71;
  the bib has 2023 and the arXiv title. Seen in that list only.
- Nandan_2019: no volume or pages in the bib; the same list gives 90, 1650 to 1659. Seen in
  that list only.
- Schoenegger_2024: the bib has five authors; version 6 of the arXiv preprint names four
  (no Bastos). The journal page was not opened.

### 6.4 Reading still owed before a citation that needs it

- Pigeot_2003: abstract only (publisher refused, no open copy found). Not citable for anything
  about retention of effect, a pretest of reference against placebo, or sample-size results.
- Zhuang_2026: abstract only (publisher refused, no preprint found). The four conditions can be
  named, not applied.
- Every other paper was read in an open copy that is not the typeset article (arXiv preprint or
  postprint, accepted manuscript, repository XML or PDF), and in the sections each note lists.
  A number quoted in the manuscript should be checked against the journal version, above all
  for Schoenegger_2024 (preprint against Science Advances) and Savran_2020 (accepted manuscript
  against BSSA).
- No separate supplement was read for any paper; appendices inside a PDF that were read are listed in the note.
