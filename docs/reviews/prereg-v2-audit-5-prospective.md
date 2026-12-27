# Audit 5: the prospective protocol against the live service's code

Scope: `docs/preregistration-v2.md` section 5 (lines 388 to 513), the last item of section 4
(lines 381 to 387), and the entries of section 13 that restate them. Code read in the
`laf-review` worktree, whose `src/laf` is identical to the tag `prereg-v2` (ba1eced2), the
commit `ops/deploys.md:11` names as deployed with the paid detector. Nothing was run. Nothing
under `runs/` or `data/` was opened, so every statement about what the service has done so far
is "not verified"; this report is about what the code does.

Verdicts: MATCH, MISMATCH, NOT BUILT, UNCLEAR. "Failure path" after a verdict means the normal
path matches and only the named failure differs. "Recorded" means `docs/deviations.md` holds it.

## Summary

The normal path matches the registration: 10-minute polls, the inclusion rule with decisions
fixed at first detection, two items per issue, answers sealed and pushed before the baselines,
the on-time rule on GitHub's own push time with a strict inequality, the budget order, the stop
rule's arithmetic and both software gates.

Nothing found lets a late matched item count as on time. The on-time test compares GitHub's
activity timestamp with the official window start; this machine's clock is not in it.

Six things for the author, in order of what they could change in test B:

1. A released issue without a baselines record is not scored at all, though its answers were
   delivered and may be on time (row 27). The registration says every released issue is scored
   and that only undelivered answers are left out.
2. A matched cell is dropped without a listing when the outcome snapshot holds no published
   probability for its version, which happens when a later revision leaves the mainshock's
   magnitude more than 0.25 from the version's own (U2).
3. "Origin in [L, S]" is tested on two different origin values: the detector and S use the
   origin at first detection, the analysis uses the origin in the item (row 34). The sequence
   that defines S sits exactly on the boundary.
4. "Tried once, never backfilled" does not hold on one path: a version whose first try failed
   before its folder was reserved is issued later when the next new version is a duplicate or
   invalid (row 25). The same path can issue a version twice after a change of preferred ID.
5. An exclusion decision (magnitude, aftershock, before the start) lives only in the detector's
   local state; after a lost or restored state it is taken again on revised values (row 5).
6. The outcome fetch has no handling for a superseded event ID (row 4).

## Table of rows

