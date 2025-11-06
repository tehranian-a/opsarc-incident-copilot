# OpsARC — K8s (Kubernetes) + vSphere Incident Copilot

Turn noisy infra alerts into **step‑by‑step, auditable actions**. The MVP uses TF‑IDF search over Markdown/YAML runbooks, a minimal UI, and optional **AWX (Ansible AWX)** triggers.

## Features
- Ingest `.md`/`.yaml` runbooks from `data/runbooks/`
- Ask plain‑English questions at `/` → returns a structured **Action Plan**
- `POST /alerts` (generic webhook) turns alerts into suggested steps
- Optional `POST /awx/trigger` to launch Ansible AWX job templates

## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000 and try a question like:
> vCenter disk almost full on /storage/archive

### AWX trigger (optional)
1. Copy `.env.example` to `.env` and set `AWX_URL` and `AWX_TOKEN`.
2. Call:
```bash
curl -X POST http://127.0.0.1:8000/awx/trigger -H "Content-Type: application/json" \
  -d '{ "template_id": 42, "extra_vars": {"namespace":"awx"} }'
```

## Repo Structure
```
opsarc-incident-copilot/
├─ app/
│  ├─ __init__.py
│  ├─ main.py
│  ├─ rag.py
│  ├─ awx.py
│  └─ utils.py
├─ templates/
│  └─ index.html
├─ data/
│  └─ runbooks/
│     ├─ 00-vcenter-disk-pressure.md
│     └─ 01-awx-restart-pod.md
├─ requirements.txt
├─ .env.example
├─ .gitignore
├─ LICENSE
└─ README.md
```

## Roadmap
- Switch search to embeddings (RAG) with pgvector/Milvus or Azure AI Search
- Action pre‑condition validator
- vSphere/vCenter webhook mappers
- Auth + audit log
