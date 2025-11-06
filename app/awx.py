import os
import httpx
from typing import Dict, Any

AWX_URL = os.getenv("AWX_URL", "http://awx.local")
AWX_TOKEN = os.getenv("AWX_TOKEN", "")

async def trigger_awx_job(template_id: int, extra_vars: Dict[str, Any] | None = None) -> Dict[str, Any]:
    if not AWX_TOKEN:
        return {"error": "AWX_TOKEN not set"}
    url = f"{AWX_URL}/api/v2/job_templates/{template_id}/launch/"
    headers = {"Authorization": f"Bearer {AWX_TOKEN}"}
    payload = {"extra_vars": extra_vars or {}}
    async with httpx.AsyncClient(timeout=30) as client:
        r = await client.post(url, json=payload, headers=headers)
        r.raise_for_status()
        return r.json()
