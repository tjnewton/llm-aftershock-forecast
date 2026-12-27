# Check of the outcome paragraphs for test A against the frozen protocol

Draft checked: `docs/manuscript/outcome-paragraphs-test-a.md` ("D <line>").
Authority: `docs/preregistration-v2.md` ("L <line>"). Context: `docs/manuscript/manuscript.md`
("M <line>"). Independent, adversarial read; the outcome space was rebuilt from protocol
section 2 before the draft's table was opened.

Nothing was corrected in place: no protocol line number is wrong and no attributed quotation
differs from the protocol's words. Everything below is for the author.

## Summary

| Check | Result |
|---|---|
| Quotations attributed to the protocol | 31 distinct passages (37 occurrences) plus the two label strings: all verbatim at the cited lines. 0 mismatches of wording; 4 notes (1.1 to 1.4) |
| Protocol line citations | all resolve to the cited content; 0 wrong |
| Numbers outside placeholders | about 45 distinct values. Every protocol constant matches its cited line. Flagged: 3 groups that are not protocol constants (2.1 to 2.3) and 1 misattribution (2.4). No observed or simulated result appears |
| Outcome space | the seven cases and the 375-combination count agree with my rebuild (24, 12, 54, 18, 42, 150, 75). No combination unmapped or mapped to the wrong case. 2 merging notes (3.1, 3.2) |
| Claims | 4 sentences say more than permitted or risk it (4.1 to 4.4); 4 say less than required (4.5 to 4.8); 4 wording defects (4.9 to 4.12) |
| "Not covered" and "Open questions" | 3 of 7 "not covered" items are partly settled by L 149 or L 144 to L 148; open questions 1 and 3 are closer to settled than the draft says; 4 ambiguities missed (5.x) |
| Internal consistency | every placeholder in the text is in the table and the reverse. 1 naming hazard, 2 disagreements with the manuscript (6.x) |

## 1. Quotations

All quoted passages were compared with the protocol after normalizing whitespace and
markdown emphasis. Notes, none a change of words:

1.1 D 146: "expected sizes" is verbatim from L 351, but the draft applies it to "89, 1,415 and
472". The protocol says "The counts quoted (89, 23, 7) are expected sizes" (L 351). 1,415 is
"test A's 1,415 cells" (L 160) and 472 appears only in the prior-exposure list (L 837). See
2.4. Proposed: "The count 89 is an 'expected size' (L 351); 1,415 cells (L 160) and 472 issue
times (L 837) are counts on the frozen forecast tables."

1.2 D 554 to D 556 and D 611 to D 613 (L 128): the protocol's inner double quotes around
"supported" are written as single quotes inside the draft's quotation. Nested-quotation
convention; words intact. Left as is.

1.3 D 146 (L 351 to L 352): the quotation starts with a lowercase "a" where the protocol has
"A sequence". Left as is.

