# 💰 Claude Code Cost Optimizer & AI Observability Skill

> **How to reduce Claude Code costs by up to 95% using intelligent routing, Bedrock, and PostHog AI Observability.**  
> Created by **[Giancarlo Fleuri](https://github.com/giancarlofleuri)** · Founder at **[1real.ai](https://1real.ai)**.

---

## 🎯 What this Skill Solves

Developers using **Claude Code CLI** frequently see their bills escalate to **$50–$200/day** because:
1. Every simple prompt, file read, or typo fix runs on top-tier **Claude 3.5 Sonnet or Opus**.
2. Autonomous loops run blind with zero per-request telemetry or budget circuit-breakers.

This skill equips Claude Code with:
- **Intelligent Difficulty Scoring:** Auto-classifies task difficulty (1–10). Simple tasks run on **Nova Lite ($0.06/M)** or **Haiku 4.5 ($1.00/M)**, saving up to 95%.
- **PostHog AI Observability:** Automatically tracks every prompt, token count, latency, and exact dollar cost per trace.
- **Budget Circuit Breakers:** Automatically falls back to cheaper tiers or stops when approaching a quota ceiling.

---

## 👥 How to Join 1REAL LTD PostHog AI Observability

If you are a collaborator or team member of **1REAL LTD**:
1. Ask Giancarlo for your **PostHog Team Invite** (free & unlimited seats).
2. Accept the invite to project `1REAL LTD` (Project ID: `731392`).
3. Set your project API key:
   ```bash
   export POSTHOG_API_KEY="<provided_by_giancarlo>"
   export POSTHOG_USER_ID="your_email@domain.com"
   ```
4. All your LLM calls will be tracked in the team's live PostHog AI Observability dashboard with zero cost to you!

---

## 🛠️ Installation & Usage

### 1. Install Dependencies
```bash
pip install posthog boto3
```

### 2. Run with Telemetry
```python
from scripts.posthog_hook import track_generation

trace_id = track_generation(
    prompt="Explain this error",
    response_text="The error occurs because...",
    model="claude-haiku-4-5",
    input_tokens=120,
    output_tokens=85,
    latency_seconds=0.62,
    task_id="debug-auth-error"
)
```

---

## 🚀 About the Author & 1REAL LTD

* **Giancarlo Fleuri:** [github.com/giancarlofleuri](https://github.com/giancarlofleuri) · [LinkedIn](https://www.linkedin.com/in/giancarlofleuri)
* **Company:** [1real.ai](https://1real.ai) — Autonomous AI Engineering & CTO Tooling
* **Repository:** [github.com/giancarlofleuri/claude-cost-optimizer](https://github.com/giancarlofleuri/claude-cost-optimizer)
