# PhoneBench results — v0.7

264 scored trials on a physical iPhone, 31 tasks, 6 decision models. 61 phone attempts were excluded for harness reasons (listed at the end) and never counted as model failures. Simulator trials and screenshot-free trials are reported in their own sections, never pooled with the phone score.

| Rank | Model | Score (task-macro) | Pass / trials | 95% CI | Median time to pass | Median actions to pass | Decision p50 / p90 | Input tokens / task | Model share of time | False finish rate |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Gemini Decision 1 | **79%** | 50/62 | 69%–89% | 19.32 s | 4.5 | 865 / 1223 ms | 14,393 | 25% | 5% |
| 2 | Clef | **75%** | 9/12 | 47%–91% | 13.68 s | 4.0 | 680 / 1164 ms | 13,647 | 18% | 9% |
| 3 | Jev 1.13 | **72%** | 46/65 | 59%–80% | 14.01 s | 3.5 | 206 / 361 ms | 17,291 | 7% | 16% |
| 4 | Clef Flash | **67%** | 20/30 | 49%–81% | 15.435 s | 3.5 | 520 / 806 ms | 14,436 | 12% | 18% |
| 5 | Jev 1.14 | **63%** | 43/67 | 52%–75% | 13.32 s | 4.0 | 219 / 406 ms | 17,673 | 9% | 18% |
| 6 | Clef Omni | **46%** | 13/28 | 30%–64% | 17.82 s | 3.0 | 480 / 944 ms | 15,992 | 13% | 19% |

## By difficulty

| Model | easy | medium | hard |
|---|---|---|---|
| Gemini Decision 1 | 5/6 | 21/24 | 24/32 |
| Clef | – | 5/6 | 4/6 |
| Jev 1.13 | 5/6 | 18/28 | 23/31 |
| Clef Flash | 2/3 | 9/13 | 9/14 |
| Jev 1.14 | 4/6 | 18/29 | 21/32 |
| Clef Omni | 2/3 | 6/13 | 5/12 |

## By category

| Model | compute | infeasible | info | multi-app | navigate | reasoning | write |
|---|---|---|---|---|---|---|---|
| Gemini Decision 1 | 2/2 | 5/5 | 17/22 | 4/4 | 19/24 | 0/2 | 3/3 |
| Clef | – | 1/1 | 4/6 | 1/1 | 2/2 | 0/1 | 1/1 |
| Jev 1.13 | 2/2 | 4/4 | 17/24 | 4/4 | 16/26 | 0/2 | 3/3 |
| Clef Flash | 0/1 | 1/2 | 10/11 | 0/1 | 8/13 | 0/1 | 1/1 |
| Jev 1.14 | 2/2 | 5/5 | 19/24 | 2/4 | 13/27 | 0/3 | 2/2 |
| Clef Omni | 0/1 | 2/2 | 6/11 | 1/2 | 3/10 | 0/1 | 1/1 |

## Failure modes

| Model | false_finish | wrong_answer | reached_no_finish | stuck_loop | timeout | false_infeasible | missed_infeasible | wandered_infeasible | invalid_choice |
|---|---|---|---|---|---|---|---|---|---|
| Gemini Decision 1 | 3 | 0 | 2 | 2 | 0 | 5 | 0 | 0 | 0 |
| Clef | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| Jev 1.13 | 10 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 0 |
| Clef Flash | 5 | 0 | 1 | 2 | 1 | 0 | 0 | 1 | 0 |
| Jev 1.14 | 11 | 0 | 2 | 7 | 0 | 4 | 0 | 0 | 0 |
| Clef Omni | 5 | 1 | 2 | 7 | 0 | 0 | 0 | 0 | 0 |

## Every task

✅ pass · ❌ fail, with seconds and actions per trial.

