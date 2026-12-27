# Check of docs/manuscript/outcome-paragraphs-other-tests.md against the frozen protocol

Independent, adversarial check of the draft (cited as "D" with its line) against
docs/preregistration-v2.md (cited as "P" with its line), sections 2, 5, 6, 7 and the decisions
of section 13. Context read: manuscript sections 2.6 to 2.10, and the prereg-v2 section of
docs/deviations.md. Draft line numbers are those of the file as checked (one in-place
correction, on one line, shifts nothing).

Severity: **E** an error of substance (says more than the protocol permits, omits what it
requires, or misstates it); **W** wording to tighten; **N** a note.

## Summary

- Quotations attributed to the protocol: 137 checked (repeats counted each time). 134 verbatim
  (ellipses honest, sections right), 1 differed in a capital letter and is corrected in
  place, 2 are labels given as the protocol's words that the protocol does not contain (left
  for the author).
- Numbers outside placeholders: 122 distinct numeric tokens listed by script (section, decision
  and row numbers included). Every figure that is a quantity was traced. 6 groups are not
  constants of the protocol (all come from the manuscript's methods or the journal, none is a
  confirmatory, development or dry-run result). No observed or simulated result is stated as
  a figure. 4 unnumbered statements pre-assert an outcome pattern as fact.
- Inventory: complete against my own list, with 3 small omissions and 2 outcome labels that are
  the software's and not the protocol's.
- Errors of substance: 8 (E1 to E8 below), 12 wordings to tighten (W1 to W12).
- Corrected in place: D 266, `"As S3 and S4"` to `"as S3 and S4"` (P 97). Nothing else changed.

## 1 Quotations

Method: every double-quoted passage extracted by script, normalized for line breaks and
markdown, each piece between "[...]" searched in the protocol; the 20 passages with an
ellipsis, and the one that joins three bullets (D 700-704), read by eye for order and sense.
The draft cites sections, not lines; each section and decision number was checked against the
line where the words stand.

Mismatches:

| D line | Draft | Protocol | Action |
|---|---|---|---|
| 266 | "As S3 and S4" | P 97: "as S3 and S4" | corrected in place |
| 479 | 'as the protocol labels it: "secondary, without a verdict"' | not in the protocol. P 92-94 has "(secondary)" and "no verdict" (P 109: "B, S1 and S2 get no verdict") in different places | author: write "labeled in the protocol's terms: secondary and without a verdict, sensitivity analysis, or descriptive and without a test", without quotation marks |
| 480 | '"descriptive, no test"' | P 98 has "D (descriptive)" and "no test" in two cells of a table row | same remedy |

Verbatim and correctly placed (D line to P line), the long ones: 42→149; 44-46→138-140;
47→148; 48→109-112; 50→562-563; 52→930-931; 126→61; 145-148→145-148; 339-341→718-720;
397-399→608-610; 446-447→180-181; 448→535-537; 464→177; 484→109-110; 488→467; 489→468;
490→657-658; 491→531-532; 492-494→437-439; 644-646→216-218; 648→225-226; 682→196-197;
700-704→555-561 (three bullets joined, "It" replaced by the elided subject: fair);
766→677-678; 867→592-593; 868-869→595-596; 870→140-141; 927-930→611-615; 970→297-298;
1001→66-67; 1002→574-575; 1004→664; 1065→616; 1066→581-582; 1133→752; 1135→745-746 and
733-734; 1179→98; 1185→627-628; 1253→351-352; 1283-1286→470-471, 480, 491, 481; 1286→385;
1333→428-429; 1334→437-439; 1379→451-452; 1404-1408→444-450; 1434→498-499; 1474→394;
1475→661; 1500-1505→316-321; 1546-1549→440-443; 1550→419-420. The quotations repeated in
Sections 6 and 7 of the draft (D 1702-1754) match the same lines.

No wrong section or decision reference was found. Two attributions claim slightly more than
the cited place says (not corrected, since the fix is a rewording):

- D 267, "on the on-time strict items of the prospective primary sequences (prereg 6)": P 661
  says "the on-time strict items"; "primary sequences" is not there for S5 (see E8).
- D 1260-1261, "7, before the supplementary snapshot, for the retrospective part of test B":
  P 351 gives "(89, 23, 7)" without saying what the 7 is. The reading is consistent with
  33 = 7 + 26 (P 152, 471) but it is an inference; say "by the protocol's count of 7".

## 2 Numbers

