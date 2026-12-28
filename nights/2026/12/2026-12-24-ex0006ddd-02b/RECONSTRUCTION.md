## GitHub reconstruction

The full original archive EX0006DDD_02B_The_Invisible_Choreography.zip (SHA-256 bf36a651ac886d02fa56a4fe68b975c0485ecc0e285c80d51fa9199109df7dc0) remains with the owner. The repository carries the original textual receipts plus exact array reconstruction. Use the pinned environment in README.md and SciPy. In a disposable copy first verify the text with `grep -v '\.npz$' MANIFEST.sha256 | sha256sum -c -`. Run `python parents.py` to rebuild frozen 02AA checkpoints from #14 and verify their hashes. Follow the regeneration commands in README.md. Check all rebuilt arrays with `grep '\.npz$' MANIFEST.sha256 | sha256sum -c -`. Platform drift can change hashes. Never overwrite original timing receipts.

Related work in #15. The 260 cases are for development only. Any generalization claim requires fresh fixtures.
