def get_agent_response(prompt: str, severity: str) -> dict:
    """Return a fallback response when the external model runtime is unavailable."""
    if severity == "low":
        model_used = "fallback-low"
    elif severity == "high":
        model_used = "fallback-high"
    else:
        model_used = "fallback-auto"

    text = (
        "ANALYSIS: Unable to connect to the external model runtime. "
        "Please configure CascadeFlow or use a compatible model provider.\n"
        "FIX: Ensure CascadeFlow credentials and environment variables are set.\n"
        "PREVENTION: Add runtime config before deploying to production."
    )

    return {
        "text": text,
        "model_used": model_used,
        "cost_usd": 0.0,
        "latency_ms": 0,
    }