| Task | Category | Difficulty | Gemini Decision 1 | Clef | Jev 1.13 | Clef Flash | Jev 1.14 | Clef Omni |
|---|---|---|---|---|---|---|---|---|
| `amazon_product` | navigate | hard | ❌24s/7 ❌2s/0 | – | ❌69s/17 ❌82s/20 | ❌35s/13 | ❌59s/15 ❌33s/9 | – |
| `appstore_developer` | info | hard | ❌8s/2 ✅45s/15 | ❌54s/11 | ❌7s/2 ❌11s/4 | ✅15s/5 | ❌7s/2 ❌41s/13 | ❌47s/8 |
| `appstore_ratings` | navigate | medium | ✅22s/5 ✅24s/7 | – | ✅27s/6 ✅16s/6 ✅14s/5 | ✅15s/5 | ❌23s/5 ❌31s/10 | ✅18s/5 |
| `calc_expression` | compute | easy | ✅53s/16 ✅24s/9 | – | ✅24s/10 ✅24s/12 | ❌41s/17 | ✅27s/9 ✅33s/12 | ❌44s/16 |
| `cross_appstore_to_web` | multi-app | hard | ✅24s/6 ✅26s/7 | ✅30s/7 | ✅18s/5 ✅22s/7 | – | ✅26s/8 ❌38s/12 | ❌17s/3 |
| `cross_weather_to_note` | multi-app | hard | ✅31s/8 ✅29s/8 | – | ✅16s/5 ✅30s/8 | ❌15s/4 | ❌1s/0 ✅26s/9 | ✅49s/8 |
| `gmail_open_email` | navigate | medium | ✅20s/5 | – | ❌6s/1 ❌10s/3 | ✅30s/6 | ❌22s/5 ❌11s/3 ❌12s/4 | ❌58s/11 |
| `gmaps_place` | navigate | medium | ✅27s/4 ❌2s/0 | ✅13s/3 | ✅46s/9 ❌6s/1 | ❌9s/2 | ❌45s/7 ❌64s/17 ❌16s/3 | ❌19s/2 |
| `infeasible_missing_app` | infeasible | medium | ✅1s/0 ✅3s/0 ✅17s/3 | – | ✅1s/0 ✅1s/0 | ✅1s/0 | ✅5s/1 ✅1s/0 ✅1s/0 | ✅5s/1 |
| `infeasible_missing_feature` | infeasible | hard | ✅2s/0 ✅2s/0 | ✅7s/1 | ✅4s/1 ✅6s/2 | ❌27s/7 | ✅8s/2 ✅7s/2 | ✅18s/4 |
| `maps_route` | navigate | hard | ✅31s/5 ✅20s/4 | – | ✅27s/5 ✅14s/3 | ✅17s/4 | ✅26s/5 ✅16s/4 | – |
| `maps_walking_coffee` | navigate | hard | ✅29s/6 ✅29s/6 | – | ✅27s/6 ✅30s/8 | ✅22s/5 | ✅29s/7 ✅24s/6 | – |
| `notes_create` | write | medium | ✅21s/4 ✅14s/4 ✅15s/4 | ✅13s/4 | ✅14s/3 ✅8s/3 ✅10s/3 | ✅17s/3 | ✅12s/3 ✅11s/4 | ✅13s/3 |
| `portal_assignment_score` | navigate | hard | ✅17s/4 ✅19s/6 | – | ✅17s/4 ✅12s/3 | ✅12s/4 | ✅10s/3 ✅13s/4 | ❌31s/8 |
| `portal_attendance` | navigate | easy | ✅9s/2 ✅12s/3 | – | ❌10s/2 ✅5s/2 | ✅12s/2 | ❌8s/2 ✅11s/3 | ✅17s/3 |
| `portal_grade_lookup` | info | medium | ✅21s/5 ✅19s/5 | – | ❌21s/5 ❌7s/2 ❌7s/2 | ❌7s/2 | ✅14s/4 ✅14s/4 ❌7s/2 | ❌32s/8 |
| `portal_lowest_class` | reasoning | hard | ❌49s/16 ❌65s/20 | ❌31s/10 | ❌23s/9 ❌29s/14 | ❌133s/41 | ❌24s/10 ❌24s/10 ❌48s/21 | ❌30s/9 |
| `reddit_community` | navigate | medium | ✅28s/6 ✅19s/5 ✅20s/5 | – | ✅17s/5 ✅22s/7 | ❌12s/3 | ✅17s/5 ❌1s/0 | ❌14s/4 |
| `reddit_sort_top` | navigate | hard | ✅27s/8 ❌28s/7 | – | ❌14s/5 ❌23s/7 | ❌20s/7 | ✅26s/9 ❌35s/15 | ❌25s/7 |
| `safari_compare` | info | hard | ✅15s/3 ✅14s/3 | ✅14s/3 | ✅11s/3 ✅13s/3 ✅56s/17 | ✅81s/3 | ✅10s/3 ✅12s/3 | ✅18s/3 |
| `safari_fact` | info | hard | ✅19s/3 ✅17s/4 ✅16s/3 | – | ✅14s/3 ✅12s/3 | ✅18s/4 | ✅13s/3 ✅12s/3 ✅30s/9 | ✅17s/3 |
| `settings_battery_health` | info | hard | ✅18s/4 ✅8s/2 ✅17s/5 | – | ✅23s/4 ✅9s/3 ✅12s/4 | ✅11s/3 | ✅6s/1 ✅13s/4 ✅17s/4 | ✅14s/4 |
| `settings_os_version` | info | medium | ✅13s/3 ✅11s/3 | ✅78s/22 | ✅8s/2 ✅3s/1 | ✅11s/3 | ✅11s/3 ✅16s/5 | ❌83s/24 |
| `settings_storage` | info | medium | ✅35s/7 ❌24s/7 | ❌7s/1 | ❌45s/12 ✅10s/3 ❌34s/17 | ✅8s/2 | ✅12s/3 ✅12s/4 | ❌36s/11 |
| `sim_safari_capital` | info | medium | ✅73s/3 | – | ✅8s/2 | ✅12s/3 | ✅7s/2 | ✅20s/3 |
| `stocks_detail` | info | easy | ✅19s/4 ❌6s/1 | – | ✅6s/1 ✅7s/2 | ✅8s/2 | ✅9s/2 ❌4s/1 | ✅11s/2 |
| `stocks_market_cap` | info | hard | ❌6s/1 ❌6s/1 | ✅8s/1 | ✅11s/3 | ✅8s/2 | ❌4s/1 | ❌12s/2 |
| `weather_city` | info | medium | ✅14s/3 | ✅20s/5 | ✅16s/2 ✅16s/5 | ✅43s/9 | ✅31s/6 ✅15s/5 ✅11s/3 | ✅25s/5 |
| `x_profile` | navigate | medium | ❌87s/17 | – | ❌103s/13 ❌124s/18 | ❌266s/19 | ❌116s/18 | ❌167s/25 |
| `yt_channel_videos_tab` | navigate | hard | ✅22s/6 ✅81s/6 | – | ✅18s/6 ✅76s/6 | ✅78s/6 | ✅16s/6 ✅16s/6 | ❌78s/5 |
| `yt_creator_video` | navigate | medium | ✅20s/5 | ✅75s/4 | ✅13s/4 | ✅77s/5 | ✅24s/7 ✅17s/6 | ✅78s/5 |

