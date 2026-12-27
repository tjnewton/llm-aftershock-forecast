# Check of the short manuscript and of the recorded readings

Report only; no existing file was changed. "Short" is `docs/manuscript/manuscript-short.md`,
"supp" is `supplement-short.md`, "test-a" and "other-tests" are the two outcome-paragraph files,
"ADR" is `docs/adr/0019-readings-of-prereg-v2.md`, "L n" is a line of
`docs/preregistration-v2.md` (identical to the tag `prereg-v2`).

## Verdict

- **The shortening is sound.** Every number of the originals is in the short pair, every
  citation is too, and every citation key is in `references.bib`. The supplement carries most
  moved paragraphs word for word. No duty of the protocol is missing from the short main text;
  one is open to reading (A13). Six sentences changed meaning or mislead without their detail
  (A1 to A6); the rest is small.
- **The readings are followed almost everywhere.** One reading is contradicted by the text (B1),
  and one half-sentence of the protocol is not covered by any reading (B2). Settle both before
  the ADR is committed, since the push of that commit is its evidence of date.

## Part 1. The short pair

### A. Errors of substance

**A1. Short 609-611, "Two forecasts in one answer": "in development some did".**
Original 827-831 and L 305-309: 17% of the primary model's answers and 85% of two other models'.
"Some" understates 85%, and only the supplement corrects it.
Proposed: "... can disagree: in development they did, at some magnitude, in 17% of the primary
model's answers and in 85% of two other models' (Supplement Section S11)."

**A2. Short 421-422, power.** "(A) is supported in 4% of simulated studies if the true mean is
the development estimate (+0.017) and in 11% if it is 0" lost "with the primary model's
development effects" (original 550-552; L 233-246). Without it the figures read as the power of
the test, while Section 4.1 (533-535) gives 39% to 45% with other effects.
Proposed: "Its power is low: with the primary model's development effects, (A) is supported in
4% ..."

**A3. Short 209-210, the supplementary snapshot.** "Its items and baselines were hashed,
time-stamped and registered before any model saw them". Original 237-239: the items and
baselines were hashed and time-stamped, and *the hash* was registered on the Open Science
Framework before the model calls. The short text says that the items themselves were registered.
The place and the "before the model calls" are in neither short file (supp S1 covers only the
main registration).
Proposed: "Its items and baselines were hashed and time-stamped, and the hash was registered on
the Open Science Framework, before any model saw them [@Newton_2026_supplementary]."

**A4. Short 473-474, budget.** "Answers not made because a vendor's monthly reserve was spent".
Original 627-631 and L 500-502: a call was withheld when its *worst-case cost* did not fit what
was left, so answers could be missed with reserve unspent.
Proposed: "Answers not requested because their worst-case cost did not fit what was left of a
vendor's monthly reserve are listed as missed for budget (Supplement Section S9)."

**A5. Short 288-289, the prompt.** "lists the M≥3 events in the circle from 7 days before the
mainshock to the information cutoff" is not true for long catalogs: only the 800 most recent are
listed, with daily counts (original 341-343; L 27). The paragraph has no pointer to S4 either.
Proposed: "lists the M≥3 events (at most the 800 most recent; Supplement Section S4) in the
circle ..."

**A6. Short 336-337, the headline number.** "the probability $p$ a forecaster gives to that
event, the headline number of the official product" now says that the M≥5 probability is the
headline number. Original 425-426 and L 75: the probability of at least one aftershock is.
Proposed: delete the insertion and add after "lower is better": "The probability of at least one
aftershock is the official product's headline number."

**A7. Short 180-181, the definition of confirmatory data.** "Every other sequence is
*confirmatory*, even if its catalog had appeared in a prompt, as long as I had not seen its
outcomes" makes the class conditional and leaves a third, unnamed class. The rule (original
189-191; L 328) is in neither short file.
Proposed (shorter): "Every other sequence is *confirmatory*: exposure of outcomes, not of inputs,
makes a sequence development data."

**A8. Short 440-442, the median.** "the primary model's median (−0.013) favors it and its mean
(+0.017) does not" stands without the caveat that moved to supp 509-510. Alone it invites reading
the median as the typical and therefore better answer.
Proposed: "... The median discounts the rare sequences with a large aftershock, which matter for
hazard: in development it favored the primary model (−0.013) and the mean did not (+0.017)."

