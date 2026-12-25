# Resources and replay

Python 3, NumPy 2.3.5, SciPy import in shared generator. Single BLAS thread. 64 development student fits (16 cells × two rates × two worlds), 128 blind student fits and ten analytical references. One CPU process, float64. Initialization, shuffle and draw rules in run.py. Training starts and full trace occupy 1,048,576 bytes per world. Training teacher generation 6144 steps per world. Endpoint-only students receive no intermediate targets. All students run 512 Adam updates, batch 64, 32768 presentations, three transitions each, 98,304 predictor applications per fit. No replay reservoir.

Student storage: W,G,V have 1536,384,1536 scalars. H,N add 512 trainable encoder/decoder scalars. I,O add 256 stored encoder scalars (orthogonal O has 120 intrinsic degrees). P is fixed identity on each side. All scored implementations actually cache both U,L and use dense matrices, even P. Model 3968 doubles = 31744 bytes. Two moments allocated across all arrays including ignored tied/fixed slots = 63488 more. Per scored case 256 input MACs + three times (3456 predictor + 256 decoder) = 11392 dense MACs, 288 tanh values and 288 gain products. Same test depth. I pays for inverse and derivative and O for polar projection during training. All CPU fits include full backprop, optimizer and constraint work. R uses 1024 doubles, 768 MACs and 48 tanh; charged same generated training panel despite using only first responses. Test cost is median CPU per world including shared training label generation, fit, separate model-specific score replay and average 64-query call (20 repeats); excludes development, common test creation, common teacher verification, disk and extra diagnostics. These scoped timings are platform dependent. No speedup claim.

## Files
Keys BH1 etc. use last digit 0 for .003, 1 for .01. Array suffixes 0..4 are U,L,W,G,V. pred and z hold decoded and latent trajectories. swap records inverse-read counts per rule. X,Y,test,truth contain starts and targets. R is the known-form reference with M estimated from first transitions. JSON files record per-case-family, rule and aggregate diagnostics. Development selection in selection.json. Star in CSV means inverse read of a frozen trajectory. Empty timings on star rows indicate diagnostic reuse.

In an extracted copy run sha256sum -c MANIFEST.sha256 and sha256sum -c freeze.sha256 first. Then:
```sh
python verify.py 11101 11102 12101 12102 12103 12104 12105 12106 12107 12108
python audit.py
```
The second command also runs report.py and regenerates CSVs. For retraining use python run.py only in a disposable copy. Timings may change. Same-assistant independent forward calculation, no external replication.
