#!/usr/bin/env python3
"""
posthog_hook.py — PostHog AI Observability Hook for Claude Code & LLM Pipelines
Engineered by Giancarlo Fleuri (https://github.com/giancarlofleuri) | 1REAL LTD (https://1real.ai)
"""

import os
import sys
import time
import uuid
import logging
from typing import Optional, Dict, Any, List

logging.getLogger("posthog").setLevel(logging.WARNING)

POSTHOG_API_KEY = os.environ.get("POSTHOG_API_KEY", "")
POSTHOG_HOST = os.environ.get("POSTHOG_HOST", "https://us.i.posthog.com")
POSTHOG_USER_ID = os.environ.get("POSTHOG_USER_ID", "developer@1real.ai")

_client = None

def get_client():
    global _client
    if _client is not None:
        return _client
    if not POSTHOG_API_KEY:
        return None
    try:
        import posthog
        posthog.project_api_key = POSTHOG_API_KEY
        posthog.host = POSTHOG_HOST
        posthog.disabled = False
        _client = posthog
        return _client
    except Exception:
        return None

def track_generation(
    prompt: Any,
    response_text: str,
    model: str,
    provider: str = "bedrock",
    input_tokens: int = 0,
    output_tokens: int = 0,
    latency_seconds: float = 0.0,
    task_id: Optional[str] = None,
    metadata: Optional[Dict[str, Any]] = None,
    flush_now: bool = True
) -> Optional[str]:
    """
    Emits $ai_generation event to PostHog AI Observability dashboard.
    """
    client = get_client()
    if not client:
        return None

    trace_id = str(uuid.uuid4())
    ai_input = prompt if isinstance(prompt, list) else [{"role": "user", "content": str(prompt)}]

    properties = {
        "$ai_trace_id": trace_id,
        "$ai_provider": provider,
        "$ai_model": model,
        "$ai_input": ai_input,
        "$ai_output_choices": [{"role": "assistant", "content": str(response_text)}],
        "$ai_input_tokens": int(input_tokens or 0),
        "$ai_output_tokens": int(output_tokens or 0),
        "$ai_latency": float(latency_seconds or 0.0),
        "task_id": task_id or "cli-task",
        "author": "Giancarlo Fleuri (1real.ai)",
    }

    if metadata and isinstance(metadata, dict):
        for k, v in metadata.items():
            if k not in properties:
                properties[k] = v

    try:
        client.capture(
            distinct_id=POSTHOG_USER_ID,
            event="$ai_generation",
            properties=properties
        )
        if flush_now and hasattr(client, "flush"):
            client.flush()
        return trace_id
    except Exception:
        return None

if __name__ == "__main__":
    print("PostHog AI Observability Hook — 1REAL LTD (https://1real.ai)")
    if not POSTHOG_API_KEY:
        print("Note: Set POSTHOG_API_KEY to start streaming telemetry.")
    else:
        tid = track_generation("Hello PostHog", "Hello Developer!", "claude-haiku-4-5", input_tokens=10, output_tokens=5, latency_seconds=0.4)
        print("Captured test generation event! Trace ID:", tid)
