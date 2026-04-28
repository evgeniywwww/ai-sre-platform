MAX_REPLICAS = 5
MAX_SCALE_STEP = 2
MAX_CPU_INCREASE_PERCENT = 0.5     # +50%
MAX_MEMORY_INCREASE_PERCENT = 0.5  # +50%
PVC_INCREASE_PERCENT = 0.5         # +50%

def apply_policy(event, decision):
    action = decision.get("action")

    # === SCALE ===
    if action == "scale":
        return apply_scale_policy(event, decision)

    # === UPDATE RESOURCES ===
    if action == "update_resources":
        return apply_resource_policy(event, decision)

    # === RESTART ===
    if action == "restart":
        return decision

    # === RESIZE PVC ===
    if action == "resize_pvc":
        return apply_pvc_policy(event, decision)

    # === NONE / UNKNOWN ===
    return {"action": "none"}

# ------------------------
# SCALE POLICY
# ------------------------

def apply_scale_policy(event, decision):
    current = event.get("current_replicas", 1)
    ai_proposed = decision.get("replicas", current)

    # сначала ограничиваем сверху
    max_allowed = min(current + MAX_SCALE_STEP, MAX_REPLICAS)

    # теперь clamp
    safe = max(current, min(ai_proposed, max_allowed))

    return {
        "action": "scale",
        "replicas": safe
    }

# ------------------------
# RESOURCE POLICY
# ------------------------

def apply_resource_policy(event, decision):
    resource = decision.get("resource")
    ai_value = decision.get("value")

    if resource == "cpu":
        max_value = calculate_cpu(event)

        return {
            "action": "update_resources",
            "resource": "cpu",
            "value": choose_safe_value(ai_value, max_value)
        }

    if resource == "memory":
        max_value = calculate_memory(event)

        return {
            "action": "update_resources",
            "resource": "memory",
            "value": choose_safe_value(ai_value, max_value)
        }

    return {"action": "none"}

def choose_safe_value(ai_value, max_value):
    if not ai_value:
        return max_value

    try:
        if "m" in ai_value:
            ai_num = int(ai_value.replace("m", ""))
            max_num = int(max_value.replace("m", ""))
            unit = "m"

        elif "Mi" in ai_value:
            ai_num = int(ai_value.replace("Mi", ""))
            max_num = int(max_value.replace("Mi", ""))
            unit = "Mi"

        elif "Gi" in ai_value:
            ai_num = int(ai_value.replace("Gi", ""))
            max_num = int(max_value.replace("Gi", ""))
            unit = "Gi"

        else:
            return max_value

        safe = min(ai_num, max_num)
        return f"{safe}{unit}"

    except:
        return max_value

def calculate_cpu(event):
    cpu_limit_raw = event.get("cpu_limit")

    if not cpu_limit_raw:
        return None

    current_cpu = int(cpu_limit_raw.replace("m", ""))
    new_cpu = int(current_cpu * (1 + MAX_CPU_INCREASE_PERCENT))
    return f"{new_cpu}m"


def calculate_memory(event):
    memory_raw = event.get("memory_limit")

    if not memory_raw:
        return None

    current_memory = int(memory_raw.replace("Mi", ""))
    new_memory = int(current_memory * (1 + MAX_MEMORY_INCREASE_PERCENT))
    return f"{new_memory}Mi"


def apply_pvc_policy(event, decision):
    ai_value = decision.get("size")
    max_value = calculate_pvc(event)

    return {
        "action": "resize_pvc",
        "size": choose_safe_value(ai_value, max_value)
    }

def calculate_pvc(event):
    pvc_raw = event.get("pvc_size", "100Gi")

    if not pvc_raw:
        return None

    current_size = int(pvc_raw.replace("Gi", ""))
    new_size = int(current_size * (1 + PVC_INCREASE_PERCENT))
    return f"{new_size}Gi"