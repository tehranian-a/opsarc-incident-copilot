from pydantic import BaseModel
from typing import Any, Dict, List

class AskRequest(BaseModel):
    query: str
    k: int = 3

class AskResponse(BaseModel):
    query: str
    results: List[Dict[str, Any]]

class AlertPayload(BaseModel):
    source: str
    severity: str
    summary: str
    details: Dict[str, Any] | None = None

class AWXTrigger(BaseModel):
    template_id: int
    extra_vars: Dict[str, Any] | None = None
