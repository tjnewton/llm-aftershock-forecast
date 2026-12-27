# Audit 3: models, settings and budget in preregistration v2 against the collection code

Scope: `docs/preregistration-v2.md` section 3 (lines 267-322), section 8 (lines 754-798), the
model-related parts of section 9 (from line 799) and the entries of section 13 (from line 933)
that restate them. Lines from sections 1, 5 and 7 are included only where section 3 or 8 points
to them (the 800-event limit, the budget priority, the retries).

Read in full: `src/laf/runner.py`, `openai_runner.py`, `providers.py`, `prompts.py`,
`schemas.py`, `pilot.py`, `items.py`, `prospective.py`; the paid commands of `cli.py`;
`prompts/v3/*`, `prompts/HASHES.json`, `prompts/user_context.txt`,
`prompts/catalog_section.txt`; `docs/model-registry.md`; ADR 0014 and ADR 0005; the v2 section
of `docs/deviations.md` (lines 155-202); `ops/deploys.md`. Read in part: `confirmatory.py`
(lines 383-462, 802-837), `d2.py` (lines 1-75), `live_scores.py` (lines 40-135, 207-235),
`live_watch.py` (lines 157-184, 430-440), `probe.py` (lines 1-80), `freeze.py` (lines 20-30,
87-101, 135-150). Nothing under `runs/` or `data/` was opened, nothing was run.

Quoting: a quote that spans lines in its source is joined with single spaces, its line range
given; " / " between two code quotes separates consecutive source lines; leading indentation
is dropped.

## Result in short

- No unrecorded mismatch on the request path. Every model ID, clean date, effort, thinking
  setting, output cap, k, prompt file and schema in the code equals the registered text.
- `git diff prereg-v2 HEAD -- src prompts config` shows one added file
  (`config/sequences_supplementary.toml`); `git log prereg-v2..HEAD -- src prompts config
  pyproject.toml uv.lock` shows one commit (b6b3a0ca). The code that could have sent the
  batches after the tag is the tagged code. The live service runs ba1eced2 (`ops/deploys.md:11`).
- The SHA-256 of the five files in `prompts/v3/` and of `prompts/user_context.txt` and
  `prompts/catalog_section.txt` in the worktree equal the values in `prompts/v3/HASHES.json`
  and `prompts/HASHES.json` (computed with `sha256sum`).
- Three budget items differ from section 8; all three are recorded in `docs/deviations.md`.
- Four promises have no code behind them and rest on the author's procedure (rows 35, 41, 48b
  and the cap schedule of row 47), and one decision has no guard (row 61).
- Twelve behaviors on the request path are not mentioned in the preregistration (U1 to U12
  below). None changes what a model was asked. U3 and U5 could change which answers are
  counted and how; they need the author's check of the ledgers, which this audit may not open.

## Table of rows

Verdicts: MATCH, MISMATCH, NOT BUILT, UNCLEAR. "recorded" means a deviation that
`docs/deviations.md` already holds.

