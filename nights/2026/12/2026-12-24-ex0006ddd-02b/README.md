# Replaying The Invisible Choreography

Read NIGHT_CARD.md and the locally frozen FREEZE.md first. No external timestamp or independent lab replication. Python 3.12.16, NumPy 2.3.5, float64. Run with assertions enabled in a disposable extracted copy.

    sha256sum -c MANIFEST.sha256
    sha256sum -c freeze.sha256
    python check.py parents
    python audit.py parents

To regenerate, save the original CSVs elsewhere and run in order, stopping on any error.

    python run.py parents
    python check.py parents
    python compress.py parents
    python report.py parents
    python audit.py parents

parents/ contains exact selected arrays from the 02AA world archives. parent.sha256 lists the original full upstream evidence files, not the reduced slices. selection.json holds upstream development choices. No refitting of students. Check numerical predictions and counts rather than binary file identity after regeneration. Timing varies. check.py and audit.py are alternate calculations by the same assistant. The latter and report.py are post-run analyses.

World-number NPZ and JSON files hold raw arrays and per-world branch metrics. The c prefix marks compression. branches.csv uses worstRule out of 256, minWorld out of 1024, medianWorldError as median of world medians. compression.csv includes paired gains and losses. selective.csv uses zero-based within-world row indices. All models share starts. In run.py, the internal state uses 16 coordinates and the predictor uses 96 features. R is a privileged fitted reference, BI endpoint-only, O orthogonal, H independent readout with starred inverse variants. See FREEZE.md for exact tests.

Branch timing summed to 3.045 CPU seconds inside run.py model loops, excluding teacher preparation, file operations outside the timer, compression, audits and upstream training. Widths 16/15/12/8 transmit 128/120/96/64 bytes per float64 state before metadata. A shared 16 by 12 basis costs 1,536 bytes plus projection and reconstruction work. No end-to-end compute or storage advantage established.
