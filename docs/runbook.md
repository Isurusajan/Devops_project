# Operations & Incident Response Runbook

This runbook provides step-by-step troubleshooting and recovery procedures for the **Cloud-Native DevOps Platform**.

---

## 1. Web Application Unreachable (`502 Bad Gateway` or Timeout)

### Symptoms
- Browser returns `502 Bad Gateway` when accessing `http://localhost`.
- `python scripts/health_check.py` fails with exit code `1`.

### Diagnosis
1. Check container health and status:
   ```bash
   docker compose ps
   ```
2. Inspect Nginx proxy logs and application logs:
   ```bash
   docker compose logs --tail=50 nginx
   docker compose logs --tail=50 web-app
   ```

### Resolution
- If `web-app` stopped or crashed, restart the application container:
  ```bash
  docker compose up -d --build web-app
  ```
- Verify recovery using the automated health check script:
  ```bash
  python scripts/health_check.py
  ```

---

## 2. Kubernetes Pod Failure (`CrashLoopBackOff` or `ImagePullBackOff`)

### Symptoms
- `kubectl get pods` shows pods not in `Running` state.
- Application unavailable on `http://localhost:30080`.

### Diagnosis
1. List all pods and check restart counts:
   ```bash
   kubectl get pods
   ```
2. Inspect events on the failing pod:
   ```bash
   kubectl describe pod <pod-name>
   ```
3. Check container logs:
   ```bash
   kubectl logs <pod-name>
   ```

### Resolution
- **`ErrImagePull` / `ImagePullBackOff` in local `k3d`:** Ensure the local image is imported into the cluster:
  ```bash
  k3d image import my-devops-app:latest -c devops-cluster
  kubectl rollout restart deployment/devops-app-deployment
  ```
- **Scale replicas to handle traffic spikes:**
  ```bash
  kubectl scale deployment devops-app-deployment --replicas=3
  ```

---

## 3. Database Backup & Disaster Recovery (PostgreSQL)

### Routine Backup Procedure
Run the automated backup utility:
```bash
python scripts/backup_db.py
```
This creates a timestamped SQL dump inside `backups/` (e.g., `backups/devops_db_YYYY-MM-DD_HH-MM-SS.sql`).

### Restore Procedure
To restore from a specific backup file:
```bash
cat backups/<backup-filename>.sql | docker exec -i my-postgres-db psql -U devops_user -d devops_db
```

---

## 4. Monitoring & Metrics Troubleshooting (Prometheus & Grafana)

### Symptoms
- Grafana shows **"No data"** for `app_requests_total` or `app_uptime_seconds`.

### Diagnosis
1. Verify the application exposes metrics through Nginx:
   - Open `http://localhost/metrics` and confirm Prometheus text metrics appear.
2. Check Prometheus scrape targets:
   - Open `http://localhost:9090/targets` and verify `devops-web-app` status is **`UP`**.
3. Verify Grafana Data Source URL:
   - Inside Docker networking, Grafana must connect to **`http://prometheus:9090`** (the Docker Compose service name), **not** `http://localhost:9090`.

---

## 5. CI/CD Security Gate Alert (Trivy Vulnerability Scan)

### Symptoms
- Trivy scan in `.github/workflows/ci.yml` reports `HIGH` or `CRITICAL` vulnerabilities.

### Resolution
1. Open the GitHub Actions run and inspect the **`Run Trivy Vulnerability Scanner`** step output.
2. Update the base image tag in `Dockerfile` (e.g., switching to a patched `python:3.11-slim` or `python:3.11-alpine` release) and rebuild.
3. Push changes and verify the pipeline passes cleanly.