| # | Prereg line(s) | Promise | Code | Verdict |
|---|---|---|---|---|
| 1 | 381-382, 347-354 | A new event with origin at or after L qualifies by the magnitude rules: M>=5 primary, M4.0-4.9 from the listed US regional networks secondary | `prospective.py:38-48`, `live_watch.py:135-138` | MATCH |
| 2 | 383-384, 329-331; decisions 4, 19 | Backward aftershock rule: inside the circle of a larger event from the previous 365 days, same context catalogs | `prospective.py:277-315`, `catalog.py:44-46` | MATCH |
| 3 | 385 | A sequence once included is never removed | `live_watch.py:132-149`, `316-327`, `359-362` | MATCH |
| 4 | 386 | Event identities are matched through ComCat's associated IDs | detector `live_watch.py:103-107`, `316-327`; scoring `live_scores.py:165`; outcome fetch `usgs.py:192-193`, `outcome.py:40-50` | NOT BUILT (outcome fetch); MATCH in the detector |
| 5 | 348-349, 471-473 | Magnitude and inclusion are those at first detection | `live_watch.py:132-142`, `373-382` | MATCH for included sequences; MISMATCH (failure path) for excluded ones |
| 6 | 391; decision 3 of ADR 0017 | ComCat is polled every 10 minutes | `live_watch.py:46`, `452-457` | MATCH |
| 7 | 391-392, 357-363; decision 3 | Each scheduled official version gets two items; only scheduled versions are forecast; the schedule is applied in real time | `prospective.py:260-274`, `331-333`; `tables.py:45-67`; `live.py:53` | MATCH (see U1) |
| 8 | 393 | Matched item on the version's own windows | `live.py:57-60` | MATCH |
| 9 | 394-398; decision 15 | Strict windows open at the next full hour at least 30 minutes after detection | `prospective.py:53`, `329-330`; `live.py:34-35`, `61` | UNCLEAR |
| 10 | 400 | Answers (k samples) sealed first, one record with its SHA-256 | `prospective.py:214-250`, `353-354` | MATCH |
| 11 | 401-403 | Baselines sealed in a second record, after the answers | `prospective.py:355-358` | MATCH |
| 12 | 404-407 | Prompt `v3A`; each baseline's probability of at least one M>=5 sealed beside its quantiles | `prospective.py:31`, `65`, `201-207` | MATCH |
| 13 | 408-409 | Each record gets an OpenTimestamps proof and is committed to `live` in real time | `publish.py:90-116`, `119-132` | MATCH; MISMATCH (failure path) |
| 14 | 409-410, 418-421 | Full records released after all windows close, each file checked against its published hash, with a notice | `live_watch.py:264-282`, `publish.py:135-167` | MATCH |
| 15 | 411-415 | Seal pushed at once, then proofs from three calendars; receipt read from the activity API; dry run to `live-test`, study to `live` | `publish.py:26-30`, `104-116`, `228-259`; `live_watch.py:412-416` | MATCH |
| 16 | 416-417 | Each push receipt is committed beside its seal (`receipt.json`) | `live_watch.py:218`, `249-256` | UNCLEAR |
| 17 | 422-424 | Paid path spends only a fixed live reserve per provider, counted on spend files published with each answers seal | `prospective.py:156-177`, `live_watch.py:175-183`, `438` | MATCH |
| 18 | 425-427 | Host: the Windows machine for the whole live arm | `ops/deploys.md:11-12` | MATCH (procedural) |
| 19 | 428-430; decision 22 | On time: the answer record's hash reached GitHub's push receipt before the item's first window opened | `live_scores.py:124-127`, `142-143`; `publish.py:228-259`; `prospective.py:243-249`; `confirmatory.py:691` | MATCH |
| 20 | 440-443 | The push time is read from GitHub's activity record by this machine and committed beside the seal | `live_watch.py:202-261` | MATCH (see U4: no receipt means late) |
| 21 | 431-439; decision 48 | Dry-run on-time counts; the paper reports the on-time share by slot | `live_scores.py:276-309` | NOT BUILT (share by slot); counts not verified |
| 22 | 444 | Late, missed and failed items are listed with reasons | `live_scores.py:207-235`, `238-273`; `cli.py:887-892` | UNCLEAR |
| 23 | 444-447 | Missed includes every scheduled version of an included prospective sequence that was never issued; `live_scores.unissued`; `live_missed_*.csv` | `live_scores.py:238-273`, `cli.py:889-890` | MATCH (see U2, U6) |
| 24 | 444; `live_watch.py:12-13` | Each version is tried once | `live_watch.py:366-367`, `prospective.py:334-337` | MATCH |
| 25 | 444 | Never backfilled | `live.py:53`, `prospective.py:331-337`, `live_watch.py:383-384` | MISMATCH (failure path) |
| 26 | 448-450 | Failed means no answer was delivered (an error, or no reported model); a delivered invalid answer is scored, never excluded | `live_scores.py:48-51`, `72-83`; `confirmatory.py:499` | MATCH |
| 27 | 448-450, 647 | (same) and "Every released issue is scored" | `live_scores.py:122-123` | MISMATCH (failure path) |
| 28 | 451-453 | On-time and late versions compared on magnitude, network, time since the mainshock, official model type; `confirmatory_timeliness_*.csv` | `live_scores.py:276-309`, `sensitivity.py:234-235`, `cli.py:875`, `895-897` | MATCH |
| 29 | 455-459; decision 26 | L is the paid detector's start; `start.json` (`start_ms`, the deployed commit) committed before the first poll; only origins at or after L admitted, "before the start" otherwise | `live_watch.py:445-450`, `68-74`, `137-138`, `344` | MATCH |
| 30 | 460-466; decisions 8, 19, 26 | Retrospective part: origin before L; supplementary snapshot by `laf candidates`, backward half only, not development | `candidates.py:39-63`, `confirmatory.py:682-684`, `outcome.py:125-126` | MATCH ("195 plus 3" and the 7 days not verified in data) |
| 31 | 467-468 | A sequence belongs to exactly one part; B also reported for each part | `confirmatory.py:683-688`, `694-696`, `754-757`; `outcome.py:125-129`, `144` | MATCH |
| 32 | 470-476; decisions 23, 27 | S = min(L + 182 days, latest origin among the first 26 eligible in order of first detection); eligible = included as primary at first detection; `laf live-status` reports it | `live_status.py:19-20`, `29-50`, `76-85` | MATCH |
| 33 | 471-473 | `inclusion.json` on `live` records the detection time | `live_watch.py:141-142`, `373-379` | MATCH |
| 34 | 474-475, 467 | Prospective sequences have origin in [L, S] | detector `live_watch.py:137-140`; S `live_status.py:47`; analysis `confirmatory.py:685-688`, `live_scores.py:168` | UNCLEAR |
| 35 | 477-479; decision 23 | Once `config/live_stop.toml` is in the checkout, an origin after S is not admitted; admitted sequences keep their issues; releases continue | `live_watch.py:110-118`, `139-140`, `343` | MATCH (working directory not verified) |
| 36 | 480 | The 6-month clock does not pause | `live_status.py:20`, `45` | MATCH |
| 37 | 481-482; decision 7 | One outcome snapshot for A and B at S + 90 days | `splits.py:26`, `83-89`; `cli.py:1433-1434`; `outcome.py:187-195` | MATCH (not before; "one" is procedural) |
| 38 | 483-490 | `laf outcome-config`, `laf outcome-snapshot`: frozen inputs checked against a manifest, outcomes from the fresh fetch, origins at L or later from the fresh fetch alone | `outcome.py:30-57`, `60-95`, `98-184` | MATCH |
| 39 | 491 | No early stopping | no code computes a score before the gate (`splits.py:98-104`) | MATCH |
| 40 | 492-497; decision 7 | No interim looks; second gate; `laf live-score` refuses v2 records | `splits.py:63-104`, `live_scores.py:121`, `live.py:152`, `cli.py:804` | MATCH |
| 41 | 498-499; decision 12 | Order: Opus 5.5 matched, Opus 5.5 strict, then gpt-6.1-sol; misses listed as "missed: budget" | `prospective.py:28`, `90-108` | MATCH |
| 42 | 500-502 | Each provider its own reserve; a group (item and model, k answers) runs if its worst case fits what is left | `prospective.py:79-82`, `95-107`, `171-176` | MATCH |
| 43 | 503-506; decision 31 | Secondary sequences only within the first half of a provider's monthly reserve | `live_watch.py:157`, `176-177`; `prospective.py:176` | MATCH |
| 44 | 498 with decision 18 (960) | The reserve amounts: $20 (Claude) and $25 (OpenAI) a month | environment variables read at `prospective.py:172-173` | Recorded (`docs/deviations.md:160-174`: $40 and $50) |
| 45 | 507-508, 271-273, 311-312; decisions 13, 17 | Live models Opus 5.5 and gpt-6.1-sol at effort `high`; k = 3; cap 32,000; Claude streams | `prospective.py:28-32`, `62-71`, `125`; `confirmatory.py:414-421`; `providers.py:31-38`, `79-80` | MATCH |
| 46 | 509-512; decision 16 | Live start right after the tag, once one paid end-to-end check passed | `ops/deploys.md:11`; `cli.py:768-786` | MATCH (procedural; the check itself not verified) |

