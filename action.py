import logging
import json

logger = logging.getLogger(__name__)

DRY_RUN = True


def execute(safe_decision: dict, request_id: str) -> dict:
    if not DRY_RUN:
        raise NotImplementedError("Live execution not yet implemented")

    message = _build_dry_run_message(safe_decision)

    logger.info(json.dumps({
        "event": "execution",
        "request_id": request_id,
        "mode": "dry_run",
        "message": message,
        "safe_decision": safe_decision,
    }))

    return {
        "executed": False,
        "mode": "dry_run",
        "message": message,
    }


def _build_dry_run_message(safe_decision: dict) -> str:
    action = safe_decision.get("action", "none")

    if action == "scale":
        replicas = safe_decision.get("replicas", "?")
        return f"[DRY RUN] Would scale deployment to {replicas} replicas"

    if action == "update_resources":
        resource = safe_decision.get("resource", "?")
        value = safe_decision.get("value", "?")
        return f"[DRY RUN] Would update {resource} to {value}"

    if action == "resize_pvc":
        size = safe_decision.get("size", "?")
        return f"[DRY RUN] Would resize PVC to {size}"

    if action == "restart":
        return "[DRY RUN] Would restart pod"

    return "[DRY RUN] No action taken (none)"