1.4 D 129 and D 130 (table 2.3): "The primary result depends on the independence of
neighboring sequences" and "The result depends on how invalid answers are handled" stand in
quotation marks beside protocol lines but are paraphrases of L 609 to L 610 ("the paper
reports the primary result as depending on the independence of neighboring sequences") and
L 719 to L 720 ("the paper reports the result as depending on how invalid answers are
handled"). They read as the paper's sentences, not as quotations, so I did not change them.
Proposed: drop the quotation marks in that column, or quote the protocol's clause.

The manuscript quotation at D 207 to D 208 ("says so on either side of the margin") is
verbatim at M 484 (Section 2.8).

## 2. Numbers

Checked by listing every numeric token outside square brackets, code spans, line citations
and section references. Protocol constants (0.02, 0.05, 0.025, 0.10, 90%, 10,000, 89, 1,415,
472, 61, 76, M5.0 to 6.4, M6.5, 3, [0.001, 0.999], log 2 and 0.69, 3%, 21, 10, 0.041, the
seven scale values, S + 90, 100 km, 30 days) all match the cited lines.

2.1 D 82, D 99 to D 100: 375 and the seven case counts (24, 12, 54, 18, 42, 150, 75) are
combinatorics derived by the draft, not protocol constants. They are correct (recounted).
They contradict D 22 to D 24 ("Every number below is a constant of the frozen protocol and
is listed in Section 1"). Proposed for D 23: "Every number below is a constant of the frozen
protocol, listed in Section 1 with its line, or a count of label combinations or of words
made in this file."

2.2 D 893 and the "Words" column D 900 to D 909: the cap of 35 and the ten word counts are
not protocol constants. The counts are right (recounted). The cap disagrees with the
manuscript: see 6.2.

2.3 D 279: "the three entries logged under prereg v2" is a count from `docs/deviations.md`,
not the protocol, and was not checked here. It is in a note, not in paper text.

2.4 D 40, D 145 to D 146, D 247, D 985: 472 issue times. L 837 gives "Reasenberg-Jones at 463
of 472" in a list of counts on the candidate snapshot's tables; it does not say in so many
words that 472 is test A's number of issue times (1,415 / 472 is close to three windows per
issue, so it very likely is). D 247 writes "registered with an expected 89 sequences, 472
issue times and 1,415 cells": only 89 is called an expected size (L 351). Proposed for D 247:
"The primary set was registered with an expected 89 sequences; on the frozen forecast tables
they have 472 issue times and 1,415 cells, a cell being ...".

No number in the draft is a development, dry-run or simulated result (no +0.017, no shares of
simulated studies, no development intervals).

## 3. The outcome space

My rebuild from L 100 to L 108, L 113 to L 142, L 186 to L 212: A has five labels; the
superiority test exists only under a supported A and cannot pass under "supported, worse
inside the margin"; generic RJ is non-inferior or not; each control is supported (either
supported label) or not; the reference's own effect is fixed by C2's label (lower bound not
above 0 exactly when C2 is "supported" or "inconclusive"). With A supported the rows combine
as: row 1 or 2 only when neither control is supported and C2's lower bound is above 0; row 3
when a control is supported; row 6 when C2's lower bound is not above 0; rows 3 and 6
together when both hold. That is the draft's cases 1 to 5, and its cases 6 and 7 are the
protocol's rows 4 and 5. The mapping in D 89 to D 97, the derivation at D 73 to D 76 and the
picking procedure at D 923 to D 931 agree with it. No combination is unmapped or mapped to
the wrong case.

3.1 D 64 cites L 623 to L 626 for the five labels of A. Those lines list four ("supported,
supported and worse inside the margin, inferior ... or inconclusive"), and decision 25
(L 980 to L 981) lists three. Only L 100 to L 106 give all five. The draft should say so,
since step 1 of D 923 relies on `status` carrying "inconclusive, worse than the official
forecast". (Outside the protocol: `src/laf/confirmatory.py` does emit all five strings, and
the generic-model row carries only noninferior / inferior / inconclusive, as D 66 says.)

3.2 Merging the two supported labels inside cases 3 and 5 hides a difference in what may be
said: see 4.1.

## 4. Claims

### More than the protocol permits, or at risk of it

4.1 D 505 to D 506 (case 3 abstract) and D 617 to D 618 (case 5 abstract), label "supported,
worse inside the margin": the abstract states that the model was "measurably worse than the
official forecast" in the sentence that ends "I make no claim from it". Row 3 says "The test
did not tell forecasters apart. No claim." (L 125) and L 211 to L 212 say "no claim rests on
A". A direction read from A's lower bound is a claim resting on A. Open question 2 chose its
"stricter" reading without noticing that in cases 3 and 5 the stricter reading is the
opposite one. Proposed: in cases 3 and 5 drop the conditional clause from the abstract (and
keep it out of the conclusions, where it already is absent); the Results and Table 2 carry
the label in full. Case 4 (D 560 to D 561) is different: L 128 withholds only claims resting
on "supported", so the clause can stay there, but the author should decide it knowingly.

4.2 D 660: in the inconclusive case the first scale alternative reads "below zero: on
average the model scored better than the official forecast". Row 4 allows "Nothing in
either direction" (L 126) and L 148 says the paper "does not present an inconclusive A as
support". Proposed: "below zero" and stop, or "below zero (the interval reaches above the
margin, so this is not evidence that the model is better)".

4.3 D 380 to D 381 (case 1 abstract, sentence 2): "the generic model and two negative
controls did not pass that test" directly after "gpt-5.1 was non-inferior" invites the
reading that the model has skill the generic model lacks. L 116 to L 118: "supported" means
the model matches the operational forecast on moderate sequences, "not that it has skill
specific to a sequence". The Results (D 369 to D 371) and conclusions (D 388 to D 389) carry
that denial; the abstract does not. Proposed: end sentence 2 with "; this does not show
skill specific to a sequence", or leave the generic model out of sentence 2.

4.4 D 905 (plain-language, case 4): "The model's chances were close to the official ones".
"Close to" drops the margin and is the kind of simplification the protocol's wording avoids
("within the margin", L 128). The sentence also does not say that no conclusion is drawn
(L 128: "No claim rests on "supported"; the paper says so in the same sentence"). Proposed
(30 words): "The model's chances were within the small margin set in advance of the official
ones, but the official forecast was not shown to beat a single fixed guess, so I draw no
conclusion."

Also D 452 (case 2 conclusions): "The language model forecast as well as a calibrated generic
model" turns the protocol's noun phrase ("a forecaster as good as a calibrated generic
model", L 124) into a statement of equal performance that test A does not test (model
against generic RJ is S4, L 96; the draft itself says so for case 7 at D 799 to D 800).
Licensed by L 124, but the protocol's own phrase is safer. Under the label "supported, worse
inside the margin" the phrase sits beside "measurably worse than the official forecast"
while the generic model may not be measurably worse: see 5.4.

