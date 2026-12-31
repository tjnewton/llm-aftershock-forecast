# Deviations from preregistration v1 (tag prereg-v1)

Each entry: UTC time, change, reason, expected effect on the registered analyses.

- 2026-10-21T17:44Z. E2 literature queries keep only papers first available on or after each
  mainshock's origin date (Valency `start_date`). Reason: earlier papers cannot be about that
  mainshock. Effect: none on counts of relevant papers.
- 2026-10-21T20:43Z. E1 adapted-model runs are written to runs/extensions/, outside the
  registered forecasters' invalid-sample penalty pool. Reason: E1 is a descriptive extension
  (section 11), not a registered forecaster. Effect: registered scores are unchanged by E1.
- 2026-10-21T23:00Z. API budget raised by Tyler to about $200 total; runner spend guard 140 ->
  195 USD and spend accounting now includes nested run folders. Effect: none on scoring.
- 2026-10-21T23:00Z. E3 extended exploratory set (docs/adr/0012-e3-extended-set.md): 40
  further sequences (39 after one unretrievable event) with an official forecast, own config and snapshot, scored with the frozen
  code. Reason: the registered official-forecast comparison rests on two sequences. Effect: none
  on registered analyses; E3 results are reported as exploratory.
- 2026-10-22T00:05Z. Live round 2 for Panama (runs/live-panama-2, tag live-panama-2): the same
  procedure as live-panama-1 on a refetch (snapshot 20261022T0001Z); no newer official version
  existed, so the matched item repeats round 1's, and the strict item's windows open
  2026-10-22T01:00Z. Outputs SHA-256
  84b02c81f7870231aa321fc49cb0e06d1b7013de017cbb5b202bd8336e8b1079, hashed 00:05:19Z. No new
  M>=6 sequence with an OAF product appeared after 2026-10-14. Effect: none on registered
  analyses; prospective record only.
  The tag was created before a rebase onto a Windows status commit, so it points to
  781d2c8, a twin of main's 44ae96f with identical files (calls.jsonl SHA-256 as above); tag
  rules forbid moving it.
- 2026-10-22T04:50Z. E1a (exploratory): the E1 recipe on a larger training set (ComCat M>=6.0
  instead of 6.5, same years and rules: 1,505 sequences, 9,030 rows), AutoScientist with E1's
  best hyperparameters and one iteration (time). E1d (Olmo base) skipped: Adaption does not
  offer that model. Effect: none on registered analyses; descriptive only.
- 2026-10-22T04:50Z. Combined forecast (exploratory, rule fixed before scoring): equal-weight
  average of each Claude model's quantile-averaged valid samples and the official quantiles.
- 2026-10-22T10:20Z. E2 method on E3's six M>=6 sequences (data/raw/literature/e3/; one shared
  "Nikolski Alaska earthquake 2026" query for the three Nikolski events, from the earliest
  origin): no paper about any of these mainshocks (all matches weak and about other events), so
  the contamination covariate is zero for every E3 sequence screened.
- 2026-10-22T11:40Z. Adaption replicates (exploratory): two more runs on the E1 data (e1r1,
  e1r2; e1r2 on a re-upload of the same file, since Adaption allows one run per dataset at a
  time) and one more on the E1a data (e1ar2), all with E1's best hyperparameters and one
  iteration, so data size and run-to-run variation can be separated. Effect: none on
  registered analyses.
- 2026-10-22T11:40Z. Outcome-aware adaptation (exploratory; laf.outcome_training): outcome
  catalogs to day 60 for the 515 E1 training sequences (2010-2025, no benchmark sequence).
  Candidates are the ETAS refit transformed by a rate factor and a spread factor on the
  log(x + 1) scale, scored by the registered log-scale quantile score against realized counts.
  E1b: preference pairs (best candidate chosen, the untransformed refit rejected), Adaption
  alignment training. E1c: SFT on the single best global transform (recalibrated ETAS). The
  same fitted transform applied to the ETAS refit on benchmark cells is a non-LLM baseline
  (`etas_recal`), which separates recalibration from anything an LLM adds.
- 2026-10-22T12:05Z. Result of the recalibration fit: on the 3,090 E1 training items the best
  global transform of the ETAS refit is the identity (k = 1, s = 1; mean log-QS 0.323), so the
  refit is already calibrated within this family; the `etas_recal` baseline and E1c (SFT on it)
  would equal ETAS and E1 and were dropped. E1b uses five preference pairs per item (the best
  candidate against the untransformed refit, unless it is best, and the worst candidates),
  15,450 rows, because Adaption alignment needs at least 12,000; one iteration.
- 2026-10-22T17:03Z. Provisional scores of live-panama-1 (results/live-panama-1_provisional.csv)
  from a refetch at the hackathon deadline (snapshot 20261022T1700Z), for the 1-day windows that
  had closed (matched and strict; no M>=5 aftershock in either). Reason: the live windows settle
  after the hackathon. Effect: none on the registered analysis; settled scores replace these.