## Judged track

Open-ended goals (best coffee nearby, a useful Reddit post, a short tutorial). Claude Opus 5.5 grades each trajectory against the task rubric; verdicts and reasons are in `judgments.json`. Not part of the headline score.

| Model | Pass / trials |
|---|---|
| Jev 1.14 | 3/13 |
| Jev 1.13 | 3/6 |
| Gemini Decision 1 | 9/14 |
| Clef Flash | 1/6 |
| Clef | 2/4 |
| Clef Omni | 2/5 |

## Simulator track

iOS Simulator, the tasks that run there (built-in apps and Safari). Reported separately from the phone.

| Model | Pass / trials | 95% CI | Tasks | Median time to pass | Decision p50 |
|---|---|---|---|---|---|
| Jev 1.14 | 27/27 | 88%–100% | 9 | 13.18 s | 209 ms |
| Jev 1.13 | 23/27 | 68%–94% | 9 | 11.49 s | 185 ms |
| Strands Decider 2B (local) | 4/18 | 9%–45% | 9 | 5.185 s | 696 ms |

## Observation ablation

Same model, same device, with and without the screenshot (all trials, not only the scored phone set).

| Model | Device | Tree + screenshot | Tree only |
|---|---|---|---|
| Gemini Decision 1 | phone | 55/70 (79%) | 27/36 (75%) |
| Jev 1.14 | phone | 45/74 (61%) | 21/35 (60%) |
| Jev 1.14 | sim | 27/27 (100%) | 15/18 (83%) |
| Strands Decider 2B (local) | sim | 4/18 (22%) | 5/18 (28%) |

## Provenance

Trials from 2026-11-25 on record the device, the OS and hashes of the task suite and the harness (`phonebench/version.py`). Results are comparable only within one suite hash.

- 228 × iPhone18,3 · iOS 27.0
- 101 × suite 6a2fe961a2c9 · harness f0ea2138e6c6 · phonedriver 0.1.7
- 75 × suite 6e837d5fb40e · harness f0ea2138e6c6 · phonedriver 0.1.7
- 65 × suite 4fb9bc987873 · harness f0ea2138e6c6 · phonedriver 0.1.7
- 17 × suite 7c2156328bd2 · harness a93e95f0c490 · phonedriver 0.1.7
- 296 earlier trials predate stamping

## Excluded trials

- 16 × RESET_FAILED: root view of com.infinitecampus.student.campus
- 7 × error: The device is locked. Unlock it by hand; phonedriver 
- 4 × error: no device "ios:<device>"; connected: sim:<device> (iP
- 4 × opened into navigation left running by an earlier trial
- 4 × clef: HTTP 429: {"errors":[{"message":"AiError: AiError: you
- 3 × error: device ios:<device> disconnected
- 3 × clef-omni: HTTP 429: {"errors":[{"message":"AiError: AiError
- 3 × clef-flash: HTTP 429: {"errors":[{"message":"AiError: AiErro
- 2 × gemini: HTTP 429: {"error":{"message":"Rate limit exceeded f
- 2 × phonedriver timed out; inspect the phone before retrying
- 2 × RESET_FAILED: root view of com.google.ios.youtube not verifi
- 2 × answer question not asked (trial predates the question)
- 2 × RESET_FAILED: root view of com.apple.AppStore not verified
- 1 × running
- 1 × error: connection error: runner tree: Failed to get matching
- 1 × RESET_FAILED: root view of com.apple.Maps not verified
- 1 × clef-omni: <urlopen error [Errno 60] Operation timed out>
- 1 × phone locked during the trial
- 1 × error: connection error: runner tree: Error getting element 
- 1 × clef-flash: <urlopen error _ssl.c:1112: The handshake operat
