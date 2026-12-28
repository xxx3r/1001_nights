# EX0006DDD-02B⁶ · The Surf School

27 December 2026 · SOMNIA Micro · **Compound FAIL**

The surfer came ashore 256 times. A camera pointed at the beach would have recorded a perfect performance. A second camera, pointed at the eighth movement, tells a different story.

## The two cameras

World 12107, latent student DI, test start 84. The controller accepted the attempt with a 92.85% forecast of whole success and a clipped estimate of zero severe risk. It listened to eight noisy coordinates every third step, correcting about 61% of the discrepancy each time.

Across 256 new noise draws, the entry passed 255 times and the landing passed 256 times. The median run missed 14 movements. **Zero complete performances.** On 142 runs the error crossed the severe threshold. The plot in the evidence package shows when the damage occurred.

![Start 84, median error and central 80% across noise draws](EX0006DDD_02B6_Start_84.png)

We replayed the same start and noise with the same correction weight. Each row uses a different observation schedule.

| Coordinates and interval | Payload | Whole / 256 | Severe / 256 |
|---|---:|---:|---:|
| 8 every third step | 1,024 B | 0 | 142 |
| 16 every third step | 2,048 B | 181 | 0 |
| 8 every step | 3,072 B | 255 | 0 |
| 16 every step | 6,144 B | 256 | 0 |

At the original schedule, simply overwriting the observed coordinates rescued 31 performances and left 18 severe violations. Even the ranking of correction rules can change with the question. These are paired exploratory results on one selected start. More frequent readings cost three times as much here. Timing and bandwidth still need an equal-budget comparison.

## What counted

Eight familiar synthetic worlds (12101–12108), two frozen students per world (DI latent and EI direct), 256 new calibration starts and 1,024 new held-out starts per world, balanced across four starting rules and sparse/dense inputs. Both students see the same starts. Rules alternate on a supplied schedule for 48 steps. The sphere preserves the initial norm. The cap limits the norm to six. Cross each with every first or third step, 16 or alternating eight coordinates, and Gaussian noise SD 0.05 or 0.20. Paired noise makes comparisons possible. The 262,144 student–start–condition outcomes are correlated. The eight worlds are the replication units.

After each correction we divide Euclidean error by the larger of one and the initial norm. Entry at step 3 and landing at 48 must be within 15%, at least 44 of 48 steps must meet that mark, and none may exceed 30%. Execution qualification requires 820 of 1,024 in every applicable student–world cell. The local protocol in FREEZE.md predates scoring. The stress test and admission audit are exploratory.

## 01 · The Instrument — replication PASS, learned superiority FAIL

With all 16 noisy coordinates every step at SD 0.20, each observing method receives 6,144 bytes. Counts are complete performances out of 16,384 per column.

| Correction | Sphere | Cap |
|---|---:|---:|
| Overwrite | 14 | 12 |
| Quarter | 16,136 | 8,473 |
| Half | 12,902 | 10,189 |
| Fitted scalar | 15,908 | 12,783 |
| Fitted per coordinate | 15,956 | 12,957 |
| Fitted context matrix | 15,482 | 9,626 |

The sphere quarter control reached at least 995 in every cell. The cap favored per-coordinate fitting in aggregate, but its worst cell reached 756. The contextual matrix missed the required qualification and 52-hit advantage over each fixed observing rival. We fitted all three learned corrections to errors along common quarter-correction calibration paths. Their own deployment paths may differ. A fixed fraction can be excellent under one geometry and costly under another.

## 02 · The Curriculum — FAIL

We taught a predictor which of five fixed strategies would succeed or cross the severe threshold. The strategies were wait, overwrite, quarter, half and a conventional variance weight. These students kept their original movement weights. Each teacher could query 512 of 4,096 calibration start–condition groups in eight rounds. The simulator precomputed all labels, so this is a matched access budget. It demonstrates no simulator cost savings.

| Teacher | Change in complete performances vs balanced uniform |
|---|---:|
| Balanced uniform | 0 (166,588 total) |
| Recent prediction error | +4 |
| Positive error reduction | −26 |
| Best versus average opportunity | −13 |
| Prevalence of exactly one successful choice | −13 |
| Ensemble disagreement | −110 |