- 2026-10-22T22:40Z (post-submission). The JSONL readers `runner._jsonl` and the frozen
  `analysis._jsonl` split on "\n" instead of `str.splitlines()`, which also breaks lines at
  U+0085/U+2028/U+2029 left raw inside JSON strings. Reason: the E1b e3all run could not be
  finalized (4 U+2028 in model text). Effect: none on registered analyses; no other tracked JSONL
  file contains these characters, so every existing record reads identically.
- 2026-10-29 (post-submission). Snooping guard for the Seismica phase (docs/adr/0013-data-splits.md,
  `laf.splits`): `analysis.cells` and `analysis.recount` (frozen at `scoring-v1`) now refuse
  sequences outside the development set until the tag `prereg-v2` exists, and `cells` refuses
  tables whose counts were sealed. Reason: no confirmatory outcome may be scored before the
  second preregistration. Effect: none on registered or E3 results; every sequence they use is
  development, and the functions return the same frames.
- 2026-10-30 (Seismica phase, exploratory). D2 prompt robustness on development items
  (docs/proposals/d2-prompt-robustness.md, approved by Tyler). A new prompt set, prompts/v2/
  with its own HASHES.json:
  - A and B are the p1 and p2 wording plus M3 quantiles, with the catalog from M3.0;
  - C is A with the catalog given as daily counts and the 20 largest events.

  Items for these runs are built at catalog floor 3.0 (items_m3.jsonl) and the runs go to
  runs/e3/d2-*. The registered prompts, prompts/HASHES.json and every registered items.jsonl
  are unchanged (tested). Effect: none on registered analyses.
- 2026-10-30 (Seismica phase). `analysis.llm_samples` (frozen at `scoring-v1`) validates v2 (D2)
  answers with their M3 quantiles; registered requests (p1, p2) keep the original targets.
  D2 runs go to runs/d2/, outside the registered `runs/*/` glob and runs/e3/. Effect: none on
  registered or E3 results.
- 2026-11-01 (Seismica phase). Speed only: `analysis.baselines` (frozen at `scoring-v1`) groups
  the fractile, bin and issue-catalog tables once instead of scanning them for every cell, and
  `forecast.poisson_mixture` (frozen) calls `scipy.special.pdtr`, the function
  `stats.poisson.cdf` evaluates, without the wrapper's per-call checks. Reason: baselines on the
  development snapshot took 27 s (now 4.6 s); they feed every scoring command and the live
  baselines record. Effect: none; all 3,780 baseline forecasts on 20261021T2300Z (quantiles,
  P(M>=6), cdf bytes, fractiles) are identical before and after.
- 2026-11-01 (Seismica phase). `laf.splits` (a frozen brake) adds the second gate: outcomes of
  confirmatory sequences stay sealed until the tag `prereg-v2-stop` (S recorded in
  config/live_stop.toml) and S + 90 days, besides the tag `prereg-v2` (prereg v2 section 5, ADR
  0018 decision 11, ADR 0013). Reason: no interim looks. Effect: none on registered or
  development results; the guard only refuses more.
- 2026-11-04 (Seismica phase). `laf.splits` (a frozen brake) hardens both gates: the tags
  `prereg-v2` and `prereg-v2-stop` must be annotated (a lightweight one is refused), the stop
  tag must descend from `prereg-v2`, and S must be epoch ms after the `prereg-v2` commit and
  within 400 days of it. Reason: the pre-freeze review found that S typed in seconds would open
  the second gate at once. The header comment of config/splits.toml (also frozen) now names both
  gates; no value changes. Effect: none on registered or development results; the guard only
  refuses more.
