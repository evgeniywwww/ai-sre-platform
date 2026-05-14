import json
import logging

from openai import OpenAI

logger = logging.getLogger(__name__)

DEBUG_AI_RESPONSES = False

client = OpenAI()

SYSTEM_PROMPT = """
You are an SRE automation agent.

Analyze the event and return EXACTLY ONE action with suggested parameters.

---

ACTIONS:

- scale → requires: replicas (int)
- restart → no fields
- update_resources → requires: resource ("cpu" or "memory"), value (string)
- resize_pvc → requires: size (string)
- none → no action

---

PRIORITY:

Use resource_state first:

- high_cpu → update_resources (cpu)
- memory_pressure → update_resources (memory)
- restart_loop → restart
- disk_pressure → resize_pvc

If no resource_state → use metrics.

---

RULES:

- Suggest reasonable values based on metrics
- Do NOT suggest extreme values
- Return ONLY valid JSON
- No explanations outside JSON
- No extra fields
- No empty values

---

OUTPUT FORMAT:

{
  "action": "...",
  "resource": "...",
  "value": "...",
  "replicas": number,
  "size": "...",
  "confidence": 0.0-1.0,
  "reason": "short explanation"
}

Include ONLY fields required for the chosen action.

---

EXAMPLES:

{
  "action": "update_resources",
  "resource": "cpu",
  "value": "750m",
  "confidence": 0.85,
  "reason": "CPU usage is high"
}

{
  "action": "scale",
  "replicas": 3,
  "confidence": 0.9,
  "reason": "load is high"
}

{
  "action": "resize_pvc",
  "size": "15Gi",
  "confidence": 0.8,
  "reason": "disk usage is high"
}
"""

def decide(event):
    user_prompt = f"Event: {json.dumps(event)}"

    response = client.chat.completions.create(
        model="gpt-4o-mini",  # дешево и достаточно
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt}
        ]
    )

    content = response.choices[0].message.content

    if DEBUG_AI_RESPONSES:
        logger.debug(json.dumps({"event": "ai_raw_response", "content": content}))

    return json.loads(content)
