# Reproduction

Run from this directory on a working copy. Python 3.12 with NumPy, SciPy, pandas and matplotlib. The package includes B⁶ frozen heads and movement parents. No external data required.

```sh
sha256sum -c MANIFEST.sha256
export OPENBLAS_NUM_THREADS=1
python run.py parents
python score.py parents
python check.py parents
python dose.py parents
python figure.py
```

FREEZE.md is the local prospective protocol. freeze.sha256 covers protocol and inputs. run.sha256 and score.sha256 cover scripts before their respective execution. No independent timestamp. Primary simulation wall time about 42 seconds with four workers, excluding scoring, audits, historical training and reporting. No run failures. Compare numerical counts after regeneration since container metadata can differ.

panel files store cal/test inputs. DI or EI followed by 0 for calibration, 1 for test. Y indexes regime, start, strategy, outcome (whole, severe). Strategy order wait, overwrite, quarter, half, variance. E indexes start, schedule, movement and stores float32 display errors. V stores exact threshold flags from float64 scoring in order 44 frames, entry, landing, severe. new/dev arrays index admitted start, repeat, schedule (original, frequent), flags. ids are zero based. err holds corresponding errors. Seeds and pairing are in run.py. school files contain original coefficients and frequencies. stress.csv comes from B⁶. stress7.csv contains the new repeats.

screen.csv gives all student–world–condition results including small cells. fail flags descriptively include small cells, filter n>=32 for adjudicated rate failures. timing.csv follows the schedule order in the card. policy.csv reports values summed over 1,024 starts. repair.csv separates admitted, declined and blanket comparisons. check.py recomputes both principal trajectories on the entire new test panel through unfused model factors and a direct teacher, checks whole flags, and verifies the original 53 identities. Maximum absolute difference under 6e-8 against stored rounded traces. Internal verification only. examples.csv and dose.csv are exploratory, with gain multipliers relative to each selected plan. The predeclared repeated comparison uses multiplier one.