- 2026-11-11 (Seismica phase, before the tag `prereg-v2`). A new prompt set, prompts/v3/ with
  its own HASHES.json (docs/proposals/prereg-v2-revision.md, P1; decided after the mock review
  of the design, docs/reviews/mock-review-design.md):
  - v3A and v3B are v2A and v2B that also ask, per window, for the probability of at least one
    earthquake at M>=3, M>=4 and M>=5, beside the one at M>=6; the line on scoring names
    probabilities as well as quantiles. The context, the catalog and the nine quantiles are
    unchanged. There is no v3C.
  - A v3 answer without one of the four probabilities, or with one outside [0, 1], is invalid.
    Two warnings, never invalid: `incoherent_probabilities` (a probability at a larger magnitude
    above the one at a smaller magnitude) and `probability_outside_quantiles` (a probability
    outside the range its own answer's nine quantiles leave for it).

  Reason: in 71% of test A's official cells all nine M>=5 quantiles are zero, so the count score
  cannot tell forecasters apart there. The registered prompts, prompts/v2/, both existing
  HASHES.json files and every items file are unchanged (tested). Effect: none on registered,
  E3 or D2 results; nothing is sent with v3 until a run is approved.
- 2026-12-13 (Seismica phase). `.github/workflows/path-guard.yml` (a frozen brake) changes in
  three ways, after a security review:
  - `actions/checkout` is pinned to the full commit SHA of v4.4.0 instead of the tag `v4`.
  - The push job's checkout no longer keeps the token in the clone's git config.
  - The comment on its triggers is corrected. It said to remove the `pull_request` fallback
    once `main` carried the workflow (it has since 2026-11-24). But GitHub's default policy
    blocks `pull_request_target` on public repositories until an Actions policy allows it.
    Since 2026-12-03 all 16 such runs ended in `startup_failure`. So the fallback stays: since
    then it has been the only path guard on each pull request.

  The guard code, frozen-path list and rules are unchanged. Effect: none on any analysis; the
  guard checks the same things.
- 2026-12-15T17:38Z (Seismica phase). The Panama follow-up that preregistration section 4 sets:
  settled scores from a refetch of Panama alone (snapshot 20261215T1737Z), more than 21 days
  after the last window closed (2026-11-22T01:00Z). Reported separately from the registered
  tables, in two parts:
  - The 12 registered cells (four issue times, three windows), from the October batch answers.
    `runs/panama_settled/score.py` calls the frozen `laf.analysis` with the registered
    notebook's runs, models, seed and bootstrap size; only the outcomes come from the new
    snapshot, recounted in the same windows and circles. Catalog revisions since October
    changed the M>=5 count of three windows that had closed by then (2 to 1, 4 to 3, 1 to 2).
    Direct answers with the catalog minus the official forecast, in log-scale quantile score
    (above 0 is worse than official): Haiku 0.070 [-0.015, 0.139], Sonnet 0.013
    [-0.008, 0.034], Opus -0.003 [-0.063, 0.006]. No interval excludes 0.
  - The two live rounds, with `laf live-score` against official version 1792598462493:
    live-panama-1, whose settled scores replace the provisional ones of 2026-10-22 (the 1-day
    rows did not change), and live-panama-2, scored for the first time. The files keep the
    command's name, `_provisional`. The windows held 0 (day), 1 (week) and 2 (month) M>=5
    aftershocks. The official forecast scored better than all three models in the week window
    (0.087 against 0.117 to 0.159); in the day and month windows every difference was below
    0.02, in either direction.

  This is one sequence with overlapping windows, and an interval from four issue times is
  rough, so neither part supports a general claim. Effect: none on the registered results,
  which exclude Panama.

# Deviations from preregistration v2 (tag prereg-v2)

Each change after the tag `prereg-v2`, with its UTC time, reason and expected effect (prereg
v2 section 12). A change made after outcomes are unsealed is exploratory.

- 2026-12-03T17:13Z. The live reserves are doubled before the live start (L): Claude from $20
  to $40 and OpenAI from $25 to $50 a month (decision 18 and section 8's cost plan; the paid
  detector reads them from `LAF_CLAUDE_LIVE_RESERVE_USD` and `LAF_OPENAI_LIVE_RESERVE_USD`).
  Reason: from 2026-11-01 to 2026-12-03 the dry run issued 62 to 70 versions a month (41 to 56
  on primary sequences, 14 to 21 on secondary ones) against the plan's 42. At the plan's cost
  per issue ($0.21 Claude, $0.41 OpenAI) and the worst-case rule of `prospective.plan_calls`,
  gpt-6.1-sol would have missed the month's last primary issues, Opus 5.5's strict item would
  have missed in busy months, and the secondary half-reserves would have run out around the
  middle of every month. Decided by Tyler before L and before any outcome was unsealed. No
  code, prompt, item, baseline or analysis changes; the budget priority and the secondary
  half-reserve rule (decision 31) stay. Effect: few or no "missed: budget" items at the
  measured rates (S2, S5 and the secondary sequences gain cells); test B's definition is
  unchanged. Test A's batches keep room under the caps: OpenAI $150 less $50 leaves $100 a
  month in December and January (about $167 estimated, $209 with the 25% margin) and $50 in
  February, before gpt-5.1's 2027-03-01 deadline.
  Correction (2026-12-04T12:30Z): the last sentence used section 8's planned $167. The
  runners' estimates, which decision 20 uses and which already add 25%, are $269.29 for test
  A's seven gpt-5.1 batches (`laf openai run --dry-run`, 2026-12-04), or $274.30 with the
  forward-excluded gpt-5.1 batch and gpt-6.1-sol's descriptive batch. At a $50 reserve the
  OpenAI batch room before 2027-03-01 is $250 under decision 20's caps. Test A fits only if
  actual costs stay near the development rerun's 70% of the estimates. Tyler decides the
  remedy; it is logged as its own entry.
- 2026-12-04T12:33Z. The OpenAI cap for February 2027 is $150 instead of $100 (decision 20;
  section 8's caps; read from `LAF_OPENAI_MONTHLY_CAP_USD`). Reason: with the live reserve at
  $50 (the entry above), decision 20's caps leave $250 of OpenAI batch room before gpt-5.1's
  2027-03-01 deadline: $100 in December, $100 in January and $50 in February. The runners'
  estimates for the OpenAI batches are $274.30, test A's $269.29 of it. At $150 in February
  the room is $300. Decided by Tyler before any OpenAI batch was sent and before any outcome
  was unsealed. The same day he set the December cap to decision 20's $150 (it had been set
  equal to the reserve), which is not a deviation. No code, prompt, item, baseline or
  analysis changes; the caps from March 2027 ($50) stay. Effect: by the runners' estimates
  all of test A's batches (v3A, the sensitivity set, v3B and the unbuffered extras) can be
  sent before 2027-03-01. The spend is only what the batches actually cost; each batch is
  still approved with its estimate.
- 2026-12-07T10:25Z. The two OpenAI batches that are not test A, gpt-5.1 on the
  forward-excluded candidates (18 requests, $1.10 estimated) and gpt-6.1-sol's descriptive
  batch (90, $3.91), were sent before test A's remaining parts (the sensitivity set, v3B, the
  unbuffered extras), against section 8's "test A's batches first". Reason: December's
  remaining OpenAI room ($39.93) cannot hold test A's next part ($41.20), and from March 2027
  the $50 cap equals the live reserve, so these two have no room after February. Decided by
  Tyler (2026-12-06), with January for the sensitivity set and February for v3B and the
  extras. No code, prompt, item or analysis changes; the answers are unscored until both
  gates open. Effect: none on any result; test A keeps its registered order and its room.
