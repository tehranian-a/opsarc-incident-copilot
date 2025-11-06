from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from dotenv import load_dotenv
from .rag import RunbookIndex, extract_action_plan
from .utils import AskRequest, AskResponse, AlertPayload, AWXTrigger
from .awx import trigger_awx_job

load_dotenv()
app = FastAPI(title="OpsARC — K8s + vSphere Incident Copilot")
templates = Jinja2Templates(directory="templates")
index = RunbookIndex()
index.load()

@app.get("/reload")
async def reload_index():
    n = index.load()
    return {"loaded": n}

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/ask", response_model=AskResponse)
async def ask(payload: AskRequest):
    hits = index.search(payload.query, k=payload.k)
    results = []
    for path, score, doc in hits:
        plan = extract_action_plan(doc)
        results.append({
            "path": str(path),
            "score": round(score, 4),
            "top_plan": plan
        })
    return AskResponse(query=payload.query, results=results)

@app.post("/alerts")
async def alerts(payload: AlertPayload):
    q = f"{payload.source} {payload.severity} {payload.summary}"
    hits = index.search(q, k=3)
    plans = [extract_action_plan(doc) for _, _, doc in hits]
    return {"query": q, "plans": plans}

@app.post("/awx/trigger")
async def awx_trigger(req: AWXTrigger):
    try:
        result = await trigger_awx_job(req.template_id, req.extra_vars)
        return result
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})
