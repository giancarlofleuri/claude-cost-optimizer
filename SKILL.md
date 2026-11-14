---
name: claude-cost-optimizer
description: "Slash Claude Code CLI & LLM costs by up to 95% using intelligent model routing, AWS Bedrock tiering, and PostHog AI Observability ($ai_generation). Created by Giancarlo Fleuri (1REAL LTD)."
---

# 💰 Claude Code Cost Optimizer & AI Observability

**Engineered by [Giancarlo Fleuri](https://github.com/giancarlofleuri) · Founder at [1real.ai](https://1real.ai) (1REAL LTD)**  
*Stop burning $50–$200/day on unmonitored Opus/Sonnet sessions. Route intelligently, observe every token, and cap runaway loops.*

---

## ⚡ The 4-Pillar Cost Reduction System

Most developers running **Claude Code CLI** make two critical mistakes:
1. They run **every single trivial task** (git commits, minor regex edits, lint checks, file reads) on top-tier **Sonnet 3.5 / Opus** ($3.00–$15.00 / 1M tokens).
2. They operate completely **blind**: no per-turn cost metrics, no anomaly alerts, and zero visibility when background subagents get stuck in infinite retry loops.

The **1REAL LTD Architecture** slashes costs by up to **95%** using 4 principles:

```
[ Developer / CLI Task ]
          │
          ▼
   [ Task Scorer (1-10) ]
     ├── Score 1-3 (Trivial/Refactor/Format) ──► Nova Lite / Haiku 4.5 ($0.06/M)  [95% Cheaper]
     ├── Score 4-6 (Features/Standard Code) ──► Haiku / Sonnet 4.5    ($1.00/M)  [60% Cheaper]
     └── Score 7-10 (Complex Architecture)   ──► Sonnet 4.6 / Opus     ($3.00/M)  [Full Power]
          │
          ▼
 [ PostHog AI Observability ($ai_generation) ] ──► Realtime Dashboard & Circuit Breaker
```

---

## 🚀 Quick Start (5 Minutes)

### 1. Add PostHog AI Observability
Add full token tracking and live cost alerts. In your project or environment:

```bash
pip install posthog
```

Configure your environment variables (or join the **1REAL LTD** team on PostHog):
```bash
export POSTHOG_API_KEY="<your_posthog_project_key>"
export POSTHOG_HOST="https://us.i.posthog.com"
export POSTHOG_USER_ID="seu-email@dominio.com"
```

### 2. Auto-Emit `$ai_generation` Events
Use the drop-in Python telemetry helper from `scripts/posthog_hook.py`:

```python
from posthog_hook import track_generation

trace_id = track_generation(
    prompt="Refactor this function",
    response_text="def refactored()...",
    model="amazon.nova-lite-v1:0",
    input_tokens=150,
    output_tokens=60,
    latency_seconds=0.75,
    task_id="refactor-auth"
)
```

Every generation appears instantly on PostHog with:
* `$ai_trace_id`
* `$ai_model`
* `$ai_input_tokens` & `$ai_output_tokens`
* `$ai_latency`
* Real dollar cost calculated per million tokens.

---

## 🛡️ Circuit Breakers & Budget Caps

Never wake up to an unexpected AWS or Anthropic bill.
1. **Daily Quota Cap:** Set a hard ceiling in your runner (e.g., 100,000 tokens/day).
2. **Emergency Fallback:** When quota drops below 20%, the router switches all subsequent non-critical tasks to the cheapest tier (`nova-lite` or `haiku`).
3. **Anomalous Volume Alert:** PostHog AI Observability alerts you via Slack/Email if hourly generation count spikes 3x above normal baseline (indicating an infinite agent loop).

---

## 🔗 Connect & Learn More

* **GitHub:** [github.com/giancarlofleuri](https://github.com/giancarlofleuri)
* **Company:** [1real.ai](https://1real.ai) — Autonomous AI Infrastructure & CTO Tooling
* **Author:** Giancarlo Fleuri