| # | Prereg line(s) | Promise | Code or file | Verdict |
|---|---|---|---|---|
| 1 | 270 | Model `gpt-5.1-2025-11-13` (OpenAI), reasoning effort `medium`, role A | `openai_runner.py:41`, `cli.py:231`, `confirmatory.py:403`, `confirmatory.py:414` | MATCH |
| 2 | 270 | gpt-5.1 cutoff 2024-09-30, clean from 2025-01-01 | ADR 0014 line 42; `confirmatory.py:386` | MATCH |
| 3 | 271 | Model `claude-opus-5-5`, no `thinking` field, effort `high`, role B | `providers.py:31-38`, `providers.py:79-80`, `runner.py:119-127`, `runner.py:164`, `confirmatory.py:670` | MATCH |
| 4 | 271 | Opus 5.5 cutoff Jun 2026, clean from 2026-10-01 | ADR 0014 line 25; `confirmatory.py:390` | MATCH |
| 5 | 272 | Model `claude-opus-4-6`, `thinking: {"type": "adaptive"}`, effort `medium`, role S1 | `providers.py:32`, `providers.py:79-80`, `confirmatory.py:406` | MATCH |
| 6 | 272 | Opus 4.6 cutoff Aug 2025, clean from 2025-12-01 | ADR 0014 line 27; `confirmatory.py:387` | MATCH |
| 7 | 273 | Model `gpt-6.1-sol` (OpenAI), reasoning effort `high`, role S2 | `openai_runner.py:41`, `cli.py:231`, `confirmatory.py:414`, `confirmatory.py:670` | MATCH |
| 8 | 273 | gpt-6.1-sol cutoff 2026-04-30, clean from 2026-08-01 | ADR 0014 line 40; `confirmatory.py:389` | MATCH |
| 9 | 273 | gpt-6.1-sol has no dated snapshot; each response's reported model is logged | `openai_runner.py:243` | MATCH |
| 10 | 274 | Model `claude-sonnet-4-6`, adaptive thinking, effort `low`, role D | `providers.py:33`, `providers.py:79-80` | MATCH |
| 11 | 274 | Sonnet 4.6 cutoff Jan 2026, clean from 2026-05-01 | ADR 0014 line 26; `confirmatory.py:388` | MATCH |
| 12 | 276-278 | The cutoff column uses each vendor's own term | ADR 0014 lines 23 and 38 | MATCH (documents only) |
| 13 | 280 | No sampling parameters | `providers.py:72-81`, `openai_runner.py:58-68`; `tests/test_providers.py:11-15` | MATCH |
| 14 | 280 | No tools | same | MATCH |
| 15 | 280 | No prefill | `providers.py:76`, `openai_runner.py:61` (one user turn) | MATCH |
| 16 | 280 | No server-side fallbacks | `providers.py:72-81` | MATCH |
| 17 | 281 | The JSON schema `prompts/v3/schema_direct.json` | `prompts.py:131-137`, `runner.py:177`, `openai_runner.py:124`, `prospective.py:66` | MATCH |
| 18 | 281 | Strict where the API supports it | `openai_runner.py:64`; `providers.py:77` (no strict field in the Claude request) | MATCH |
| 19 | 281-282 | An explicit effort | `providers.py:77`, `openai_runner.py:62` | MATCH |
| 20 | 283 | Base URLs pinned to the official APIs | `providers.py:62`, `providers.py:66`, `openai_runner.py:35`, `openai_runner.py:52` | MATCH |
| 21 | 283-284 | `response.model` and `usage` logged for every call | `runner.py:486`, `runner.py:489`, `openai_runner.py:243`, `openai_runner.py:246`, `providers.py:130`, `providers.py:133` | MATCH |
| 22 | 284-285 | Batches: a reported model other than the requested ID makes the answer invalid | `d2.py:38-39`, `d2.py:46-49` | MATCH |
| 23 | 285-286, 316-321, 990-991 | Live: the first mismatched reported model stops that model's accrual from that issue on; earlier answers stand; later ones are listed | `live_scores.py:54-69`, `live_scores.py:131-134`, `live_scores.py:231-233` | MATCH (see U7) |
| 24 | 287, 1005-1006 | Prompt `v3A` is the scored prompt; hashes in `prompts/v3/HASHES.json` | `runner.py:123`, `runner.py:132`, `prospective.py:31`, `cli.py:730`; file hashes equal | MATCH (see U4) |
| 25 | 289-291 | v3A asks nine quantiles at M>=5, 4, 3 and four probabilities, and shows the catalog from M3.0 | `prompts/v3/task_direct_A.txt:3-10`, `prompts/v3/schema_direct.json:51-71`, `prompts.py:23`, `prompts.py:104`, `runner.py:126`, `cli.py:711`, `prospective.py:30` | MATCH |
| 26 | 291-292 | v3A is v2A plus three probabilities; context, catalog and quantile lines unchanged | diff of `prompts/v2` and `prompts/v3`; `tests/test_d2_prompts.py:199-202` | MATCH |
| 27 | 292-294 | One line of the system prompt changed | `prompts/v3/system_A.txt:13-14` | MATCH (note below the table) |
| 28 | 297-298 | `v3B` is run by the A and B models only | `confirmatory.py:802`, `confirmatory.py:817-818` | MATCH |
| 29 | 311, 948 | k = 3 per item | `runner.py:124`, `runner.py:133`, `runner.py:142`, `openai_runner.py:113`, `prospective.py:29` | MATCH |
| 30 | 311 | The three requests of an item (the text names no difference) | `runner.py:156-159`, `runner.py:181-194`: identical parameters, the sample index only in `custom_id` | MATCH |
| 31 | 312 | Output cap 32,000 tokens, batch or live | `runner.py:21`, `runner.py:179`, `openai_runner.py:42`, `openai_runner.py:115`, `prospective.py:32`, `prospective.py:69-71` | MATCH |
| 32 | 312 | Live Claude calls stream; OpenAI calls do not | `prospective.py:123-125`, `providers.py:118-122`, `openai_runner.py:214` | MATCH |
| 33 | 27 | The prompt lists at most 800 events, with daily counts beyond that | `items.py:15`, `items.py:133-134`, `items.py:159`, `prompts.py:48-59` | MATCH |
| 34 | 316-317 | A withdrawn model: accrual stops, tests use what accrued | live: an error is a failed call (`live_scores.py:48-51`); batches: retried, then listed (`runner.py:343-370`) | MATCH |
| 35 | 314-315, 802 | All test A forecasts are generated by 2027-03-01 | no code | NOT BUILT (procedural) |
| 36 | 745-749 | Retrospective transport errors are retried, up to 10 attempts, unchanged, checked against the ledger hash, as `-retry2` to `-retry10`; an answer is never resent | `runner.py:335`, `runner.py:343-370`, `cli.py:734-737`, `cli.py:1523-1524` | MATCH |
| 37 | 749-751 | A retried error that a later attempt answered drops out | `d2.py:58-61`, `d2.py:64-65` | MATCH |
| 38 | 755-756 | Claude spend capped per calendar month (`LAF_CLAUDE_MONTHLY_CAP_USD`), OpenAI separately (`LAF_OPENAI_MONTHLY_CAP_USD`) | `runner.py:22`, `runner.py:298-316`, `runner.py:405`, `openai_runner.py:36`, `openai_runner.py:166-167`, `openai_runner.py:259` | MATCH (UTC month; the values are in the environment, not read) |
| 39 | 758, 422-424 | Live calls spend only a fixed live reserve per provider | `prospective.py:156-177`, `live_watch.py:176-177`, `live_watch.py:438` | MATCH |
| 40 | 498-502, 947 | If the reserve binds: Opus 5.5 matched, Opus 5.5 strict, then gpt-6.1-sol; a group runs if its worst case fits; misses are listed as "missed: budget" | `prospective.py:28`, `prospective.py:90-108` | MATCH |
| 41 | 757 | Every retrospective batch is approved by Tyler with its cost estimate | `cli.py:739`, `cli.py:1526-1530` (the estimate is printed; no approval step) | NOT BUILT (procedural) |
| 42 | 503-506, 996-997 | Secondary sequences use only the first half of a provider's monthly reserve | `live_watch.py:157`, `live_watch.py:176`, `prospective.py:176` | MATCH |
| 43 | 759-761 | Each batch's own estimate, with a 25% margin | `openai_runner.py:185-203`, `runner.py:198-227` | UNCLEAR |
| 44 | 762-766 | The batches of the plan: gpt-5.1 v3A on 175 and v3B on 89; Opus 5.5 v3A and v3B; Opus 4.6; gpt-6.1-sol; Sonnet 4.6 | `confirmatory.py:805-837`, `runner.py:119-145`, `cli.py:222-223` | MATCH (the dollar amounts and counts are not verified) |
| 45 | 767-769 | Live cost per issue: two items, k = 3, both live models; worst case $3.89 and $1.94 | `prospective.py:79-87` with `providers.py:23` and `openai_runner.py:41` | MATCH (arithmetic: 6 answers of 32,000 output tokens are $3.84 and $1.92 before input) |
| 46 | 770-772, 959-960 | Claude $200 with a $20 live reserve; OpenAI with a $25 live reserve | environment variables; `runner.py:282-289` | recorded (`docs/deviations.md:160-162`) |
| 47 | 770-772, 968-970 | OpenAI cap $150 to January 2027, $100 in February, $50 after | one environment variable, no schedule in code (`openai_runner.py:36`) | recorded for February (`docs/deviations.md:182-183`); the schedule itself NOT BUILT (set by hand) |
| 48 | 773-776 | Order: test A's batches first | no code | recorded (`docs/deviations.md:194-197`) |
| 48a | 776-777, 926 | Confirmatory batches run after the tag | `cli.py:29-35`, `cli.py:762`, `cli.py:1529` | MATCH |
| 48b | 777-778 | B's batches on the supplementary snapshot after L | no code | NOT BUILT (procedural) |
| 49 | 779-783 | The commands; runs under `runs/confirmatory/`; each sends the model's own clean set at its study settings | `cli.py:18-26`, `cli.py:723-733`, `cli.py:1507-1513`, `confirmatory.py:417-421`, `confirmatory.py:805-837` | MATCH |
| 50 | 783-785 | `--chunk K/N` splits a batch; `--forward-excluded` runs the forward-excluded snapshot | `confirmatory.py:828-836` | MATCH (see U5) |
| 51 | 785-788 | The runners' estimates use pilot output tokens plus 25% | `openai_runner.py:185-203`, `cli.py:738` | MATCH for OpenAI (figures not verified) |
| 52 | 808-816 | The two paid end-to-end checks: 12 answers from Opus 5.5 and gpt-6.1-sol, published nowhere | `prospective.py:28-29` (2 items x 2 models x 3), `cli.py:785` (no `publish` argument) | MATCH for the code path (the answers are not verified) |
| 53 | 958 | Decision 17: gpt-6.1-sol at effort `high` | `confirmatory.py:414` | MATCH |
| 54 | 971-973 | Decision 21: gpt-5.1 on the unbuffered extras, v3A, k = 3 | `cli.py:222-223`, `cli.py:730-732`, `confirmatory.py:819-825` | MATCH |
| 55 | 979 | Decision 24: the retrospective gpt-6.1-sol batch is descriptive | `confirmatory.py:404-406` | MATCH |
| 56 | 1013-1014 | Decision 36: Sonnet 4.6 stays descriptive | `confirmatory.py:403-406`, `cli.py:815` | MATCH |
| 57 | 507-508 | Live models: Opus 5.5 and gpt-6.1-sol, the latter at effort `high` | `prospective.py:28`, `prospective.py:62-71` | MATCH |
| 58 | 775-777 | gpt-5.1 shuts down 2027-04-01; Opus 4.6 retires no sooner than 2027-02-05, Sonnet 4.6 no sooner than 2027-02-17 | ADR 0014 lines 26, 27, 42 | MATCH (documents only) |
| 59 | 283-286 | In the batches the comparison is with "the requested ID" | `d2.py:38`: exact string inequality with the ledger's `model` | MATCH |
| 60 | 699-701 | Only a failure to deliver an answer is a transport error | `openai_runner.py:350-353`, `runner.py:482-493`, `live_scores.py:48-51` | UNCLEAR (see U3) |
| 61 | 1057 | Decision 49: no recall probe on confirmatory mainshocks | `probe.py:64-71`: no guard by split | NOT BUILT (no guard; whether a probe ran is not verified) |