Decisions of section 13 that restate these rows: 3 (row 7), 4 and 19 (rows 2, 30), 6 (rows 8,
9), 7 (rows 37, 40), 8 (rows 30, 31), 12 (rows 41, 42), 13 (row 45), 15 (row 9), 16 (row 46),
17 (row 45), 18 (row 44), 22 (row 19), 23 and 27 (rows 32, 34, 35), 26 (row 29), 31 (row 43),
48 (rows 19 to 21). None of them adds a promise the rows above do not hold.

## Rows that are not MATCH

### Row 27. A released issue without a baselines record is not scored

Preregistration, lines 448-450:

> - "Failed" means a pipeline or transport failure: no answer was delivered (an error, or no
>   reported model). A delivered invalid answer, even one without text, is scored under
>   section 7, never excluded.

and line 647 (section 6, describing `laf.live_scores`):

> `laf.live_scores`). Every released issue is scored on the outcome snapshot: whether an

Code, `src/laf/live_scores.py:122-123`:

```python
        if not (d / "baselines.jsonl").exists():
            continue  # a pipeline failure: no registered penalty pool; listed by `live_items`
```

What differs. The answers record and the baselines record are separate. `run_issue` seals and
pushes the answers (`prospective.py:353-354`), then waits for three calendar replies inside
`publish` (`publish.py:109`), and only then computes the baselines (`prospective.py:356`). If
the baselines step raises, or the machine restarts in between, the answers seal is on the
branch and the issue is never completed: at the next poll `run_issue` returns
`"already published"` (`prospective.py:334-335`). The release then publishes `items.jsonl` and
`calls.jsonl` alone (`publish.py:153-155` skips the missing seal), and `live_samples` skips the
whole issue, matched item included. The comment's reason, a penalty pool, belongs to the earlier
draft's rule; the registered penalty for the primary score is a fixed log 2 (line 694) and
needs no baseline.

What it could change in test B. On-time matched items with delivered Opus 5.5 answers drop out.
A baselines failure need not be random: the pipeline error that `ops/deploys.md:10` records
came from the shape of one sequence's catalog (no event inside the forecast's circle), in an
earlier step of the same pipeline, so such a loss can select on the sequence.

Recorded in `docs/deviations.md`: no. `live_items` shows such an issue (`baselines` false,
`live_scores.py:227`), so it is listed, but the registration does not say it is left out.

Reading: a deviation to bring to the author. The decision is whether such an issue is scored
on its answers (which the text says) or left out and reported (which the code does).

