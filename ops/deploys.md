# Deploys of the detector's service worktree (runbook section 0.4)

One line per deploy, written at the time and never edited afterwards. From 2026-12-13, lines
give the UTC time, the commit and the reason, without paths or machine details.

2026-11-04T11:27:57Z 22c337e9 dry run moved into the service worktree under the startup task (T16)
2026-11-04T17:40:02Z 7329a4c7 pre-freeze review fixes (#98-#102): 40-day poll lookback, receipts from the branch, live-status; first step crashed on the hand-made seal check/mac-2026-11-01 (no items), stopped at 17:41:13Z by adding it to receipts_missing in the dry run's state.json; code fix in #104
2026-11-04T23:22:26Z f09a30fa receipt and release housekeeping never stop the detector, a seal without items gets its receipt (#104); check/mac-2026-11-01 taken off receipts_missing while stopped, its receipt came on the first poll (live-test 60ad5823)
2026-11-12T10:44:58Z fe904a0b prompt v3 and the probability score on the live path (#110-#114): new issues seal each baseline's probability of at least one M>=5 earthquake; live_watch.py unchanged; run by Tyler (admin PowerShell, runbook section 0.4), first poll on this code 10:45:04Z, no error
2026-11-20T00:04:06Z f1cb6232 the issue catalog keeps its columns when the forecast's circle holds no event (#123): the dry run's us6000ubw3 failed with KeyError 'issue_id' at the 2026-11-19 00:33:54Z poll; only live.py changed on the detector's path; run by Tyler (admin PowerShell, runbook section 0.4, card 20261119-04), last poll on fe904a0b 23:53:57Z, first poll on this code 00:04:13Z, no error
2026-12-03T17:58:32Z ba1eced2 THE LIVE START (L): the tag prereg-v2 deployed with the paid detector (`laf live-watch --paid --publish ..\laf-live --out runs\live --live-data data\interim\live`), replacing the dry run (its final log 266c9caf on live-dryrun); live reserves $40 Claude and $50 OpenAI a month (deviation v2, 2026-12-03T17:13Z); uv 0.13.10 since 2026-12-01T14:13Z (0.12.2 before, no commit change); run by Tyler (admin PowerShell, chief tools\laf-live-start.ps1); start.json 6da97f54 on live; first poll 17:58:41Z, no error; `laf live-status`: 0 of 26 eligible, S 2027-06-03T17:58Z
