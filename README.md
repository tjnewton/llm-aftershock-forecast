# live

Study records of the live arm (prereg v2 section 5, frozen at the tag `prereg-v2`;
docs/adr/0017-live-pipeline.md). The paid detector (`laf live-watch --paid`) is the only writer.

- `start.json`: L, the live arm's start (epoch ms UTC) and the commit the detector runs, written
  once before its first poll. Only sequences with origin at or after L are admitted.
- `<sequence id>/<OAF update ms>/answers.seal.json`: SHA-256 of the items and the model answers,
  and the seal time. Pushed before the baselines run.
- `<sequence id>/<OAF update ms>/baselines.seal.json`: SHA-256 of the pipeline's baselines.
- `*.ots`: OpenTimestamps proofs of each seal file, one per calendar, pending until Bitcoin
  confirms (`ots upgrade`, then `ots verify`, with the official client).
- Once every window of an issue has closed, its items, answers and baselines are released here;
  they must hash to the seals above.

These are research forecasts, not official forecasts. Outcomes are scored only after the stop
`S` and the outcome snapshot at S + 90 days (prereg v2 section 5).