**A9. Short 345, the count score.** The main text no longer says that the count was the primary
target of an earlier draft (original 433-434; only supp 265 and Table S1). Section 4.1 (550) says
only that "the score" was settled after development results.
Proposed: "The count of aftershocks is a secondary target; it was the primary one in an earlier
draft of the protocol (Table S1)."

**A10. Short 571, population.** "71 of the 89 are in two regions" does not name them, and no
other place in the short main text does. 
Proposed: "71 of the 89 are in Alaska or the Marianas region".

**A11. Short 463, the dry run.** "none of the first versions" hides that there were three, and
that 13 of the 24 versions were on secondary sequences (original 613-615).
Proposed: "11 of 24 versions were on time, and none of the 3 first versions (shares by slot in
Supplement Section S9)".

**A12. In neither short file, minor.**
- Original 505-506: "a forecaster just inside the margin has kept about a third of that
  advantage" (the complement, two thirds given away, is kept).
- Original 257: USGS updates a forecast many times in the year after a mainshock, which is why a
  schedule is needed. Proposed at short 227: "USGS updates a forecast many times. From each
  sequence I took ..."
- Original 431: "the scorer reconstructs nothing; it does clip" (L 57). No loss of meaning.

**A13. Duties of the protocol.** I checked those the plan lists: L 134-137, 138-142, 182-185,
190-192, 211-212, 276-278, 351-352, 437-444, 451, 531-532, 535-537, 562-563, 609-610, 704-709,
719-722, 752, the gaps (L 29-42), the clip (L 58-68), and decisions 19, 41 to 43, 45, 46, 48, 49.
All are met in the short main text. One depends on a reading: decision 48 (L 1054-1056) says "The
text states ... the dry run's on-time share by slot". The short main text gives the total and the
first versions; the six shares are in supp S9. If "the text" is the paper's main text, about 30
words must return to Section 2.9. The wording of A11 at least says where they are.

### Small points in the short main text

- **Short 454-455:** "the hash of each record": no record has been introduced. Proposed: "the
  hash of the record that holds them was pushed to a public branch at once".
- **Short 470:** "an OpenTimestamps proof" is now its first mention. Proposed: "an OpenTimestamps
  proof (a public time stamp that is accurate to hours)", then end the sentence at "outside only".
- **Short 311:** add "(the mainshock not counted)"; otherwise the probability of zero in almost
  every cell (437, 565) is hard to understand.
- **Short 291-292:** the models were told that their "probabilities and quantiles" are scored
  properly. The caveat that this holds for a sensitivity score only (L 293-296) is in supp
  200-202. Section 2.7 (347-348) keeps half of it, which I consider enough.
- **Short 25, 45 and 8-47:** the comment still names `manuscript.md` and `supplement.md`; so does
  supp 10. Update them when the short pair takes over the names.
- **Short 490:** "[TBD: Supplemental Table]" against "Supplement Section" everywhere else.

### Short main text against the supplement

I found no contradiction in fact. All Section, S-section and Table references in the two short
files resolve, and each target holds what the reference promises. Repetition:

- **Supp 56-66** repeats the opening of S1 (16-18) and then summarizes the list just above it.
  Delete from "Before the freeze, no confirmatory forecast was scored" to "quoted where they are
  used", about 145 words. Keep the sentence on the frozen material and resume at "The code
  enforces the split". Put the one fact stated only there (the first set of counts was that of
  11 November) in item 5, where it already is.
- **Supp 295-307 (S8, Primary hypothesis)** is the main text's paragraph almost word for word and
  holds nothing on size or power. Delete it, or keep only its last sentence.
- **Supp S11:** seven bullets are identical to Section 4.1 (The reference's own effect, A few
  sequences decide, What the pre-registration covers, Different sequences, One prompt, Review of
  the protocol, Selection by the future). Replace them by one line: "The bullets not repeated here
  stand in full in Section 4.1." Reword 517: "Section 4.1 shortens some of these limitations; this
  is their full text."

### References that will break when the outcome paragraphs are pasted

The paragraphs were written against the long manuscript. In the short one the target has moved:

| File, line | Now says | Should say |
|---|---|---|
| other-tests 1079, 1230, 1243 | Section 2.10 (number test, probes) | Supplement Section S10 |
| other-tests 1078, 1623 | rebuilt as in Section 2.7 | Supplement Section S7 |
| other-tests 718 | 95% interval, Section 2.8 | Supplement Section S10 |
| other-tests 460 | a constant passes at 0.05, Section 2.8 | Section 4.1 |
| other-tests 634 | own reserve, Section 2.9 | Supplement Section S9 |
| other-tests 904, 921 | regions and depth, Section 4.1 | Supplement Section S11 |
| other-tests 1364, 1929 | dry-run shares, Section 2.9 | Supplement Section S9 |
| other-tests 36 | shares and sizes stand in 2.8 and 2.9 | 2.8, S8 and S9 |
| test-a 572 | reference must beat a forecaster that knows nothing, Section 2.8 | Section 4.1 |