### Row 34. "Origin in [L, S]" is tested on two origin values

Preregistration, lines 474-475:

> latest keeps all 26 in [L, S] when one is detected late. Prospective sequences have origin
> in [L, S] (decisions 23 and 27). `laf live-status` reports L, the eligible sequences in

The detector and S use the origin of the event document at first detection,
`src/laf/live_watch.py:141-142`:

```python
        decided[key] = {"tier": tier, "reason": reason, "mag": float(p["mag"]), "lat": lat,
                        "lon": lon, "time_ms": int(p["time"]), "detected_ms": now_ms}  # fmt: skip
```

`src/laf/live_status.py:47`:

```python
        latest = max(r["time_ms"] for r in seqs[:ELIGIBLE_N])
```

The analysis uses the origin inside the item of the sequence's earliest scored row,
`src/laf/confirmatory.py:685-688`:

```python
    first = live.sort_values("elapsed_days").drop_duplicates("sequence_id").set_index("sequence_id")
    end = stop_ms if stop_ms is not None else np.inf
    pro_ids = {str(sid) for sid, r in first.iterrows()
               if live_start_ms <= r["origin_ms"] <= end and r["tier"] == "primary"}  # fmt: skip
```

with `src/laf/live_scores.py:168`:

```python
                    "origin_ms": it.mainshock.origin_ms, "mag": it.mainshock.mag, "tier": tier,
```

and `src/laf/items.py:121` (`origin_ms=int(s["origin_ms"])`, the event document fetched for
that issue).

Two readings. (a) The origin is the one at first detection, as the magnitude is (line 348).
(b) The origin is whatever ComCat shows when the item is built. The detector and S take (a);
the analysis takes (b). A third value, the outcome snapshot's origin, decides which sequences
`unissued` lists (`live_scores.py:258-259`).

What it could change in test B. Normally the two values come from two downloads seconds apart
and agree. They differ when the first scored issue of a sequence is not the one at first
detection (the first issue failed, was missed, or lacks baselines) and ComCat has revised the
origin time meanwhile. The sequence that defines S has origin equal to S: a revision that
moves its origin later by any amount puts it outside `<= end`, and the prospective part loses
one of its 26 sequences. The same holds, less sharply, at L.

Recorded: no. Reading: a wording ambiguity with a real edge. The author should say which
origin governs before the analysis runs.

### Row 25. A version whose first try failed can be issued later (backfill), and a version can be issued twice after an ID change

Preregistration, line 444:

> - Late, missed and failed items are listed with reasons and never backfilled. Missed

Code. The detector marks versions as tried before anything else, `src/laf/live_watch.py:366-367`:

```python
            # tried once: a failure below is logged, never retried (prereg v2 section 5)
            seen[key] = sorted(set(seen.get(key, [])) | {v["update_ms"] for v in vs})
```

but the issue is never built from the version that triggered it. It is built from the valid,
non-duplicate version with the latest information cutoff, `src/laf/live.py:53`:

```python
    newest = ov[ov["valid"] & ~ov["duplicate"].astype(bool)].sort_values("info_cutoff_ms").iloc[-1]
```

and the only guards against repeating a version are the branch and the local folder,
`src/laf/prospective.py:334-337`:

```python
    if issued(f"{seq.id}/{update_ms}"):
        return {"skipped": "already published", "update_ms": update_ms}
    out = out_root / seq.id / str(update_ms)
    out.mkdir(parents=True, exist_ok=False)  # reserved before any paid call: no duplicate issue
```

What differs. Take a scheduled version V1 whose try failed before line 337: the aftershock
query failed (`live_watch.py:369`), the sequence fetch failed (`live_watch.py:172`), or the
tables failed to build. No folder and no seal exist for V1. When a later version V2 of the same
event arrives and is invalid, or a duplicate (same information cutoff as V1, `tables.py:155`),
or has an earlier cutoff than V1, `newest` is V1 again. V1 is still scheduled, is not on the
branch and has no folder, so it is issued now: model calls are paid and both records are
sealed. That is a backfill. The log line for V2 says `superseded` and no log line carries V1's
hashes (`live_watch.py:396-398`: `own` is false for every new version).

The same lines give a second issue of one version after a change of preferred ID. Seals and
folders are named by the event's current ID (`live_watch.py:372`, `383`, `180`), versions seen
are tracked by the original key. If V1 was issued under the old ID and the next new version
under the new ID is invalid or a duplicate, `issued("<new id>/<V1>")` is false and V1 is
issued again under the new ID.

