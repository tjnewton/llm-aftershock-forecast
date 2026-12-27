# Second check of the outcome paragraphs, after the edits

Files, cited by their current lines: `docs/manuscript/outcome-paragraphs-test-a.md` ("A <line>") and
`docs/manuscript/outcome-paragraphs-other-tests.md` ("O <line>"). Authority:
`docs/preregistration-v2.md` ("L <line>"). Manuscript: `docs/manuscript/manuscript.md` ("M <line>").
Method: diff against the copies from before the edits, every combination of alternatives in the
changed paragraphs read out, and a script for placeholders, word counts and quotations.
Nothing was edited.

Severity: **E** error of substance, **W** wording to tighten, **N** note.

## Summary

| Question | Result |
|---|---|
| 1. Changed passages | 5 errors (E1 to E5), 9 wordings (W1 to W9). The rest is true to the protocol and reads correctly with and without its clauses |
| 2. Listed as applied | Test A: 4.11 is not achieved, 2.4 is partial. Other tests: W9 is partial, W11 was applied in a form that is now too weak. The "not applied" list of the other-tests check is incomplete (section 2) |
| 3. Open questions | Every new quotation is verbatim. Question 4 is "open" in one file and "settled" in the other (E3). Four new questions do not state two readings (section 3) |
| 4. Placeholders | Every one used is in its table and the reverse. No edit removed the last use of one. Two new ones, both in the table |
| 5. Results outside placeholders | No figure. One qualitative dry-run result, not from these edits (N1) |
| 6. The two files against each other | Two contradictions (E3, E4); one shared clause that does not fit five of the seven cases (E5) |

## 1. Changed passages

### Errors of substance

**E1. A 934 and A 942 (summary sentence, case 6).** "... whether the model's chances were within the
small margin of the official ones or worse." Finding 4.11 was that under "inconclusive, worse than
the official forecast" the data *did* show the model worse (L 105 to L 106). The edit replaced
"clearly worse" by "or worse" and dropped "by more than it", so under that label the sentence is
now false as a reader takes it. The note at A 942 explains the ellipsis to the author only.
Proposed (30 words, one sentence for both labels): "The main test was inconclusive: with [N_seq]
moderate earthquakes, the data could not show whether the model's chances were worse than the
official ones by more than the small margin." Then delete the first sentence of the note at A 942.

**E2. A 206 to A 210 against A 595 to A 597 (case 4 conclusions).** Open question 2 now says that in
case 4 "the same sentence says that the model is measurably worse" and that only the summary
sentence leaves it out. The case 4 conclusions have no such clause. Its reason for cases 3 and 5
("a direction read from A's bound is a claim") would also apply to case 4, where no claim rests on
"supported" either (L 128), so the different treatment is not explained. Proposed, one of:
- keep the rule: in A 595 write "`gpt-5.1` was within the margin of the official forecast on
  moderate sequences{*only for "supported, worse inside the margin":* and measurably worse than
  it}, but on the same cells ...", and add to A 207: "Case 4 differs because L 128 withholds only
  what rests on 'supported', while L 125 says 'No claim'.";
- or treat case 4 like cases 3 and 5 and drop the clause from its abstract (A 586 to A 587).

The first follows the first check (4.1).

**E3. A 223 to A 238 against O 1731 to O 1740 (what "the verdict differs" compares).** Test A's file
leaves the question open. The other file now says "The protocol settles it as reading 1", quoting
L 623. A 840 to A 841 still says "The two files read the rules the same way". L 623 defines "the
registered decision for A", not "verdict"; L 109 to L 112 use "verdict" and "label" for the same
thing, which favors the other reading. The two first checks disagree on this and each was applied
in its own file. "Settles" is too strong. Proposed at O 1738: "L 623 favors reading 1 ('The
registered decision for A is its `noninferior` column at 0.05'); 'no verdict [...] so a label would
claim more' (prereg 2) favors reading 2, so this stays open." At A 234 add: "The text uses (a),
which the registered table decides without a new computation."