Note on row 27. The preregistration says (line 293) "One line of the system prompt changed
with it". In `prompts/v3/system_A.txt` the changed rule covers file lines 13 and 14, and its
second half changed too: v2 reads "so intervals that are too narrow or too wide both lose
points", v3 reads "so overconfident and underconfident answers both lose points". One rule
changed, as stated; the quoted words are exact. Harmless.

## Rows that are not MATCH

### Row 35. Test A's deadline has no code behind it (NOT BUILT, procedural)

- Preregistration, lines 314-315: "gpt-5.1 is removed from the API on 2027-04-01, so all test
  A forecasts are generated by 2027-03-01."
- Code: the only gate on a confirmatory batch is the tag, `src/laf/cli.py:34-35`:
  `if block.startswith("confirmatory") and not _tagged(UNSEAL_TAG):` /
  `raise SystemExit(f"{block}: confirmatory batches run only after the tag {UNSEAL_TAG}")`.
- What differs: nothing refuses a gpt-5.1 batch or a retry sent after 2027-03-01.
- What it could change: a late retry would add answers after the registered date. The batch
  record holds `created_at`, so it would be visible.
- Recorded: not applicable, nothing has deviated that I can see without the ledgers.
- Reading: harmless as long as the author checks `created_at` of every gpt-5.1 batch against
  the date when the runs are complete.

