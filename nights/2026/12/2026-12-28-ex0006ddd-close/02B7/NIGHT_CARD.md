# EX0006DDD-02B⁷ · The False Calm

27 December 2026 · SOMNIA Micro · D · **Compound FAIL**

Start 84 came back to the school. In 64 new trials it failed every complete performance under the original schedule and passed every one with more frequent observations. The rescue replicated. The general rule failed.

## What we tested

Can the surfer tell when its confidence is unreliable, request useful observations at a price, and preserve the capabilities it already has? A simpler rival uses success frequencies and a single schedule.

Eight familiar worlds (12101–12108), latent DI and direct EI frozen students, 256 new calibration and 1,024 new held-out starts per world. Each split balances dense and sparse inputs within four starting rules. Earlier inputs excluded within rule. The 53 original selected B⁶ admissions remain development cases. Each fresh starting state is shared between students and conditions. The 262,144 primary student–start–condition observations are correlated. Replication rests on eight worlds, with substantially fewer contributing to rare admissions.

Two geometries preserve initial norm or cap norm at six. Each crosses observation periods 1 and 3, widths 16 and alternating 8, and noise SD .20 and .05, in that order. For 48 known alternating movements, score post-correction Euclidean error relative to max(1, initial norm). Whole success requires entry at 3 and landing at 48 within 15%, at least 44 accurate frames and no frame above 30%. An excursion above 30% counts as severe. No changes to movement weights.

## 01 · Confidence — FAIL for shrinkage, qualified frequency control

The original clipped ridge predictor scores five options before noise. Admit an option at predicted success ≥80% and severe risk ≤5%. Within each world and student require at least 25% coverage across conditions. Require each attempted condition to have ≥32 attempts and meet both outcome rates. Smaller groups are unresolved. Empty conditions are abstentions.

| Screen | Attempts | Whole | Severe | Cells below rates with ≥32 attempts |
|---|---:|---:|---:|---:|
| Original ridge | 144,090 | 138,300 | 20 | 31 |
| Original frequencies, 32 examples | 136,192 | 133,318 | 2 | 5 |
| Half ridge, half frequency | 136,810 | 134,476 | 1 | 14 |
| Wilson screen, 32 examples | 0 | 0 | 0 | 0 |
| Fresh frequencies, 256 examples | 131,072 | 130,078 | 1 | 0 |
| Wilson screen, 256 examples | 131,072 | 130,078 | 1 | 0 |

The original ridge also had 39 undersized cells. Midpoint shrinkage reduced worst-condition success Brier score versus both original predictors in 14 of 16 student–world cells. The frozen requirement was all 16. Mean worst scores were .129918 for midpoint, .134990 for ridge and .145797 for frequency. This metric averages over all five options within each condition.

The 256-example screens passed by accepting exactly the same eight of sixteen conditions throughout, excluding the difficult condition. The additional data cost eight times as many labels per condition and came from a different sample. No added benefit of Wilson screening was demonstrated. With zero severe outcomes the two-sided 95% Wilson upper endpoint is 3.8416/(n+3.8416). At n=32 even a flawless record gives 10.72%, so this screen could never admit. At least 73 flawless observations are needed to clear 5%. These are descriptive bounds, without simultaneous coverage or selection correction.

### The hidden failure replicated

On the sphere with eight alternating coordinates every third step and SD .20, the original controller accepted 35 of 16,384 fresh opportunities, across only three worlds and four student–world cells. Mean forecasts were 88.53% whole and 0.17% severe. Six completed and three were severe. Across 64 further noise tapes per admission, 433/2,240 (19.33%) completed and 143/2,240 (6.38%) were severe. Repeated draws test these starts only.

## 02 · The Price of Looking — FAIL

Use the selected or fallback plan on every fresh start in that condition. Hold correction weight fixed. The 301 wait plans make no reads. Others use the indicated scalar payload, at eight bytes per value.

| Schedule | Values | Whole / 16,384 | Severe |
|---|---:|---:|---:|
| 8 every third step | 128 | 1,928 | 1,523 |
| 8 at steps 1–12, 21, 30, 39, 48 | 128 | 928 | 5,999 |
| 16 every sixth step | 128 | 1,874 | 1,907 |
| 4 twice per three steps | 128 | 1,878 | 1,442 |
| 8 every step | 384 | 8,022 | 292 |
| 16 every second step | 384 | 8,049 | 309 |

Front-loading was costly even at equal payload. The spacing comparison does not isolate every aspect of timing or coordinate coverage.

Each attempt earns one for whole success, loses one for severe failure and pays 0.10 per 128 values. Declining earns zero. Choose before noise among original, request eight every step, or decline. Compare the best constant from calibration per student/world with the decision learned separately by rule and input type (32 calibration starts per group).

| Policy | Whole | Severe | Total utility |
|---|---:|---:|---:|
| Decline | 0 | 0 | 0 |
| Original | 1,928 | 1,523 | −1,203.3 |
| Always request | 8,022 | 292 | 2,905.1 |
| Calibration constant | 6,946 | 124 | 2,863.2 |
| Conditional | 7,174 | 71 | 3,202.7 |

Conditional requested 12,928 times, kept the original 384 times and declined 3,072. It gained .0207 per opportunity over the calibration constant pooled. Only seven of sixteen cells cleared +.01. Three regressed. No mid-run selection or lifecycle efficiency claim.

## 03 · The Unforgotten Surfer — FAIL

On the 35 fresh admissions, eight readings every step improved whole success from 6 to 16. Twelve of 29 failures were rescued, two of six successes lost. Three entries and one landing were newly lost. Severe events fell from three to zero. All 35 met the pooled sample-size requirement, with narrow world coverage. The repair missed 80% whole, half of failures rescued and zero new damage.

| Paired panel | Original whole | Revised whole | Rescued | Lost | Severe before → after | New severe |
|---|---:|---:|---:|---:|---:|---:|
| Fresh admissions × 64 | 433 | 912 | 584 | 105 | 143 → 8 | 1 |
| Development admissions × 64 | 583 | 1,307 | 844 | 120 | 264 → 8 | 5 |
| Blanket change including fallback plans | 1,928 | 8,022 | 6,389 | 295 | 1,523 → 292 | 33 |

More readings contain the old observations. Applying every new correction also changes the state used at the next step. The controller could always ignore additional observations if given that choice.

## Exploratory follow-up · Two surfers

![Two selected cases](EX0006DDD_02B7_Two_Surfers.png)

We selected two opposite cases after scoring. In 1,024 further paired draws, start 72 (EI, 12108) went from zero successes to 1,024 with frequent readings, then 450 when the correction weight fell from .50 to .25. Start 610 (DI, 12103) went from 666 to 354 and then 1,024 as its frequent correction weight fell from .610 to .305. These differ in world, learner, initial state and selected weight.

On the 35 fresh admissions using the same 64 repeat tapes, halving the frequent correction weight yielded 1,472 whole successes versus 912 at full weight, yet 66 severe events versus eight. All 66 came from start 304 in world 12108, split 64 DI and two EI. This is a development diagnostic. No retrospective winner replaces the frozen intervention.

## Handoff to DDD-03 and E/EE

Predict the paired change in whole, entry, landing and severe outcomes, including uncertainty and observation expense. Preserve both gains and losses per parent, start, noise and intervention. Keep the protected cases out of future confirmatory evaluation. Neither later mission ran. No broader guarantee about unseen worlds or weight updates follows.