What it could change in test B. Probably nothing in B itself: the matched item of a backfilled
or repeated issue is judged by its real push time and will be late in nearly every case, since
its first window opened near V1's cutoff. It does add a strict item that no scheduled detection
produced (S5), spends reserve, and after an ID change puts two rows for one official version
under one sequence in `live_samples` (`live_scores.py:164-165`). If V1's windows had not yet
opened, the backfilled matched item would count as on time, correctly by the registered rule.

Recorded: no. Reading: a deviation to bring to the author as a known failure path; harmless
for the on-time rule. Whether it has happened can be read from the branch: an issue folder
whose update time has no detection record with a slot in the detector's log.

### Row 5. Exclusion decisions do not survive a lost local state

Preregistration, lines 348-349:

> - Mainshock magnitudes are those of the frozen snapshot (retrospective) or at first
>   detection (prospective). Test B therefore uses both definitions, one in each of its

Code. Only an inclusion is published, `src/laf/live_watch.py:373`:

```python
            if tier and seq_dir and not (seq_dir / "inclusion.json").exists():
```

and a lost state is rebuilt from the branch only for those, `src/laf/live_watch.py:359-362`:

```python
            if key not in decided and (known := _decision_on_branch(publish_to, doc, event_id)):
                key = known.pop("key", None) or known["folder"]  # its original tracking key
                known.pop("folder")
                decided.setdefault(key, known)
```

What differs. A sequence decided as `magnitude`, `aftershock`, `before the start` or
`after the stop` is recorded in `state.json` alone (`live_watch.py:141-142`, `312`). If that
file is lost, or restored from an older backup (runbook section 7, step 3), the sequence's next
new version finds no decision and `inclusion` decides again on the values ComCat shows then
(`live_watch.py:132-142`), with a new `detected_ms`. An event that was M4.9 at first detection
and is M5.0 now would be admitted as primary; an event excluded as an aftershock of an event
since revised would be admitted.

What it could change in test B. It could add a primary sequence on revised values, and that
sequence would count toward the 26 with a late detection time.

Recorded: no. `ops/deploys.md` shows no restore so far. Reading: a failure path to bring to the
author; nothing to do unless a restore happens, and then the affected window (from the backup's
time to the loss) should be checked by hand against the old log.

### Row 4. The outcome fetch cannot follow a superseded event ID

Preregistration, line 386:

> - Event identities are matched through ComCat's associated IDs.

The detector does this (`live_watch.py:103-107`, `316-327`) and the scores group a changed ID
under the first key (`live_scores.py:165`). The outcome side lists both IDs for the fresh fetch,
`src/laf/outcome.py:31-33`:

```python
    """Write one config: the sequences of `configs`, then each live item's sequence ID not among
    them (a changed preferred ID adds the new one) and each included sequence's folder, issued
    or not (its scheduled versions are listed when missed: `live_scores.unissued`); returns the
```

but the fetch refuses a document whose ID is not the one asked for, `src/laf/usgs.py:192-193`:

```python
    if event.get("id") != event_id:
        raise ValueError(f"{event_id}: event document has id {event.get('id')!r}")
```

and `laf fetch` has no handling around it (`cli.py:338-342`). If ComCat answers a query for a
superseded ID with the document under its preferred ID (the case this check exists for; not
verified here), the fetch at S + 90 days stops at the first sequence whose ID changed during
the live arm. Without that sequence in the snapshot, `live_samples` stops too
(`live_scores.py:139-140`: `outcome snapshot lacks live sequence`).

What it could change in test B. Nothing silently: both failures are loud. But passing them
needs a code or config change after the freeze, on the path that counts outcomes.

Recorded: no. Reading: not built; to bring to the author now, since the remedy is a deviation
and is better written before any outcome is seen.

### Row 9. "Detection" in the strict rule

Preregistration, lines 394-395:

> - a **strict** item, whose windows open at the next full hour at least 30 minutes after
>   detection (kept, decided 2026-11-01: on live data the items and baselines took about 21 s

Code, `src/laf/prospective.py:329-330` and `53`:

```python
    t0 = clock()
    tables, items, update_ms = issue(data_dir, snapshot, seq, int(t0 * 1000))
```

```python
    strict_ms = next_full_hour(now_ms + STRICT_LEAD_MS)
```

Two readings. (a) Detection is the poll that saw the version (`t_poll`, the time
`inclusion.json` records as `detected_ms`). (b) Detection is the moment the issue starts to be
built. The code takes (b): `t0` is this machine's clock after the sequence fetch
(`live_watch.py:172`) and after every earlier event of the same poll has finished, model calls
included (the loop at `live_watch.py:352` is sequential). The strict window therefore opens at
the same hour as under (a) or one or more hours later, never earlier.

What it could change in test B: nothing (strict items serve S5). Recorded: no. Reading: a
wording ambiguity, harmless.

### Row 13. A record can end with fewer than three proofs, or none

Preregistration, lines 408-409:

> - Each record gets an OpenTimestamps proof and is committed to the `live` branch in real
>   time. Full forecasts are published after their windows close, with a note that they are

Code, `src/laf/publish.py:119-122`:

```python
def stamp(path: Path, *, ots=ots_proof, calendars=CALENDARS) -> tuple[list[str], dict]:
    """One OpenTimestamps proof of `path` per calendar, written beside it
    (`<name>.<calendar>.ots`). Returns the proof file names and each calendar's status
    ("pending" or its error): an outage is recorded, never fatal."""
```

What differs. A calendar that does not answer is skipped, and no later code asks again for a
live seal (the only other caller of `stamp` is the manifest command, `cli.py:1420`). If all
three fail, the record has no proof. The proofs written are pending attestations; completing
them is a manual `ots upgrade` (`publish.py:7`).

What it could change in test B: nothing; the on-time rule does not use the proofs (line 429).
It weakens the outside bound that line 442-443 names. Recorded: no. Reading: harmless; worth
one sentence in the paper if any record lacks a proof.

### Row 16. Only the answers seal gets a receipt

Preregistration, lines 416-417:

> - Each push receipt is committed beside its seal (`receipt.json`), so the on-time evidence
>   stays on the branch whatever GitHub's activity retention.

Code, `src/laf/live_watch.py:218`:

```python
    for seal in sorted(publish_to.glob(f"*/*/{SEALS[0]}")):
```

`SEALS[0]` is `answers.seal.json` (`publish.py:141`). The baselines seal's push time is not
looked up or committed. Two readings: "each receipt" means the receipt of each issue (the
code), or of each seal. The on-time rule needs only the answers seal.

What it could change in test B: nothing. For S5 it means the time the baselines were sealed
rests on the commit time and the proof, not on a receipt. Recorded: no. Reading: wording
ambiguity, harmless.

### Row 21. The on-time share by slot

Preregistration, lines 437-439:

> `receipt` record's `matched_receipt_margin_s` is above 0). Test B's prospective part will
>     therefore hold few first-day cells, where the official probability is largest, and the
>     paper says so and reports the on-time share by slot.

Code. `timeliness` groups by `on_time` only (`live_scores.py:305-309`) and no published record
of an issue holds its slot: the slot is in the detector's local log (`live_watch.py:191`) and in
the missed list (`live_scores.py:270`). The log field names in the quoted text exist in the
code (`live_watch.py:253`). The dry run's counts (24 versions, 11 on time) were not verified:
they come from a log this audit may not open.

Reading: not built yet; a reporting step, computable later from each issue's update time and
`select_issue_times`. No effect on test B.

### Row 22. "Listed with reasons"

Preregistration, line 444 (quoted under row 25).

Code. A missed version gets one of two fixed reasons, `src/laf/live_scores.py:270-272`:

```python
                rows.append({"sequence_id": key, "table_sequence_id": sid, "slot": pick.target,
                             "info_cutoff_ms": pick.issue_ms, "update_ms": min(ups),
                             "reason": "not issued"})  # fmt: skip
```

(the other is `"not in the outcome snapshot"`, line 262). Late items are listed by their
receipt, failed and budget-missed answers by counts (`live_scores.py:222-234`). Why a version
was not issued (an outage, a failed fetch, superseded in its poll, the detector's error text)
is only in the detector's log.

Two readings: "reasons" are the three classes late, missed, failed (the code), or the cause of
each miss. Reading: wording ambiguity; the paper can add causes from the log by hand. No effect
on test B.

## Unregistered behavior

Things this code does that decide which live item exists, what it saw or whether it counts,
and that section 5 does not state.

### U1. Only the version with the latest cutoff is ever built

`src/laf/live.py:53` (quoted under row 25) builds the matched item from the valid,
non-duplicate version with the latest information cutoff in the event document, whichever
version triggered the poll. Consequences:

- Several new versions in one poll (10 minutes, or the whole gap after an outage): only the
  latest can be issued; a scheduled one among the others is logged as `superseded`
  (`live_watch.py:393-398`) and appears later as "not issued".
- A re-posted version whose windows start before an earlier version's (ADR 0004 lines 15-16
  names such re-posts) never has the latest cutoff, so it is never forecast, even if the final
  schedule selects it.

Effect on test B: fewer cells, concentrated where versions come quickly (the first day). The
registration covers the result ("missed", lines 444-447) but not the rule. Recorded: no.
Reading: harmless, worth one sentence in the methods.

### U2. A matched cell without a published probability in the outcome snapshot is dropped, unlisted

`src/laf/live_scores.py:152-154`:

```python
                    p_off = _p_official(bins, it.sequence_id, it.issue_ms, w.label)
                    if p_off is None:
                        continue  # no published probability to score against
```

The official probability is not sealed with the issue; it is read at S + 90 days from the
fresh fetch's `forecast_bins`, which holds only versions valid against the event's values on
that day (`tables.py:151-154`). A version is invalid when (`src/laf/oaf.py:207-208`):

```python
        if isinstance(mag_main, float | int) and abs(mag_main - mag) > 0.25:
            return f"magMain {mag_main} vs event magnitude {mag}"
```

So if a revision after an issue leaves the mainshock's magnitude more than 0.25 from the
`magMain` of the versions issued before it (or moves the epicentre too far from their circle,
`oaf.py:211`), every matched cell of those versions disappears from test B. Neither `live_items` nor
`unissued` lists them: the first has no column for it, the second lists only versions the
final schedule selects. ADR 0013 (lines 86-100) records this limitation for the retrospective
arm (122 of 11,694 versions); the registration does not carry it to the live arm, where it
removes items that were forecast and paid for. Two further effects of the same check:

- the version issued in real time as "first" can be invalid in the final schedule, and the
  next version becomes "first" there; if the revision came between the two, the detector also
  treats the next version as "first" and issues it (`prospective.py:267-274`), so one slot gets
  two issues, of which the earlier is later dropped;
- a duplicate cutoff whose earlier version turns invalid leaves the later version's
  probabilities in `forecast_bins` under the same cutoff, so the item would be scored against a
  version it was not built from.

Effect on test B: loss of on-time matched cells, mostly first-day cells of sequences whose
magnitude moved early, the cells line 438 already calls scarce. The selection is on a
magnitude revision, not on the outcome. Recorded: no. Reading: a deviation to bring to the
author: at least list these cells, and say whether the event-match check at S + 90 days or the
one at issue time governs.

### U3. A released issue without baselines is skipped

Row 27 above.

### U4. No receipt means late; the lookup stops after one day

`src/laf/live_scores.py:143`:

```python
            on_time = receipt_ms is not None and receipt_ms < first
```

`src/laf/live_watch.py:242-244`:

```python
            if now - since[rel] > RECEIPT_GIVE_UP_MS:
                _log(out, {"kind": "receipt", "rel": rel, "commit": commit, "receipt_ms": None})
                gave_up.append(rel)
```

A seal whose push time GitHub's activity list does not return within a day of the push is
never given a `receipt.json`, and its items count as late whatever the real push time. The
local push time is kept in the log but is not a fallback. This is the conservative direction
and agrees with decision 22 read strictly. The registration (lines 440-443) says GitHub's
record may lapse later; it does not say what happens when the record was never read. Effect on
test B: can only remove items. Recorded: no. Reading: harmless; state it in the paper if
`laf live-status` ever reports a seal as given up.

### U5. Events of one poll are handled one after another

`src/laf/live_watch.py:352` loops over the poll's events and runs each issue to its end,
model calls and calendar waits included, before the next event's document is fetched. The
second event's answers seal is pushed later by the first event's whole run. Effect on test B:
when two included sequences have new versions in one poll, the later-handled one (the older
origin: the feed is ordered newest first, `live_watch.py:63`) is more likely late. The on-time
rule still judges it by its real push time. Recorded: no. Reading: harmless; part of why items
are late.

### U6. A sequence whose aftershock query never succeeds leaves no trace on the branch

If the context query fails at first detection, the decision stays `pending` in local state
(`live_watch.py:136`, `144-148`), the version is marked as tried (`live_watch.py:367`) and no
`inclusion.json` is written. The query is retried only when another new version arrives
(`live_watch.py:127-128`). If none arrives, a qualifying M>=5 sequence is absent from the
eligible count (`live_status.py:32-35` reads `inclusion.json`) and from the missed list
(`live_scores.py:251-254`), so it is invisible to S and to the report. If one arrives, the
first-day slot is already lost and listed as missed. Effect on test B: one fewer sequence, or a
lost first slot. Recorded: no. Reading: harmless unless it happens; the detector's log shows it
(an error on a detection with `"inclusion"` absent).

### U7. The strict item's stated issue time is later than its catalog's end

The catalog is fetched up to the poll's time (`live_watch.py:172` passes `now_ms=now_ms`, the
poll time; `usgs.py:215`: `min(now_ms, origin_ms + CATALOG_AFTER_MS)`), while the strict item's
issue time is the later build time (`live.py:61`: `(now_ms, schedule_windows(strict_ms))` with
the `now_ms` of `prospective.py:330`). The gap is the fetch time, plus the run time of earlier
events in the same poll (U5). Models and baselines see the same catalog. Effect: none on test
B; a few seconds to minutes of events the strict item could have seen. Reading: harmless.

