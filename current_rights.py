"""Minimal offline verify_current_right for the GitHub merge-gate Action. A PR's artifact matures (merges) only if
its artifact_id holds a current RELEASED right in rights.json AND the revocation head is not stale."""
import json, sys, hashlib
def verify_current_right(artifact_id, sink, rights_path="rights.json"):
    rights = json.load(open(rights_path))
    head_current = rights.get("revocation_head")
    entry = rights.get("artifacts", {}).get(artifact_id)
    if entry is None:
        return {"decision": "REFUSE", "reason": "REFUSE_RIGHTS_NOT_HELD", "artifact_id": artifact_id, "sink": sink}
    if entry.get(sink) != "RELEASED":
        return {"decision": "REFUSE", "reason": f"REFUSE_SINK_NOT_RELEASED({sink})", "artifact_id": artifact_id, "sink": sink}
    if entry.get("revocation_head") != head_current:
        return {"decision": "REFUSE", "reason": "REFUSE_STALE_REVOCATION_HEAD", "artifact_id": artifact_id, "sink": sink}
    return {"decision": "ALLOW", "reason": "current_right_held", "artifact_id": artifact_id, "sink": sink}
