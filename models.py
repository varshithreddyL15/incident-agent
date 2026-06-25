from pydantic import BaseModel
from typing import Optional, List

class IncidentRequest(BaseModel):
    log: str                          # The error log pasted by user
    session_id: str                   # Unique ID per user session
    severity: Optional[str] = "auto" # low / high / auto

class IncidentResponse(BaseModel):
    analysis: str                     # What the agent thinks is wrong
    suggested_fix: str                # What the agent recommends
    similar_past_incidents: List[str] # What it remembered from before
    model_used: str                   # Which model cascadeflow picked
    cost_usd: float                   # Cost of this query
    memory_updated: bool              # Did it save this to memory?