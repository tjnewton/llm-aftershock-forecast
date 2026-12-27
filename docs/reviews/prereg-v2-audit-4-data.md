# Audit 4: preregistration v2 against the code that built its data

Scope: `docs/preregistration-v2.md` section 1 ("Information parity", "Contamination"), section 4
without its last item, section 10 (data rows), section 11, and the section 13 decisions that
restate them. Code read in full: `src/laf/registry.py`, `usgs.py`, `asof.py`, `catalog.py`,
`oaf.py`, `tables.py`, `items.py`, `candidates.py`, `splits.py`, `freeze.py`, `path_guard.py`,
`outcome.py`; the data commands of `cli.py`; `config/*.toml`; ADRs 0002, 0003, 0004, 0007,
0011, 0013; `docs/data-card.md`; the v2 part of `docs/deviations.md`. Read in part, because
the scope's sentences are implemented there: `confirmatory.py` (clean periods, `eligible`,
`confirmatory_cells`, `stratum`, `batch_items`), `analysis.py` (`cells`, `baselines`),
`d2.py` (`analyze`, `m3_complete`), `e3.py` (`claimed`), `sensitivity.py` (`sensitivity`,
`extras`, `exact_match`), `prospective.py` (`US_REGIONAL`, `qualifies`). Nothing under `runs/`
or `data/` was opened, so every count that needs the built tables is marked "not verified".

Verdicts: MATCH, MISMATCH, NOT BUILT, UNCLEAR (two readings). "Recorded" would mean an entry in
the v2 part of `docs/deviations.md`; that part holds three entries (lines 160, 182, 194), all
about budgets and batch order, so nothing below is recorded there.

## 1. Table of rows

