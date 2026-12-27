# Length plan for the manuscript

A proposal. No manuscript file, supplement or protocol file was changed. "L 123" is line 123 of
`docs/preregistration-v2.md`; "decision 19" is a numbered decision of its section 13. The
journal's limit is 10,000 words and 10 display items in the main text.

## 1. The budget

**Where the draft stands.** The requirements check counted Sections 1 to 5 at 9,399 words, of
which Section 1 has 1,054, Section 2 has 6,497 and Section 4.1 has 1,842; 601 words are left.
My own count of the same text, by the same rule (no YAML header, HTML comments, `[TBD ...]`
blocks or reference list; a citation key is one word), gives 9,366 words for the paragraphs of
Sections 1, 2 and 4.1 without their headings. The two counts differ by about 30 words; the
plan's totals use mine, and the room uses the check's 601.

**What the empty sections need.** Estimated from the pre-written text in
`outcome-paragraphs-test-a.md` and `outcome-paragraphs-other-tests.md`, counting only the
blockquoted manuscript text, one alternative per choice, each placeholder as one word. Figure
and table captions are left out (the journal does not count figure captions).

| Part of Results | Pre-written text it comes from | Words |
|---|---|---|
| Opening: the sample analyzed, attrition, invalid answers | test A file, 3.1 (227 to 337 by the alternatives kept) | 280 |
| The primary test, one case | test A file, case 6 (inconclusive, the outcome the protocol calls most likely): 543 words as written, about 430 with one alternative kept. The other six cases have 261 to 314 | 430 |
| Sentences added in every case: dependence, invalid answers, the second level and the sensitivity margins | test A file, 5.2 to 5.4 (77 to 85, 20 to 91, 53 to 56) | 190 |
| Test B, with its two parts | other-tests file, 3.1 (220 + 63 + 98) | 381 |
| S1 and S2, one or two sentences each beside Table 2 | other-tests file, 3.2 and 3.3 (97 and 96 in full) | 100 |
| S3, S4 and S5 (the secondary tests with a rule) | other-tests file, 2.1 to 2.3. With the frames and a sentence for every model: about 880. With the frames and one joining sentence each, the per-model numbers in Table 2: about 500 | 500 |
| Prospective arm: size and stop, attrition, on-time share by slot, on-time against late, late and missed items, budget, model change | other-tests file, 4.1 to 4.5 and 4.7 (558 to 723); 4.6 and 4.8 (245 more) by pointer | 600 |
| Pointer to the supplement for the rest, with one sentence each for Figures 4 and 5 | other-tests file, 3.7 (97) and one sentence from 3.8, 3.12 and 3.14 | 220 |
| **Results, central estimate** | | **2,700** |
| Results, lean: S1, S2, S4 and the opening's detail carried by Table 2 and the supplement | | 2,400 |
| Results, if every pre-written paragraph for one case were pasted | all of the above in full, and 3.4 to 3.15 | about 4,900 |

- **Discussion beyond Section 4.1:** 900 words at the least, 1,500 to 1,900 for a discussion a
  referee would call complete. Basis: five paragraphs (the estimate read against the registered
  scale and what the controls allow; earlier work on task-trained models against ETAS and on
  language models as forecasters; what the prospective arm adds; what the primary model's
  answers look like, labeled exploratory; what a decisive study needs). The journal asks a
  null-result paper for a "discussion of the null results in the context of previous work" and
  for insights, and the referee round lists about 70 uncited works and ten more to read.
- **Conclusions:** 200 words. The pre-written sentences have 41 to 82 words (82 for case 6);
  the rest is the take-home message the journal asks of a null result.