**E4. O 134 to O 135 against A 193 to A 195 and A 775 to A 778 (inferior A with a supported
control).** The S3 lead-in states "The primary model is worse than the official forecast by more
than the margin" whenever A is inferior. Test A's file is written for reading (b) of its question 1
(L 211 to L 212), under which that sentence is withheld when a control is supported. As written,
the Results would withhold the claim in one paragraph and make it in another. Not caused by these
edits. Proposed at O 132: "(A) inferior (if a negative control was supported and reading (b) of
question 1 in the other file is kept: 'The primary test's label is inferior, and no claim rests on
it; this contrast asks only ...')". Under reading (a), which is recommended there, the present
sentence stands.

**E5. A 884 to A 885, A 903 to A 904, O 386 to O 389, O 426 to O 428 (where "a result that depends
on ..." goes).** The two files give the same clause (L 609 to L 610, L 719 to L 720), but an
appositive appended to the sentence works only where that sentence ends on the result (cases 1
and 7). In cases 3 to 5 it would read "I make no claim from it, a result that depends on ...". In
case 6 it attaches to "a margin of 0.02", and in case 2 to "no claim of skill". Proposed, in both
files, a sentence of its own for the abstract and the conclusions: "The result of the primary test
depends on treating neighboring sequences as independent." / "The result of the primary test
depends on how invalid answers are handled."

### Wording

**W1. A 253 to A 256 (open question 7).** "the model may then be measurably worse than the official
forecast while the generic model is not": under that label the model *is* measurably worse (L 102
to L 103); only the generic model's state is unknown. The last clause is also not right: the
generic model's label shows no "worse", but its lower bound is reported (`[lower_G]`, A 444), so
the author can tell. Proposed: "but the model is then measurably worse than the official forecast,
and the generic model may not be. Its label does not say; `[lower_G]` above 0 does."

**W2. A 401 to A 403 (case 1 abstract, sentence 2).** "...and the official forecast was shown to beat
a constant probability; this does not show skill specific to a sequence." "This" points at the
official forecast. L 116 to L 118 is about the model. Proposed: "; none of this shows that the
model has skill specific to a sequence." Also, A 358 to A 360 allows sentence 2 to be dropped in
case 1; say there that the denial goes with it, which is acceptable only because the comparison
with the generic model goes too.

**W3. A 439 to A 442 (case 2 Results).** The defect of finding 4.9 remains here; only the abstract
and conclusions were reordered. With the clause the text reads "... within the margin of the
official forecast and, because the lower bound is above 0, measurably worse than it. So is the
generic model." Proposed at A 442: "The generic model is within the margin too."

**W4. A 463 to A 467 (case 2 abstract, with the clause).** The protocol's phrase now follows
"measurably worse than the official forecast inside that margin: a forecaster as good as a
calibrated generic model", so the colon explains the wrong clause. Without the clause it reads
well. Proposed: put the clause last, "... with no claim of skill specific to a sequence{*only for
...:* ; `gpt-5.1` was measurably worse than the official forecast inside that margin}." Drop "also"
here and at A 477, where it can be read as "like the generic model".

**W5. A 193 to A 199 (open question 1).** Two statements do not match the text they describe.
"the abstract, summary and conclusions then give the estimate, the interval and the label": the
alternative abstract (A 804 to A 807) has no label, the conclusions (A 817 to A 819) have neither
estimate nor interval, and the summary (A 936) has none of the three. "Reading (b) would also take
an unfavorable result out of the abstract": it takes out the claim; the estimate and interval stay.
Proposed: "the abstract gives the estimate and its interval, and the summary and conclusions the
direction, without the claim of L 127" and "would also take an unfavorable finding that L 127
licenses out of the abstract".

**W6. O 720 to O 723 (median on the other side of 0).** The template serves any test, but Figure 3
shows A only and the influence table holds A and B only (L 556 to L 557), so for S1 the new
parenthesis points at nothing. "Median (or both)" is the trigger, but the sentence names only the
median. Proposed: "The {median lies | median and the trimmed mean lie} on the other side of 0 from
the mean{*only for A and B:* (the influence table shows which sequences move the mean)}. ..."

**W7. O 839 to O 842 (release-date row).** "the size of the bound was not simulated at this number of
sequences (Section 4.1)". The cited section says more: "at a sample size where the bound's size is
not controlled (compare 0.14 to 0.17 at 23 and 33 sequences)" (M, Section 4.1, "Contamination").
The edit left out the second half of the first check's proposal, so the text is weaker than the
manuscript and than L 546 to L 547. Proposed: "the size of the bound was not simulated at this
number of sequences and is above the nominal level at 23 and 33 (Section 2.8)."