### Row 41. Approval of each batch is not a step in the code (NOT BUILT, procedural)

- Preregistration, line 757: "Every retrospective batch is approved by Tyler with its cost
  estimate."
- Code, `src/laf/cli.py:1528-1530`: `if not a.dry_run:` / `_after_the_freeze(a.block)` /
  `batch = runner.submit(`. The estimate is printed two lines above and the budget check runs
  inside `submit` (`src/laf/runner.py:405`).
- What differs: the code asks nobody. The approval is the project's procedure.
- What it could change: nothing in a result.
- Recorded: not applicable.
- Reading: harmless; the paper should describe the approval as a manual step.

### Row 43. What the 25% margin is applied to (UNCLEAR)

- Preregistration, lines 759-761: "Estimates use the token counts measured in D2 and the
  gpt-6.1-sol pilot at current prices; each batch's own estimate, with a 25% margin, is what
  Tyler approves." Line 785: "The runners' estimates (pilot output tokens, plus 25%)".
- Code, `src/laf/openai_runner.py:198-201`:
  `"input_tokens": len(json.dumps(r["params"], ensure_ascii=False)) / CHARS_PER_TOKEN,` and
  `"output_tokens": 1.25 * sum(out) / len(out),`. For Claude, `src/laf/runner.py:208`:
  `m: 1.25 * statistics.mean(r["usage"]["output_tokens"] for r in rs)`, and for the models
  the registered pilot never called, `src/laf/runner.py:216`:
  `mean_out[m] = 1.25 * statistics.mean(d1)` (the D1 batch, not a pilot).
- Two readings: (a) 25% is added to the whole estimate; (b) 25% is added to the mean output
  tokens only, the input being counted from the request length. The code takes (b); line 785
  says (b). For Opus 5.5 the output mean comes from the hackathon pilot (`runs/pilot`, prompt
  p1, both arms), for Opus 4.6 and Sonnet 4.6 from their D1 batches.
- What it could change: the size of an estimate and so whether a batch fits a month. No
  answer and no score.
- Recorded: `docs/deviations.md:175-177` states "The runners' estimates, which decision 20
  uses and which already add 25%".
