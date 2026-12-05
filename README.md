# End-to-End Cloud-Native DevOps Platform

![CI/CD Pipeline](https://github.com/isurusajan/Devops_project/actions/workflows/ci.yml/badge.svg)
![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-Orchestrated-326CE5?logo=kubernetes&logoColor=white)
![Terraform](https://img.shields.io/badge/Terraform-AWS_IaC-7B42BC?logo=terraform&logoColor=white)
![Ansible](https://img.shields.io/badge/Ansible-Automation-EE0000?logo=ansible&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-Metrics-E6522C?logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-Dashboards-F46800?logo=grafana&logoColor=white)

A complete hands-on DevOps portfolio project demonstrating containerization, reverse proxy routing, automated CI/CD & DevSecOps security scanning, server configuration management, Kubernetes orchestration, real-time observability, and AWS Infrastructure as Code (IaC).

---

## 🏗️ System Architecture

```mermaid
flowchart LR
    Dev([Developer]) -->|Git Push| GHA[GitHub Actions CI/CD<br/>Docker Build + Trivy Scan + Health Test]

    User([Client / Browser]) -->|HTTP :80| Nginx[Nginx Reverse Proxy]
    subgraph Local Stack - Docker Compose
        Nginx -->|Proxy Pass :5000| WebApp[Python Web App + /metrics]
        WebApp --- DB[(PostgreSQL 15)]
        Prom[Prometheus :9090] -->|Scrape /metrics| WebApp
        Graf[Grafana :3000] -->|Query| Prom
    end

    subgraph Orchestration & Cloud IaC
        K8s[Kubernetes Deployment & NodePort :30080]
        TF[Terraform AWS VPC + Subnet + SG + EC2]
        Ans[Ansible Nginx & UFW Playbook]
    end
```

---

## 🚀 Implemented DevOps Capabilities

| Domain | Tools & Implementation | Location |
| :--- | :--- | :--- |
| **Containerization** | Minimal Python image + 3-tier orchestration | [Dockerfile](Dockerfile), [docker-compose.yml](docker-compose.yml) |
| **Reverse Proxy** | Nginx routing port `80` to internal port `5000` | [nginx/nginx.conf](nginx/nginx.conf) |
| **CI/CD & DevSecOps** | Automated Docker build, Trivy CVE scan, health test | [.github/workflows/ci.yml](.github/workflows/ci.yml) |
| **Kubernetes** | Self-healing multi-replica `Deployment` + `NodePort` `Service` | [k8s/deployment.yml](k8s/deployment.yml), [k8s/service.yml](k8s/service.yml) |
| **Observability** | App `/metrics` endpoint + Prometheus + Grafana live charts | [app.py](app.py), [monitoring/prometheus/prometheus.yml](monitoring/prometheus/prometheus.yml) |
| **Infrastructure as Code** | AWS VPC, Public Subnet, IGW, Security Group, EC2 instance | [terraform/main.tf](terraform/main.tf), [terraform/variables.tf](terraform/variables.tf) |
| **Config Management** | Agentless Nginx provisioning & UFW firewall hardening | [ansible/playbook.yml](ansible/playbook.yml), [ansible/inventory.ini](ansible/inventory.ini) |
| **Automation Scripting** | Service health verification & timestamped DB backup script | [scripts/health_check.py](scripts/health_check.py), [scripts/backup_db.py](scripts/backup_db.py) |
| **Operations Docs** | Incident troubleshooting & recovery runbook | [docs/runbook.md](docs/runbook.md) |

---

## 📁 Repository Structure

```text
Devops_project/
├── .github/workflows/ci.yml              # GitHub Actions CI + Trivy security scan
├── ansible/
│   ├── inventory.ini                     # Target server inventory
│   └── playbook.yml                      # Nginx & UFW automation playbook
├── docs/
│   └── runbook.md                        # Incident response & recovery guide
├── k8s/
│   ├── deployment.yml                    # 2-replica Kubernetes Deployment
│   └── service.yml                       # NodePort Service (:30080)
├── monitoring/prometheus/
│   └── prometheus.yml                    # Scrape config for web-app metrics
├── nginx/
│   └── nginx.conf                        # Reverse proxy configuration
├── scripts/
│   ├── backup_db.py                      # Automated PostgreSQL backup utility
│   └── health_check.py                   # HTTP 200 service health checker
├── terraform/
│   ├── main.tf                           # AWS VPC, Subnet, IGW, SG, EC2
│   └── variables.tf                      # Parameterized region, CIDR, instance type
├── app.py                                # Python web server with /metrics endpoint
├── docker-compose.yml                    # App, Nginx, Postgres, Prometheus, Grafana
├── Dockerfile                            # Container image definition
└── README.md                             # Project documentation
```

---

## 🛠️ Quick Start

### 1. Run the Full Local Stack (App + Nginx + Postgres + Prometheus + Grafana)
```bash
docker compose up -d --build
```
- **Web App (via Nginx):** `http://localhost`
- **Raw Metrics:** `http://localhost/metrics`
- **Prometheus UI:** `http://localhost:9090`
- **Grafana UI:** `http://localhost:3000` (default: `admin` / `admin`)

### 2. Run Automation Scripts
```bash
python scripts/health_check.py
python scripts/backup_db.py
```

### 3. Deploy to Local Kubernetes (`k3d`)
```bash
k3d cluster create devops-cluster -p "30080:30080@loadbalancer"
k3d image import my-devops-app:latest -c devops-cluster
kubectl apply -f k8s/
kubectl get pods
```
Access the Kubernetes-hosted app at `http://localhost:30080`.

### 4. Validate Terraform AWS Infrastructure
```bash
cd terraform
terraform init -backend=false
terraform validate
```

### 5. Tear Down Local Stack
```bash
docker compose down
```
