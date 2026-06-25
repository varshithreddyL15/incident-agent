import os
from typing import List
from hindsight_client import Hindsight

HINDSIGHT_API_KEY = os.getenv("HINDSIGHT_API_KEY")
HINDSIGHT_API_URL = os.getenv("HINDSIGHT_API_URL", "https://api.hindsight.com")

client = None
_memory_store: dict[str, list[str]] = {}

if HINDSIGHT_API_KEY:
    client = Hindsight(base_url=HINDSIGHT_API_URL, api_key=HINDSIGHT_API_KEY)

def save_incident(session_id: str, log: str, fix: str):
    """Save an incident and its fix to memory."""
    content = f"Incident: {log}\nFix applied: {fix}"

    if client:
        client.retain(bank_id=session_id, content=content, metadata={"type": "incident"})
    else:
        _memory_store.setdefault(session_id, []).append(content)

def recall_similar(session_id: str, log: str) -> List[str]:
    """Recall past incidents similar to the current one."""
    if client:
        response = client.recall(bank_id=session_id, query=log, tags=["incident"], max_tokens=4096, budget="mid")
        results = getattr(response, "results", None) or []
        return [getattr(item, "content", str(item)) for item in results]

    return _memory_store.get(session_id, [])
