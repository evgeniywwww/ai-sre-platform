import json
import logging
import uuid

from dotenv import load_dotenv
from fastapi import FastAPI, Request

from action import execute
from ai_decision import decide
from policy import apply_policy

load_dotenv()

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger(__name__)

app = FastAPI()


@app.post("/alert")
async def receive_alert(request: Request):
    request_id = str(uuid.uuid4())
    data = await request.json()

    logger.info(json.dumps({"event": "alert_received", "request_id": request_id, "data": data}))

    alert = data["alerts"][0]
    event = build_event(alert)

    logger.info(json.dumps({"event": "event_normalized", "request_id": request_id, "event_data": event}))

    decision = decide(event)

    logger.info(json.dumps({"event": "ai_decision", "request_id": request_id, "decision": decision}))

    safe_decision = apply_policy(event, decision)

    logger.info(json.dumps({"event": "safe_decision", "request_id": request_id, "safe_decision": safe_decision}))

    execution_result = execute(safe_decision, request_id)

    return {
        "request_id": request_id,
        "decision": decision,
        "safe_decision": safe_decision,
        "execution": execution_result,
    }


def build_event(alert):
    labels = alert.get("labels", {})
    annotations = alert.get("annotations", {})

    return {
        "pod": labels.get("pod"),
        "container": labels.get("container"),
        "namespace": labels.get("namespace"),

        "resource_type": annotations.get("resource_type"),
        "resource_state": annotations.get("resource_state"),
        "cpu_usage": float(annotations.get("cpu_usage", 0)),
        "memory_usage": float(annotations.get("memory_usage", 0)),
        "cpu_limit": annotations.get("cpu_limit"),
        "memory_limit": annotations.get("memory_limit"),
        "pvc_size": annotations.get("pvc_size"),
        "current_replicas": int(annotations.get("current_replicas", 1)),

        "severity": labels.get("severity"),
        "alert_status": alert.get("status"),
    }