- **Placeholders still inside Sections 2 and 4.1** (eleven): 150 words.
- **Margin: 300 words.** The 52 citations of the main text count as one word each here and
  print as about three (104 words); new citations in the discussion (about 40); Table 1 and its
  caption if tables count (129; the journal's pages do not say); the difference between the
  two counts (about 30).

| | Lean Results | Central Results |
|---|---|---|
| Results | 2,400 | 2,700 |
| Discussion (least) | 900 | 900 |
| Conclusions | 200 | 200 |
| Placeholders | 150 | 150 |
| Margin | 300 | 300 |
| Needed | 3,950 | 4,250 |
| Left today | 601 | 601 |
| **To free from Sections 1, 2 and 4.1** | **about 3,350** | **about 3,650** |

Not in this budget: the text additions that the referee round proposed and that are not yet
applied (ranked list, items 3, 5 to 8, 10, 13 to 18, 20, 23 and 24). If all are taken they add
perhaps 300 to 500 words to Sections 2 and 4.1. The deeper plan has room for them; the
conservative plan does not.

## 2. Paragraph by paragraph

Word counts are mine (see Section 1). "Text n" refers to Section 3. New supplement sections
that the moves need, after the existing S1 (prior exposure), S2 (Table S1) and S3 (changes
after the freeze):

| New section | Takes |
|---|---|
| S4 Catalog reconstruction, prompt and requests | the rebuild mechanics of 2.4; the prompt details of 2.5 |
| S5 Invalid answers and failed requests: the full rule | the rule details of 2.5 |
| S6 The ETAS refit and its checks | the validation of 2.6 |
| S7 The count score through nine quantiles | the reconstruction of 2.7 |
| S8 Simulated size and power | the simulation details of 2.8; the shares of 4.1 (The controls) |
| S9 Prospective arm: sealing, budget order, calendar, the dry run's on-time shares by slot | the logistics of 2.9 |
| S10 The registered sensitivity, diagnostic and descriptive analyses | the list of 2.10 as the row index of the sensitivity table; the cluster definition and the hierarchical model of 2.8 |
| S11 Limitations fixed by the design, in full | Section 4.1 as it stands today, unshortened, so that nothing moved is lost |

"**Required**" in the protocol column marks a sentence the protocol says the paper carries.
Where the protocol names no place, I say so. In both plans every such sentence stays in the
main text.

| Paragraph (section: first six words) | Words | Conservative plan | Deeper plan | Reason | Protocol requires it in the paper? (protocol line) | What a reader of the main text loses |
|---|---|---|---|---|---|---|
| 2.1: The study has two stages. A | 127 | shorten; 110 words | shorten; 95 words | Defines development and confirmatory data; every later section leans on it. | L327-328 define the split. No duty on the paper. | Wording only. |
| 2.1: The protocol for the confirmatory stage | 350 | shorten (text 2); 176 words | shorten; 140 words | The six exceptions are already printed in full in Supplement S1; here they are a second copy. | L803-840 list the prior exposure in the protocol. No line says where the paper puts it: may go to the supplement. | The list of exposures at a glance; the two sets of counts of 11 and 12 November are named only in S1. |
| 2.2: The retrospective candidates are all events | 198 | shorten; 135 words | shorten; 115 words | The forward-looking half of the rule is told here, in 2.10 and in 4.1. Keep the rule and the count of three; the sentence on which of the three enters a test goes to S10. | L335-346 (decision 4): a registered sensitivity analysis. The limitation duty is decision 19 (see 4.1, Selection by the future). | That only one of the three (M5.5) would enter the primary test. |
| 2.2: The candidate list ends before the | 96 | shorten; 85 words | shorten; 70 words | Defines the supplementary snapshot that test B needs. | L460-466, decision 19. | Nothing. |
| 2.2: The primary set for each model | 84 | keep | shorten; 70 words | Short; carries the attrition sentence. | L351-352: "that attrition is reported". **Required** (the numbers go in Results; the sentence stays). | Nothing. |
| 2.3: Each OAF product version gives, for | 87 | keep | shorten; 70 words | Defines the official forecast. | L364-365. | Nothing. |
| 2.3: USGS updates a forecast many times | 130 | shorten; 115 words | shorten; 100 words | Defines issue and cell, the units of every result. | L357-363. | Wording only. |
| 2.4: Every forecaster is given what the | 210 | shorten; 130 words | shorten; 105 words | How ComCat's version history is used moves to S4 in one block; the check, its two percentages and the caveat that it is made at creation time stay. | L20-28. No duty on the paper by wording. | The mechanics of the rebuild (which version of an origin is kept). |
| 2.4: Six gaps remain and are not | 193 | shorten; 150 words | shorten; 125 words | The protocol calls these gaps "stated and not corrected". | L29-42, decision 46 ("stated as a sixth gap"). I read this as **required in the paper**; place not fixed, but a gap moved out of the Methods would read as hidden. Keep all six in the main text. | Wording only. |
| 2.5: `gpt-6.1-sol` has no dated snapshot; the | 16 | keep | keep | Note to Table 1. | L273. | Nothing. |
| 2.5: Five models from two vendors were | 179 | shorten (text 9); 102 words | shorten; 60 words | Repeats Table 1 cell by cell (cutoffs, clean dates, roles). | L276-278, decision 49: "The paper uses the vendor's term for each". **Required**; met by the caption of Table 1 and one clause. | Why two models run at a lower reasoning setting (Table S1 has gpt-5.1's pilot; the clause on claude-sonnet-4-6 must be added there). |
| 2.5: The unit of the study is | 141 | shorten; 110 words | shorten; 85 words | Says what was asked of the models and what was not (no chatbot, no tools). | L83-84, L279-286. | Wording only. |
| 2.5: The prompt states the mainshock, the | 246 | shorten (text 11); details move to S4; 170 words | shorten; 110 words | Prompt details (quantile levels, the 800-event listing, what "proper scoring rules" covers) move as one block. | L287-296. No duty on the paper. | The quantile levels; that long catalogs are cut to the 800 most recent events; the caveat that the promise of proper scoring holds for the quantile score, not the count score (2.7 keeps half of it). |
| 2.5: For the primary score an answer | 337 | shorten (text 3); details move to S5; 167 words | shorten; 100 words | The rules for the other targets, the Brier score, the strict items and the retry counts move as one block. | L719-720 ("the paper reports the result as depending on how invalid answers are handled"): **required**, kept. L704 and decision 43 (the change "is disclosed"): **required**, kept by the pointer to 4.1. L721, L752 (invalid rates "are reported"): **required**, kept. | The rules for invalid answers outside the primary score; ten and four attempts. |
| 2.6: Four statistical forecasts were computed for | 15 | keep | keep | Lead-in. | None. | Nothing. |
| 2.6: 1. *Rule of thumb.* The number | 45 | shorten; 35 words | shorten; 25 words | A negative control; its definition is needed to read Results. | L90, L201-204. | Nothing. |
| 2.6: 2. *Generic RJ.* The RJ model | 39 | shorten; 35 words | shorten; 25 words | The generic-model check rests on it. | L186-197. | Nothing. |
| 2.6: 3. *RJ refit.* Maximum-likelihood Omori–Utsu parameters | 38 | shorten; 30 words | shorten; 25 words | Short. | L741-742. | Nothing. |
| 2.6: 4. *ETAS refit.* A reimplementation of | 193 | shorten (text 7); validation move to S6; 97 words | shorten; 60 words | The validation against the USGS code is a block of detail; the fallback to 4.95 and 1 on RJ products stays (a referee asked for it). | No duty on the paper. | That no paper describes the fitting in full; 5 of 5 test issues; three of five development sequences. |
| 2.6: All four were computed and their | 59 | shorten; 40 words | shorten; 25 words | Says the baselines were frozen before unsealing and that the RJ refit is seldom its own forecast. | L741-742, L918. | Wording only. |
| 2.7: The outcome of a cell is | 96 | keep | shorten; 80 words | Defines the outcome; holds the doublet remark. | L376-380, L600-602. | Nothing. |
| 2.7: The primary score is the logarithmic | 118 | keep | shorten; 100 words | Defines the primary score. | L48-57. | Nothing. |
| 2.7: The count of aftershocks was the | 228 | shorten (text 6); mechanics move to S7; 131 words | shorten; 80 words | The reconstruction (interpolation, tail, floor) is a block of detail for a secondary score. | L69-81. No duty on the paper by wording. | How the distribution is rebuilt; that nine zero quantiles mean at most 2.5% against an official median of 0.8%. |
| 2.7: For a model and a cell, | 52 | keep | shorten; 45 words | Defines dS and its sign. | L47; L375 (the Brier score of P(M≥6) "is reported": a duty on Results or the supplement). | Nothing. |
| 2.7: The clip decides part of the | 142 | shorten; 115 words | shorten; 95 words | The protocol calls this "stated and not corrected"; it is the one place the main text needs it in full. | L58-68. I read this as **required in the paper**; keep in the main text. | Wording only. |
| 2.8: The estimand is the mean over | 156 | shorten; 105 words | shorten; 90 words | The cluster definition goes to S10; the sentence on a differing verdict stays. | L603-610 ("the paper reports the primary result as depending on the independence of neighboring sequences"): **required**, kept. | How clusters are formed. |
| 2.8: **Primary hypothesis (A).** `gpt-5.1` is non-inferior | 188 | shorten; 160 words | shorten; 140 words | The registered test; nothing here is detail. | L100-108, L533-537 (the bound at 0.025 "is reported beside it": **required**, kept). | Wording only. |
| 2.8: **The margin.** A margin has to | 272 | shorten (text 5); 161 words | shorten; 125 words | The scale stays (Results reads the estimate against it). The history is told again in 4.1 and step by step in Table S1. | L159-185. The history (L168-179) carries no duty by wording, but it is a disclosure: it stays in the main text, in 4.1. | The history at the point where the margin is defined; that 0.05 was anchored on the rule of thumb and that the anchor was an artifact of the clip (add to S2). |
| 2.8: **Controls.** Four registered analyses say what | 336 | shorten (text 10); 260 words | shorten; 180 words | Drops the note on the term "assay sensitivity" and the two simulation figures for the generic model (to S8). | L134-137, decision 45 ("The paper therefore reports, beside test A, whether the lower bound ..."): **required**, kept. L211-212 ("the paper says that the test could not tell forecasters apart"): **required**, kept. L190-192: kept. | Why the check is not called assay sensitivity; 99% and 70%; that seven sequences lie just above the threshold. |
| 2.8: **The bound and its power.** The | 279 | shorten (text 4); simulation move to S8; 164 words | shorten; 115 words | The simulation's details (three sizes at each level, resamples, the most likely joint outcome) move as one block. | L182-185, decision 42 (expected to be inconclusive; the finding is the estimate with its interval): **required**, kept. L144-148 ("does not present an inconclusive A as support") is a duty on Results. | The size with effects like claude-opus-5-5's; the three sizes at 0.025; that the error rate hardly responds to the level. |
| 2.8: **Secondary analyses.** (B) `claude-opus-5-5` against the | 250 | shorten; 150 words | shorten; 120 words | Definitions stay. The two per-effect sizes (0.144, 0.165) and why S2 was not simulated go to S8. | L109-112 (B, S1, S2 reported "beside the simulated size of the same bound"): **required**; the sizes stay here or in Table 2. L531-532 ("cannot rule out a rare-event deficit, and the paper says so"): **required**, kept. | The per-effect sizes. |
| 2.8: Beside the mean I report the | 107 | shorten; 45 words | shorten; 25 words | The form of the hierarchical model goes to S10; the development median and mean stay. | L554-561. | The random and fixed effects of the hierarchical model. |
| 2.9: The prospective arm started at a | 155 | shorten; 130 words | shorten; 110 words | Defines L, the matched and the strict item. | L391-398, L455-459. | Wording only. |
| 2.9: For each issue the answers of | 155 | shorten; 100 words | shorten; 80 words | Sealing mechanics (two records, proofs) go to S9; the on-time rule and the duties stay. | L428-430 (on time). L444 (late, missed and failed items "are listed with reasons and never backfilled"): **required**, kept. L451 (on-time against late): kept. | That answers and baselines are sealed in two records. |
| 2.9: The on-time rule selects. With polling | 112 | shorten; slot list move to S9; 50 words | shorten; 40 words | Keep: the rule selects, the dry run's total (11 of 24, none of the first versions), few first-day cells. The six shares by slot move. | L437-439 ("the paper says so and reports the on-time share by slot"): **required**; the sentence stays, the study's shares go in Results. Decision 48 names the dry run's shares in "the text"; place not fixed. | The dry run's shares slot by slot. |
| 2.9: The evidence of timeliness is the | 81 | shorten; 60 words | shorten; 45 words | The protocol asks that the evidence be stated. | L440-443, decision 48 ("what the evidence of timeliness is"): **required**; place not fixed. Keep in the main text. | Wording only. |
| 2.9: The live models spent only a | 92 | move to S9; leave one sentence; 25 words | move to S9; nothing left | Logistics. One sentence stays so that "missed for budget" in Results can be read. | L498-506. No duty on the paper. | The order of spending and the half-reserve rule. |
| 2.9: Sequences stopped entering at a time | 90 | shorten; 75 words | shorten; 65 words | The stopping rule and the single outcome snapshot. | L470-482, L492. | Wording only. |
| 2.9: Two constraints on the calendar came | 76 | shorten; 30 words | shorten; 20 words | The withdrawal date is also in 4.1 (Reproducibility of the models). | L314-321. | The 1 March 2027 deadline (to S9). |
| 2.10: All of the following were registered | 548 | shorten (text 1); the list move to S10; 163 words | shorten; 110 words | The list is the row index of a table that is itself planned for the supplement. | L562-563 ("all reported in one table whatever their result; anything not listed is exploratory"): **required**, kept; the protocol does not say where the table goes. L138-142 (no claim from a stratum in title, abstract or conclusions): **required**, kept. | The full list of registered analyses; the names of the three diagnostics and their six citations. |
| 2.11: The software for this study (data | 139 | keep | keep | The journal's AI policy puts this in the Methods. | Decision 41 (the reviews are not independent): **required**, here and in 4.1. | Nothing. |
| 4.1: These hold whatever the results are. | 6 | keep | keep | Lead-in. | None. | Nothing. |
| 4.1: **Power.** The primary test is | 59 | shorten; 40 words | shorten; 25 words | Only place for the 39% to 45% figure. | L182-185, L244-246, decision 42: **required** (expected to be inconclusive). | Wording only. |
| 4.1: **What non-inferiority means.** A supported | 135 | shorten; 45 words | move to S11; nothing left | The scale is in 2.8; keep the reading (lenient to under-forecasting, two thirds, the generic model is expected to pass). | L113-118, L124. | The repeated scale values. |
| 4.1: **The reference's own effect.** On | 46 | keep | keep | A registered condition on any claim. | L128, L130-137, decision 45 ("claims nothing from 'supported' when it is not"): **required**. | Nothing. |
| 4.1: **The margin's history.** The margin | 101 | shorten; 75 words | shorten; 60 words | After the change to 2.8 this is the main text's only account of the history. | L168-179. A disclosure; keep in the main text. | Wording only. |
| 4.1: **The invalid-answer rule's history.** The | 97 | shorten; 50 words | shorten; 40 words | Keep that the rule changed after the development run and both means (+0.019, +0.017). | L704-709, decision 43 ("the text discloses that the rule changed after the rerun and by how much"): **required**; place not fixed, keep in the main text. | That the three answers had quantiles out of order. |
| 4.1: **A few sequences decide.** The | 30 | keep | keep | The Results opening points here. | L247-250. | Nothing. |
| 4.1: **Small samples and rare events.** | 53 | shorten; 40 words | shorten; 35 words | A registered sentence. | L531-532 ("cannot rule out a rare-event deficit, and the paper says so"): **required**. | Wording only. |
| 4.1: **Neighboring sequences.** The primary analysis | 54 | shorten; 30 words | shorten; 20 words | 2.8 has the count and the analysis; keep that the exclusion rule can leave an aftershock in as a mainshock. | L603-610. | Nothing new. |
| 4.1: **The controls.** The rule of | 75 | move to S11; leave one sentence; 20 words | move to S11; nothing left | Keep that the rule of thumb is a weak control (zero in 96% of cells); the simulated shares go to S8. | L201-210. No duty on the paper by wording. | 63%, 37% and 8%. |
| 4.1: **Population.** The sequences are those | 259 | shorten (text 8); counts move to S11; 171 words | shorten; 100 words | The counts by region, depth, network and magnitude type move as one block; the scope of the claim stays. | L113-118 (scope of the claim), L595-602. The licensing table's "on moderate sequences" is a duty on the abstract and Results. | 36/35/18 by region, depth counts, 72 on the global network, 19 with mb; the doublet remark (also in 2.7). |
| 4.1: **Contamination.** In the retrospective arm, | 137 | shorten; 90 words | shorten; 70 words | A referee asked for more here, not less: shorten by wording only. | L611-615, decision 49 (no recall probe; the release contrast). | The comparison with the sizes at 23 and 33 sequences. |
| 4.1: **Late detection.** The on-time rule | 62 | shorten; 20 words | cut | Both statements are in 2.9; one sentence with a pointer. | L437-443: **required**, met in 2.9. | Nothing new. |
| 4.1: **What the pre-registration covers.** The | 64 | shorten; 55 words | shorten; 45 words | The honest limit of a retrospective registration. | None by wording. | Wording only. |
| 4.1: **Different sequences for different models.** | 27 | keep | keep | Short; the outcome paragraphs point here. | None. | Nothing. |
| 4.1: **One prompt, one answer.** The | 41 | keep | keep | Scope of the claim. | L83-84. | Nothing. |
| 4.1: **Counts in a circle.** The | 101 | shorten; 40 words | move to S11; nothing left | Keep the 10 km radius and the mixed magnitude types; drop the count of issue times. | None. | 448 of 472; the largest radius. |
| 4.1: **The clip.** Probabilities are clipped | 71 | shorten; 20 words | cut | Every number is in 2.7; a pointer is enough. | L58-68: **required**, met in 2.7. | Nothing new. |
| 4.1: **Two forecasts in one answer.** | 70 | shorten; rates move to S11; 25 words | move to S11; nothing left | The rates are development figures; Results reports the study's own. | L305-310. No duty on the paper by wording. | 17% and 85% (conservative keeps the sentence without them; deeper has it only in the supplement). |
| 4.1: **Wording.** Adding the probabilities to | 62 | shorten; 30 words | move to S11; nothing left | Keep the limits of the paraphrase check, which a referee raised. | L297-304. | 0.14 nats per cell for one model (to S11). |
| 4.1: **Review of the protocol.** No | 51 | keep | keep | A registered sentence. | Decision 41 ("not an independent outside review, and the paper says so"): **required**. | Nothing. |
| 4.1: **The catalog as it stood.** | 77 | shorten; 20 words | move to S11; nothing left | 2.4 states every gap; keep the one statement not there (analysts may have had information that never reached ComCat). | L29-42: **required**, met in 2.4. | Nothing new. |
| 4.1: **Selection by the future.** Three | 45 | keep | keep | A registered sentence. | Decision 19 ("the paper notes it as a limitation"): **required**. | Nothing. |
| 4.1: **Reproducibility of the models.** The | 64 | shorten; 40 words | shorten; 30 words | The withdrawal is also in 2.9. | L314-321. | Nothing new. |
| 4.1: **One host.** The prospective arm | 50 | shorten; 35 words | shorten; 25 words | Holds a placeholder for the count of missed forecasts. | L444, L498-502. | Wording only. |

Section 1 is outside the table asked for but inside the budget:

| Paragraph (first six words) | Words | Conservative | Deeper |
|---|---|---|---|
| 1: After a large earthquake, the question | 247 | shorten; 210 | shorten; 185 |
| 1: General-purpose large language models (LLMs) are | 140 | shorten; 125 | shorten; 110 |
| 1: A fair test of that kind | 17 | keep | keep |
| 1: The first is contamination. An LLM | 88 | shorten; 75 | shorten; 70 |
| 1: The second is hindsight in the | 44 | keep | keep |
| 1: The third is statistical. Aftershock productivity | 49 | keep | keep |
| 1: The fourth is the freedom of | 48 | keep | keep |
| 1: This study is built around those | 139 | shorten; 115 | shorten; 100 |
| 1: The primary hypothesis is that the | 269 | shorten; 170 | shorten; 140 |
| 1: These are probabilistic forecasts of aftershock | 33 | keep | keep |

Totals by section (paragraph text without headings):

| Section | Words now | Conservative | Freed | Deeper | Freed |
|---|---|---|---|---|---|
| 1 Introduction | 1074 | 886 | 188 | 796 | 278 |
| 2.1 | 477 | 286 | 191 | 235 | 242 |
| 2.2 | 378 | 304 | 74 | 255 | 123 |
| 2.3 | 217 | 202 | 15 | 170 | 47 |
| 2.4 | 403 | 280 | 123 | 230 | 173 |
| 2.5 | 919 | 565 | 354 | 371 | 548 |
| 2.6 | 389 | 252 | 137 | 175 | 214 |
| 2.7 | 636 | 512 | 124 | 400 | 236 |
| 2.8 | 1588 | 1045 | 543 | 795 | 793 |
| 2.9 | 761 | 470 | 291 | 360 | 401 |
| 2.10 | 548 | 163 | 385 | 110 | 438 |
| 2.11 | 139 | 139 | 0 | 139 | 0 |
| 4.1 | 1837 | 1092 | 745 | 696 | 1141 |
| **Total** | **9366** | **6196** | **3170** | **4732** | **4634** |

## 3. Shortened text, ready to paste

The eleven largest "shorten" items of the conservative plan, largest first (ten were asked
for; the eleventh was already written). Each keeps the manuscript's voice. No fact is changed
and no number is added: every number in each text was checked by script to occur in the
manuscript. Three ranges are new wordings of numbers already there and should be read once
more by the author: "70% to 99%" in the Controls text (the manuscript has 99% and 70% as two
cases), "above that level in every case simulated" in the bound's text (for 0.031, 0.030 and
0.062 at a nominal 0.025) and "71 of the 89 are in two regions" (in the manuscript as "71 of
the 89 in two regions").

**Text 1. 2.10: All of the following were registered** (548 words now, 163 after, 385 freed)

```text
All of the following were registered and are reported in one table whatever their result [TBD: Supplemental Table]; anything else in this paper is labeled exploratory. Supplemental Section S10 defines each row. The analyses vary the set of sequences, the dependence between sequences (Section 2.8), the cells, the handling of answers, the margin and level, and the score. Only analyses on the primary score at its registered clip carry a verdict; the others give an estimate and a bound. Strata by time since the mainshock (the official probability has a median of 8.4% in the first day and 0.3% after day 7), by mainshock depth and by region are estimates without a verdict, and no claim is made from any of them in the title, abstract or conclusions. Diagnostics of the count forecasts and the registered descriptive results (`claude-sonnet-4-6`, the retrospective `gpt-6.1-sol`, the M≥4 and M≥3 targets, behavioral probes of the models and the effect of hindsight in the catalog) are reported without a test.
```

**Text 2. 2.1: The protocol for the confirmatory stage** (350 words now, 176 after, 174 freed)

```text
The protocol for the confirmatory stage was frozen as a pre-registration at the commit tagged `prereg-v2` (commit `ba1eced2`, tagged at 15:55 UTC on 3 December 2026). The same day I registered the protocol, a manifest with the SHA-256 of the 33 frozen files and three OpenTimestamps proofs of that manifest on the Open Science Framework [@Newton_2026]. The frozen material is the protocol, the prompt templates, the package versions, the analysis code, the candidate sequences with their forecast items, the data manifest, and the baseline forecasts, which were computed before any outcome was unsealed. Before the freeze, no confirmatory forecast was scored. The protocol lists six prior exposures to confirmatory data, which Supplemental Section S1 gives in full. The code enforces the split: outcome counts of confirmatory sequences are written as nulls until the freeze tag exists and a second tag records the end of the prospective arm and 90 days have passed since then (Section 2.9). No confirmatory score or test was computed before that date. Changes after the freeze are listed in Supplemental Section S3.
```

**Text 3. 2.5: For the primary score an answer** (337 words now, 167 after, 170 freed)

```text
For the primary score an answer is invalid in a window when it gives no usable probability of an M≥5 earthquake there. An invalid answer is not dropped: it counts as a score difference of $\log 2$ (0.69 nats), and an invalid rate of 3% would alone use up the margin of Section 2.8. Two registered analyses bracket that penalty: the worst possible score in place of $\log 2$, and a stricter rule under which a defect anywhere in the answer makes it invalid, which was the registered rule until the development run with this prompt (Section 4.1). If the verdict differs between $\log 2$ and the worst possible score, I report the result as depending on how invalid answers are handled. Invalid rates are reported per model and arm, by time since the mainshock and by whether an M≥5 earthquake occurred in the cell. Supplemental Section S5 gives the full rule, the rules for the other targets and the handling of requests that delivered no answer.
```

**Text 4. 2.8: **The bound and its power.** The** (279 words now, 164 after, 115 freed)

```text
**The bound and its power.** The sequence effects are heavy-tailed: in development two of 39 sequences carried the primary model's mean. A percentile bootstrap bound then claims non-inferiority too often, so the registered bound is studentized (bootstrap-*t*) [@Efron_1994]. In simulations before the freeze with the true mean at $\delta$ (Supplemental Section S8), its size at a nominal 0.05 is 0.034 with effects like the primary model's and 0.083, above the nominal level, with effects like the constant control's; at a nominal 0.025 it is above that level in every case simulated. Its power is low: (A) is supported in 4% of simulated studies if the true mean is the development estimate (+0.017) and in 11% if it is 0. The protocol therefore states in advance that the primary test is expected to be inconclusive, that an inconclusive result is evidence in neither direction, and that the finding is then the estimate with its 90% interval, read against the scale given under "The margin" above.
```

**Text 5. 2.8: **The margin.** A margin has to** (272 words now, 161 after, 111 freed)

```text
**The margin.** The margin's meaning comes from the forecasts alone. If the official probability were the truth, a forecaster stating half of it in every cell would lose 0.006 nats per cell on the primary test's cells, one stating double 0.012, one stating a third 0.014, one stating a fifth 0.025, one stating a tenth 0.042, one stating three times it 0.052, and one stating a single constant probability in every cell, sequence and window at least 0.031. A margin of 0.02 therefore lets through a forecaster that is wrong by a factor of two everywhere and keeps out a forecaster that knows nothing about the sequence. It is not symmetric: it admits a threefold under-forecast and rejects a threefold over-forecast. And it is about two thirds of the official forecast's expected advantage over that constant. It was fixed before the freeze and after development results were known (Section 4.1; Table S1). Margins of 0.05 and 0.10 are registered sensitivity analyses.
```

**Text 6. 2.7: The count of aftershocks was the** (228 words now, 131 after, 97 freed)

```text
The count of aftershocks is a secondary target. An LLM gives nine quantiles of the count, not a distribution, so the scorer rebuilds a distribution from nine quantiles in the same way for every forecaster, the official forecast included (Supplemental Section S7); this is not a proper score of the reported quantiles alone. A review of the design before the freeze, by an LLM agent instructed to act as a hostile referee (Section 4.1), showed what it costs on moderate sequences: in 71% of the primary test's cells all nine M≥5 quantiles of the official forecast are zero, and the reconstruction then gives every forecaster the same distribution, whatever it believed. The count score is still reported, because counts carry information that the probability of at least one event discards [@Nandan_2019].
```

**Text 7. 2.6: 4. *ETAS refit.* A reimplementation of** (193 words now, 97 after, 96 freed)

```text
4. *ETAS refit.* A reimplementation of the Bayesian ETAS model in the USGS operational code [@Barall_2025; its public forecasts are evaluated in @van_der_Elst_2022], refitted at each issue on the as-of catalog and forecast with 10,000 simulated catalogs. Its completeness magnitude and b-value are those of the official product where that is an ETAS product; where it is an RJ product (463 of the primary set's 472 issue times) they are 4.95 and 1, so only events of M≥4.95 enter the fit. Supplemental Section S6 describes the reimplementation and its checks against the USGS code and the published products.
```

**Text 8. 4.1: **Population.** The sequences are those** (259 words now, 171 after, 88 freed)

```text
- **Population.** The sequences are those for which USGS published a forecast between November 2024 and the end of the study, less the ones used for development, and the largest recent sequences were all used for development. In the primary set as it stood at the freeze, no mainshock is M6.5 or larger and 61 of 89 are below M5.5; 71 of the 89 are in two regions; the official forecast is a Reasenberg–Jones product at 463 of 472 issue times and the generic one at the first issue of 76 sequences; and it expects only about 11 of the 89 sequences to have any M≥5 aftershock in the first month. The primary test therefore speaks to automatic forecasts for moderate mainshocks with mostly empty windows, not to the large sequences for which an aftershock forecast matters most, and results need not carry over to other regions, other catalogs or mainshocks without an operational forecast. Supplemental Section S11 gives the counts by region, depth, network and magnitude type; they use no outcome.
```

**Text 9. 2.5: Five models from two vendors were** (179 words now, 102 after, 77 freed)

```text
Five models from two vendors were run (Table 1). A sequence is *clean* for a model when its mainshock occurred at least three months after the end of the month of the cutoff that the model's vendor documents; I use each vendor's own term for that date (Table 1). The primary model, `gpt-5.1-2025-11-13`, is clean on almost the whole OAF archive, and `claude-opus-5-5` and `gpt-6.1-sol` are the models of the prospective arm. `claude-sonnet-4-6`, and `gpt-6.1-sol` on the retrospective sequences, are descriptive: their results are reported without a test. Reasoning settings were fixed on development items before the freeze by pilots (Table S1).
```

**Text 10. 2.8: **Controls.** Four registered analyses say what** (336 words now, 260 after, 76 freed)

```text
**Controls.** Four registered analyses say what a result on (A) can mean. The *generic-model check* runs the same non-inferiority test for the generic RJ forecast on the same cells; if generic RJ is also non-inferior, the result is reported as unable to separate the model from a generic default. I expect that clause to apply: simulated from development data, generic RJ is supported in 70% to 99% of studies of 89 sequences (Supplemental Section S8). Two *negative controls* are tested exactly as a model would be and are predicted not to be supported, which an inconclusive result also fulfills: the rule of thumb, and a constant probability of 0.041 in every cell (the share of scored development cells with an M≥5 earthquake). If either is supported, the test could not tell forecasters apart and no claim rests on (A). *The reference's own effect*: a non-inferiority result means something only if the reference is itself better than a forecaster that knows nothing, and on development data that is not shown: the constant control's mean $dS$ is +0.021 (90% interval −0.030 to +0.099). Whatever the result of (A), I therefore report whether the lower bound of that difference is above 0; if it is not, no claim rests on a supported (A). The *informative-sequence* estimand repeats the primary analysis on the 49 of the primary set's 89 sequences for which the generic RJ forecast gives at least a 10% chance of an M≥5 aftershock in the first month, a criterion that uses no outcome and neither of the two forecasts under comparison.
```

**Text 11. 2.5: The prompt states the mainshock, the** (246 words now, 170 after, 76 freed)

```text
The prompt states the mainshock, the forecast circle, the issue time and the windows, and lists the catalog of M≥3 events in the circle from 7 days before the mainshock to the information cutoff (Supplemental Section S4). It asks, for each window, for nine quantiles of the number of earthquakes of M≥5, M≥4 and M≥3, and for the probability of at least one earthquake of M≥3, M≥4, M≥5 and M≥6. The system prompt tells the model that its probabilities and quantiles will be scored with proper scoring rules, that it has no tools, and that nothing after the issue time is known. The model is told neither where the catalog is complete (Section 2.4) nor that probabilities are clipped before scoring (Section 2.7). The wording was fixed on development items; a paraphrase of it is run as a robustness check. Each item was sent three times, and a model's score in a cell is the mean of its three answers' scores, which counts the spread between answers against the model.
```


For the other "shorten" rows the table gives a target and what to keep; I did not write their
text.

## 4. Two plans and a recommendation

| | Conservative | Deeper | Recommended (deeper in Sections 1 and 2, conservative in 4.1) |
|---|---|---|---|
| Sections 1, 2 and 4.1 today | 9,366 | 9,366 | 9,366 |
| After the plan | 6,196 | 4,732 | 5,128 |
| Freed | 3,170 | 4,634 | 4,238 |
| Room for Sections 3 to 5 (freed + 601) | 3,771 | 5,235 | 4,839 |
| Discussion that fits with lean Results (2,400), Conclusions 200, placeholders 150, margin 300 | 721 | 2,185 | 1,789 |
| Discussion that fits with central Results (2,700) | 421 | 1,885 | 1,489 |

- **Conservative.** Moves eight blocks to the supplement and shortens with the texts of
  Section 3. Every limitation keeps at least one sentence in Section 4.1. It frees 3,170
  words, about 180 short of the 3,350 that Section 1 asks for at the least: the paper then fits
  only with lean Results (the per-model numbers of S1 to S5 in Table 2) and a discussion of
  about 721 words, below the 900 I take as the least. It is the smallest plan that fits at
  all, and it leaves no room for anything a referee asks to add.
- **Deeper.** The same moves, shorter remainders throughout Section 2, and Section 4.1 cut to
  the limitations the protocol requires and the ones a referee raised; six bullets leave the
  main text for S11 (What non-inferiority means, The controls, Counts in a circle, Two
  forecasts in one answer, Wording, The catalog as it stood) and two are cut as pointers (Late
  detection, The clip). I wrote no text for the deeper targets.
- **Recommendation.** Take the deeper plan in Sections 1 and 2, where everything removed is
  detail that the registered protocol and the supplement hold, and stop at the conservative
  plan in Section 4.1. The cost of a limitation that a referee finds only in the supplement is
  larger than the 300 or so words it saves, and three referees have already asked for more
  disclosure there, not less. Write the Results lean. If the paper is still over once the
  results are in, the next step is the journal's own: ask the Executive Editor for Production
  before submission.

## 5. Risks

**What a referee could read as hiding a limitation.**

1. *Section 4.1 bullets moved whole (deeper plan only):* Two forecasts in one answer (the
   stated probability lay outside the range of its own quantiles in 17% and 85% of development
   answers), The controls (the rule of thumb is a weak control), Wording, Counts in a circle.
   None is required by the protocol's wording, and each is a disclosure.
2. *The margin's history leaves Section 2.8.* It stays in Section 4.1 and Table S1, but the
   reader of the Methods no longer meets it where the margin is defined. Two details are then
   in the protocol only and need a sentence in S2: that 0.05 was anchored on the rule of
   thumb's deficit, and that the anchor was an artifact of the clip.
3. *The size at a nominal 0.025 and "the error rate hardly responds to the level".* The ranked
   referee list (item 4) treats this as the main statistical weakness. Text 4 keeps one clause;
   the three figures go to S8.
4. *The prior exposures leave Section 2.1 for S1.* The main text keeps the count of six and
   the pointer, not what they are.
5. *The dry run's on-time shares by slot leave Section 2.9.* Decision 48 says "the text states"
   them; I read "the text" as the protocol's own section 5, where they stand, and L437 to L439
   as the duty on the paper (say that few first-day cells remain, report the study's shares).
   If the stricter reading is taken, the six shares stay in Section 2.9 (about 45 words).
6. *The promise of "proper scoring rules" in the system prompt.* The caveat that it holds for
   the quantile score and not for the count score moves to S4; Section 2.7 still says that the
   count score is not a proper score of the reported quantiles.
7. *The pilot's halved output limit for the primary model* (16,000 tokens) leaves Section 2.5
   for Table S1, which has it. The matching clause for `claude-sonnet-4-6` is not in Table S1
   and must be added.
8. *Population counts by depth, network and magnitude type* move to S11; a referee (item 15)
   asked about mixed magnitude types and small circles.
9. *The ETAS refit:* "I found no paper that describes this model's fitting in full" moves to
   S6.
10. *The invalid-answer rule:* the rules for the other targets move to S5. The change of the
    primary rule after the development run stays in both places it is told now.

**Cross-references that a move or cut would break.** Each must be checked by hand after the
edit.

| Where the reference is | Points to | What happens |
|---|---|---|
| 2.9, "where the official probability is largest (Section 2.10)" | the 8.4% and 0.3% medians | kept in Text 1; breaks if that clause is cut |
| 2.4, "listed among the prior exposures (Section 2.1)" | the list in 2.1 | change to Supplemental Section S1 |
| Table S1 caption, "Section 2.1 lists what was seen of the confirmatory data" | the list in 2.1 | change to Supplemental Section S1 |
| S3, "the worst-case cost rule of Section 2.9" | the budget paragraph of 2.9 | change to S9 |
| S1, "The catalog check of Section 2.4", "(Section 2.2)" | 2.4, 2.2 | still hold |
| 2.5, "the margin of Section 2.8"; 2.7, "the margin of Section 2.8" | the margin | still hold |
| 2.5, "(Section 4.1)" for the changed invalid-answer rule | 4.1, The invalid-answer rule's history | holds only while that bullet stays in the main text |
| 2.7 and 2.11, "(Section 4.1)" for the reviews by LLM agents | 4.1, Review of the protocol | holds; the bullet is required |
| 2.2, "Section 4.1 describes it"; 1, "almost always an RJ product (Section 4.1)" | 4.1, Population | holds while 463 of 472 stays in the main text (Text 8 keeps it) |
| 2.8, "read against the scale given under 'The margin' above" | the scale in 2.8 | holds; the scale must not move |
| 4.1, references to Sections 2.4, 2.7, 2.8, 2.9, 2.10 | the Methods | hold; check each after the edit |
| Results opening (test A file, 3.1), "The result turns on those sequences (Section 4.1)" | 4.1, A few sequences decide | holds; keep the bullet |
| Results opening, "an invalid rate of 3% would alone use up the margin (Section 2.5)" | 2.5 | holds (Text 3 keeps it) |
| Case text, "not shown to beat one constant probability (Section 4.1)" | 4.1, The reference's own effect | holds |
| Case 6 text, "read against the scale of that section" (2.8); "The registered checks stand beside it (Section 2.8)" | 2.8 | holds |
| Table 2 caption, "the size of the bound is not controlled (Section 2.8)" | the sizes in Secondary analyses | holds while 0.14 to 0.17 stays in 2.8 |
| S3 frame (other-tests file, 2.1), "the study had power (Section 2.8)", "set by the clip (Section 2.7)" | 2.8, 2.7 | hold |
| Other-tests file, "each model is tested on its own sequences, Section 4.1" | 4.1, Different sequences for different models | holds |
| Other-tests file, section 0: the simulated sizes and the dry run's shares "already stand in Sections 2.8 and 2.9" | 2.8, 2.9 | after the moves some stand in S8 and S9; its placeholder list must be updated |
| S5 definition in 2.8, "the on-time strict items of Section 2.9" | 2.9 | holds |

**Citations and one acronym that leave the main text.** `ICH_2000` (the note on assay
sensitivity), `Fritsch_1980` (the reconstruction), and from Section 2.10 `Bracher_2021`,
`Bosse_2023`, `Zechar_2010`, `Savran_2022`, `Czado_2009` and `Rhoades_2011`. The journal lists
only works cited in the article and does not copyedit supplements, so each needs either one
clause in the main text or a reference list in the supplement. CSEP is defined in Section 2.10
and nowhere else.

**Other.** The supplement grows from about 1,600 to about 5,500 words. The journal's pages
give no limit for a Research Article's supplement. Sections S4 to S11 have to be written from
the removed text, not only pasted: the removed sentences lean on their neighbors.

## 6. What I did not check

- The two outcome-paragraph files were read in part: their conventions, the inventory, case 6
  of the primary test and the S3 entry in full; for the rest only the headings and the word
  count of each blockquote. Their open questions and placeholder lists were not read.
- The three referee reports and the two mock reviews themselves; only the ranked list.
- Sections 8 and 11 of the protocol were read once and not searched for duties on the paper
  beyond the phrases named in the task. Whether "stated" in section 1 of the protocol binds the
  paper or only the protocol is my reading, marked where used.
- The journal's pages; the limits are taken from the requirements check.
- Whether tables, table captions, the non-technical summary or the end statements count
  toward 10,000 words.
- `references.bib`, and whether a moved citation is cited elsewhere.
- The shortened texts were checked for numbers by script and read once against the paragraph
  they replace. They were not checked sentence by sentence against the protocol, and nothing
  was rendered.
- No text was written for the "shorten" rows outside Section 3, for the deeper plan's targets
  or for the new supplement sections; their word targets are estimates.
- The estimate for the Results rests on pre-written text with placeholders; real numbers,
  Table 2's layout and the outcome that occurs will move it by several hundred words.
- The length of the abstract and the non-technical summary, which are counted apart.
- Nothing under any runs, data or results folder was opened, and no test, build or
  repository command that writes was run.