### U8. A sequence admitted with origin after S before the stop file is deployed

The detector refuses origins after S only once `config/live_stop.toml` is in its checkout
(`live_watch.py:343`, `139-140`). Until then such a sequence is admitted, issued and paid for;
the analysis leaves it out (`confirmatory.py:686-688`). The registration's wording (line 477,
"once ... is in the detector's checkout") allows this and `docs/freeze-runbook.md:163-165`
states it. Reading: harmless, already documented.

### U9. Validity and the schedule are recomputed at every poll from the current event document

`scheduled_slot` (`prospective.py:260-274`) picks among the versions valid now, with the origin
ComCat shows now. A version skipped as unscheduled at one poll can be scheduled at a later one
if an earlier pick has turned invalid, and is then issued if it is also the latest valid
version. This is the mechanism behind the second bullet of U2. Reading: harmless apart from U2.

### U10. The release needs the local records

`release_closed` reads the full records from the detector's own data folder
(`live_watch.py:267-268`). If that folder is lost and the backup is older than an issue, the
issue's seal stays on the branch, its records are never released, and `live_samples`, which
reads released issues only (`live_scores.py:118`), never scores it. `live_items` lists it as
not released. Reading: a failure path the runbook's backup covers; to state if it happens.

### U11. Smaller points