**W8. O 1083 to O 1085, O 1923 ([share_zero_counts]).** The set is not given, and each forecaster has
its own cells. Proposed table entry: "share of the observed M≥5 counts equal to 0, over the cells
of the three batch-tested models". The sentence's "so" also assumes a high share; if it is not,
delete "and [share_zero_counts] of the observed counts are zero".

**W9. O 30 to O 33.** "or come from the manuscript's Methods where the text points to a section of it
(for example the 95% intervals of the trimmed mean and the median ...)". The template with those
intervals (O 713 to O 716) points to no section. Proposed: add "(Section 2.8)" at O 715 after "95%
interval", and "(Section 2.10)" at O 1074 after "either 2.5% tail".

### Read and sound

A: 3.1 opening; Table 2 caption; case 1 conclusions (both labels); case 2 conclusions apart from
W4; case 3 Results, abstract and conclusions; case 4 abstract; case 5 Results, abstract and
conclusions; all six scale alternatives of case 6; "not covered" items 2, 3 and 6. O: the frames of
S3, S4 and S5; the ETAS patterns; W-1, W-2, K-0 and K-1 in every combination; 3.1, 3.4, 3.7, 3.9
and 3.11 patterns; the sequences after *S* (all three slots, singular and plural, L 477 to L 479);
P-b; 4.5; 4.6 (L 646 to L 648, L 661 to L 662).

## 2. Listed as applied

Test A (A-file check, last section):

- **4.11 applied but not achieved:** E1.
- **4.9 applied in the two places it named;** the same defect stands in the Results: W3.
- **2.4 partial.** A 145 to A 147 and A 268 to A 269 are right, but the constants table still files
  1,415 cells and 472 issue times under "Expected size of the primary set" (A 40). Proposed row
  name: "Primary set: expected sequences; cells and issue times on the frozen forecast tables".
- **4.8** is applied in open question 2 (A 207 to A 210), not in the notes at A 940 as proposed.
  Enough, once E2 is settled.
- 1.1, 1.4, 2.1, 4.1 to 4.7, 4.10, 4.12, 5.2, 5.4, 6.2 and the section 5 notes: applied. The ten word
  counts are right and all at most 30; with a 30-word sentence the summary comes to 200 words (170
  without the placeholder).

Other tests (O-file check, last section):

- **W9 partial.** The PIT patterns are changed. The Results still define the PIT without saying that
  it is randomized (O 1080 to O 1081; the caption at O 1604 does), and Figure 5's caption still says
  "a U shape means distributions that are too narrow, a hump distributions that are too wide"
  (O 1605 to O 1606). Proposed there: "a U shape is what distributions that are too narrow would
  give, a hump what distributions that are too wide would give".
- **W11** applied in a weaker form: W7 above.
- E1 to E8, W1 to W8, W10, N7, the two pseudo-quotations and the notes on questions 4 and 6 and on
  item 12: applied (question 4 with the reservation of E3).
- **Findings neither applied nor listed as not applied:** how an invalid answer is scored in S3 and
  S4 (end of its section 4, and section 7, missed item 3); the level and kind of the intervals of
  the trimmed mean, the median and generic RJ on B's and S1's cells (missed item 5); "the
  stricter" for S5's three baselines, which is the narrower reading (O 272 to O 273, O 1744;
  L 97, L 661); the source of the "7" (O 1257); the notes on "not covered" items 3 and 14; the two
  additions to G8. The first is the one that matters: L 694 fixes a dS against the official forecast
  and L 738 to L 740 the strict items, and nothing covers S3 and S4. Proposed for O section 6: "How
  an invalid answer is scored in S3 and S4. The protocol fixes its dS against the official forecast
  and its score on strict items, not its difference from a baseline."

## 3. Open questions

Quotations: every protocol passage quoted in the new or amended questions is verbatim. The code
quotation in O 1768 is in the docstring at `src/laf/confirmatory.py` line 734.