- Reading: a wording ambiguity.

### Rows 46 and 47. Reserves and the February cap (recorded)

- Preregistration, lines 770-772: "Caps and reserves: Claude $200 a month with a $20 live
  reserve; OpenAI $150 a month from November 2026 to January 2027, $100 in February and $50
  after, with a $25 live reserve (decision 20)."
- Deviations: `docs/deviations.md:160-161`: "The live reserves are doubled before the live
  start (L): Claude from $20 to $40 and OpenAI from $25 to $50 a month";
  `docs/deviations.md:182`: "The OpenAI cap for February 2027 is $150 instead of $100
  (decision 20;".
- Code: the caps and reserves are four environment variables. `src/laf/runner.py:287-289`:
  `def _limit(cap_var: str) -> float:` ... `return usd_var(cap_var, required=True) -
  usd_var(reserve_var(cap_var), required=False)`. No month schedule exists in code: the
  OpenAI steps of decision 20 are made by editing `LAF_OPENAI_MONTHLY_CAP_USD` by hand.
- Not verified: the values set on the machine (the environment file is not to be read).
  Note that the reserve is optional for batches (`required=False`): if the reserve variable
  were unset where batches are sent, batches could use the whole cap and the live service its
  reserve on top. The live service refuses to start without it (`src/laf/live_watch.py:438`).
- Reading: recorded deviations; the hand-made schedule is harmless but worth one sentence in
  the methods.

### Row 48. Order of the batches (recorded)

- Preregistration, lines 773-774: "Order: test A's batches first, two half-parts a month
  (v3A on the 89, then the sensitivity set, then v3B, then the unbuffered extras)".
- Deviation: `docs/deviations.md:194-197`: "The two OpenAI batches that are not test A,
  gpt-5.1 on the forward-excluded candidates (18 requests, $1.10 estimated) and gpt-6.1-sol's
  descriptive batch (90, $3.91), were sent before test A's remaining parts".
- Reading: recorded. No code orders batches.

### Row 48b. "After L" for B's supplementary batches has no gate (NOT BUILT, procedural)

- Preregistration, lines 777-778: "B's batches on the supplementary snapshot after L."
- Code: `_after_the_freeze` (above) checks the tag only. Nothing reads L before a batch.
- What it could change: nothing if the order was kept; the batch's `created_at` shows it.
  The commit message of c9b51ee9 says the two batches were sent after the OSF registration of
  the snapshot's manifest; I did not open the batch records.
- Reading: harmless; a fact for the author to confirm from `created_at`.

### Row 61. No guard for decision 49 (NOT BUILT)

- Preregistration, line 1057: "49. No recall probe on confirmatory mainshocks."
- Code, `src/laf/probe.py:66-71`: `out.mkdir(parents=True, exist_ok=False)  # before any paid
  call` and the filter `if s["role"] != "dev" and s["sequence_id"] not in EXCLUDED`.
  `laf probe --snapshot ID` (`src/laf/cli.py:1361-1362`) takes any snapshot and does not ask
  `laf.splits` whether its sequences are confirmatory. It writes to the fixed folder
  `runs/probe`, so it refuses when that folder exists.
- What it could change: a probe on confirmatory mainshocks would be a prior exposure that
  section 9 must list.
- Not verified: whether `runs/probe` exists and what it holds.
- Reading: harmless if `runs/probe` is the hackathon's probe; the author can confirm by the
  folder's commit history alone.

## Unregistered behavior on the request path

### U1. Live calls are retried inside the call, up to four attempts

- Preregistration: retries are stated for batches only, line 745: "Retrospective transport
  errors are retried, up to 10 attempts." For live items, lines 448-449: ""Failed" means a
  pipeline or transport failure: no answer was delivered (an error, or no reported model)."
- Code, `src/laf/providers.py:110-114`: `def call_anthropic(` / `c: anthropic.Anthropic,
  params: dict, *, attempts: int = 4, stream: bool = False` / `"""One Messages call; retries
  only 429/5xx/connection errors. Returns a loggable record.`
  `src/laf/openai_runner.py:206-207`: `def call_openai(c, params: dict, *, attempts: int = 4)
  -> dict:` / `"""One synchronous Responses call (the live arm), retried only on rate limits,
  server and`. `src/laf/prospective.py:123-125` calls both with the default.
- What differs: a live answer can come from the second to fourth attempt, after waits of 2,
  4 and 8 seconds or the server's `retry-after`. The record keeps the count
  (`src/laf/providers.py:127`: `"attempts": i + 1,`) but not the earlier errors.
- What it could change: no selection on content, since a completed answer is never asked
  again. It can delay the answers seal and so the on-time status of a matched item. A stream
  that broke after output began may be billed and is not in the spend file.
- Recorded: no.
- Reading: harmless for the scores; one sentence for the methods. The count of live answers
  with `attempts` above 1 can be reported without reading any answer text.

### U2. OpenAI request fields the text does not name

- Preregistration, line 280: "No sampling parameters, no tools, no prefill, no server-side
  fallbacks."
- Code, `src/laf/openai_runner.py:60`: `"instructions": system,`; line 64:
  `"format": {"type": "json_schema", "name": "forecast", "schema": schema, "strict": True}`;
  line 67: `"store": False,`.
- What differs: the system prompt is sent as `instructions`, the schema carries the name
  "forecast", and storage of the response is switched off. The Claude request holds only
  `model`, `max_tokens`, `system`, `messages`, `output_config` and, for the 4.6 models,
  `thinking` (`src/laf/providers.py:72-81`).
- What it could change: nothing known; the model sees the name "forecast" as the schema's
  name.
- Recorded: no.
- Reading: harmless; list the full request shape in the paper's supplement.

### U3. An OpenAI response that arrives with HTTP 200 but a status other than completed or incomplete counts as a delivered answer

- Preregistration, lines 699-701: "A delivered answer without text (cut off while reasoning,
  or a refusal with no text) is invalid too, batch or live; only a failure to deliver an
  answer is a transport error."