No teacher achieved the required two percentage point gain and lower worst-condition success Brier score across all cells. The one-choice teacher reduced worst-condition squared probability error in 14 of 16 cells, from 0.133426 to 0.129390 on average. More accurate forecasts can leave the selected action unchanged.

For 88,288 trials none of the five choices worked. Exactly one worked in 16,749, and multiple worked in 157,107. Every zero-choice trial had a successful option when replayed under full, frequent, low-noise sensing in its own geometry. This is hindsight over five plans on paired noise. The controller had no advance access to that information. It gives us a reason to test requests for better instruments.

## 03 · The Relevant World — mask recovered, execution and active selection FAIL

Each coordinate had two candidate slots. A shuffled example supplied the decoy, preserving marginal statistics. Correlation with teacher coordinates on one calibration frame identified all 16 slots in every world and geometry. This uses privileged supervision and known pairs. The learned mask matched the oracle exactly. At quarter gain it inherited the same 16,136 sphere and 8,473 cap successes. Arbitrary slot selection and averaging all 32 readings each yielded only 16 and 7 respectively. Averaging doubled the payload.

With eight readings per step, prioritizing older coordinates and larger predicted motion yielded 9,531 sphere successes versus 9,566 for alternation and 8,111 for random selection. Cap counts were 522, 534 and 346. The hand-designed priority rule failed the 52-hit advantage. Identifying the right signals still leaves the timing problem.

## 04 · The Brave Surfer — PASS within the frozen scope

Before seeing noise, choose the highest scoring eligible strategy with predicted success at least 80% and severe risk at most 5%. Otherwise decline. The gate requires at least 25% coverage, 80% success among attempts and at most 5% severe among attempts **within each student and world, pooling the 16 sensor conditions**. Every cell passed on both panels. Declines earn zero wins.

| Policy | Attempts / 262,144 | Whole | Severe |
|---|---:|---:|---:|
| Always stop | 0 | 0 | 0 |
| Force the selected or fallback plan | 262,144 | 166,621 | 12,115 |
| Calibration frequencies alone | 136,192 | 133,406 | 9 |
| Learned admission | 144,364 | 138,896 | 36 |

Learned coverage was 55.07% with 96.21% success among attempts. The fallback would have succeeded on 27,725 declines. Frequency alone had higher conditional success and fewer severe outcomes with lower coverage. The repeat panel used four fresh tapes on 128 balanced held-out starts per world. It yielded 70,079 successes and 33 severe outcomes in 72,756 attempts out of 131,072 opportunities. Repeats share starts.

An exploratory comparison randomly redistributes admissions in expectation within each world, student, condition and tape while keeping each start’s plan and the admission count fixed. Expected primary totals were about 136,136 successes and 147 severe outcomes. The actual choices improved both totals in all 16 student–world cells. This comparison cannot establish calibrated probabilities.

### The hole in the passing grade

The learned scores summed to 8.72 expected severe events among accepted attempts. We observed 36. In 32 of those 36 the model had clipped its severe score to zero. A bounded ridge output gives no guarantee of calibration.

On the sphere with eight coordinates every third step and SD 0.20, only 53 of 16,384 were admitted. Eight succeeded and four crossed the severe threshold. The repeat panel admitted seven student–starts four times each, with five successes and seven severe events.

We then replayed **all 53** admitted cases in this condition on 256 fresh noise draws each. The mean forecast was 91.56% success and 0.025% severe. Observed success was 2,311/13,568 (17.03%) and severe incidence was 1,080/13,568 (7.96%). Only three of 53 achieved at least 80% success. This stress panel tests repeatedly sampled noise on selected cases. Its rates cannot be extrapolated to all starts. Start 84 belongs to this panel.

## What to teach next

**Proposed 02B⁷ · The False Calm.** Freeze new starts and report calibration, coverage and violations by instrument condition. Compare frequency, shrinkage toward frequency and the existing predictor. Require adequate evidence before treating a rare forecast as reliable. Give the surfer a priced choice to request a different observation schedule, attempt or decline. Compare equal payloads and record safe declines, missed opportunities and harmful attempts separately. Keep these 53 cases for development only.

For DDD-03, predict changes in intermediate damage, landing, capability gained and capability lost with uncertainty before modifying weights. For E/EE, keep start 84 with its neighboring successes, forecast, parent, observation schedule, correction strength, error trace and payload. Protect the successful landing while addressing the failed middle. Neither later mission ran tonight.