Traced to the protocol and matching: 0.02, 0.05, 0.10, 0.025 (P 157, 180, 533-537); the clip
0.001 and its variants 0.0001, 0.01 (P 50, 65, 573); 6.9 and 0.001 nats (P 61, 716); log 2
and 3% (P 694, 723); 90% and 95% intervals for B/S1/S2 and for ETAS (P 92, 96); 10% trimmed
mean (P 555); 10,000 resamples (P 515); 89, 23, 7, 175, 13, 49, 0.101, 0.103, 62, 27, 36, 35,
18, 20 (P 351, 355, 583, 225, 613, 597-599); 33 (P 152, 531, 546); 26, 182, 90 (P 470-481);
100 km and 30 days (P 605); 70 km (P 596); 21 and 2 days (P 379-380); 10 and 30 minutes
(P 391, 394); slots 1, 3, 7, 14, 28 (P 358); M4.0-4.9 (P 353); 1 October 2026 (P 461);
floors 1e-4, 1e-8, 1e-6 (P 581, 79); 97.5% (P 582); radius 0.5 and 1.5 (P 591); ten attempts
(P 745); three answers per item (P 311); four baselines (P 401); Brier score of 1 (P 737).
"Most ... in Alaska or the Marianas region" (71 of 89) and "about a fifth" (20 of 89) are fair
(P 597-599).

Not constants of the protocol (flagged; the draft's Section 0, D 29-30, says every number is
one, "each with its protocol line"):

| D line | Number | Where it comes from | Proposed |
|---|---|---|---|
| 258-259 | "only events of M≥4.95 enter the refit", "On most of these sequences" | manuscript 2.6 (line 401). The protocol has 4.95 only for the RJ refit's fallback (P 742) | cite Section 2.6 as the source, not the protocol; or drop the clause (it also offers a reason for a result before the result, see W6) |
| 714, 1855 | "95% interval" of the trimmed mean and the median | manuscript 2.8 (line 575: "95% percentile bootstrap intervals"). P 555 says only "with bootstrap intervals" | keep, and list under the gaps that the level and kind of this interval are the software's, not the protocol's |
| 1077, 1081, 1093, 1608, 1610 | "either 2.5% tail", "nominal 5%" | manuscript 2.10 (line 672); ADR 0015 by reference at P 616. Not fixed in the protocol's text | cite ADR 0015 at the tagged commit |
| 1228-1229 | "four inputs", "three probed models" | manuscript 2.10 (lines 678-681). P 98 says only "D1 behavioral probes" | source it to Section 2.10 |
| 1583 (context), 1599-1600 | PIT "randomized within the step" | not in the protocol | source it to ADR 0015 or the code |
| 1727 | abstract "limited to 200 words" | the journal, not the protocol | name the source |

Stated as fact before the outcome (no figure, but a result all the same):

- **W1** D 536-537: "a comparison on later, mostly quiet windows". "Quiet" is an outcome.
  Proposed: "a comparison mostly on later windows, where the official probability is lower."
- **W2** D 1086-1087 and 1096-1097: "most observed counts are zero", "here mostly zero".
  Expected (P 247-248) but not yet seen. Proposed: a placeholder, "[share_zero_counts] of the
  observed counts are zero", and "{here mostly zero | ...}" as a choice.
- **W3** D 1454 and 1465: "The misses fall in the months with most issues" and "(they follow
  how many earthquakes a month had)". Proposed: "The misses fall in [months_budget_bound]."
  and, in (c), "that the misses are random (no registered comparison shows it)".
- **W4** D 1481-1482: a matched item's windows "had often opened before the version was
  detected". The dry run's pattern (P 431-437); make it "{had often | had sometimes | had
  seldom}" from Figure 6a, as D 286 already does for a like clause.

## 3 Inventory

My own list from P 87-98, 100-227, 428-512, 515-691 and 694-752, made before reading the
draft's, has the same 34 entries once A, C1, C2, the generic-model check on A's cells, the
reference's own effect and the superiority test after A are set aside, as D 14-16 does.

Missing from the table (each is in the text somewhere, or nowhere):

- **N1** The limitation that decision 19 requires ("the paper notes it as a limitation",
  P 963-967). The sentence is at D 543-545; no inventory row carries the duty.