### Less than the protocol requires

4.5 D 903 (plain-language, case 2, "supported, worse inside the margin"): the sentence drops
the clause that the plain case 2 sentence carries ("so I claim no insight into individual
aftershock sequences"). L 124 requires that clause wherever the first is carried. Proposed
(30 words): "The model's chances were measurably worse than the official ones but passed the
test; a standard formula that ignores what follows the first earthquake passed too, so I
claim no insight into individual sequences."

4.6 D 490 to D 493 (case 3 Results) and D 607 to D 608 (case 5 Results): when generic RJ is
non-inferior the protocol requires that "A is reported as unable to separate the model from
the generic default" (L 190 to L 192), with no condition on the controls. Case 4 has the
conditional clause (D 551 to D 552); cases 3 and 5 do not. Proposed: add after "[label_G]"
in both: "{*only if "non-inferior":* , so the test also could not separate the model from
the generic default}".

4.7 D 627 to D 630 (case 5 conclusions): "within the margin" and "not shown to beat one
constant probability" share a sentence, but the statement that no conclusion is drawn is in
the next one. L 128: "No claim rests on "supported"; the paper says so in the same
sentence." Case 4's conclusions (D 569 to D 571) do it in one sentence. Proposed: "... and on
the same cells the official forecast was not shown to beat one constant probability, so I
draw no conclusion from it about how the model compares with the official forecast."

4.8 D 904 to D 906 (plain-language, cases 3 to 5): no variant for "supported, worse inside the
margin", although D 198 to D 199 and D 341 to D 342 say every statement of the supported
result under that label carries "measurably worse". Either add variants (case 4 only, given
4.1) or state in the notes at D 911 that cases 3 to 5 have none and why.

### Wording defects that change the meaning

4.9 D 437 to D 442 (case 2 abstract) and D 449 to D 451 (case 2 conclusions), label
"supported, worse inside the margin": with the conditional clause inserted the text reads
"... and measurably worse than it, and so was the generic model", which says that the
generic model was measurably worse too. Same defect at D 903. Proposed order: "... was
within a margin of 0.02 nats per cell of the official forecast, and so was the generic
model, which uses nothing about a sequence but its mainshock{*only for ...:* ; `gpt-5.1`
was also measurably worse than the official forecast inside that margin}: a forecaster as
good as ...".

4.10 D 388 to D 389 (case 1 conclusions), same label: "measurably worse inside it. This says
that the model matched the operational forecast" puts "matched" directly after "measurably
worse". Proposed under that label: "This says that the model stayed within the margin of the
operational forecast on such sequences while scoring measurably worse, not that it has skill
specific to a sequence."