| # | Prereg line(s) | Promise | Code | Verdict |
|---|---|---|---|---|
| 1 | 20-21 | Every forecaster gets the catalog the OAF had at each issue time | `tables.py:316-351`, `asof.py:188-199` | UNCLEAR (which clock; detail 5.3) |
| 2 | 22-23 | Retrospective catalog rebuilt from ComCat product histories (ADR 0011) | `asof.py:147-199`, `tables.py:219-229` | MATCH; unregistered parts in 6.1, 6.2 |
| 3 | 23-26 | Rebuild reproduces official observation counts in 99.05% of 23,264 checks | `asof.py:224-280`, `cli.py:406-421` | MATCH for the check's existence; figures not verified; see 5.3 |
| 4 | 27 | Prompt lists at most 800 events, daily counts beyond that | `items.py:15`, `items.py:133-134`, `items.py:159` | MATCH (items; prompt rendering not audited) |
| 5 | 28 | Prospectively, the catalog fetched at detection | `live.py`, `prospective.py` | not covered |
| 6 | 30 | Events since deleted from ComCat are not rebuilt | `asof.py:98-100`, `cli.py:50` | MATCH; other classes not rebuilt are unlisted (6.1) |
| 7 | 31-32 | Mainshock location, depth, type, place from the snapshot; magnitude from the official version | `items.py:120-129`, `tables.py:280-282`, `tables.py:242` | MATCH |
| 8 | 33-34 | Version matched to its event by today's mainshock magnitude and location | `tables.py:151`, `oaf.py:194-213` | MATCH; thresholds only in ADR 0013 and the data card; ADR 0002 disagrees (5.6) |
| 9 | 38 | Prompt lists the catalog from M3.0 | `items.py:130`, `freeze.py:120` | MATCH |
| 10 | 43-44; table 268-274 | Scored only on sequences after cutoff plus 3 months | `confirmatory.py:385-393`, `confirmatory.py:459-460` | MATCH (the table's dates; boundary inclusive at 00:00 UTC) |
| 11 | 324-326 | Candidates: every ComCat event with an OAF product, 2024-11-14 to 2026-10-29, 254; 195 kept | `config/sequences_confirmatory.toml` (195 ids); no builder in `src/laf` | NOT BUILT as code (5.4) |
| 12 | 327-328 | Development sequences excluded (config/splits.toml) | `splits.py:30-41`, `config/splits.toml:7-16` | MATCH |
| 13 | 329-331 | Fore/aftershock rule: inside the 1.5 x Wells-Coppersmith circle (at least 10 km) of a larger event within 365 days | `e3.py:44-54`, `catalog.py:44-46` | MATCH for the rule; its run on the 254 is not in code (5.4) |
| 14 | 332-334 | nn00914068 restored | `config/sequences_confirmatory.toml:919`, `e3.py:22` | MATCH |
| 15 | 343-344; decision 4 | Candidate list stays as built | `freeze.py:24-26` (config hashed) | MATCH |
| 16 | 345; decision 19 | Only the backward half of the rule after the candidate snapshot | `candidates.py:39-44`, `candidates.py:59-62` | MATCH (supplementary); prospective not covered |
| 17 | 346; decision 4 | A, B, S1 also with the 3 forward-excluded | `confirmatory.py:441-462`, `sensitivity.py:135-137` | MATCH |
| 18 | 347 | Primary set: M>=5 mainshocks in each model's clean period | `confirmatory.py:459-462` | MATCH |
| 19 | 348-350 | Mainshock magnitudes of the frozen snapshot | `tables.py:237`, `outcome.py:131-137` | MATCH |
| 20 | 351-352 | No valid official version or no primary cell: sequence drops out; attrition reported | `d2.py:237`, `d2.py:278-279`, `analysis.py:70-72`; no attrition table | MATCH (drop); UNCLEAR (report: a count only; 5.5) |
| 21 | 353-354 | Secondary set: M4.0-4.9 from US regional networks | `prospective.py:38-48` | UNCLEAR (list matches; no retrospective selection uses it; 5.7) |
| 22 | 355 | Test A sensitivity on all of gpt-5.1's clean candidates | `confirmatory.py:455`, `cli.py:813`, `sensitivity.py:130-132` | MATCH (175 not verified) |
| 23 | 358 | "The first valid official version" | `tables.py:57-60`, `tables.py:141-142`, `tables.py:253` | UNCLEAR (earliest information cutoff, not first posted; 5.2) |
| 24 | 358-360; decision 3 | Slots t in {1, 3, 7, 14, 28}: earliest valid version with cutoff in [origin + t, origin + t + max(1 d, t/4)) | `tables.py:32`, `tables.py:61-66` | MATCH |
| 25 | 358-360 (ADR 0004 lines 18-19) | Duplicate and invalid versions | `tables.py:146-180`, `oaf.py:245-262` | MATCH with ADR 0004; prereg silent (6.4, 6.5) |
| 26 | 361-363 | Prospective: same schedule in real time | `live_watch.py`, `prospective.py` | not covered |
| 27 | 364-365 | Windows day, week, month from each official version; year not used; half-open | `tables.py:33`, `tables.py:294-298`, `catalog.py:55-57` | MATCH |
| 28 | 366 | Strata: under 1 day, 1 to 7 days, 7 days or more | `confirmatory.py:336-340`, `tables.py:276` | MATCH (measured at the information cutoff; 1.0 d and 7.0 d go to the later stratum) |
| 29 | 368-369 | M>=5 primary, M>=4 descriptive | `d2.py:259`, `d2.py:277-279`, `d2.py:287-288` | MATCH (descriptive tables not audited) |
| 30 | 370-374 | M3 counts only where complete: product Mc <= 3.0, regional Mc <= 3.0, MagComp reaches 3.0 before the window opens | `d2.py:148-157`, `d2.py:270-275`, `d2.py:286` | MATCH ("35 California candidates" not verified) |
| 31 | 375 | P(M>=6) with its Brier score | `d2.py:310-315`, `d2.py:334` | MATCH (existence only) |
| 32 | 377-378 | ComCat counts at or above the threshold (tolerance 1e-6) in the official circle and window | `catalog.py:49-61`, `tables.py:257`, `tables.py:309-311`, `outcome.py:172-178` | MATCH |
| 33 | 379 | Cell primary once its window closed at least 21 days before the outcome snapshot | `analysis.py:33`, `analysis.py:70`, `outcome.py:152`, `outcome.py:179-181`, `usgs.py:164`, `usgs.py:215` | MISMATCH (5.1) |
| 34 | 380 | 2 days as a sensitivity analysis | `analysis.py:34`, `analysis.py:71`, `cli.py:837` | MATCH (same cap as row 33) |
| 35 | 843 | 195 confirmatory candidates | config: 195 distinct ids, none in the development configs or the forward-excluded config | MATCH |
| 36 | 845 | Buffer applies to the Claude 5.5 models | `confirmatory.py:390-392` | MATCH |
| 37 | 863 | No item marked OPEN, TO BUILD or TO FIX | the only match in the document is line 863 itself | MATCH |
| 38 | 864-905 | Rehearsals done with the named commands | `cli.py:256-289`, `cli.py:906-975` (flags exist) | commands exist; the runs themselves not verified |
| 39 | 876-877 | `laf confirmatory` refuses before the tag | `cli.py:804`, `splits.py:83-89`, `splits.py:119-123` | MATCH |
| 40 | 907-908 | Annotated tag on a commit holding the document and the manifest | `splits.py:52-60`; git objects | MATCH (verified; section 3) |
| 41 | 908 | Hashes posted publicly with the commit hash | outside the code | not verified |
| 42 | 909-918 | What the manifest hashes | `freeze.py:20-28`, `freeze.py:130-154` | MATCH (verified for the non-data files; section 3) |
| 43 | 919-920 | Tag opens gate one; outcomes sealed until S + 90 days | `splits.py:63-89`, `tables.py:134`, `tables.py:309-311`, `tables.py:357`, `outcome.py:182`, `outcome.py:193-195`, `cli.py:1433-1434` | MATCH |
| 44 | 921-925 | `laf freeze-manifest` writes items, baselines with the M>=5 probability, hashes, one hash over the manifest | `cli.py:1442-1453`, `freeze.py:52-66`, `freeze.py:104-127`, `freeze.py:152-154` | MATCH; two wording notes (5.8) |
| 45 | 926 | Confirmatory runs start after the tag | `cli.py:29-35`, `cli.py:762`, `cli.py:1529` | MATCH (batches); live start not covered |
| 46 | decision 21 | Unbuffered rule adds gpt-5.1 M>=5 sequences | `confirmatory.py:429-430`, `confirmatory.py:824-825` | MATCH (13 not verified) |
| 47 | decisions 23, 26, 27 | L, S and prospective origins | `live_watch.py`, `live_status.py` | not covered |

## 2. Boundary arithmetic checked (all rows above marked MATCH)

- Clean period: `confirmatory.py:459-460` keeps `origin_ms >= clean_ms` and
  `mag >= min_mag - 1e-9`, where `clean_ms` is 00:00:00 UTC of the "Clean from" date of the
  table at prereg lines 270-274. The five dates in `CLEAN_FROM` (`confirmatory.py:386-390`)
  equal the table. Each date is the first day of the fourth month after the cutoff month, so
  for the two cutoffs given to the day (2024-09-30, 2026-04-30) the buffer is 3 months and 1 or
  2 days: longer than "a 3-month buffer", never shorter. The magnitude is the snapshot's
  ComCat value as a float: 4.99 is out, 5.0 is in.
- Slots: `tables.py:62-64` gives `lo = origin + t days`, `hi = lo + max(1 d, t/4)` in integer
  ms (tolerances 1, 1, 1.75, 3.5 and 7 days), and takes the earliest cutoff with
  `lo <= c < hi`. The five intervals do not overlap; a slot can only merge with "first".
- Windows: `catalog.py:56-57` uses `time_ms >= t0_ms` and `time_ms < t1_ms`; times are epoch
  ms throughout (`catalog.py:27`, `oaf.py:58-59`).
- Outcome threshold: `catalog.py:58` uses `mag >= mag - 1e-6` on ComCat's preferred magnitude
  of any type at the snapshot (ADR 0003 line 9-10).
- Circle: `catalog.py:51` uses `d <= circle.radius_km` (inclusive) with the haversine distance
  on a 6371 km sphere (`catalog.py:14`, `catalog.py:35-41`); the circle is the selected
  version's own (`tables.py:257`).
- Strata: `confirmatory.py:336-340` uses `elapsed_days < 1.0`, then `< 7.0`, then the rest;
  `elapsed_days` is `(issue_ms - origin_ms) / DAY_MS` (`tables.py:276`), the information
  cutoff, not the window start or the creation time.
- Settling: `analysis.py:70` uses `days_since_close >= 21` (inclusive).
- As-of rule: `asof.py:194` keeps origin versions with `index_ms <= t_ms`; `tables.py:328` and
  `items.py:131` keep events with `time_ms < issue_ms`; `issue_ms` is
  `min(creationTime, timeStart)` (`oaf.py:151`, `tables.py:141-142`).
- Gates: `splits.py:89` opens at `now >= s + SETTLE_MS` with `SETTLE_MS = 90 * 86_400_000`
  (`splits.py:26`), only with both annotated tags and the stop tag descending from the freeze
  tag (`splits.py:71-74`).

## 3. Freeze checks made on the git objects

- `git cat-file -t refs/tags/prereg-v2` prints `tag` (annotated). Its commit is
  ba1eced28c38eb462d251e4e9954a1d9a01bb151, which holds both `docs/preregistration-v2.md` and
  `results/freeze_manifest.json`.
- For the nine non-data files the manifest lists (the document, `prompts/HASHES.json`,
  `prompts/v3/HASHES.json`, `uv.lock`, `config/splits.toml` and the four sequence configs), the
  SHA-256 of the blob committed at the tag equals the manifest's value. The same holds for all
  51 files under `src/laf` against the manifest's `src_files`.
- `git diff --stat prereg-v2 HEAD -- src/laf prompts config docs/preregistration-v2.md` lists
  only `config/sequences_supplementary.toml` (added at L, as section 5 says).
- Not checked: the hashes of `data/manifest.jsonl` and of the files under `data/processed`
  (off limits), the combined `src/laf` digest and `manifest_sha256` (they need a JSON
  serialization I could not run), and the public post.

## 4. Summary of what is not MATCH

One mismatch (5.1), two sentences with two readings that select different versions or
catalogs (5.2, 5.3), one list with no builder in the code (5.4), four smaller wording points
(5.5 to 5.8), and eleven behaviors the preregistration does not state (section 6). None is in
`docs/deviations.md`. None reads an outcome: each rule below depends on dates, magnitudes
before the issue time, or product metadata.

## 5. Rows that are not MATCH

### 5.1 Row 33: settling is measured to the catalog's end, which stops 90 days after the mainshock (MISMATCH)

Preregistration, lines 379-380:

> `  - A cell is primary once its window closed at least 21 days before the outcome snapshot;`
> `    2 days is a sensitivity analysis.`

Code. The catalog of every sequence, in every snapshot, ends at the earlier of the snapshot
time and 90 days after the mainshock, `src/laf/usgs.py:164` and `src/laf/usgs.py:215`:

```
CATALOG_AFTER_MS = 90 * DAY_MS  # covers the 28-day target plus a 1-month window
    t0, t1 = origin_ms - CATALOG_BEFORE_MS, min(now_ms, origin_ms + CATALOG_AFTER_MS)
```

The outcome snapshot takes that end from the fresh fetch and measures settling against it,
`src/laf/outcome.py:152` and `src/laf/outcome.py:179-181`:

```
    end = new["sequences"].set_index("sequence_id")["catalog_end_ms"]
    oc_end = oc["sequence_id"].map(end)
    oc["closed"] = oc["time_end_ms"] <= oc_end
    oc["days_since_close"] = (oc_end - oc["time_end_ms"]) / DAY_MS
```

and `src/laf/analysis.py:70`:

```
    c["primary"] = c["closed"] & (c["days_since_close"] >= PRIMARY_SETTLING_DAYS)
```

What differs. The text measures the 21 days back from the outcome snapshot. The code measures
them back from `min(snapshot time, origin + 90 days)`. The outcome snapshot is taken at
S + 90 days, later than origin + 90 days for every retrospective sequence, so for all of them
the rule in force is: the window ends at most 69 days after the mainshock (88 days under the
2-day rule). A window that ends later is never primary, however late the snapshot is taken; a
window that ends after day 90 is not `closed` and its count is cut at day 90
(`src/laf/tables.py:311` and `src/laf/outcome.py:175-176` count in a catalog that ends
there).

What it could change. Nothing on the five slots: the last cutoff is before day 35 and a month
window is at most 31 days, so a slot's windows end before day 66 unless the window starts more
than 3 days after the cutoff. It changes the "first" issue of any sequence whose first valid
official version is late: its month cell is dropped when the version's window starts later than
about day 38, its week cell later than day 62, its day cell later than day 68. The first valid
version is late when no forecast was issued early or when the early versions fail the
event-match check (row 8). A sequence whose only cells are such cells leaves the test as "no
primary cell". How many cells this touches I could not count (it needs
`observed_counts.time_end_ms` and `sequences.origin_ms`, both outcome-blind columns of the
frozen tables).

