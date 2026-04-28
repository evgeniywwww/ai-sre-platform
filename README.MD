# 🤖 AI SRE Agent — Safe Decision Engine for Autonomous Infrastructure

## 🧭 Vision

Modern infrastructure is too complex for manual operations and too unpredictable for naive automation.

This project explores a foundational idea:

AI can assist SRE decision-making — but must never be trusted without deterministic control.

The goal is to build a safe, AI-augmented control plane for infrastructure systems.

---

## 🧠 Core Concept

Instead of replacing SRE logic with AI, this system separates responsibilities:

AI → proposes decisions  
Policy → enforces safety  
System → remains deterministic  

This allows probabilistic reasoning (LLM) to exist inside a controlled and predictable system.

---

## ⚙️ Control Loop

Alert → Event → AI Decision → Policy Enforcement → Safe Decision → (Execution)

---

## 🧩 Architecture

1. Input Layer  
Alert ingestion (Alertmanager / Webhooks)  
Event normalization into structured signals  

2. AI Layer  
LLM-based reasoning engine  
Selects action and proposes parameters  

3. Safety Layer (Critical)  
Deterministic policies (limits, validation, clamping)  
Prevents unsafe or extreme decisions  

4. Output Layer  
Safe decision, ready for execution  

---

## 🛡️ Safety Model

The system assumes:

LLM output is unreliable by default.

Therefore:

- AI decisions are never executed directly  
- All outputs pass through policy enforcement  
- All changes are bounded and controlled  
- Invalid outputs fall back to safe defaults  

### Implemented Controls

Scaling:
- No scale-down
- Step-limited increase
- Max replica cap

Resources:
- CPU / Memory increase capped (e.g. +50%)
- AI values clamped to safe limits

Storage:
- PVC growth limited
- Prevents cost explosions

Resilience:
- Safe fallback on invalid AI output
- System remains stable under failure

---

## 🔥 What This Project Is

This is not a chatbot.

This is a prototype of an AI-driven SRE control plane.

Comparable to:
- Kubernetes autoscalers (HPA/VPA)
- Cloud auto-remediation systems

But extended with:
AI-assisted reasoning + deterministic enforcement

---

## 📁 Components

- main.py — API / alert ingestion
- ai_decision.py — AI reasoning engine
- policy.py — safety enforcement layer

---

## ⚠️ Current Scope

Implemented:
- Event normalization
- AI decision generation
- Policy-based safety enforcement
- API interface

Not yet implemented:
- Execution layer (kubectl / cloud APIs)
- Observability integration (Prometheus, Loki)
- Feedback loop
- Historical context (RAG)
- Multi-agent orchestration

---

## 🧭 Roadmap

Phase 1 — Decision Engine (current)  
AI reasoning + policy safety  

Phase 2 — Execution Layer  
Apply decisions to infrastructure  

Phase 3 — Observability  
Integrate metrics, logs, traces  

Phase 4 — Feedback Loop  
Evaluate decisions and improve system  

Phase 5 — Multi-Agent System  
Specialized agents and orchestration  

---

## 🧠 Design Principles

1. Separation of concerns  
AI does not make final decisions  

2. Deterministic safety  
All outputs are bounded and predictable  

3. Incremental autonomy  
From advisory → controlled automation → autonomous systems  

---

## 🚀 Strategic Direction

The long-term goal is to build:

- AI-native SRE platforms  
- Autonomous remediation systems  
- Intelligent infrastructure control layers  

Core model:

observability → reasoning → controlled action  

---

## 👤 Author

Platform / SRE Engineer focused on AI-driven infrastructure and control plane design.