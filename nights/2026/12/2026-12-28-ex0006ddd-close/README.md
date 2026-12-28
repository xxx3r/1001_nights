# SOMNIA · The Choreographer through The False Calm

28 December 2026 · [SOMNIA #15](https://github.com/xxx3r/1001_nights/issues/15) · [Sources and inspirations](REFERENCES.md) · [Replay instructions](#evidence-and-replay)

A camera at the beach recorded 256 successful landings. The camera on the rail recorded zero complete performances. Both were watching start 84. When the surfer took more readings, 255 complete performances became possible on those draws. One night later the same intervention destroyed successes elsewhere. A repair needs a record of whom it helped and whom it hurt.

## Closed evidence

[D and DD](../2026-12-20-ex0006dd/README.md) preceded this series. DD failed acquisition before the retention experiment. The historical plans and time-stamped decisions below remain as written. A later result never changes a closed verdict.

| Night | What survived scrutiny |
|---|---|
| [01 · The Movement](../2026-12-21-ex0006ddd/history/01/NIGHT_CARD.md) | Multiplication improved execution. Joint qualification failed. |
| [01B · The Missing Movement](../2026-12-21-ex0006ddd/history/01B/NIGHT_CARD.md) | None of seven arms qualified. A good ending could hide a bad path. |
| [01C · The Broken Choreography](../2026-12-21-ex0006ddd/history/01C/NIGHT_CARD.md) | PASS. Endpoint optimization recovered 32 matrices with the known equation. Compression remains open. |
| [02A · Learning the Language of Movement](../2026-12-21-ex0006ddd/02A/NIGHT_CARD.md) | Paired readiness failed. |
| [02AA · The Interpreter](../2026-12-21-ex0006ddd/02AA/NIGHT_CARD.md) | Paired acquisition and readout intervention passed. Inverse-training superiority failed. |
| [02B · The Invisible Choreography](../2026-12-24-ex0006ddd-02b/NIGHT_CARD.md) | Displacement and transported interventions passed. Interrupted-rule and compression gates failed. |
| [B² · The Roads Not Taken](../2026-12-24-ex0006ddd-02bb/NIGHT_CARD.md) | Precision reduction preserved many more pairs than dropping dimensions at equal message size. Qualification and protected-memory advantage failed. |
| [B³ · The Three R’s](02B3/NIGHT_CARD.md) | 15,844 successful endings, 237 continuously accurate paths in 16,384 noisy half-observation trials. Compound FAIL. |
| [B⁴ · The Whole Trick](02B4/NIGHT_CARD.md) | Rail controls passed. Grind and Landing failed. Fixed initial scale exposed apparent recovery. |
| [B⁵ · Is the Wave Rideable?](02B5/NIGHT_CARD.md) | Compound FAIL. Under the old menu the best clairvoyant counts were 328 sphere and 7 cap per 1,024. The gate was 820. |
| [B⁶ · The Surf School](02B6/NIGHT_CARD.md) | Compound FAIL. Pooled participation passed. At one sensor setting 53 admitted cases averaged 91.56% predicted success and 17.03% on fresh noise. |
| [B⁷ · The False Calm](02B7/NIGHT_CARD.md) | Compound FAIL. The original forecast failed again. On 35 new admissions × 64 draws, frequent correction rescued 584 and lost 105 whole successes. |

## Four cases to keep out of future evaluation

Use zero-based IDs with the indicated panel. [B⁶ trace](02B6/EX0006DDD_02B6_Start_84.png) · [B⁷ paired results](02B7/stress7.csv) · [Two surfers](02B7/EX0006DDD_02B7_Two_Surfers.png) · [Correction sweep](02B7/dose.csv)

- B⁶ 12107 DI 84 demonstrates an accurate landing after a damaged trajectory.
- B⁷ 12108 EI 72 needed frequent, sufficiently strong correction.
- B⁷ 12103 DI 610 deteriorated with frequent correction and recovered with a smaller gain.
- B⁷ 12108 start 304 accounted for all 66 severe events in the frequent half-gain diagnostic, 64 DI and two EI. The panel contained 35 admitted student–starts from three familiar worlds. Repeated noise draws do not create independent worlds.

These selected cases inform [Memory #10](https://github.com/xxx3r/1001_nights/pull/10) and [Transfer #18](https://github.com/xxx3r/1001_nights/pull/18). Keep them, their cohorts and descendants in development. Timing effects alone establish no ATG bound, autonomous dreaming or lifecycle savings.

## Decision before The Dream

The B expedition is closed. [02C composition](../2026-12-21-ex0006ddd/SEQUENCE.md) remains unqualified. Its exact six-transition paired test was never run. The earlier sequence requires composition before [DDD-03](../2026-12-21-ex0006ddd/DDD-03.md). Decide whether to retain that prerequisite or separately scope a narrower diagnostic on acquired parents. Neither choice has been made here.

For discussion only, with no frozen thresholds or launch. 03-01 The Sleeping Mirror predicts changes before edits. 03-02 The Counterfactual Dream ranks matched forks. 03-03 The Awakening tests independent verification, persistence after reset, interference and rollback. Carry forward uncertainty, direction, magnitude, new gains and losses per condition. Keep a separate experiment for predicting one's own hypothetical choice.

## Evidence and replay

Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, SciPy and Matplotlib. Use assertions and one BLAS thread. From this directory run:

```sh
python verify_archive.py
python replay.py 02B7 /tmp/somnia-b7-new
```

[December 28 verification](VERIFICATION.md) · [Inventory](inventory.csv) assigns each of 695 members from eleven archived packages to Git or regeneration. B² has its own [manifest](../2026-12-24-ex0006ddd-02bb/MANIFEST.sha256). Git includes all original text including failure logs, CSVs, B⁴ compressed forks, B⁵ policy inputs, B⁶ forecasts and trace, full B⁷ panels and shared parents. Earlier derived arrays are reconstructed in a disposable copy. Shared parents are stored once in 02B7/parents. Original ZIPs remain with the owner. Pass their directory to verify_archive.py for full [ZIP and member verification](archives.sha256). The default checks tracked receipts and available members. Old instructions for checking a complete extracted ZIP apply after restoring missing files.

Use replay.py with 01, 01B, 01C, 02A, 02AA, 02B, 02BB or 02B3 through 02B7 and a fresh destination. Earlier training may take considerable time. Hardware, timing, floating point and serialization can differ. Inspect mismatches before interpreting a replay. Same-team checks remain distinct from external replication.
