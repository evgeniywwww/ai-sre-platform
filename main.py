from fastapi import FastAPI, Request
from ai_decision import decide
#from action import run_action

app = FastAPI()

@app.post("/alert")
async def receive_alert(request: Request):
    data = await request.json()
    alert = data["alerts"][0]
    event = build_event(alert)
    decision = decide(event)

    print(f"[ALERT] {data}")
    print(f"[EVENT] {event}")
    print(f"[DECISION] {decision}")
    return decision

def build_event(alert):
    labels = alert.get("labels", {})
    annotations = alert.get("annotations", {})

    event = {
        "pod": labels.get("pod"),
        "container": labels.get("container"),
        "namespace": labels.get("namespace"),

        "resource_type": annotations.get("resource_type"),
        "resource_state": annotations.get("resource_state"),
        "cpu_usage": float(annotations.get("cpu_usage", 0)),
        "memory_usage": float(annotations.get("memory_usage", 0)),
        "current_replicas": int(annotations.get("current_replicas", 1)),

        "severity": labels.get("severity"),
        "alert_status": alert.get("status")  # firing / resolved
    }

    return event

#    run_action(name, container, decision)
#    return decision

# CLI режим (для тестов)
#if __name__ == "__main__":
#    import sys
#
#    name = sys.argv[1]
#    container = sys.argv[2]
#    state = sys.argv[3]
#
#    decision = decide(state)
#
#    print(f"[DECISION] {decision}")
#    result = run_action(name, container, decision)
#    print(f"[ACTION RESULT] {result['message']}")







#def request_form(data):
#    text = (
#        f"You are a senior SRE engineer.\n"
#        f"Alert: {data.get('alert')}\n"
#        f"Resource: {data.get('source')}\n"
#        f"Severity: {data.get('severity')}\n\n"
#        f"Provide short actionable advice."
#    )
#    return text


#def analyze_alert(data):
#    alert = (data.get("alert") or "").lower()
#    if "cpu" in alert:
#        return (
#            "High CPU detected.\n"
#            "1. Check top processes (kubectl top pod / node)\n"
#            "2. Check recent deployments\n"
#            "3. Verify autoscaling settings\n"
#            "4. Check for infinite loops or spikes"
#        )
#    return alert
#