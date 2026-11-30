# Cloud-Native 3-Tier Web Architecture & DevOps Automation

![CI/CD Pipeline](https://github.com/isurusajan/Devops_project/actions/workflows/ci.yml/badge.svg)
![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?logo=docker&logoColor=white)
![Nginx](https://img.shields.io/badge/Nginx-Reverse_Proxy-009639?logo=nginx&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15_Alpine-4169E1?logo=postgresql&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/CI%2FCD-GitHub_Actions-2088FF?logo=github-actions&logoColor=white)

A production-ready, containerized 3-tier microservices application demonstrating modern DevOps practices, including multi-container orchestration, reverse proxy routing, automated health checking, and GitHub Actions CI/CD pipelines.

---

## 🏗️ Architecture Overview

The system follows a secure 3-tier architecture. Only the **Nginx Reverse Proxy** exposes port 80 to external traffic, keeping the application runtime and database isolated within an internal Docker network.

```mermaid
flowchart LR
    User([Client / Browser]) -->|HTTP Port 80| Nginx[Nginx Reverse Proxy<br/>Port 80]
    
    subgraph Docker Internal Network
        Nginx -->|Proxy Pass| WebApp[Python Web Microservice<br/>Port 5000]
        WebApp -->|Internal Query| DB[(PostgreSQL 15 Database<br/>Port 5432)]
    end
```

---

## 🚀 Key Features

- **Reverse Proxying**: Nginx routes incoming public traffic from port 80 to the internal Python web server.
- **Microservices Isolation**: Only Nginx is publicly accessible; the backend and database communicate over an isolated Docker bridge network.
- **Automated Health Checks**: Dedicated Python automation script (`scripts/health_check.py`) verifying service availability with exit code status.
- **CI/CD Pipeline**: GitHub Actions workflow automatically builds, tests, and validates containers on every `push` and `pull_request` to `main`.
- **Infrastructure Reproducibility**: Everything is spun up or torn down with a single command via Docker Compose.

---

## 📁 Repository Structure

```text
Devops_project/
├── .github/
│   └── workflows/
│       └── ci.yml             # GitHub Actions CI/CD Pipeline
├── nginx/
│   └── nginx.conf             # Nginx Reverse Proxy Configuration
├── scripts/
│   └── health_check.py        # Automated Service Health Check Utility
├── app.py                     # Python Web Application
├── Dockerfile                 # Multi-stage/Minimal Python Container
├── docker-compose.yml         # 3-tier Multi-container Orchestration
├── .gitignore                 # Version control exclusions
└── README.md                  # System Documentation & Architecture Guide
```

---

## 🛠️ Quick Start

### Prerequisites
- [Docker & Docker Compose](https://www.docker.com/)
- [Python 3.x](https://www.python.org/)
- [Git](https://git-scm.com/)

### 1. Start the entire stack
```bash
docker compose up -d
```

### 2. Verify running containers
```bash
docker compose ps
```

### 3. Access the application
Open your web browser and navigate to:
```text
http://localhost
```

### 4. Run automated health checks
```bash
python scripts/health_check.py
```

### 5. Tear down the stack
```bash
docker compose down
```