- **N2** The per-item scores of every released issue (P 646-648: "Every released issue is
  scored on the outcome snapshot"; P 661: "Every live item is listed with its on-time, failed
  and missed answers"). Row 32 has the lists, not the scores. See E7.
- **N3** Sequences admitted after *S* before the stop was deployed (P 477-479). See E6.

Listed with outcomes that the protocol does not define:

- **N4** Row 1 (D 64) "no bound from fewer than two sequences" and row 10 (D 73) "no interval
  from fewer than two sequences". The protocol's only rule for a part with fewer than two
  sequences is P 657-658 (all sequences resampled together, for the joined test). The two
  outcomes are the software's behavior; mark them so.
- **N5** Rows 1, 2, 4: the labels "superior" and "superiority not shown" are the draft's.
  The protocol says "superiority, alpha 0.05" (P 95-97) and names no label. Harmless; say
  "labels of this file".

Wrong or doubtful:

- Row 4 (D 67) restricts S5 to two tested baselines and the ETAS refit. P 97 says "the
  pipeline's baselines" and P 661 "each baseline", and four are sealed (P 401). The draft
  raises it (Open question 5) but calls its reading "the stricter" (D 271). It is the
  narrower one: it reports less than "each baseline". Say "the reading the registered
  software follows" and state in the Results that the RJ refit has no S5 row.

## 4 The six entries with a decision rule

**E1. S3, S4 and S5 are not labeled secondary in the text the reader sees.** P 153: "The
secondary superiority tests (S3, S4, S5) are at 0.05 each and labelled secondary." The label
is in the author's note (D 112) and in Figure 6's caption (D 1635-1636) only; none of the
three frames (D 116-124, 201-206, 276-286) and none of the outcome sentences has the word.
Section 3's templates each carry "(labeled: ...)"; Section 2's do not. Proposed, D 117: "For
each tested model I compared, as a registered secondary test, the model's score ..."; D 202:
"... I tested superiority over it, as a secondary test, as over the rule of thumb ..."; D 279:
"... so the two live models are compared, in secondary tests, with the baselines ...".

**E2. S5's frame says more than is true of the design** (D 276): "S5 is the one comparison
made wholly ahead of time." S2 is prospective only, on on-time matched items whose answers
were sealed before the window opened (P 94, 428-429, 658-659), and so is test B's prospective
part. Proposed: "S5 compares the live models with the baselines on windows that opened after
the answers were sealed, where no official forecast exists."

**E3. The abstract sentence offered under Open question 1, reading 2** (D 1711-1714): "{All
four | [N_superior_S3] of the four} tested models scored better than a rule of thumb ...".
The protocol does not license it. P 138-140 bars a headline claim from a "secondary interval
below 0"; S3 is "(secondary)" (P 95) and its supported outcome is an upper bound below 0.
P 126 fixes what the abstract says under an inconclusive A ("the abstract says the comparison
with the official forecast was inconclusive") and adds nothing. P 145-148 says "The paper then
reports", not the abstract. The sentence also drops "secondary", turns "superiority is
supported" into "scored better", and in the mixed case hides the models for which it was not
shown. Proposed: delete the sentence from the file, or keep it marked "not licensed by the
protocol; needs Tyler's decision and a deviations entry".

**E4. "The verdict does not depend on ..." in W-1 and K-0** (D 365-366, 409-410). The protocol
registers a sentence only when the verdict differs (P 719-720, 609-610). The opposite
sentence is the draft's, and the registered sensitivity row can support only "the bound is on
the same side of the margin". Proposed, both places: end at "it stays {below | not below}
the margin under both rules" and "it is {below | not below} the margin in both", and drop
"so the verdict does not depend ...". K-0 also covers only one form of dependence, as its
own (c) says.

**W5** W-2 (D 381-382): "that label does not survive the worst-case rule" reads as an
overturned result against P 149. Proposed: "under the registered rule (A) is [label_A];
under the worst-case rule the bound is {not below | below} the margin." K-1 (D 423-424), "(A)
is [label_A] only if neighboring sequences are treated as independent", is stronger than
"depending on"; proposed: "(A) is [label_A] with sequences resampled as independent, and the
bound is {not below | below} the margin with clusters resampled."

**W6** ETAS refit under S4 (D 251-256). The three patterns are not symmetric: below 0 gets "I
make no claim from it", above 0 gets "the ETAS refit scored better", a reading of an estimate
that has no test (P 96). Proposed for above 0: "The interval lies above 0, the side on which
the ETAS refit scores better. The protocol registers this contrast as an estimate and not as
a test, and I make no claim from it." The clause at D 258-259 ("so it has little to fit")
gives a reason for a result in advance; keep it in Section 2.6 only.

Checked and sound: the S3 frame's sentence on the clip (P 61, 146-148); the lead-ins by A's
outcome (P 126-127, 148); S3-b, S4-b and S5-b, which claim nothing from a test not passed;
the joining sentences; S4's (c); the registered "depending on" sentences in W-2 and K-1
(P 719-720, 609-610); all four cases of 2.6 and the 0.025 sentence (P 180-181, 533-537, 177);
no (b) entry in Section 2 offers an abstract or conclusions sentence other than the two
"depending on" clauses, which restrict and do not claim.

Not raised by the draft: D 342 asserts "The verdict is (A)'s". S3, S4 and S5 also have a
decision. Whether "if the verdict differs between the two rules" (P 719) reaches their
superiority results, and how an invalid answer is scored in a contrast with a baseline on
matched or retrospective cells (P 694 fixes dS against the official forecast, P 738-740 the
strict items; nothing for S3 and S4), is not in the draft's lists. Add both to Section 6.

## 5 The templates without a rule

Read: all 22 (3.1 to 3.15 and 4.1 to 4.8), with every pattern sentence. Each carries its
label ("secondary, without a verdict", "sensitivity analysis", "estimates without a verdict",
"descriptive, no test"), except 3.5, whose heading has none (its text says "neither carries a
label", which serves). Findings:

**E5. Pattern sentences that are a dependence or weakness verdict where none is registered.**
- D 821-822 (sensitivity table): "I name these rows because a result that moves with {this
  choice | these choices} is weaker than one that does not." D 824-825 says, rightly, that
  for these rows "no dependence sentence is registered, and none is written". This is one.
  Proposed: "No sensitivity analysis overturns the primary result, which is [label_A]; the
  rows are in Table [sensitivity table]."
- D 1022-1024 (clips): "so the direction of the difference between the model and the official
  forecast depends on a choice that the models were not told about." The clips are "reported
  without a verdict" (P 66). Proposed: "The estimate changes sign with the clip; these rows
  carry no verdict."
- D 817-818: "the sensitivity analyses leave the label unchanged". A row records the side of
  the margin, not the label of five (the draft's own Open question 4). Proposed: "leave the
  bound on the same side of the margin."

**W7** D 719-721 (median): "on the typical sequence the model scored {better | worse} than
the official forecast, and the mean is carried by a few sequences". For B and S1 that is a
better/worse statement on a comparison without a verdict, and "carried by a few" is the
influence table's to show. Proposed: "The median lies on the other side of 0 from the mean
(Figure 3 and the influence table show which sequences move the mean)."

**W8** D 669-670 (informative sequences): "The difference from the official forecast is
larger on the sequences where an M≥5 earthquake was more likely." Proposed: "The estimate is
further from 0 on this subset ([mean_inf, A] against [mean_A]); no test of the difference was
registered."

**W9** D 1101-1108 (PIT): "the forecast distributions are too narrow / too wide", "the
observed counts tend to exceed the forecast". A calibration reading on a diagnostic with no
test. Proposed form: "The histogram is U-shaped, the shape that distributions too narrow
would give; with dependent cells I attach no test." D 1083-1085 calls the PIT uniform for a
calibrated forecaster without saying it is randomized, which the caption (D 1599-1601) does.

**W10** D 948-953 (release contrast, interval below 0): "I report it as a caution on this
model's retrospective result". The protocol registers the difference "with a 90% interval"
(P 611-613) and no reading. The hedge before it is good; proposed ending: "I report it beside
the primary result and draw no conclusion from it." D 954-955, "the model did worse on the
sequences that predate its release": proposed "the difference has the opposite sign to the
one contamination would produce."

**W11** D 842-843 (release-date row): "at this number of sequences the bound's size is not
controlled". Not simulated at that number (P 546 gives 33 and 23). Proposed: "the size of
the bound was not simulated at this number of sequences and is above nominal at 23 and 33
(Section 2.8)."

**N6** D 522-524 (B, interval above 0): "the side on which the official forecast scores
better" is on the edge of a label for a test without a verdict; the two disclaimers that
follow keep it within Open question 8's reading 2. If reading 1 is chosen, it goes with the
others.

**N7** D 477-478: "none permits a sentence in the abstract or the conclusions" is stated as
the protocol's rule. The protocol bars headline claims (P 138-140); the neutral case is open,
as D 573-574 and Section 6 item 1 say. Make D 477 say "this file writes none".

Sound: B's required sentences (P 531-532, 437-439, decision 19) are all present; S1 and S2
carry the size or "not simulated" (P 111-112, 546-550); 3.5 follows P 196-197; strata carry
"estimates without a verdict" and no reading of the order; 3.10 refuses a dependence
sentence; 3.13, 3.14, 3.15, 4.2, 4.3 and 4.4 attach no verdict.

## 6 The prospective special cases against section 5

- Stop rule, both cases (D 1289-1310): correct against P 470-476, 480-481, 491, including the
  "latest origin among the first 26" and the sequences detected after the 26th.
- **E6. Sequences admitted after *S*.** P 477-479: a sequence with origin after *S* is
  refused only "once config/live_stop.toml (S) is in the detector's checkout". Between *S*
  and that deploy the detector can admit and forecast sequences that lie outside [L, S]
  (P 474-475). D 1304-1305 asserts "no sequence after *S* was added" under P-b, and P-a has
  no sentence. Proposed, both outcomes: "{No sequence with a mainshock after *S* was
  admitted | [N_seq_pro_after_S] {sequence | sequences} with a mainshock after *S* {was |
  were} admitted before the stop was deployed; {it was | they were} forecast and released
  and {enters | enter} no test}." New placeholder [N_seq_pro_after_S] (`inclusion.json`
  against *S*).
