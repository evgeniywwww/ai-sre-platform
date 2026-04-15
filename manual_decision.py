def decide(state):
    if state == "high_load":
        return {
            "action": "scale",
            "replicas": 3
        }

    elif state == "low_resources":
        return {
            "action": "update_resources",
            "cpu": "400m",
            "memory": "512Mi"
        }

    elif state == "terminated":
        return {
            "action": "restart"
        }

    elif state == "disk_pressure":
        return {
            "action": "resize_pvc",
            "size": "2Gi"
        }

    else:
        return {
            "action": "none"
        }