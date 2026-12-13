# EX0006c original archive custody

December 13, 2026: local archive manifest 12/12 PASS; independent scalar replay on a disposable copy PASS. Remote original-byte import **partial**: 8/12 manifest-covered files plus MANIFEST.sha256; matching local Git blob identities verified. Missing: fixtures.json, worlds.json, trials.csv, results.json. Preserve original archives. Do not run the experiment to fill missing files.

From repository root on a new custody branch after this documentation is merged:

```sh
python nights/2026/12/2026-12-10-ex0006c/import_original.py c /path/to/EX0006c_two_clocks.zip
(cd nights/2026/12/2026-12-10-ex0006c/evidence && sha256sum -c MANIFEST.sha256)
git add nights/2026/12/2026-12-10-ex0006c/evidence
git commit -m "Complete EX0006c original evidence custody"
```

For BB PR #6, obtain the original BB ZIP, fetch main, export the importer from main before switching branches:
```sh
git fetch origin
git show origin/main:nights/2026/12/2026-12-10-ex0006c/import_original.py > /tmp/somnia_import_original.py
git switch ex0006bb-evidence-custody
python /tmp/somnia_import_original.py bb /path/to/EX0006bb_dreaming_dancer.zip
(cd nights/2026/12/2026-12-09-ex0006bb/evidence && sha256sum -c MANIFEST.sha256)
git add nights/2026/12/2026-12-09-ex0006bb/evidence
git commit -m "Complete EX0006bb original evidence custody"
git push
```
Do not merge PR #6 until all 15 hashes pass. The importer does not change existing files, regenerate trials or make commits. No claim that either archive is complete remotely until all corresponding bytes are verified.

## December 13 follow-up

BB custody completed by owner upload, with all 15 local SHA-256 checks and all 16 remote blob identities (including manifest) matching; PR #6 merged at 7eae12e5b566d3db9aae88d714b116f57131f99e. The BB instructions above are historical. C custody branch is `ex0006c-evidence-custody`, based on that merge. Fresh local original archive check: 12/12 PASS; the eight previously imported C originals and manifest match the archive by Git blob identity. Remaining four data files require exact-byte transfer. Do not merge this custody branch until those four also match. No experiment rerun, no verdict change.