Other text. Section 5 describes the same design without the consequence, lines 481-482:
"`One outcome snapshot for A and B is taken at S + 90 days. That covers the last 28-day`" /
"`issue, its tolerance, a month window and 21 days of settling.`", and lines 488-490 say the
fresh fetch gives "`the catalog end that decides`" / "`settling`". The 90-day end itself is
stated only in `docs/data-card.md:28-29` ("from 30 days before to 90 days after the mainshock
or to the" / "snapshot time").

Recorded in deviations: no. Reading: the code's rule is outcome-blind and its effect is
covered in general terms by line 351-352 ("no primary cell drops out"), but line 379 as written
promises more cells than the code can score. A point to bring to the author: state the rule as
"the window ends at most 69 days after the mainshock" and report the cells it removes.

### 5.2 Row 23: "the first valid official version" is the version with the earliest information cutoff (UNCLEAR)

Preregistration, line 358:

> `  - The first valid official version, plus for each target t in {1, 3, 7, 14, 28} days the`

Code, `src/laf/tables.py:57-60`:

```
    cs = sorted(set(creations))
    picks: dict[int, list[str]] = {}
    if cs:
        picks.setdefault(cs[0], []).append("first")
```

where `creations` is the list of information cutoffs of the valid, non-duplicate versions
(`src/laf/tables.py:141-142`: "`# Keyed by info cutoff = min(creationTime, window start): the
issue time.`"; `src/laf/tables.py:253`:
`picks = select_issue_times(origin_ms, list(forecasts) or None)`).

Two readings. (a) The first version posted (lowest `updateTime`) that is valid. (b) The valid
version whose information cutoff is earliest. The code takes (b). They differ when a version
posted later carries an earlier window start, which the project has seen: ADR 0004 line 16
names "Kamchatka up to -7 days on a re-post". Under (b) such a re-post becomes "first" with
the catalog of its early window start, although it was computed and posted days later.

What it could change: which version is the "first" issue of a sequence, hence its day, week
and month cells and their stratum. Recorded: no. Reading: a wording ambiguity; ADR 0004 line
7 has the same words ("the first valid archived version"). Worth one sentence from the author;
the lead can count the sequences where the two readings differ from `oaf_versions`
(`update_ms`, `info_cutoff_ms`, `valid`, `duplicate`), which holds no outcome.

### 5.3 Rows 1 and 3: the catalog shown is ComCat as indexed at the information cutoff; the 99.05% check rebuilds it at creationTime (UNCLEAR)

Preregistration, lines 20-21 and 22-26:

> `- **Information parity:** every forecaster is given the catalog the OAF had at each issue`
> `  time, as closely as it can be rebuilt; the known gaps are listed at the end of this item.`

> `    (ADR 0011). On 194 of the 195 candidates (computed before nn00914068 was restored), the`
> `    rebuilt catalog reproduces the official products'`
> `    own observation counts in 99.05% of 23,264 checks; today's revised catalog would give`

Code for the prompts, `src/laf/tables.py:317`:

```
                seen, fallback = as_of_or_hindsight(hist, cat, pick.issue_ms)
```

with `src/laf/asof.py:194`: `    v = versions[versions[clock] <= t_ms]`. Code for the check,
`src/laf/asof.py:258-260`:

```
            created = int(r["creation_ms"])
            end = min(int(r["time_start_ms"]), created)
            now = as_of(versions, created - lag_ms, clock)
```

Two readings of "the catalog the OAF had": (a) ComCat as it stood when the product was
computed (creationTime), cut to events before the cutoff; (b) ComCat as it stood at the
cutoff `min(creationTime, timeStart)`. The prompts take (b); the validation figure takes (a).
They are the same catalog when the window starts at or after creationTime. When the window
starts before creationTime (`docs/data-card.md:78-79`: "Window start minus creation ranges
from" / "-10,027 min (Kamchatka re-post) through -6 h (Flores) to +877 min (Colombia)"), the
forecasters get the origins indexed by the window start, while the product, and the 99.05%,
use the origins indexed by creationTime: events that occurred before the window start and
were indexed after it are missing from the prompt, and magnitudes revised in between are the
older ones.

What it could change: the prompt content of versions whose window starts before their
creation time; always toward less information for the model than the official product had. The
scores' "exact-match subset" (`src/laf/sensitivity.py:33-44`) is computed on the prompt's own
catalog, so that sensitivity analysis is not affected. Recorded: no. Reading: a wording
ambiguity; ADR 0011 line 7 defines the rebuild at "every issue time T", which is reading (b).
The 99.05% then describes a slightly different rebuild than the one shown. The share of issue
times with a negative window offset can be counted from `oaf_versions.window_offset_min`.

### 5.4 Rows 11 and 13: no code builds the candidate list (NOT BUILT as code)

Preregistration, lines 324-326 and 329-331:

> `- **Retrospective candidates** (config/sequences_confirmatory.toml, snapshot 20261029T2000Z;`
> `  195 candidates): every ComCat event with an OAF product from 2024-11-14 (the archive start)`
> `  to 2026-10-29, 254 in all. Excluded:`

> `  - foreshocks and aftershocks of a larger event: 10. That is an event inside the`
> `    1.5 x Wells-Coppersmith circle (at least 10 km) of a larger event within 365 days. The`
> `    context is the OAF events plus ComCat M>=6 from 2023-11-01 (ADR 0006 rule, `laf.e3.claimed`).`

Code. The rule exists, `src/laf/e3.py:48-53`:

```
        big = context[
            (context["mag"] > r["mag"])
            & ((context["time_ms"] - r["time_ms"]).abs() <= 365 * DAY_MS)
        ]
        dist = haversine_km(r["latitude"], r["longitude"], big["latitude"], big["longitude"])
        out.append(bool((dist <= big["mag"].map(wells_coppersmith_radius_km)).any()))
```

("larger" is strict, 365 days and the circle edge are inclusive, the circle is the larger
event's). But no command or function writes `config/sequences_confirmatory.toml`:
`git grep sequences_confirmatory -- src tests` finds only `src/laf/freeze.py:25` and
`tests/test_freeze.py:25`, which hash the file. `laf.e3.select` builds the E3 list with another
window and context (`src/laf/e3.py:17-23`: `CONTEXT = ("2025-01-01", "2026-10-15")`), and
`laf.candidates.select` builds the supplementary list with the backward half only. The list
of 195 and the counts 254, 49 and 10 therefore rest on the config file's header
(`config/sequences_confirmatory.toml:1-10`) and ADR 0013 lines 59-63, not on code a reader can
run. No test rebuilds the config from the stored event lists.

What I could check without `data/`: the config holds 195 distinct ids; none is in
`config/sequences.toml`, `config/sequences_e3.toml`, `config/sequences_forward_excluded.toml`
or `config/sequences_supplementary.toml`; the names run from 2024-11-14 to 2026-10-28; all
have `role = "test-post"` and `catalog_min_mag = 3.0`. Not verified: 254, 49, 10, the
membership itself, and the claim at line 465-466 that `laf candidates` "on the candidate
window" gives "the 195 candidates plus the 3 forward-excluded ones".

Reading: not a deviation in behavior (the list is frozen and hashed), but the selection is not
reproducible from `src/laf`. For the author: either a short script or test that rebuilds the
195 from `data/raw/confirmatory/`, or a sentence saying the list was built once by hand with
`laf.e3.claimed`. Also a wording point: "to 2026-10-29" excludes that day (the last candidate
is dated 2026-10-28 and the supplementary list starts with an event of 2026-10-29,
`config/sequences_supplementary.toml:7`), so the two lists meet without a gap.

### 5.5 Row 20: attrition is reported only as a number of sequences (UNCLEAR)

Preregistration, lines 351-352:

> `  - The counts quoted (89, 23, 7) are expected sizes. A sequence with no valid official version`
> `    or no primary cell drops out, and that attrition is reported.`

Code. The drop is there: `src/laf/d2.py:237`

```
    cells = cells[cells[settle] & cells["oaf_cell"] & cells["role"].isin(roles)]
```

and `src/laf/d2.py:278-279` (`continue  # no published probability to score against`). I found
no output that lists the sequences that dropped or why: the registered extra tables are
"failures", "invalid", "invalid_cells", "influence" and "timeliness"
(`src/laf/sensitivity.py:231-235`), and the test row carries the count
`"sequences": n` (`src/laf/confirmatory.py:92`). Two readings: "reported" as
the count of scored sequences beside the expected 89, which the code gives, or as a list of
dropped sequences with reasons (no valid version; no M>=5 bin; no settled window), which no
code writes. Reading: wording; harmless if the paper derives the list by hand, but then it is
not produced by `laf confirmatory`.

### 5.6 Row 8: ADR 0002 gives another magnitude threshold than the code (documents disagree)

Preregistration, lines 33-34:

> `    - an official version is matched to its event by today's mainshock magnitude and location`
> `      (ADR 0013; about 1% of issue times);`

Code, `src/laf/oaf.py:207` and `src/laf/oaf.py:211`:

```
        if isinstance(mag_main, float | int) and abs(mag_main - mag) > 0.25:
        if offset > max(50.0, 0.5 * r.radius_km):
```

ADR 0013 lines 87-88 agree with the code ("more than 0.25"), and so does
`docs/data-card.md:85-86`. ADR 0002 lines 22-23 do not: "is more than max(50 km, half the
radius) from the epicentre, when `magMain` differs from the" / "event magnitude by more than
0.3". The two thresholds differ exactly for a difference of 0.3 (the code comment at
`src/laf/oaf.py:205-206` names Venezuela's M7.2 against M7.5, which in floating point is below
0.3 and above 0.25). The preregistration cites ADR 0013, so the code matches what the
preregistration points to; ADR 0002 is stale. Reading: harmless, a one-word fix in ADR 0002
(not a frozen file by this audit's knowledge; not checked against `.github/frozen-paths.txt`).

### 5.7 Row 21: the secondary set has no retrospective selection (UNCLEAR)

Preregistration, lines 353-355:

> `  - Secondary set: M4.0-4.9 mainshocks from US regional networks (`laf.prospective.US_REGIONAL`:`
> `    ak, ci, hv, mb, nc, nm, nn, pr, se, tx, uu, uw).`
> `  - Test A's sensitivity analysis uses all of gpt-5.1's 175 clean candidates; test B stays on`

Code. The list equals `src/laf/prospective.py:38`. The rule
(`src/laf/prospective.py:46`: `if mag >= 4.0 - 1e-9 and network.lower() in US_REGIONAL:`) is
called only by the live detector (`src/laf/live_watch.py:135`). Retrospectively the only set
below M5 is "every clean candidate", `src/laf/confirmatory.py:460` with `min_mag` 0:

```
    s = sequences[(sequences["origin_ms"] >= clean_ms) & (sequences["mag"] >= min_mag - 1e-9)]
```

So the retrospective sensitivity set also holds candidates below M5 from the global `us`
network or from a network outside the list (the config has 121 `us` ids and one `ew` id), and
any below M4.0. That is what line 355 says ("all of gpt-5.1's 175 clean candidates"), so the
code matches line 355; line 353 then defines a set that no retrospective analysis selects.
Reading: wording; harmless.

### 5.8 Row 44: two wording points on the manifest

Preregistration, lines 923-925:

> `  (`baselines_m3.jsonl`, with the ETAS refit of `laf etas`; each row carries the baseline's`
> `  probability of at least one M>=5 earthquake beside its quantiles) without any outcome, and the SHA-256`
> `  of every artifact above with one hash over the whole manifest (`results/freeze_manifest.json`).`

- `src/laf/freeze.py:64` writes
  `"p_m5": None if fc.cdf_m5 is None else float(1.0 - fc.cdf_m5[0])`: a row may carry a null
  probability. Whether any frozen row does I could not check (the file is under `data/`).
- `src/laf/freeze.py:152-154` computes `manifest_sha256` over the `files` map (the per-file
  hashes and the `src/laf` digest); the keys `snapshots` and `src_files` are outside it. The
  `src_files` are covered through the digest. Harmless.

## 6. Unregistered behavior

Each item decides which sequence, issue time, window, event or cell exists, and is not stated
in the preregistration's own text. Where an ADR or the data card states it, that is noted: the
preregistration cites ADRs 0004, 0011 and 0013, so those items are documented by reference.

### 6.1 The rebuild starts from today's event list, so four more classes of events are not rebuilt

Preregistration, lines 29-30:

> `  - Known gaps, stated and not corrected:`
> `    - events since deleted from ComCat are not rebuilt (ADR 0011);`

Code. Histories are loaded only for the events of the snapshot's catalog file,
`src/laf/tables.py:220-223`:

```
        others = cat.loc[
            (cat["id"] != seq.id) & (cat["time_ms"] >= origin_ms - FORESHOCK_LOOKBACK_MS), "id"
        ]
        hist = load_versions(data_dir, others)
```

and that file is one query on today's values, `src/laf/usgs.py:46-52`:

```
        "starttime": iso(t0_ms),
        "endtime": iso(t1_ms),
        "latitude": f"{lat:.4f}",
        "longitude": f"{lon:.4f}",
        "maxradiuskm": f"{radius_km:.1f}",
        "minmagnitude": f"{mag:.1f}",
        "eventtype": "earthquake",
```

with `catalog_min_mag = 3.0` for all 214 confirmatory, forward-excluded and supplementary
sequences. So an event the official forecast had at issue time is absent from the prompt when,
since then, (a) its magnitude was revised below 3.0, (b) it was relocated outside the query
circle or re-timed outside the catalog span, (c) its type was changed from "earthquake", or
(d) it was merged into another event (ADR 0011 lines 65-67 state the association case). The
preregistration lists deletion only. ADR 0011 lines 86-88 attribute the misses of the check to
deletion ("all 222 misses are undercounts of 1-4 events (consistent with deleted events). They
sit" / "mostly in M3 counts of five small US-network sequences"); undercounts at M3 are
equally what case (a) produces.

What it could change: prompt content near M3 (and the M3 descriptive scores); for M>=5 the
check agrees in 99.98% (ADR 0011 line 85), so the primary score is hardly touched. Reading:
harmless for the primary test; a gap the list at lines 29-42 could name.

### 6.2 Events without a history are shown with today's values, and the freeze check counts them only from M4

Code, `src/laf/asof.py:213`:

```
    extra = hindsight.loc[~hindsight["id"].isin(have) & (hindsight["time_ms"] < t_ms), cols]
```

and `src/laf/tables.py:352-355`:

```
            # events shown to forecasters (M >= 4) that lack a history; 0 expected
            rows["issue_times"][-1]["n_hindsight_m4"] = int(
                (visible["from_hindsight"] & (visible["mag"] >= 4.0 - 1e-6)).sum()
            )
```

ADR 0011 lines 34-35: "such rows `from_hindsight` and `issue_times.n_hindsight_m4` counts those
a forecaster would see" / "(M >= 4). The freeze requires 0." and line 83: "`n_hindsight_m4` = 0
for every issue time". The v3 items list events from M3.0 (`src/laf/items.py:130`,
`src/laf/freeze.py:120`), so an event of M3.0 to 3.9 whose history request failed would be in
the prompt with today's origin and magnitude and would not be counted by the check. The
preregistration does not mention the fallback (ADR 0011 does). Whether any such row exists I
could not check; it is the count of `issue_catalogs` rows with `from_hindsight` and
`mag >= 3.0` in the three frozen snapshots (prompt content, no outcome). Reading: probably
zero (`laf asof` fetches every catalog event by default, `src/laf/cli.py:51`), but the stated
check does not show it. Worth one count by the lead.

### 6.3 Only events ComCat types as "earthquake" are counted or shown

`src/laf/usgs.py:52` (`"eventtype": "earthquake"`), stated in `docs/data-card.md:14`, not in
the preregistration (line 377 says "ComCat counts of events"). It excludes explosions, quarry
blasts and other types from outcomes and prompts. Reading: harmless; the official forecast's
own target is earthquakes.

### 6.4 What makes an official version "valid"

The preregistration uses "valid" (lines 351, 358, 359) without defining it. In code a version
is invalid, and can never be an issue time, when:

- its JSON fails the schema after at most one repair of trailing commas
  (`src/laf/oaf.py:223-233`);
- any bin of any window, the unused "1 Year" window and the M>=6 to M>=8 bins included, has
  a probability outside [0, 1], decreasing fractiles, a median outside its 95% range, bins not
  strictly increasing, or a higher bin's fractile above a lower bin's (`src/laf/oaf.py:42-53`,
  `src/laf/oaf.py:62-73`);
- its windows do not share one start, the region is not a circle, or neither `Mc` nor `Mcat`
  is numeric (`src/laf/oaf.py:106-119`);
- it was created at or before the mainshock, its `magMain` differs from today's magnitude by
  more than 0.25, or its circle's centre is more than max(50 km, half the radius) from today's
  epicentre (`src/laf/oaf.py:202-212`).

A version can therefore be dropped for a defect in a window or bin the study does not score.
The product's `status` field is stored but not used (`src/laf/oaf.py:251-261`,
`src/laf/tables.py:145`), so a product version stays eligible whatever its status, as long as
its `forecast.json` is listed. Documented: ADR 0004 line 19, ADR 0007 lines 23-25, ADR
0013 lines 86-100, the data card's quality findings. Reading: harmless as a rule; the number
of versions lost per reason is in `oaf_versions.error` and could be reported with the attrition.

### 6.5 Two versions with the same information cutoff: the one posted first is kept

`src/laf/tables.py:155` (`duplicate = f.info_cutoff_ms in forecasts`) and
`src/laf/tables.py:178-179` (`if duplicate:` / `continue`), in posting order
(`src/laf/oaf.py:262`). Stated in ADR 0004 line 18 ("Duplicates (same information cutoff) keep
the earliest posted version."), not in the preregistration. When windows start before
creationTime, two versions computed at different times share the cutoff (the window start);
the earlier post is the official forecast of the cell, the later one is ignored. Reading:
documented by reference; harmless.

### 6.6 A window that starts at or before the mainshock is not refused

`src/laf/oaf.py:202-203` checks the creation time only:

```
        if self.creationTime <= origin_ms:
            return "created before the mainshock"
```

A valid version created after the mainshock whose `timeStart` is at or before the origin would
have an information cutoff before the mainshock, become "first" with a non-positive
`elapsed_days` (stratum "under 1 day"), show a catalog without any aftershock, and its window
would contain the mainshock itself, which the count does not exclude
(`src/laf/tables.py:311`: `else count_in_window(cat, scoring, t0, t1, m),` on the full
catalog, mainshock included). I do not know that such a version exists; nothing in the code
rules it out. It is checkable without outcomes: any `issue_times.elapsed_days <= 0`. Reading:
one count by the lead; if it is zero, nothing to do.

### 6.7 Scoring keeps only sequences whose config role is "test-post"

`src/laf/d2.py:193` (`roles: tuple[str, ...] = ("test-post",)`), `src/laf/d2.py:237`, and
`src/laf/cli.py:808` (`samples, _ = analyze(proc, runs, score=PRIMARY_SCORE)`): `laf
confirmatory` scores a sequence only if its role in the config is `test-post`. All 214
sequences of the three confirmatory configs have that role (the candidate config's header
calls it "a placeholder so the registered code applies"), and `laf outcome-config` writes it
for live sequences (`src/laf/outcome.py:49`). Reading: harmless today; a sequence given
another role would vanish from every test without a message.

### 6.8 A sequence with no valid version still gets issue times and items

`src/laf/tables.py:54-56` gives such a sequence scheduled issue times (origin + 0.3 d and
origin + t), `src/laf/items.py:117` builds an item for every issue time, and
`src/laf/confirmatory.py:821-837` selects batch items by sequence, not by issue source. The
cells are dropped at scoring (`oaf_cell`, `src/laf/d2.py:237`). Reading: harmless for the
results (cost only); it matches "drops out" at line 352.

### 6.9 The catalog horizon: 30 days before to 90 days after the mainshock

`src/laf/usgs.py:163-164`, `src/laf/usgs.py:215`; stated in `docs/data-card.md:28-29`.
Besides 5.1: an issue time later than day 90 would get a prompt catalog that stops at day 90,
and the prompt never shows events earlier than 7 days before the mainshock
(`src/laf/tables.py:35`, `src/laf/tables.py:329`) or outside the version's own circle on the
rebuilt location (`src/laf/tables.py:330-333`); both are in `docs/data-card.md:73`. The
official model itself used only events after the mainshock, so the 7 days of foreshocks are
extra information for the other forecasters. Reading: harmless; documented outside the
preregistration.

### 6.10 Small numeric conventions

- The Wells-Coppersmith radius is rounded to 0.1 km (`src/laf/catalog.py:46`).
- The catalog query sends the radius with one decimal and times cut to whole seconds
  (`src/laf/usgs.py:33-35`, `src/laf/usgs.py:50`); counts are filtered locally in ms.
- An origin version without `indexTime` is dated by its `updateTime`, and an origin product
  whose latest version has no magnitude or time is skipped in favor of another product
  (`src/laf/asof.py:165`, `src/laf/asof.py:196`).
- Daily counts use the tolerance 1e-6 at M3 and none at M4, M5, M6 (`src/laf/items.py:101-104`).

Reading: harmless.

### 6.11 The supplementary list and L

`config/sequences_supplementary.toml:2` covers origins in [2026-10-29, 2026-12-04); the outcome
snapshot keeps a frozen sequence in the retrospective part only when `origin_ms < live_start`
(`src/laf/outcome.py:125-126`), so a supplementary sequence that began on L's day after L is
left to the prospective part. This follows section 5 (line 467) and belongs to the audit of the
prospective arm; noted here because `candidates.py` is in this audit's file list.

## 7. What I did not cover

- Anything that needs the built tables or raw downloads: the counts 254, 49, 10, 89, 23, 7,
  175, 13, "35 California candidates", the completeness figures of lines 39-40, 99.05% and
  96.85% of 23,264, the membership of the candidate list, whether any frozen item has a
  hindsight row, a non-positive elapsed time or a null baseline probability, and how many
  cells 5.1 and 5.2 touch. Each is named above with the outcome-blind columns that answer it.
- The prospective side of every item: line 28, lines 36-37, lines 361-363, section 4's last
  item, L, S, the detector (`live.py`, `live_watch.py`, `prospective.py`, `live_scores.py`).
- Prompt rendering (`prompts.py`, the templates): how the 800 rows, the daily counts and the
  mainshock line appear in the text, and whether the mainshock also appears in the listed
  catalog.
- The baselines and the ETAS refit (their inputs are the same issue catalogs), the scoring
  rules, the tests, the descriptive tables and the hindsight analysis.
- The history claims of section 11 (lines 866-905: what was run on which day), the public post
  of the hashes, the OpenTimestamps proofs, the GitHub rulesets, and
  `.github/frozen-paths.txt`.
- The E1 outcome pool's 515 ids (`data/raw/training/outcomes`), so "none of the candidates is
  development" is checked against the two development configs only.
- Tests were read by name and in two places (`tests/test_candidates.py`,
  `tests/test_oaf.py:113-138`); none was run.

## 8. Method notes

No `laf`, `python`, `uv` or test command was run. Hashes in section 3 were computed with
`sha256sum` on `git show prereg-v2:<path>` output. One slip against the rule of writing a
single file: while comparing the id lists of the configs I wrote four scratch files to the
shell's temporary directory, outside every repository, and deleted them in the same command.