4.11 D 907 and D 916 (plain-language, case 6): "could not show whether the model's chances
were close enough to the official ones or clearly worse". Under the label "inconclusive,
worse than the official forecast" the data did show the model measurably worse, and a lay
reader takes "clearly worse" to mean that. Proposed (28 words): "The main test was
inconclusive: with [N_seq] moderate earthquakes, the data could not show whether the
model's chances were within the small margin of the official ones or worse by more than
it."

4.12 D 294 to D 297 (Table 2 caption): "with "worse" added when the lower bound is above 0"
is also true of "inferior", which takes no such word. Proposed: "with "worse" added to
*supported* or *inconclusive* when the lower bound is above 0".

Minor, for the author's eye: "asked once" (D 385, D 448, D 784) beside k = 3 answers per item
(L 311; the unit is "a single chatbot answer", L 83, and a cell's dS is the mean over k
samples, L 83 to L 84); "an M≥5 aftershock" in the conclusions, where L 601 to L 602 say that
for 61 mainshocks the event is "a doublet or foreshock probability more than an aftershock
one"; "the official forecast beat a constant probability" (D 381, D 444, D 508) where the
registered wording is "shown to beat".

## 5. "Not covered" and "Open questions"

### Not covered (D 145 to D 174)

- Item 1 (minimum number of sequences): really not covered. See 1.1 for the quotation.
- Item 2 (invalid answers): really no threshold. But "valid answers only" and "invalid by the
  whole answer" are listed sensitivity analyses (L 571 to L 572), so their consequence is
  settled: "No secondary target, secondary set or sensitivity analysis overturns a primary
  result" (L 149). Only the sentence is missing. Say so.
- Item 3 (release contrast): the same. It is in the sensitivity list (L 611 to L 615), so
  L 149 settles "what happens to the claim on A": nothing. No sentence is fixed.
- Item 4: the draft already cites L 181 and L 537; L 149 belongs beside them.
- Item 5 (beside the mean): really not covered; these are not in the sensitivity list
  (L 554 to L 561).
- Item 6 (generic RJ non-inferior, A not supported): partly covered. This is the joint
  outcome the protocol calls most likely and it says what the paper then reports: "A
  inconclusive, the control not supported, generic RJ non-inferior. The paper then reports
  the estimate with its interval, the contrast S3 (...) and the descriptive results. It does
  not present an inconclusive A as support" (L 144 to L 148). Case 6 uses this (D 678 to
  D 681, D 690 to D 692); item 6 should cite it and narrow itself to "no sentence about the
  pair".
- Item 7 (no bound): not in the protocol for A (L 657 to L 658 covers only a part of B). The
  statement about what the code returns was not checked.

### Open questions (D 180 to D 234)

- Question 1 (a supported control under an inconclusive or inferior A): less open than
  stated. L 211 to L 212 end with "(the table above)", so they restate row 3, whose A is
  "supported"; rows 4 and 5 say "any" for the controls (L 126, L 127), and L 119 makes the
  table the statement of "what each outcome licenses". The table reading is (a). The draft's
  choice of (b) is also not clearly the cautious one for case 7: it removes from the abstract
  and conclusions an unfavorable finding that row 5 licenses whatever the controls did
  (D 777 to D 780, D 790 to D 792, D 909). Recommendation: reading (a) for the claim, with
  the supported control reported beside it in the same place.
- Question 2: really open. Decision 40 supports reading (b): "a supported row whose lower
  bound is above 0 is labelled as worse inside the margin" (L 1022 to L 1023). But see 4.1:
  (b) is not the stricter reading in cases 3 and 5.
- Question 3: settled by the row itself, "inconclusive (either label)" (L 126), as reading
  (a). Not a real ambiguity in the protocol; the tension is with the label's name only.
- Question 4: really open. One more line bears on it: L 109 to L 112 use "verdict" and
  "label" for the same thing ("B, S1 and S2 get no verdict ... so a label would claim more"),
  which favors reading (b); L 623 favors (a).