- Code, `src/laf/openai_runner.py:350-351`: `if resp.get("status_code") == 200 and not
  x.get("error"):` / `row |= {"result": "succeeded", **_record(resp["body"])}`.
  `src/laf/openai_runner.py:89`: `return body.get("status")`. Live,
  `src/laf/openai_runner.py:214`: `body = c.responses.create(**params).model_dump()`, and
  `src/laf/live_scores.py:51`: `return not call.get("error") and call.get("model_reported") is
  not None`.
- Two readings of "a failure to deliver": (a) only an HTTP or batch-level error; (b) also a
  response object whose own status is `failed` (a server error reported inside the body).
  The code takes (a): such a body is "succeeded", has no text, is validated as
  `schema_invalid`, gets the log 2 penalty for the primary score, and `retry_plan` never
  resends it (`src/laf/runner.py:357`: `failed = {r["custom_id"] for r in results if
  r["result"] != "succeeded"}`).
- What it could change: each such row costs the model log 2 in three windows where reading
  (b) would retry it or list it as a failure. With a margin of 0.02 a handful of rows matter.
- Not verified: whether the Batch API or the Responses API ever returns such a body with
  status code 200; I did not read OpenAI's documentation or any collected row.
- Recorded: no.
- Reading: to bring to the author. The check needs only the `status` and `stop_reason`
  columns of the collected OpenAI rows, not their text or any outcome: count rows with
  `result` "succeeded" and `stop_reason` outside `completed`, `max_tokens`, `refusal`. If
  the count is zero the question is closed.

### U4. The templates are not checked against the recorded hashes when a batch is sent, and the batch record covers only part of the prompt

- Preregistration, line 287: "**Prompt:** `v3A` (hashes in `prompts/v3/HASHES.json`; decided
  2026-11-11, wording approved by Tyler)." Lines 910-911: "`prompts/v3/HASHES.json` and
  `prompts/HASHES.json` (the shared templates every v3 prompt also renders);".
- Code, `src/laf/runner.py:408`: `"prompt_hashes_sha256": _sha256(PROMPT_DIR / prompt_set /
  "HASHES.json"),` (the same at `src/laf/openai_runner.py:262`). The request text is read
  from the template files at run time: `src/laf/prompts.py:105`: `context =
  _t("user_context.txt").substitute(` and `src/laf/prompts.py:123-124`: `task = (sub /
  f"task_{arm}_{v2[0]}.txt").read_text(encoding="utf-8")` / `system = (sub /
  f"system_{v2[0]}.txt").read_text(encoding="utf-8").strip()`.
- What differs: (1) the hash written to `batch.json` is the hash of the file
  `prompts/v3/HASHES.json`, not a fresh hash of the templates, so it would not show an edited
  template; (2) `prompts/HASHES.json`, which covers `user_context.txt` and
  `catalog_section.txt`, is not written to `batch.json` at all; (3) the only comparison of
  templates with recorded hashes is a test (`tests/test_d2_prompts.py:204-206`), run before a
  commit, not before a batch; (4) the request bodies are not stored, only their hash
  (`src/laf/runner.py:417`: `"params_sha256": params_sha256(r["params"]),`).
- What holds instead: `batch.json` records `git_sha` and `git_dirty`
  (`src/laf/runner.py:443-444`), and `git_dirty` covers tracked files, which the templates
  are. A batch sent from a clean tree at a commit whose `src` and `prompts` equal the tag
  sent the registered prompt. Live seals hold `items.jsonl` and `calls.jsonl` only
  (`src/laf/prospective.py:238-241`); the live prompt is tied to the tag by the deploy log
  (`ops/deploys.md:11`).