Test-a 329 takes the caption text for rows S3 to S5 of Table 2 "from the files that cover them",
but other-tests has captions for Figures 4 to 6 only. That caption text does not exist yet.

### Where the main text can still lose words

Outside Section 4.1. Counted by script, a citation group as one word. The ten save about 280
words. The proposals above put roughly 60 back. I found no further large block that could go
without losing content; 600 more would mean moving content, not tightening it.

| No. | Place | Words | Saves | Replacement |
|---|---|---|---|---|
| 1 | Section 1, 157-164, "Non-inferiority is a weaker claim ... interval." | 112 to 39 | 73 | "Non-inferiority is a weaker claim than equivalence in skill, and the test is expected to be inconclusive at this sample size; Section 2.8 gives the controls that say what a result can mean, and what I will not claim." |
| 2 | Section 1, 143-150, "This study is built ... (Section 2.8)." | 119 to 67 | 52 | "This study answers them with a protocol, prompts, code and candidate list frozen before any confirmatory forecast was scored (Section 2.1); sequences that began at least three months after each model's documented cutoff, and a prospective arm with sealed, time-stamped forecasts (Section 2.9); the catalog as it stood, with six known gaps (Section 2.4); and one one-sided primary test over sequences, with a stated margin (Section 2.8)." |
| 3 | Section 2.7, 350-353, the count score's reason | 50 to 22 | 28 | "The count score is still reported, because a distribution of counts holds more than the probability of at least one event [@Nandan_2019]." (The California detail is in S7.) |
| 4 | Section 2.6, items 1 to 3 | 86 to 60 | 26 | "*Rule of thumb.* The number of later M≥5 events in the circle so far, extended with an Omori decay." / "*Generic RJ.* The RJ model with the USGS generic parameters for the tectonic regime [@Page_2016; @Garcia_2012], which uses nothing about the sequence but the mainshock." / "*RJ refit.* RJ parameters fitted to the sequence's M≥4.95 events; below 10 events, generic RJ." (All details are in S6.) |
| 5 | Section 1, 100-107, benchmarks | 88 to 64 | 24 | "Both are simple and hard to beat: on California catalogs no neural point process beat ETAS [@Stockman_2024], and a single neuron reproduced a well-known deep-learning result on aftershock locations [@DeVries_2018; @Mignan_2019]. Models trained for the task have since reported gains over ETAS [@Dascher_Cousineau_2023; @Zlydenko_2023], in preprints also [@Xiong_2026; @Tian_2026], and over the operational forecast [@Zhu_2026]; what they mean depends on how strong the ETAS benchmark was [@Zhuang_2026]." (Drops only that one preprint shares authors with the benchmark; keep that clause if it matters to you.) |
| 6 | Section 2.10, 491-493, "They vary the set ... and the score." | 23 to 0 | 23 | delete; S10 lists them |
| 7 | Section 2.5, 271-272, note under Table 1 | 16 to 0 | 16 | delete; Section 4.1 (625-627) says it |
| 8 | Section 2.11, 507-512, "Freezing ... LLM agents" | 71 to 55 | 16 | "Freezing the protocol, prompts and code and sealing the forecasts lets others repeat the scoring from the archived answers. It does not show that the code is correct or make the evaluation independent of the tool that built it: LLM agents also made the reviews of the protocol and of this paper's draft (Section 4.1)." |
| 9 | Section 2.7, 339-341, "It is one of the proper scores ..." | 35 to 23 | 12 | "It is a proper score recommended for binary earthquake forecasts with small probabilities [@Serafini_2022], and comparing mean scores is principled in general [@Brehmer_2023]." |
| 10 | Section 2.8, 380-382, the level | 37 to 25 | 12 | "That level is looser than the usual one-sided 0.025, because power is low; the bound at 0.025 is reported beside it and changes no verdict." (If supp 295-307 is deleted, keep "matches the 90% interval of equivalence testing" somewhere.) |

## Part 2. The readings

### B. Errors of substance