- 2026-12-23T00:31Z. An audit of preregistration v2 against the code at the tag
  (`docs/reviews/prereg-v2-code-audit.md`, which quotes both texts for each point; its section
  numbers are used below) found test A's primary path built as registered, and the places
  below where the code and the text differ or where the text promises something that has no
  code yet. No confirmatory outcome has been read and no confirmatory score computed, so none
  of them has changed a number. Decided by Tyler (2026-12-23T00:31Z): "1 A, 2 A", on these
  options. 1 A: "one entry in docs/deviations.md now, by pull request [...]: the list above,
  and for each the reading the analysis will use. The missing pieces of section 3 are built
  before unsealing, on development data, each logged. Nothing on the live service changes."
  2 A, on four metadata counts on the collected batches ("They read ledger fields only (how
  many answers per item, stop reason, reported model name). They read no answer text and no
  outcome, but they do open files under runs/."): "I run them [...] and report the counts."
  Each reading is fixed by this entry, before any outcome is unsealed. No frozen file changes
  with it; each code change it names is made on development data before unsealing and gets
  its own entry. The live service is not changed.
  - 2.1, a released live issue without a baselines record. Section 6 says "Every released
    issue is scored" and section 5 that a delivered answer is "never excluded";
    `live_scores.py:122-123` skips such an issue whole. The answers are sealed and pushed
    before the baselines run, so the case can arise. Reading: the issue's matched item is
    scored on the primary probability score, which needs only the answers, the official
    probability and section 7's log 2 rule, and it counts in test B if it is on time. Its
    cells are absent from S3 and S4, which compare with the baselines, and its strict item,
    which is scored against the baselines only, is not scored. The issue is listed. Needs
    code. So far all 26 issues have their baselines.
  - 2.2, a matched live cell whose official version does not pass the event check in the
    outcome snapshot. `live_scores.py:152-154` then finds no published probability, drops the
    cell and lists it nowhere; section 5 says late, missed and failed items "are listed with
    reasons". The usual cause would be a mainshock magnitude revised after the issue: the
    check rejects a version whose `magMain` is more than 0.25 from the event's magnitude
    (`oaf.py:207-208`). Reading: the event check is applied once, when the issue is built, as
    in the retrospective part. A version that passed it then stays the matched version, and
    its cell is scored against the probability that version published, read from the
    version's product in the outcome snapshot's fresh fetch (section 5: "Sequences with
    origin at L or later come from the fresh fetch alone"). A cell whose published
    probability cannot be read there is listed with that reason. Needs code.
  - 2.3, "never backfilled" (section 5). If a scheduled version's first try fails before its
    folder is made and the next new version is a duplicate or invalid, `live.py:53` builds the
    older version then. Reading: as built. The push receipt alone decides whether its matched
    item is on time; its strict item's windows start after the build, as in any issue, and
    are scored as usual. The issue is reported as issued late. It has not happened: the live
    branch holds 26 issues and the detector's log 26 published detections.
  - 2.4, exclusion decisions. Section 4 takes a prospective mainshock's magnitude "at first
    detection", and the detector decides inclusion then. Only an inclusion is published
    (`live_watch.py:373`); an exclusion is kept in the detector's local state. Reading: the
    first decision governs. If that state is ever restored from a backup, each decision made
    again afterward is checked against the first one in the detector's log, and the restore
    is logged here. No restore has happened.
  - 2.5, "Prospective sequences have origin in [L, S]" (section 5). The detector and S use the
    origin at first detection (`live_watch.py:137-142`); the analysis uses the origin in the
    first scored item (`confirmatory.py:687-688`). Reading: the origin at first detection, as
    published in the sequence's inclusion record, governs. A sequence with an inclusion
    record belongs to the prospective part and to no other, so a revised origin cannot put
    it in both parts or in neither (section 5: "A sequence belongs to exactly one part").
    Needs code.
  - 2.6, an OpenAI response delivered with HTTP 200 whose body reports the status `failed`,
    an error without an answer. `openai_runner.py:350-351` records it as a delivered answer,
    and the live call does the same, so it would be scored log 2 and never sent again. The
    text says otherwise: "only a failure to deliver an answer is a transport error"
    (section 7), and "Failed" means "no answer was delivered (an error, or no reported
    model)" (section 5). Reading: such a response is a transport error. In the retrospective
    runs it is sent again under section 7's rule ("retried, up to 10 attempts"); in the live
    arm it is listed as failed. A response cut off or refused is a delivered answer, as
    built. Needs code if any such row exists; their number is one of the four counts and is
    reported whatever it is.
  - 2.8, the live ETAS refit. ADR 0010 uses the minimum magnitude that the matched official
    version's fractiles reveal; the live issue rows do not carry it (`live.py:66-80`), so the
    live refit always takes the date rule. Reading: as built. The sealed live ETAS baselines
    stand and the paper says so. It touches the ETAS contrasts only, not tests A or B.
  - 2.9, settling. Section 4: "A cell is primary once its window closed at least 21 days
    before the outcome snapshot". The code counts the 21 days back from the end of the
    sequence's catalog, the earlier of the snapshot and 90 days after the mainshock
    (`usgs.py:215`, `outcome.py:179-181`; the live cells follow the same rule), and section 5
    agrees with the code: the fresh fetch gives "the catalog end that decides settling".
    Reading: as built: a window must end at most 69 days after the mainshock (88 for the
    2-day sensitivity analysis). The five scheduled issues keep every cell as long as a
    version's windows start within about three days of its information cutoff. A first
    version issued later than about 38 to 41 days after the mainshock (by the month's length)
    loses its month cell, then its week cell (about day 62) and its day cell (day 68). The
    rule reads no outcome and is the same for every forecaster; the number of cells it
    removes is reported with the results.
  - Promised, not built yet (the audit's section 3); each is built before unsealing and
    logged then: the attrition of sequences and cells (section 4); the trimmed mean, median
    and hierarchical model for test B's two-part set, and the sensitivity and scoring tables
    for its prospective answers (section 6); invalid rates by stratum and by M>=5 event for
    the prospective answers, and the rates of the two probability warnings (section 7); the
    on-time share by slot (section 5); the outcome fetch for a sequence whose preferred ComCat
    ID changed (`usgs.py:192-193` stops on it; section 4 matches identities through
    associated IDs); and a check that makes `laf probe` refuse confirmatory mainshocks
    (decision 49). Until that check exists no probe is run.
  - The four counts (2 A) are made by `docs/reviews/audit_counts.py`, whose header lists every
    field it keeps: fields of the request ledgers and of the result rows other than the
    answer and its token usage, and, for the fourth count, two columns each of two frozen
    input tables. It prints how many succeeded rows each request and item has, the delivered
    rows whose stop reason is not an expected one (the expected ones are not split, so the counts of
    cut-off and refused answers stay unseen), and the reported model names. The fourth count opens
    two tables of each frozen snapshot under `data/processed`, which option 2 A's text did not name.
    Tyler approved it separately (2026-12-23): "count 4 yes", on the question put to him as the
    validity and error fields of the official-forecast table and the minimum-magnitude fields of the
    baseline-forecast table, with no model answer and no outcome. The script reads those four
    columns only (`valid`, `error`; `min_mag`, `min_mag_source`). Their results, and anything they
    change above, go in a later entry.
  The audit's sections 2.7 and 2.10 are points of wording with no effect on the analysis.
- 2026-12-25T20:30Z. Live arm, operations (section 5; runbook section 7). An outage stopped the
  detector between the polls of 16:44Z and 20:31Z and left its local state file without content,
  so it could not restart. In place of the nightly backup, which was 12 hours older, the state
  was rebuilt from the detector's own log (the versions already seen, the time of the last good
  poll) and from the inclusion decisions already published on the live branch; the exclusions
  keep the reason logged at first detection. The frozen code read the rebuilt state on a copy
  before it was put in place. Decided by Tyler (2026-12-25). No code, prompt, item or analysis
  changed, and nothing was forecast, repeated or scored by the repair: the live branch, not the
  local state, decides what is already issued. The detector's first poll looked back to the last
  good poll and found no new version, so no scheduled issue was missed. The last line of the
  log before the outage (141 bytes, the size of a failed-poll line) was not written to disk and
  is lost. Effect: none on any forecast or result; the gap in polling is reported with the others.
- 2026-12-27T20:00Z. The four metadata counts of the entry of 2026-12-23T00:31Z, made once by
  `docs/reviews/audit_counts.py` (run 2026-12-27T20:00Z, as merged). They read no answer text,
  no token usage and no outcome. They cover the eleven retrospective batches collected so far
  (2,553 requests) and the three frozen snapshots; test A's batches 8 to 10 and the live arm are
  not in them. No reading of that entry changes, and no deviation follows from them.
  - Answers per item: each of the 2,553 requests has one result, all succeeded. Every item in
    the request ledgers has exactly three answers per model and prompt: `gpt-5.1` 478 items (472
    of the candidate snapshot and 6 of the forward-excluded sequences), `claude-opus-4-6` 127
    (121 and 6), `claude-opus-5-5` 71 under each of v3A and v3B, `claude-sonnet-4-6` 74,
    `gpt-6.1-sol` 30. No request was answered twice and no two answers share the key the
    analysis pools on. An item that was never sent would not show in these counts.
  - Stop reasons: no answer has one outside the four expected (complete, cut off, refused). How
    the answers divide among those four was not looked at. So no row of the kind described in
    2.6 exists in these batches; the reading stays for the batches and live calls still to come.
  - Reported model: every answer names the model that was requested.
  - Frozen inputs, official versions: the event check accepted 11,625 of 11,747 versions in the
    candidate snapshot (119 rejected for a mainshock magnitude more than 0.25 from the event's,
    3 for a circle centered too far from the epicenter), all 165 in the forward-excluded
    snapshot, and 348 of 379 in the supplementary snapshot (31 rejected, all for the magnitude).
    That is 1.0% and 8.2% of the versions; section 1 gives about 1% of issue times.
    The check works as registered; the rejections also show that the case in 2.2 can arise.
  - Frozen inputs, ETAS refit: the simulated minimum magnitude is at most 3.4, so the undefined
    case of a minimum above 5 (the audit's part 6) does not occur. All 3,317 rows of the
    forecast tables took the date rule; no matched official version revealed a minimum. The
    retrospective refit therefore used the same rule as the live one (2.8).
- 2026-12-30T11:18Z. Live arm, a second "first" forecast after a magnitude revision (section 4's
  issue times; section 6, test B and S5). The live sequence us7000u76p had its forecasts for the
  first version, day 1, day 3 and day 7. USGS then revised its mainshock from M5.6 to M5.3 (its
  catalog: 2026-12-27T23:14Z). The event check rejects an official version whose mainshock
  magnitude is more than 0.25 from the catalog's (`oaf.py:207-208`), so the earlier versions
  stopped counting as valid, and at the next new version (2026-12-28T22:38Z, day 10) the detector
  took that one for the first valid version and issued a forecast. Its push receipt is 1,036 s
  before its matched window opens, so it is on time. The cause is inferred from the detector's
  log (M5.6 at the earlier detections, M5.3 at this one) and the code; the version files were not
  opened. The service did what is frozen. The protocol applies the schedule "in real time" and
  does not say what happens when a version's validity changes later; reading 2.2 of the entry of
  2026-12-23T00:31Z keeps the earlier forecasts but does not mention an extra one.
  - Decided by Tyler (2026-12-30T11:18Z): "A", on this option: "the extra forecast does not count
    in test B or in the test on our own windows (S5). It is listed with its reason, and one added
    row shows test B with it included. This carries reading 2.2 through: the first version stays
    the one of 12-18, and day 10 is no target." The other option was to count it like any other
    forecast, as the frozen code would. The choice was made knowing that the forecast is on time,
    so it leaves out one that would otherwise count; no answer, score or outcome was looked at.
  - The rule holds for every later case of the same kind: a sequence's second forecast for a
    slot it already has one for, issued because a magnitude revision made the earlier version
    invalid. S2 to S4, which are computed on the same live items, follow test B.
  - Effect: one of the 36 live issues so far is affected, and no other sequence has two
    forecasts for one slot. The code is written on development data with the code for 2.2, before
    unsealing, and gets its own entry. The live service is not changed.
- 2026-12-30T11:34Z. Code for reading 2.2 (entry of 2026-12-23T00:31Z) and for the extra forecasts of the
  entry of 2026-12-30T11:18Z, in `laf.live_scores` and `laf.confirmatory`. Written and tested on
  development data and synthetic issues; no live answer, score or outcome was read.
  - Reading 2.2: a matched version the event check rejects in the outcome snapshot is scored
    against the probability in its own product in the fresh fetch. If that cannot be read, the
    cell is left out and `live_items_*.csv` lists it with that reason (new column `reason`).
  - Extra forecasts: an issue is extra if the ADR 0004 schedule, applied to the sequence's own
    issues, does not pick it and an earlier issue of the sequence had another mainshock
    magnitude. It is left out of test B, S2 to S4 and S5, and listed with both magnitudes. When
    there is one, the row "B with extra forecasts" gives test B with it included. A first
    forecast that came late, or one after a revision that fills an empty target day, counts.
  - The invalid-answer rates and the on-time table still cover every released issue.
  Effect: none on any number so far; nothing prospective has been scored.
- 2026-12-30T22:21Z. Code for readings 2.1, 2.5 and 2.6 (entry of 2026-12-23T00:31Z), in
  `laf.live_scores`, `laf.outcome`, `laf.openai_runner` and `laf.cli`. Written and tested on
  development data and synthetic issues; no live answer, score or outcome was read.
  - Reading 2.1: a released issue without a baselines record keeps its matched item on the
    primary score, so it counts in test B if it is on time. It has no cell in S3 and S4, and its
    strict item is not scored. `live_items_*.csv` lists both items with that reason.
  - Reading 2.5: the origin in the sequence's inclusion record decides whether it lies in [L, S],
    in the tests and in the list of missed issues. The outcome snapshot takes every sequence
    with an inclusion record from the fresh fetch and never from a frozen snapshot, so such a
    sequence cannot also be in the retrospective part. Sequences are matched by the IDs on the
    live branch (folder name and tracking key).
  - Reading 2.6: an OpenAI response with the status `failed` is a transport error. In a batch it
    is recorded as an error with its token usage, and `--retry` sends it again; in the live arm
    it is listed as failed and not scored. None exists in the eleven batches collected so far
    (entry of 2026-12-27T20:00Z).
  Effect: none on any number so far; nothing confirmatory has been scored. The live service is not
  changed.
- 2026-12-30T23:51Z. Six of the eight pieces listed as "promised, not built yet" in the entry of
  2026-12-23T00:31Z. Written and tested on development data and synthetic issues; no live answer,
  score or outcome was read. The attrition of sequences and cells, and the sensitivity and scoring
  tables for test B's prospective answers, are still to be built.
  - Test B's row carries the trimmed mean, the median and the hierarchical model on its two-part
    set (section 6), without a verdict. Two readings:
    - The 95% intervals of the trimmed mean and the median resample the retrospective and the
      prospective part separately, each at its own size, as test B's mean does (section 6:
      "Test B resamples its retrospective and prospective parts separately"). If a part has
      fewer than two sequences, all are resampled together, as for the mean. Section 6 says of
      these two only "with bootstrap intervals". Decided by Tyler (2026-12-30T23:50Z): option
      A, "The lead changes these intervals to resample each part separately, as the primary test
      does."
    - The hierarchical model is fitted to both parts together, without a term for the part: the
      registered formula has none.
  - Invalid answers by stratum and by whether an M>=5 earthquake occurred are also counted for the
    prospective answers of B and S2 (section 7), over those tests' own cells.
  - The rates of the two probability warnings (section 7) stand beside the invalid rates. Their
    denominator is the valid answers, because only a valid answer is checked for them.
  - The on-time share by slot (section 5; reading 13 of ADR 0019) covers the released matched
    items: primary sequences, and beside them all sequences. A version rejected after its issue
    keeps its slot, and an extra forecast (entry of 2026-12-30T11:18Z) has a row of its own.
  - The fetch accepts a sequence whose preferred ComCat ID changed if the event document lists
    the old ID among its associated IDs (section 4); the tables keep the old ID throughout.
  - `laf probe` refuses any mainshock that is not development data (decision 49), before and
    after unsealing.
  Effect: none on any number so far; nothing confirmatory has been scored. The live service is not
  changed.
- 2026-12-31T00:59Z. The attrition of sequences and cells (section 4: "that attrition is reported"), one of
  the two pieces the entry of 2026-12-30T23:51Z leaves open, in `laf.attrition`. Written and tested
  on development data and synthetic issues; no live answer, score or outcome was read.
  - `confirmatory_attrition_*.csv` gives, per arm and model, the sequences and cells of the test
    set, how many are scored, the delivered answers per scored cell, and the losses by reason.
    `confirmatory_attrition_cells_*.csv` lists every lost cell and sequence.
  - Batches: every cell of the official versions of the model's clean M>=5 set. A cell is lost
    because its window is not settled, no probability was published, no answer was collected, or
    every answer failed; a whole sequence, because it has no valid official version or issue.
  - Live arm, for B and S2: every matched cell of the sequences included as primary with origin in
    [L, S], lost also when it was not on time or is an extra forecast. Scheduled versions never
    issued stay in `live_missed_*.csv`.
  The count changes nothing that is scored. The sensitivity and scoring tables for test B's
  prospective answers are still to be built. Effect: none on any number so far.
- 2026-12-31T12:20Z. The sensitivity and scoring rows with test B's prospective answers, from the last
  of the eight pieces of the entry of 2026-12-23T00:31Z. What that piece still lacks is named below.
  Written and tested on development data and synthetic issues; no live answer, score or outcome was
  read.
  - `confirmatory_sensitivity_live_*.csv` gives test B on its two-part set and S2, as estimate and
    bound without a verdict: both clean rules, the 3 forward-excluded candidates, valid answers
    only, the whole-answer and worst-case rules, the 2-day settling rule, one-sided 0.025, the
    strata, the clips at 0.0001 and 0.01, the Brier score and the region radius x0.5 and x1.5.
    The tables of the batches stay as they were. Four readings:
    - B resamples its two parts separately in every row, as in the test (section 6).
    - The clean rules and the excluded candidates change B's retrospective part only: every
      prospective sequence starts after the models' release.
    - The margins 0.05 and 0.10 have no rows: they change a verdict, and B and S2 carry none.
      v3B has none either: the live arm asks v3A only.
    - At x1.5 a live issue counts only if the outcome tables hold its issue time and mark its
      catalog query as covering that circle, the rule of the batches.
  - Not built for the prospective answers, because the protocol does not say how they apply there:
    the non-overlapping subset, the as-of catalog match, the cluster-block bootstrap together with
    two separate parts, and the count scores. The decision is Tyler's.
  - Not built for them either: the diagnostics of the count quantiles (how often each log floor
    binds, the cells above the 97.5% quantile, N-test, PIT, information gain per earthquake), which
    still cover the batches only.
  Effect: none on any number so far; nothing confirmatory has been scored.
- 2026-12-31T12:29Z. The four sensitivity analyses that the entry before this one leaves open
  for test B's prospective answers. Written and tested on development data and synthetic issues; no
  live answer, score or outcome was read. The protocol lists the analyses but does not say how they
  apply to a live issue; these readings are ours, not the protocol's. Decided by Tyler
  (2026-12-31T12:25Z, "yes to all three entries"):
  - The non-overlapping subset: a live issue is named by the scheduled slot it fills, as in the
    on-time table. An issue that fills no slot keeps its day window only.
  - The as-of catalog match: the count of M>=5 aftershocks is taken from the catalog the model was
    shown in that live issue, against the count in the official version it is matched to.
  - The cluster-block bootstrap: neighbors are joined over test B's whole set (section 6:
    "mainshocks of a model's set"), so a cluster can hold sequences of both parts. In this row the
    two parts are therefore not resampled separately.
  - The count scores (six rows), with two readings. The live record keeps nine quantiles of the ETAS
    refit and not its full distribution, so in the row "full distributions" the nine stand in for
    it; this can change only the penalty of an invalid answer. And that penalty is the worst
    baseline's score (section 7), so an issue published without its baselines record is left out of
    these six rows; `live_items_*.csv` lists it with that reason.
  Effect: none on any number so far; nothing confirmatory has been scored.
- 2026-12-31T18:55Z. The diagnostics of the count quantiles for the prospective answers
  (section 6), which the entry of 2026-12-31T12:20Z names as not built, in
  `laf.sensitivity.live_diagnostics`. Written and tested on development data and synthetic issues;
  no live answer, score or outcome was read. The protocol lists the diagnostics but does not say how
  they apply to a live issue; the three readings are ours. Decided by Tyler
  (2026-12-31T18:46Z, "diagnostics yes").
  - `confirmatory_diagnostics_live_*.csv` gives, per forecaster at M>=5, how often each log floor
    binds, the cells above the 97.5% quantile, N-test failures, the PIT's KS distance and the
    information gain per earthquake, computed as for the batches, whose table stays as it was.
  - The live forecasts have a table of their own and are not pooled with the batches.
  - The cells are those of test B's prospective part and of S2. A model's forecasts are its wholly
    valid answers on its own cells; the official forecast and the baselines count once per cell of
    either model. The official quantiles are read from the matched version's own product; a cell
    where that cannot be read has no official forecast here and no information gain.
  - An issue published without its baselines record keeps the model's and the official forecasts and
    has no baseline ones.
  Effect: none on any number so far; nothing confirmatory has been scored.