- **Headers no longer true.** A 183 ("Each quotes two readings. The text below is written for the
  reading named as stricter") and O 1703 to O 1704 ("gives the two readings [...] the stricter one
  in every case"). A 6 follows (a), which is the less strict reading. A 7 and O 10 and O 11 give one
  reading or none. O 8 follows reading 2. Proposed: "Each quotes the wording and says which reading
  the text follows; where that is not the stricter one, it says why."
- **A 247 to A 251 (question 6)** leaves out the line that weighs most for (b): "If generic RJ is
  also non-inferior, A is reported as unable to separate the model from the generic default"
  (L 190 to L 192), which has no condition on the controls. Add it, and say that (b) is the
  stricter reading. For (a) add that L 125 and L 128 fix those rows' wording with "any" under
  generic RJ.
- **O 1769 to O 1770 (question 10)** states no second reading. Proposed: "Reading 1 (written for):
  (A) only, since 'the result' in prereg 7 follows the primary score's rule. Reading 2: also the
  superiority results of S3, S4 and S5, which have a decision at 0.05 (prereg 2)."
- **O 1771 to O 1772 (question 11)** names no alternative either; it is a gap filled by the
  manuscript and belongs in section 6 or among the gaps.
- **A 220 (question 3), O 1706 (question 1), O 1747 (question 6), O 1764 (question 9):** fair. A 185
  (question 1): fair after W5.

## 4. Placeholders

No unlisted placeholder is used and no listed one is unused (generic index forms such as
`[mean_sens, row, model]` matched by name). No edit removed the last use of any. New:
`[N_seq_pro_after_S]`, `[share_zero_counts]`.

- **N2.** Reflowing the edited paragraphs broke placeholders over two lines: O 379 to O 380, O 406
  to O 408, O 418 to O 420, O 1079 to O 1080, O 1082 to O 1083. A plain search for
  `[upper_sens, worst case, gpt-5.1]` misses them when the figures go in. Rejoin them, or fill with
  a tool that ignores line breaks.
- **N3.** O 1093 uses the form `{*only if ...:* text}`, which section 0 of that file does not define
  (O 37 to O 38 define only `{this | that}` and italics in parentheses). Add one sentence.
- **N4.** A 842 to A 845 lists the names that differ between the files but not `[N_clusters]`, which
  is `[N_clusters, gpt-5.1]` there.

## 5. Results outside placeholders

No observed, development, dry-run or simulated figure stands outside a placeholder in either file.

- **N1.** O 1364 to O 1366: "As the dry run had shown, most early versions were late" is a dry-run
  result in words (L 431 to L 437), while the figures for it are a placeholder. Not from these
  edits, and public in the protocol; O 29 should say so, or drop "As the dry run had shown".

## 6. The two files together

- What the "verdict" compares: contradiction, E3.
- The claim of an inferior A when a control is supported: contradiction, E4.
- Where the "depends on" sentence goes: the same in both (Results, abstract and conclusions; the
  summary has no room), but the form fails in cases 2 to 6, E5.
- The abstract: consistent. Neither file gives S3, S4, S5, B, S1, S2, a stratum or a sensitivity
  margin a place there. **N5:** O 1273 to O 1275 still says that nothing in section 4 "permits a
  sentence in the abstract or the conclusions", as if by rule; the same words were changed at O 478
  (finding N7). Proposed: "and this file writes no sentence from it for the abstract or the
  conclusions beyond the facts of the design".
- **N6.** A 838 to A 840 calls Sections 5.2 to 5.4 the short form of the other file's. After E3 and E5
  are settled that holds.

## Not checked

- Unchanged passages, except where a changed one depends on them or the two files had to be compared.
- The "Supplied by" columns, gaps G1 to G8 and other statements about the code, except the one
  docstring named above.
- `docs/deviations.md`, the ADRs, the supplement, and anything under runs/, data/ or results/.
- How the text renders, and the abstract's length against its limit of 200 words.

## What was applied afterwards

Line numbers above are those of the drafts as re-checked. Applied: E1 to E5, W1 to W9, N1 to N3,
N5, the partial W9 of the first check, the missing item on invalid answers in S3 and S4, and the
notes on questions 1, 4, 6 and 10 and on the two headers. Not applied: 2.4 (the row name in the
constants table), N4, question 11's place in the file, and the smaller findings of the first check
listed in section 2 (interval levels on B's and S1's cells, S5's three baselines, the source of
the "7", "not covered" items 3 and 14, G8). These edits have not been read by anyone else.