**B1. Reading 3 (ADR 31-34) and case 4 of test-a disagree.** ADR: "Where no claim may rest on A,
only the Results and Table 2 say it [that the model is measurably worse]." In case 4 no claim
rests on A (L 128: "No claim rests on 'supported'"), yet the abstract (test-a 587-588) and the
conclusions (596-597) add "and measurably worse than it". Test-a 202-208 defends this: cases 1, 2
*and 4* carry the words, cases 3 and 5 do not, because L 125 says "No claim" and L 128 withholds
only what rests on "supported". The ADR's next sentence, on the summary, fits test-a and not the
ADR's own rule. The ADR says that readings 3 to 15 were accepted "as the drafts had them", so its
wording is probably the error; the author should confirm.
Proposed ADR text: "Where a control is supported, so that the protocol says 'No claim' (L 125),
only the Results and Table 2 say it. Where only the last row of the table applies (L 128), the
abstract and the conclusions say it too. The one-sentence summary leaves it out in both
situations." If the ADR's wording is what was meant, delete the two clauses in case 4 and change
test-a 202-208.

**B2. Reading 1 covers half of the sentence at L 211-212.** The full sentence: "If either control
is supported, the paper says that the test could not tell forecasters apart, and no claim rests on
A (the table above)." The ADR (24-25) quotes and settles only the second half. Under an
inconclusive or inferior A with a supported control, does the paper still say that the test could
not tell forecasters apart? Cases 6 and 7 (test-a 701-703, 774-778) do not say it; Section 2.8 of
the short main text (407-408) says it for any A. A reader can hold the two against each other.
Proposed ADR text: "The whole sentence, including 'the test could not tell forecasters apart', is
read as restating the table's row for a supported A." Then change short 407-408 (and supp 320-321)
to: "If either is supported, a supported (A) could not tell forecasters apart, and no claim rests
on it." The alternative that claims less is to add to cases 6 and 7, inside the supported-control
alternative: "so on these cells the test does not reliably tell forecasters apart".

**B3. Other-tests 1749-1750, "so this stays open".** It contradicts 1711 ("All are settled") and
reading 5. Proposed: "... favors reading 2. Settled as reading 1 (docs/adr/0019)."

### C. Text left from rejected readings

- **Test-a 358-360:** "under reading (a) it can be dropped in cases 1, 2, 3, 6 and 7" lets the
  author drop the sentence that reading 7 requires in every case. Proposed: "Sentence 2 (in cases
  4 and 5 the first sentence) reports the reference's own effect in the abstract, in every case
  (docs/adr/0019, reading 7)." It should also stop saying that sentence 2 reports the controls:
  in cases 3, 6 and 7 it does not.
- **Other-tests 519-521 and 1772-1774:** the offer to delete the pattern sentence "under the
  strictest reading". Reading 14 is settled. Delete the offer.
- **Other-tests 1733-1734:** the clause "its bound is {below | not below} the margin" is a
  sentence for the rejected reading of question 2 (against reading 10). Delete it.
- **Other-tests 79 and 654:** "whether it carries a label ... is Open question 2". Proposed: "no
  label (docs/adr/0019, reading 10)".
- **Other-tests 147, 219, 273, 388, 429, 1346:** "Open question n" and "under the stricter
  reading" for settled points. Replace by "docs/adr/0019, reading n". Harmless in the paper, since
  all of it is in notes.

### D. Cases 6 and 7: the alternatives

I read every combination of the braces. All are grammatical and none contradicts its label, with
these remarks:

- **Case 6, 688-694:** three choices are tied to the label but offered as free. With
  "inconclusive, worse than the official forecast" the interval never includes zero and the
  estimate is not below zero; with plain "inconclusive" the interval always includes zero.
  Proposed note at 713: "'does not include' goes with the 'worse' label and with no other; 'below
  zero' cannot occur with it."
- **Case 6, 694:** the "say 'at'" rule of the note (714-715) covers the estimate only; extend it
  to [upper_A].
- **Cases 6 and 7, the constant:** "the constant probability was supported" with "above 0" occurs
  only under C2's label "supported, worse inside the margin". It reads correctly.
- **Case 7, 776-778:** "the sentence above" no longer points at the claim, which ends the previous
  paragraph; and "withholds a claim for a supported control" reads as a claim about the control.
  Proposed: "The protocol's table licenses the claim of the previous paragraph whatever the
  controls do, and withholds a claim because of a supported control only when (A) is itself
  supported; ..."
- **Case 7, 804 and 814:** the plural reads as restrictive. Proposed: "{A negative control | Both
  negative controls}, predicted to fail the same test, passed it."
