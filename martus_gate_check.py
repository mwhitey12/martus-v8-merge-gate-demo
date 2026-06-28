import sys, re
from current_rights import verify_current_right
txt = open("CHANGE.md").read()
m = re.search(r"artifact_id:\s*(\S+)", txt)
if not m:
    print("::error::CHANGE.md missing 'artifact_id:'"); sys.exit(1)
art = m.group(1)
r = verify_current_right(art, "merge")
print(f"MARTUS current-rights check: artifact={art} -> {r['decision']} ({r['reason']})")
if r["decision"] != "ALLOW":
    print(f"::error::MARTUS REFUSED merge of {art}: {r['reason']} — this PR is physically blocked by branch protection.")
    sys.exit(1)
print("::notice::MARTUS ALLOWED — current right held; merge may proceed.")