- Fewer than 26 (P-b): correct; nothing changes in how B is reported, and no power is
  claimed.
- Budget misses (4.5): order and half-reserve rule correct (P 498-506). The doubling is the
  first entry of the prereg-v2 section of the deviations log, timed before *L*: correct. See
  W3 for the two presupposed patterns.
- Model change and withdrawal (4.7): V-0 and V-1 follow P 316-321. V-2 is the draft's own
  construction for a case the protocol marks only by `response.model`; it says so.
- **E7. Matched item late, strict item on time (4.6).** D 1486-1487: late items "are scored
  in no registered analysis", and D 1680-1681 (Section 6 item 12): "no registered analysis
  scores them". P 646-648: "Every released issue is scored on the outcome snapshot ... On
  matched items the answer's stated probability is scored against the matched official
  version's published probability", and P 661-662 lists every live item. Late matched items
  are scored and listed; they enter no test (P 428). Proposed: "The answers to late items
  were sealed and released with the others; like every released issue they are scored on the
  outcome snapshot and listed, and they enter no registered test." The (c) at D 1495-1496
  then reads "any estimate or interval from the late matched items without the word
  exploratory".
- **W12** 4.6 has three cases of the four. Matched on time and strict late is possible when
  the official windows open after the strict item's hour. Add
  [N_issues_matched_on_time_strict_late], or a line that it cannot occur with the reason.
