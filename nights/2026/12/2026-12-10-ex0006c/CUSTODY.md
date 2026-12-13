# EX0006c original archive custody

**COMPLETE — December 13, 2026.**

Original source: EX0006c_two_clocks.zip. Fresh local manifest check: 12/12 SHA-256 PASS. All 13 remote Git blob identities (12 covered originals plus manifest) matched the byte-derived identities from that ZIP at upload head `13bfd4ee3f4e3cd1f6543e358c79b14f5f153b53`. The tree was not truncated and contained exactly 13 files in evidence/. Owner uploaded the final four files; no regeneration or replacement of historical data. Earlier scalar replay on a disposable copy passed 338,695 assertions; the custody check is separate from that numerical verification and is not an external replication.

| File | Git blob SHA-1 |
|---|---|
| fixtures.json | 3051ca3f5cf1a5cc84d2e438be97b278a6840177 |
| worlds.json | 4b4ab44773a98a2db6335104b3bd46b3c2677eb1 |
| trials.csv | 2fe4095dbd9155c5caad54e08b18a9a402c27df7 |
| results.json | fc376f78c12b3be79bfb2c6294b0a1aea3bf3d57 |

The pinned [manifest](evidence/MANIFEST.sha256) is the original SHA-256 authority. To verify a checkout, from this directory run:

```sh
(cd evidence && sha256sum -c MANIFEST.sha256)
````

Keep an untouched copy before running the instrument or verifier, since generated files or receipts can be overwritten. [import_original.py](import_original.py) remains a recovery utility, not a required task. No historical experimental verdict changed.

## Related custody

EX0006bb owner upload completed earlier December 13: 15/15 local SHA-256 checks and 16/16 remote identities including manifest. [PR #6](https://github.com/xxx3r/1001_nights/pull/6) merged at 7eae12e5b566d3db9aae88d714b116f57131f99e. BB primary FAIL is preserved. [PR #7](https://github.com/xxx3r/1001_nights/pull/7) preserved the prospective C design; [PR #8](https://github.com/xxx3r/1001_nights/pull/8) added the execution receipt and CC proposal. [PR #9](https://github.com/xxx3r/1001_nights/pull/9) closes the C original-data transfer. EX0006cc remains proposed, NOT RUN and not frozen.
