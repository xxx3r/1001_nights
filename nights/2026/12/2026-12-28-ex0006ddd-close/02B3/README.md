# The Three R’s · Evidence and replay
Read NIGHT_CARD.md, FREEZE.md and REFERENCES.md. All decisions are local. Python 3.12, NumPy 2.3.5, SciPy and pandas. Run from a disposable extracted copy, with assertions enabled.

    sha256sum -c MANIFEST.sha256
    sha256sum -c freeze.sha256
    sha256sum -c parents.sha256
    python run.py parents
    python report.py > summary.txt
    python margins.py parents
    python audit.py parents
    sha256sum -c MANIFEST.sha256

Versions, floating point libraries and table formatting can affect hashes. The eight parents are the checked selected slices from 02B. original.py supplies the old start generator and the frozen model arithmetic. The new seed is [world, rule, 303]. Sensor noise and random timing share a deterministic generator [world,304,test flag]. The new starts are disjoint within source rule, not independent worlds. DI and EI share fixtures. Calibration starts are a balanced subset already used in training the underlying student. Use separate worlds in a transfer study.

## What is in the files
World NPZs contain starts, 48-step relative error traces (columns are steps 1–48), 8 decision times per trajectory, 8 risk forecasts, fitted correction and timing matrices. Rebuild physical states from parents and fixed seeds. scores.csv aggregates checkpoints per student/world. early counts looks at step two. repair and damage count immediate flips. risk.csv leaves AUC blank for single-class samples. summary.txt is the printed report. In the last wide table only counts have meaningful sums. phase.csv and stages.csv are exploratory. same12 holds each row's allowed absolute error at its step-12 level. Positive endMargin means success, zero also passes. stages.csv uses zero-based start indices.

## Cost and information
48 student transitions per deployed path. One look per six steps, so 2/4/8 observations at 12/24/48. No look costs zero. Measured coordinates use float64. At step 48 noisy half consumes 512 bytes, full 1,024 excluding shared schedule and mask. The greedy oracle sees both readings and true window endings, twice the distinct reads, and implementation replays the chosen branch (three window evaluations). No cost comparison with the oracle is fair. Release and policy features require an extra predictor call per window. A policy uses 71 × 2 × 8 doubles and learned half gains use 8 × 16 × 8 doubles per world/student. The gain is fitted at step three then reused at other timings. All learned heads use ridge one. Offline gain fitting uses a six-step rollout per window, policy fitting two more on random-choice histories. Each uses 512 calibration trajectories per student/world. Shell timing in cost.log covers all arms with shared teacher simulation and output, excludes upstream training and later checks. replay_cost.log covers the archival replay. No net compute savings claimed.

## Verification history
The first attempt stopped before scoring due to a missing return when excluding past starts. setup_failure.log and initial.sha256 document it. frozen_run.py is the corrected pre-score program. The first audit found the saved timing weights shared a key with the policy error trace. run.py changes only that serialization key to weights. Replay matched both CSVs byte for byte and every previously stored array exactly. audit.py separately decodes physical transitions, checks all endpoint counts, Brier calculations, and full step traces for the half sensor and selected controls. It also verifies the learned decisions against stored weights. This is an alternate calculation by the same assistant, not independent replication. No new scientific run or tuning followed the results.