- What it could change: nothing if every confirmatory `batch.json` has `git_dirty` false and
  a `git_sha` on which `git diff prereg-v2 <sha> -- src prompts` is empty.
- Recorded: no.
- Reading: harmless, with one check for the author: `git_sha` and `git_dirty` of every
  confirmatory batch record (two fields, no answers). Rebuilding the requests from the frozen
  items and comparing `params_sha256` would prove it to the byte.

### U5. A second batch of the same requests is possible and would be pooled; a wrong chunk count would leave sequences unsent without a trace

- Preregistration, lines 747-749: "an answer, valid or not, is never resent." Line 311:
  "**Samples:** k = 3 per item".
- Code: the guard against a second submission is per folder, `src/laf/runner.py:376-377`:
  `if (out / "batch.json").exists():` / `raise SystemExit(f"{out}/batch.json exists: run
  already submitted")`. The folder name can be set freely: `src/laf/cli.py:117`:
  `rn.add_argument("--name", help="run name under runs/ (default <block>-<model>)")` and
  `src/laf/cli.py:225`. The analysis reads every folder with results,
  `src/laf/cli.py:805`: `runs = sorted(d for d in a.runs.iterdir() if (d /
  "results.jsonl").exists())`, and the only de-duplication is of transport errors
  (`src/laf/d2.py:60-61`). Chunks: `src/laf/confirmatory.py:836`: `ids = ids[k - 1 :: n]`.
- What differs: (1) the same block and model sent again under another `--name`, or chunks
  cut with two different N, would give more than three answers for some items, all with
  sample indexes 0 to 2, and I found no check that refuses them (searched `d2.py`,
  `confirmatory.py`, `analysis.py` for "duplicat"; not a full read of the analysis);
  (2) chunks cut with two different N can also leave a sequence in no ledger; it would then
  be absent, not listed as a failure, because the failure list is built from the ledgers.
- What it could change: the number of answers per item, and the set of sequences in a test.
- Recorded: no.
- Reading: to bring to the author as a check, not as a known deviation. The check needs the
  ledgers' metadata only: for each model, block and prompt, every eligible item has exactly
  three ledger rows with an answer across the attempts, and no item has more.

### U6. Which text of a response is kept

- Preregistration: no sentence. Line 283 names what is logged: "`response.model` and `usage`
  are logged for every call."
- Code, `src/laf/runner.py:490`: `"text": next((b.text for b in m.content if b.type ==
  "text"), None),` (the first text block; likewise at `src/laf/providers.py:123`).
  `src/laf/openai_runner.py:100`: `return "".join(texts) if texts else None` (all output
  text parts joined). Thinking and reasoning content is not kept.
- What it could change: an answer split over two text blocks would be read from the first
  block only on Claude and whole on OpenAI. With a JSON schema enforced this is not expected.
- Recorded: no. Reading: harmless.

### U7. The live detector keeps calling a model after a model change

- Preregistration, lines 316-317: "If a model is withdrawn or changes (shown by
  `response.model`), its accrual stops then".
- Code: the stop is applied when scoring (`src/laf/live_scores.py:67-69`). The collection
  side has a fixed list, `src/laf/prospective.py:28`: `LIVE_MODELS = ("claude-opus-5-5",
  "gpt-6.1-sol")  # in budget priority (prereg v2 section 5)`, and `plan_calls`
  (`src/laf/prospective.py:90-108`) does not look at earlier answers.
- What it could change: the reserve keeps being spent on answers that will be listed and
  left out; with Opus 5.5 first in the priority this can cost gpt-6.1-sol cells in a tight
  month. No score changes.
- Recorded: no. Reading: harmless; matches lines 317-320, which define the stop as an
  exclusion from scoring.

### U8. The live worst case counts one attempt per answer, and no request timeout is set

- Preregistration, lines 500-501: "Each item and model (k answers) runs if its worst case
  fits what is left, in that order".
- Code, `src/laf/prospective.py:82`: `return _cost(model, {"input_tokens": len(json.dumps(p))
  / 1.25, "output_tokens": MAX_TOKENS})` and `src/laf/prospective.py:100`: `cost = k *
  call_bound_usd(item, m)`. With U1 an answer can take four requests. The spend file lists
  only calls with a usage record (`src/laf/prospective.py:143`: `for c in calls if
  c.get("usage")`). No `timeout` appears in `providers.py`, `openai_runner.py` or
  `prospective.py`, so the SDK defaults apply.
- What it could change: (1) the published live spend can be below the billed amount when an
  attempt failed after the provider began to answer; (2) the OpenAI live call does not
  stream, so an answer that takes longer than the SDK's default limit is retried and, after
  four attempts, recorded as a failed call, which is listed and left out, not penalized.
  Long reasoning would then be lost selectively for gpt-6.1-sol.
