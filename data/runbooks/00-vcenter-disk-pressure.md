# vCenter Disk Pressure — /storage/archive nearly full

**Symptoms**: Alerts show high usage on `/storage/archive/vpostgres` and `/storage/archive/vmware-postgres-archiver`.

**Pre‑Checks**
- Verify vCenter version and partitions: `df -h` and `du -sh /storage/archive/*`.
- Confirm `vmware-postgres-archiver` is running and healthy.

**Action Steps**
1. Temporarily stop services that flood logs (change window).
2. Prune old Postgres archives safely:
   - Use the supported CLI to rotate/prune archives.
   - Avoid manual deletion unless VMware KB explicitly allows it.
3. If archive backlog persists, increase pruning frequency and verify retention policy is applied.
4. Add a short‑term disk extension to `/storage/archive` if policy permits.
5. Create a permanent task to tune retention and archiver schedule.

**Rollback**
- Restore previous retention and re‑start affected services.
