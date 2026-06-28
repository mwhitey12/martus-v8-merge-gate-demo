# MARTUS V8 — real GitHub merge-gate demo
A required GitHub Actions status check (`martus-current-rights-gate`) runs `verify_current_right` on every PR.
With branch protection requiring it, GitHub **physically blocks** the merge of any PR whose artifact does not hold a
current RELEASED right in `rights.json`. This is enforcement at a real sink (GitHub's merge protection), not a dashboard.