- **Case 6, abstract:** a supported control is not mentioned, while test-a 196-197 says it is
  reported "in the abstract too" for both rows. Reading 1 is about an inferior result only.
  Proposed at 197: "beside the claim, in the abstract too (case 7); in case 6, which makes no
  claim, in the Results only".
- **Summary (test-a 932, 936-937):** the note on two supported controls names cases 3 and 5 and
  forgets case 7. The case 7 sentence with a supported control has 27 words, not 25 (still under
  30); the other nine counts are right.

### E. The fifteen readings, one by one

| Reading | References to the protocol | Followed in the two files |
|---|---|---|
| 1 | correct (L 125, 127, 211-212) | yes in case 7; see B2 |
| 2 | correct (L 138-142) | yes, in every entry for S3, S4, S5 |
| 3 | none given (L 102-103, 125, 128) | contradicted in case 4, B1 |
| 4 | correct (L 126) | yes |
| 5 | correct (L 609-610, 719-720, 623) | yes, except the note in B3 |
| 6 | none needed | yes (test-a 5.2, 5.3; other-tests 2.4, 2.5) |
| 7 | none given (L 134-136) | yes in all seven abstracts; see C on 358-360 |
| 8 | none given (L 190-192) | yes, cases 3 to 5 |
| 9 | correct (L 124) | yes, case 2 and its summary sentence |
| 10 | none given (L 216-227) | yes in the text; leftovers in C |
| 11 | none given (L 97, 661) | yes; `confirmatory.py` 550 and 781-797 do the same |
| 12 | none given (L 428-430 defines it for matched items only) | yes |
| 13 | none given (L 437-439) | yes; [on-time share, strict] (1365) does not say over which sequences |
| 14 | none given (L 109-112, 138-142) | yes for B, S1, S2; see below |
| 15 | none given (L 717-720) | yes |

- **Reading 14 is narrower than the text.** Side-of-zero sentences also stand in other-tests 3.5
  (generic RJ on B's and S1's cells, 697, without the caveat on the bound's size), 2.2 (the ETAS
  interval, 254-260) and 3.9 (the release contrast, 949-959). Proposed: name them in the ADR ("for
  B, S1, S2 and the other registered intervals without a verdict"), and add the caveat at 697.
- **References.** Adding the lines in the second column to the ADR would let a reader check the
  readings that now cite nothing.

### F. The manuscript against the readings

- **Short 51-68 (the abstract's placeholder)** predates the readings. It does not say that a
  supported control is named beside an inferior result (1), that S3 to S5 stay out (2), that the
  dependence sentences enter the abstract (6), or that the reference's own effect is in it in
  every case (7); it names that last only for a supported A. Add one line: "How the open points
  are read: docs/adr/0019."
- **Short 412-414:** "The *informative-sequence* estimand repeats the primary analysis" suggests a
  verdict, and 493 ("Only analyses on the primary score at its registered clip carry a verdict")
  does not exclude one. Reading 10 gives none. Proposed: "... gives the primary estimate and its
  bound, without a label, on the 49 of the 89 sequences ..."
- **Short 437-438 (S5):** "against the baselines" leaves open what reading 11 fixes. Proposed:
  "the same three contrasts for the prospective models on the on-time strict items of the primary
  sequences".

## Not checked

- Whether the numbers are right against data or results: nothing under `runs/`, `data/` or
  `results/` was opened. Numbers were compared between the texts and, where quoted here, with the
  protocol.
- What the author actually said about readings 1 to 15; only the ADR's own account was available.
- Column names and "supplied by" entries in the placeholder tables, except the few code lines
  named above.
- Whether the cited papers support the sentences; only that the keys exist.
- The journal's rules, the rendering, and whether tables count toward its limit.
- The earlier reviews in `docs/reviews/` other than `length-plan.md`.

## What was applied afterwards

Line numbers above are those of the files as checked. Applied: A1 to A6, A7 to A11 and A13 (the six
dry-run shares are back in Section 2.9), the schedule's reason in A12, the small points except
"probabilities and quantiles", the file names in the comments and "Supplemental Table"; the three
repetitions in the supplement; the broken references; cuts 3 (in part), 6 and 9; B1 to B3, C, D, and
the points of E and F. Not applied: the kept-advantage sentence and "reconstructs nothing" of A12,
and cuts 1, 2, 4, 5, 7, 8 and 10. The caption text for rows S3 to S5 of Table 2 was written afterwards. These
edits have not been read by anyone else.