- The definition of "on time" for a strict item is taken as given (D 1473-1474). P 428
  defines it for a matched item only; P 661 uses "the on-time strict items" without a
  definition. Manuscript 2.9 states it. Add to the gaps.
- **E8. Does S5 hold strict items of the secondary (M4.0-4.9) sequences?** D 267 and D 282
  say "prospective primary sequences" and cite prereg 6. P 97 ("prospective strict items")
  and P 661 do not restrict; P 653-655 restricts test B's part to sequences "included as
  primary", and P 355-356 keeps test B on M>=5. The restriction for S5 is the draft's (or the
  software's). It belongs in Section 7 as an open question with the line that the software
  follows, not in the Rule as the protocol's words.

## 7 "Not covered", "Open questions" and "Gaps"

Not covered (D 1647-1695): items 1, 2, 4, 5, 6, 7, 8, 9, 10, 13, 15, 16 and 17 are real; I
found no protocol line that settles them. The others:

- Item 3 (generic RJ non-inferior together with S4 superior): largely settled. P 149: "No
  secondary target, secondary set or sensitivity analysis overturns a primary result";
  P 190-191: "no claim of sequence-specific skill rests on it"; P 138-140 bars a headline
  claim from the S4 interval. The clause of the licensing table stands whatever S4 shows,
  which is what D 225-227 already does.
- Item 11 (secondary sequences): real for test B; open for S5 (E8).
- Item 12 (late matched items): wrong as written (E7). What is not covered is any estimate
  from them.
- Item 14 (a sensitivity batch never generated): partly settled by P 316-317, "its accrual
  stops then, and its tests use what accrued (decision 28)", and P 314-315.

Open questions (D 1702-1760):

- 1: real. P 126 and P 145 support reading 1 (see E3).
- 2: real. P 623-626 applies the status column "to A"; P 149 covers a "secondary set".
- 3: real; "the paper reports" names no place.
- 4: settled. P 623: "The registered decision for A is its `noninferior` column at 0.05." The
  verdict that can differ is that column, which is reading 1. Quote the line and close it.
