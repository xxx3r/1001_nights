# EX0006DDD-01B · The Missing Movement
December 22, 2026 · approved by M, AI-only practice D. **Primary FAIL. Acquisition 0/7 arms.** Development checks passed. DDD-02 and DDD-03 remain unexecuted. No tuning or stage-two work.

Does witnessing intermediate movements help a shared recurrent network acquire the final transformation? Direct trace supervision D needed ≥820 of 1024 and ≥52 additional hits over endpoint-only recurrence B in every world. D scored 639–676 and gained −3 to +4 per world. E used a shared training-only PCA target on intermediate states. This tests projected state supervision, without a learned encoder or full StepJEPA objective. E minus D ranged −4 to +5. These are descriptive differences across worlds, not equivalence tests.

[Precommitment](FREEZE.md) · [paired counts](paired.csv) · [summary](summary.txt) · [costs](COST.md) · [diagnostics](diagnostic.txt). In paired.csv BA means B minus A in hits, etc. No missing or invalid scores in 57,344 blind arm-queries. Eight worlds are the replication units. No world met 80% with any arm. A/B/C/D/E/F/G totals 5214/5290/5790/5296/5303/5241/5189 out of 8192 each. Blind queries used rule IDs, never intermediate targets.

B beat A by 1–21 hits per world at roughly three times the dense training work. C beat B by 36–72 hits, clearing the comparative floor in seven worlds. C also has three times the parameters. C trained to 80.68% pooled but tested at 70.68%. Its worst rule scored 164/256. G knew the equation and estimated coefficients from endpoints. Its 63.34% does not imply an information limit. Its matrices remained about 40% away from the generating coefficients in relative Frobenius norm.

## What we learned
B reached 8192, 7960 and 5290 hits across successive steps. C reached 4837, 2537 and 5790. Post hoc, only 1670 of C's endpoint hits also cleared both intermediate checks, versus all 5290 for B. Internal states are unconstrained for C. It may implement a different factorization. An endpoint does not certify the teacher's path. Intermediate states need not be unique or causally necessary.

Independent draws from a finite sparse family repeated 28 same-rule training inputs on the test panel. Preserved the frozen denominator. Excluding those, C leads with 5768/8164 and D gets 5276/8164. No ranking or gate changes. Use unique sparse draws for future transfer tests.

Separate NumPy forward and hit replay passed all ten worlds, with teacher traces recomputed in factored form. Development directional gradient checks passed. Same assistant, no external replication. Local pre-outcome hashes rechecked. Total session minutes unrecorded. CPU details per arm in JSON.

## Next decision
Keep 02 and 03 gated. First validate a positive control using the first transition to identify the teacher matrix on calibration data only. Under row convention y=x+0.35 tanh(xM), solve X M = atanh((Y−X)/0.35) by least squares on finite unsaturated full-rank rows. Record saturation, rank and condition number. Verify the full rollout on fresh starts. Contrast this privileged fit with endpoint-only optimization of the same form and count additional observations. This isolates fit failure from model capacity. For 02 preserve direct intermediate regression and score endpoints and trajectories separately. For 03 require reliable acquisition on parent checkpoints before forecasting loss of mastery.