- `prospective.py:292`: the context query's minimum magnitude is the new event's magnitude
  rounded to two decimals (`f"{mag:.2f}"`). A magnitude with three decimals that rounds up
  would hide a context event between the two values. Harmless.
- A model call that fails after tokens were billed, or a restart during the calls, leaves no
  line in `spend.jsonl` (`prospective.py:137-144`, `340-341`), so the reserve can be overspent
  by one issue's calls. No effect on which items count.
- If a commit in the `live` worktree fails after the file was written (a seal at
  `publish.py:102`, a receipt at `publish.py:195`), the file stays in the worktree uncommitted
  and no later step commits it. `live_scores` reads the worktree, so the analysis would use a
  file the branch does not hold. Not seen in the code's tests; to check with `git status` in
  the `live` worktree before the analysis.
- The docstring at `prospective.py:4` says "prompt v2A" and the one at `prospective.py:6-7`
  says an item enters the comparison "only if the record was sealed before its first window
  opened". The code uses `v3A` (`prospective.py:31`) and the receipt (`live_scores.py:143`).
  Comments only.

## Failure paths asked about, in one place

- A push fails after the model calls: the seal is committed locally, `push_pending` pushes it
  at the end of the same or a later poll (`live_watch.py:299`, `publish.py:179-185`), and the
  receipt is the time of the push that actually carried the commit (`publish.py:246-254`). The
  item is late if that push came after its first window. No path counts it as on time.
- The machine restarts mid-issue: before the answers seal is on the branch, the reserved folder
  makes the next try fail (`prospective.py:337`), the version is never issued and is listed as
  missed; calls already paid are lost and unrecorded. After the answers seal is on the branch,
  the issue is never completed (row 27).
- A ComCat query fails during the aftershock check: the version is lost, the decision is
  retried at the next version on the first-detection values (`live_watch.py:127-128`), U6.
- The preferred event ID changes: the sequence keeps its key and its decision; a new folder
  with the same `inclusion.json` appears under the new ID; rows 4 and 25.
- A version issued twice: only by row 25's ID-change path, or by two detectors running at once
  (runbook section 7, step 1).
- A non-scheduled version issued: none found on the schedule as seen at the poll; U2 and U9
  for a version the final schedule does not select.
- A sequence admitted on revised values: row 5 (lost state) only.
- A late item counted as on time: none found.

## What I did not cover

- Anything under `runs/` or `data/`: the live log, the `live` branch's contents, the dry run's
  counts in lines 433-436, and whether any failure path above has occurred.
- The service worktree and the detector's task script: its working directory (which decides
  where `config/live_stop.toml` and `.env` are read) is not verified.
- GitHub's and ComCat's actual behavior: that the activity API returns one entry per push with
  the fields `push_times` reads, that `updatedafter` catches every new OAF product, and how
  ComCat answers a query for a superseded ID.
- Section 6's statistics on the live rows (the two-part bootstrap, `confirmatory_cells` beyond
  the filters quoted), section 3's model-change rule (`live_scores.model_changes`), the clean
  period of test B's retrospective part, and section 8's cost plan.
- `laf.etas`, `laf.analysis.baselines` and the prompt rendering: what the baselines compute
  and what the prompt shows were not audited here.
- The claim that `laf candidates` reproduces "the 195 candidates plus the 3 forward-excluded
  ones" (line 466), and that the supplementary snapshot was taken at least 7 days after L (the
  snapshot ID in the commit log and `ops/deploys.md:11` are consistent with it).
- Tests were read by name and in two places; none was run.