- 5: real (see Section 3 above on "stricter").
- 6: settled. P 661: "S5 contrasts the on-time strict items with each baseline." The table's
  cell (P 97) names the kind of item and does not contradict it.
- 7: real.
- 8: real, and the file's device (pattern sentences that can be deleted whole) is sound.

Gaps G1 to G7 are statements about what the registered tables hold (column and row names,
which sets they cover). I did not open the code or any output, so they are **not checked**.
G1 matters: P 621-622 says trimmed mean, median and hierarchical model for "A, B and S1"; if
the tables give them for B's retrospective part only, the Results must say so where the
numbers appear, not only here. G8 ("no contradiction with the manuscript's methods"): not
checked beyond the lines read for context; two places where the manuscript fixes what the
protocol leaves open belong in it (the 95% percentile interval, manuscript line 575; the
on-time rule for strict items, lines 593-594).

Missed, to add to Section 6 or 7 of the draft:

1. Sequences admitted after *S* before the stop is deployed (E6).
2. Whether S5 includes secondary sequences (E8).
3. Whether the worst-case sentence reaches S3, S4 and S5, and how an invalid answer is scored
   in S3 and S4 (end of Section 4 above).
4. The definition of "on time" for a strict item.
5. The level and kind of the bootstrap interval of the trimmed mean and median (P 555), and
   the level of the interval of generic RJ on B's and S1's cells (P 196-197; the template at
   D 688-689 gives none).
6. Matched on time, strict late (W12).

## 8 Placeholders

By script: every placeholder name used in Sections 0 to 7 has an entry in Section 8, and
every entry of Section 8 is used, except the generic index [slot], used only inside other
placeholders. Inconsistencies:

- [size_B_sim] is one placeholder for two figures: P 546 gives two sizes at N = 33 (one per
  kind of effects) and P 111 "about 0.14"; manuscript 2.8 gives a range. Make it
  [size_B_sim, gpt-5.1-like] and [size_B_sim, Opus-5.5-like], or a range.
- The same quantity under two names: [mean, test] (D 718) is [mean_A], [mean_S1] and, for B,
  by gap G1, [mean_B_retro] and not [mean_B]; [upper_sens, main, model] (D 442) is [upper_A]
  or [upper_B_retro]. Use the named ones or say so in 8.4.
- [N_invalid_event_cells], [share_invalid_event_cells] and [share_invalid_day1] have no model
  index, while [share_event_cells, model] beside them has; W-2 (D 382) means `gpt-5.1`, 3.13
  means each model. Add the index.
- [N_m6_events] has no model index though each model has its own cells.
- S4 against ETAS is [mean_S4_ETAS, model]; S5 against ETAS is [mean_S5, model, ETAS refit]
  with [lower95_S5_ETAS, model]. Two styles for one kind of quantity.
- [invalid_rate, gpt-5.1, v3B] puts a prompt where the index is an arm; 8.6 says so, which
  is enough.
- [upper_inf, S1] has no lower end while B and S2 have one (8.4 explains it by the table).
  S1 is registered as an estimate with a 90% interval (P 93, 109); the sentence at D 662-663
  should say why S1 shows an upper bound only.
- New placeholders the proposals above need: [N_seq_pro_after_S], [share_zero_counts],
  [N_issues_matched_on_time_strict_late].

## Not checked

- Anything under runs/, data/ or results/, the code, and therefore gaps G1 to G7, every
  "Supplied by" column of Section 8, and every statement of the form "the registered software
  computes".
- ADR 0015 and ADR 0016 (the number test's tails, the PIT's randomization, the hindsight
  analysis) and the D1 tables.
- The manuscript beyond sections 2.6 to 2.10 read as context; Section 4.1 was not read in
  full, so the draft's cross-references "(Section 4.1)" were not verified.
- Table and figure numbers ("Table 2", "Figure 3").
- No test, build or analysis command was run.

## What was applied afterwards

Line numbers above are those of the draft as checked. Applied to the draft: E1 to E8, W1 to W11,
N7, the two pseudo-quotations, and the notes on open questions 4 and 6 and on "not covered" item
12. Three open questions were added (which sequences S5 holds, where the frozen software follows
primary sequences only; how far the worst-case sentence reaches; "on time" for a strict item).
Not applied: W12, N1 to N6 and the remaining placeholder names of section 8. Among those,
[size_B_sim] stands for two simulated sizes and must be split when the figures go in.
