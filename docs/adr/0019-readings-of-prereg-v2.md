# ADR 0019: How the paper reads docs/preregistration-v2.md where its wording is open

Status: accepted by Tyler Newton; written down 2026-12-25 21:11 UTC, wording
corrected 22:51 UTC the same day after a check against the drafts, before the registered analysis
has run. Readings 1 and 2 were decided one by one, readings 3 to 15 accepted together as the drafts
had them. This changes no rule of the protocol.

## Why this record exists
The text for every possible outcome was written before any result (docs/manuscript/
outcome-paragraphs-test-a.md and outcome-paragraphs-other-tests.md). Writing it showed places
where the protocol can be read in more than one way. The readings are fixed here so that no
result can choose them.

What was known at this time: development results, the simulations and the dry run, all quoted in
the protocol. No confirmatory score or test had been computed; the archived confirmatory answers
were unscored. The evidence for the date is the push of the commit that adds this file, not the
line above. The author knew the development estimate of the primary model (+0.017 nats per cell).

"L" numbers are lines of docs/preregistration-v2.md at the tag `prereg-v2`.

## The two readings that change what the abstract says
1. **An inferior primary result when a negative control is supported.** The claim stands:
   "gpt-5.1 is worse than the official forecast by more than the margin" (L 127, whose row
   says "any" under the controls). The abstract, conclusions and summary report the
   supported control beside it. The whole sentence "the test could not tell forecasters
   apart, and no claim rests on A (the table above)" (L 211 to L 212) is read as restating
   the table's row for a *supported* A (L 125). Under an inconclusive A a supported control
   is reported in the Results. The other reading would have withheld an unfavorable result
   from the abstract.
2. **S3, S4 and S5 in the abstract.** A supported superiority test over a baseline is reported in
   the Results only: not in the title, the abstract or the conclusions (L 138 to L 142).

## The smaller readings, for test A
3. Under "supported, worse inside the margin", the sentence that carries the claim also says
   that the model is measurably worse. Where a control is supported, so that the protocol
   says "No claim" (L 125), only the Results and Table 2 say it. Where only the last row of
   the table applies (L 128), the abstract and the conclusions say it too. The one-sentence
   summary leaves it out in both situations (L 102 to L 103).
4. Under "inconclusive, worse than the official forecast", the abstract and conclusions say
   "inconclusive" and give the interval; the Results and Table 2 give the label in full (L 126).
5. "The verdict differs" (L 609 to L 610, L 719 to L 720) means that the upper bound is below the
   margin under one rule and not under the other (the `noninferior` column, L 623).
6. When it differs, the sentence that the result depends on that rule goes in the Results, the
   abstract and the conclusions.
7. Whether the official forecast is shown to beat a constant is in the abstract in every
   case (L 134 to L 137).
8. Where no claim rests on a supported A, the generic model's result is in the Results and
   not in the abstract (L 190 to L 192).
9. "As good as a calibrated generic model" (L 124) is kept when the model is measurably worse than
   the official forecast inside the margin, with both facts stated.

## The smaller readings, for the other tests
10. The informative-sequence estimand is an estimate with its bound, without a label (L 216
    to L 227).
11. S5 uses the three contrasts of S3 and S4 (the RJ refit is not a fourth baseline), on the
    on-time strict items of the primary sequences, as the frozen code does (L 97, L 661).
12. A strict item is on time when its answers were pushed before its own first window opened
    (L 428 to L 430 define it for matched items only).
13. The on-time share by slot is that of the matched items of primary sequences, with the
    share over all sequences beside it (L 437 to L 439).
14. For registered intervals without a verdict (B, S1, S2, the generic model on the cells of
    B and S1, the ETAS refit, the contrast before and after the release) the Results may say
    on which side of 0 the interval lies, without a label and with the caveat on the bound's
    size. This reading says more than the strictest one (L 109 to L 112, L 138 to L 142).
15. The sentence on dependence on the invalid-answer rule is written for A only (L 717 to L
    720).

## Still open
What the protocol does not cover is listed in section 6 of outcome-paragraphs-other-tests.md and
section 2.4 of outcome-paragraphs-test-a.md. Nothing is claimed there. A later change to a reading
above goes in docs/deviations.md with its reason and what was known when it was made.
