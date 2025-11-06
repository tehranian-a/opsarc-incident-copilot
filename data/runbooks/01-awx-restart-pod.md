# AWX (Ansible AWX) — Restart web task pod

**Pre‑Checks**
- Confirm affected namespace and pod names via `kubectl get pods -n awx`.

**Action Steps**
1. Trigger AWX job template `restart_awx_web` with `{ "namespace": "awx" }`.
2. Watch rollout status: `kubectl rollout status deployment/awx-web -n awx`.
3. Re‑run smoke tests to confirm API/UI health.