- Question 5: really open; decision 45 (L 1043 to L 1045) gives no place either.

### Ambiguities the draft missed

5.1 Whether "measurably worse" may be stated outside the Results when no claim rests on A
(cases 3 and 5): see 4.1.

5.2 Whether the generic-model clause is owed in cases 3 to 5. L 190 to L 192 put no condition
on the controls, and L 124 says the abstract carries the clause "whenever it carries the
first" (within the margin of the official forecast). The abstracts of cases 3 to 5 say
"within" or "inside" the margin (D 504, D 558, D 615) and never mention the generic model.
Defensible because no claim is made, but it is a choice and should be listed.

5.3 The protocol's lists of labels disagree (L 100 to L 106 five; L 623 to L 626 four;
L 980 to L 981 three): see 3.1.

5.4 Row 2 under the label "supported, worse inside the margin": "a forecaster as good as a
calibrated generic model" (L 124) beside "measurably worse than the official forecast"
(L 102 to L 103), when the generic model's own row may not be measurably worse. The protocol
does not say whether the phrase still holds; the generic-model row carries no "worse" label
in the output, so the draft cannot tell the two situations apart.

## 6. Internal consistency

Every placeholder used in Sections 3 to 6 is in Section 8, and every entry of Section 8 is
used. The four names at D 816 to D 818 that are not in the table belong to the other file
and are introduced as such. The free-text placeholders "[what changed, and its expected
effect]" (D 245) and "[Rows S3 to S5 ...]" (D 306 to D 308) are not in the table, which is
reasonable. The same name stands for the same quantity throughout; `[upper_A]` is rightly
reused for the superiority test.

6.1 `[delta_A]` names the estimate (mean dS), while "delta" and $\delta$ name the margin in
the protocol and in this file. The companion file calls the same quantity `[mean_A]`
(D 815 to D 816). Proposed: rename to `[mean_A]` here too (and `[delta_G]`, `[delta_C1]`,
`[delta_C2]`, `[delta_A_worst]` likewise).

6.2 D 892 to D 894 against the manuscript: the summary's placeholder allows "the finding, at
most 30 words" (M 81 to M 83), the draft allows 35, and five of the ten sentences are over
30 (D 902 to D 906: 32, 31, 33, 32, 33). The draft also names "a small amount set in advance"
as the summary's own term; the summary says "a small margin set in advance" (M 75 to M 76).
The proposals in 4.4, 4.5 and 4.11 are within 30 words and use "margin".

6.3 Section 8 is headed "Registered outputs, as section 6 of the protocol names them"
(D 940). The protocol names `noninferior`, `status`, `official_beats_constant`, the `control`
rows and the rows `one-sided 0.025` and `cluster-block bootstrap`; the other column names
(`generic_rj_status`, `naive_status`, `constant_status`, `p_sup`, `superior`, `clusters`,
`mean_without` and so on) come from the code. A spot check of `src/laf/confirmatory.py`
found them, but they are not the protocol's.

## Not checked

- The manuscript sections the draft points to (2.1, 2.5, 2.8, 4.1) beyond the three
  passages quoted above; whether the pasted text fits the manuscript's word limits.
- `docs/deviations.md` (the "three entries" of D 279) and
  `outcome-paragraphs-other-tests.md` (the claim at D 811 to D 818 that the two files agree).
- Statements about the code's behavior (D 172 to D 174, D 218 to D 222, D 968, the "Supplied
  by" columns of Section 8) beyond a grep for the column and label names.
- No runs, data or results were opened; no tests or commands of the project were run.

## What was applied afterwards

Line numbers above are those of the draft as checked. Applied to the draft: 1.1, 1.4, 2.1, 2.4,
4.1 to 4.12 (some with shorter wording), 6.2, and the notes of section 5 on "not covered" items
2, 3 and 6, on open questions 1 to 3, and 5.2 and 5.4 (added as open questions 6 and 7). Left
for the author: every open question itself; the text still follows reading (b) of question 1,
with (a) recommended. Not applied: 3.1, 6.1 and 6.3 (names and references, no effect on the
paper's text), and the minor notes on "asked once" and "aftershock" at the end of section 4.
