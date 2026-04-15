import json
from openai import OpenAI

client = OpenAI()

SYSTEM_PROMPT = """
You are an SRE automation agent.

Your task is to analyze an infrastructure event and choose EXACTLY ONE action.

---

AVAILABLE ACTIONS:

1. scale
Use when CPU or load is high.
Required field:
- replicas (integer)

2. restart
Use when a container is unhealthy, restarting, or in a bad state.
No additional fields required.

3. update_resources
Use when CPU or memory limits are insufficient.
Required fields:
- cpu (string, e.g. "500m")
- memory (string, e.g. "512Mi")

4. resize_pvc
Use when disk usage is high.
Required field:
- size (string, e.g. "5Gi")

5. none
Use when no action is needed.

---

IMPORTANT RULES:

- Return ONLY valid JSON
- Do NOT include explanations
- Do NOT include extra fields
- Include ONLY fields required for the chosen action
- NEVER return empty strings

---

EXAMPLES:

scale:
{
  "action": "scale",
  "replicas": 3
}

restart:
{
  "action": "restart"
}

update_resources:
{
  "action": "update_resources",
  "cpu": "500m",
  "memory": "512Mi"
}

resize_pvc:
{
  "action": "resize_pvc",
  "size": "5Gi"
}

none:
{
  "action": "none"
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

    print("[AI RAW]", content)

    return json.loads(content)