- Not verified: the SDKs' default timeouts (the installed packages are outside what this
  audit may read).
- Recorded: no.
- Reading: (1) harmless; (2) to bring to the author as a count to report: the number of
  failed gpt-6.1-sol live calls whose error is a timeout, readable from the `error` field
  without any answer text.

### U9. The `notes` field

- Preregistration, lines 289-290, describe what the prompt asks: "nine quantiles of N(M>=5),
  N(M>=4) and N(M>=3) and for the probability of at least one earthquake at M>=3, M>=4, M>=5
  and M>=6".
- File, `prompts/v3/schema_direct.json:95-98`: `"notes": {` / `"type": "string",` /
  `"description": "At most two sentences on the main considerations."`. It is required
  (line 104). The task text does not mention it; the models see it through the schema.
  `src/laf/schemas.py:139` makes an answer without it `schema_invalid` under the
  whole-answer rule; the primary score does not read it (`src/laf/schemas.py:89-108`).
- Recorded: the schema is registered by its hash. Reading: harmless; the paper's
  description of the prompt should name the field.

### U10. Any Claude model name is accepted by `laf run`

- Code, `src/laf/cli.py:113`: `rn.add_argument("--model", required=True)` (the OpenAI command
  restricts it, `src/laf/cli.py:231`). `src/laf/confirmatory.py:391-392` gives
  `claude-sonnet-5-5` and `claude-haiku-5-5` a clean period, and
  `src/laf/providers.py:37-38` gives any unlisted model effort `high` without `thinking`.
- What it could change: a confirmatory batch for a model outside section 3 could be sent and
  would enter the tables as descriptive (`src/laf/cli.py:815`).
- Not verified: which models were sent. Reading: harmless unless such a folder exists.

### U11. Stale text in the code

- `src/laf/prospective.py:4`: "(catalog from M3, prompt v2A)", while line 31 reads `PROMPT =
  "v3A"  # prereg v2 decision 33 (`confirmatory.PRIMARY_PROMPT`)`. The code sends v3A.
- `docs/model-registry.md:23-24` describes the hackathon's settings ("`output_config =
  {"effort": "high"`"); lines 6-7 of the same file point to the preregistration for the
  study's settings. No conflict. Reading: harmless.

### U12. The requested ID is compared as an exact string

- Preregistration, lines 284-285: "In the batches, an answer whose `response.model` differs
  from the requested ID is invalid (`d2.samples`)."
- Code, `src/laf/d2.py:38`: `elif res.get("model_reported") != m["model"]:  # invalid (prereg
  v2 section 3)`; live, `src/laf/live_scores.py:62`: `if _delivered(c) and
  c["model_reported"] != m:`.
- What it could change: if a vendor begins to report a dated name for an undated ID
  (`claude-opus-5-5`, `claude-opus-4-6`, `claude-sonnet-4-6`, `gpt-6.1-sol`), every batch
  answer of that model is invalid and the live accrual stops, although the model may be the
  same. This is what the text registers; it is listed here because the consequence is large.
- Not verified: the reported names in the collected rows. The count of rows by
  `model_reported` per run needs no answer text.
- Recorded: not a deviation. Reading: harmless if the count shows one name per model.

## What I did not cover

- Anything under `runs/` and `data/`: which batches exist, their `git_sha`, `git_dirty`,
  `created_at`, request counts, reported models, statuses, and every figure the text takes
  from collected runs (lines 299-310, 786-797, the plan's dollar amounts and counts in lines
  762-766, the 12 answers of lines 808-816).
- The values of the cap and reserve variables on the machine.
- The installed SDKs: their default headers, timeouts, whether they read other environment
  variables (proxy settings, organization or project IDs), and whether `messages.stream`
  adds anything to the request beyond streaming. `uv.lock` was not read; `pyproject.toml`
  lines 11-16 give ranges (`anthropic>=1.15,<2`, `openai>=2,<3`).
- Vendor documentation: the cutoff and retirement dates were compared with ADR 0014 only.
- The scoring and analysis code beyond the lines named above (the handling of duplicates in
  U5 is the analysis auditor's to confirm).
- The clean-period variants of section 6 (`unbuffered`, `release`) and the release dates in
  `confirmatory.py:396-402`.
- The detector's code path before the model calls (detection, items, as-of catalog) and the
  hackathon's paid commands (`smoke`, `pilot`, `probe`, `live`, `d1`) beyond confirming that
  they build requests with the same `anthropic_params` and are not part of the study's
  collection.
- Tests were read in three places only (`tests/test_providers.py:8-22`,
  `tests/test_d2_prompts.py:198-207`, a search for banned parameters); none was run.
