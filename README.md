# 🚀 DevOps Automation Toolkit

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)

![CI/CD Pipeline](https://github.com/minabisa/devops-automation-toolkit/actions/workflows/ci-cd.yaml/badge.svg)

## 📌 Project Overview

A DevOps automation toolkit designed to automate Kubernetes application deployment, infrastructure monitoring, and troubleshooting using **Python, Bash, and GitHub Actions**.

The project demonstrates how scripting and CI/CD can work together to reduce repetitive operational tasks, detect infrastructure failures, and improve deployment reliability.

---

## 🏗️ Architecture

```mermaid
flowchart TD
    A["Developer"] -->|Git Push / Pull Request| B["GitHub Repository"]

    B --> C["GitHub Actions CI/CD"]

    subgraph CI["CI/CD Pipeline"]
        C --> D["Install Python Dependencies"]
        D --> E["Validate Python and Bash Scripts"]
        E --> F["Provision Minikube Cluster"]
        F --> G["Bash Deployment Script"]
        G --> H["Verify Deployment Rollout"]
        H --> I["Python Kubernetes Troubleshooter"]
        I --> J["Bash Server Health Check"]
        J --> K["Pipeline Success"]
    end

    subgraph K8S["Kubernetes Cluster"]
        L["Nginx Service"]
        L --> P1["Nginx Pod 1"]
        L --> P2["Nginx Pod 2"]
        L --> P3["Nginx Pod 3"]
        M["Kubernetes API Server"]
        N["Linux Node"]
    end

    G -->|Deploy Resources| K8S
    I -->|Kubernetes API| M
    J -->|CPU, Memory, Disk| N

    I -->|Health Check Failed| X["Pipeline Failure"]
    J -->|Health Check Failed| X

    K --> Z["Cluster Cleanup"]
    X --> Z

    style C fill:#2088FF,color:#fff
    style G fill:#4EAA25,color:#fff
    style I fill:#3776AB,color:#fff
    style M fill:#326CE5,color:#fff
    style L fill:#326CE5,color:#fff
    style K fill:#16a34a,color:#fff
    style X fill:#dc2626,color:#fff
```

---

## ✨ Key Features

### 🐍 Python Automation

- Kubernetes API integration using the official Python client.
- Pod health and container readiness monitoring.
- CrashLoopBackOff and ImagePullBackOff detection.
- Excessive container restart detection.
- Kubernetes node readiness monitoring.
- Automated health reports.
- Exception handling and CI/CD exit codes.

### 💻 Bash Automation

- Automated Kubernetes application deployment.
- Kubernetes connectivity verification.
- Deployment rollout validation.
- Python health check integration.
- Linux CPU, memory, disk usage, and uptime monitoring.
- Disk utilization threshold alerts.

### ⚙️ CI/CD Automation

- Automated GitHub Actions workflows.
- Python dependency installation.
- Python and Bash syntax validation.
- Temporary Kubernetes cluster provisioning.
- Automated application deployment and health checks.
- Pipeline failure detection.
- Automated environment cleanup.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Monitoring and troubleshooting automation |
| Bash | Deployment and server automation |
| Kubernetes | Container orchestration |
| Minikube | Kubernetes testing environment |
| Docker | Container runtime environment |
| GitHub Actions | CI/CD automation |
| Nginx | Sample web application |
| Linux | Infrastructure and system monitoring |
| Git | Source code version control |

---

## 📂 Project Structure

```text
devops-automation-toolkit/
│
├── .github/
│   └── workflows/
│       └── ci-cd.yaml
│
├── bash/
│   ├── deploy.sh
│   └── server_health.sh
│
├── python/
│   ├── k8s_health_check.py
│   └── k8s_troubleshooter.py
│
├── kubernetes/
│   ├── deployment.yaml
│   └── service.yaml
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3
- Docker
- Kubernetes CLI (kubectl)
- Minikube
- Bash
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/minabisa/devops-automation-toolkit.git

cd devops-automation-toolkit
```

### 2. Configure Python Environment

```bash
python3 -m venv venv

source venv/bin/activate

pip install -r requirements.txt
```

### 3. Start Kubernetes Cluster

```bash
minikube start --driver=docker

kubectl config use-context minikube

kubectl get nodes
```

### 4. Deploy the Application

```bash
chmod +x bash/*.sh

./bash/deploy.sh
```

### 5. Access the Application

```bash
kubectl port-forward svc/nginx-service 8080:80
```

Open your browser:

http://localhost:8080

---

## 🔍 Kubernetes Monitoring

### Basic Health Check

```bash
python3 python/k8s_health_check.py
```

### Advanced Troubleshooting

```bash
python3 python/k8s_troubleshooter.py
```

### Example Output

```text
=== KUBERNETES TROUBLESHOOTER ===

[OK] nginx-app-pod-1
[OK] nginx-app-pod-2
[OK] nginx-app-pod-3

--- POD HEALTH SUMMARY ---

Total pods: 3
Healthy pods: 3
Unhealthy pods: 0
Completed pods: 0

[OK] Node minikube is Ready

[OK] Health checks passed
```

---

## 🚨 Failure Simulation

The toolkit can be tested against common Kubernetes failure scenarios.

### Scenario 1: ImagePullBackOff

```bash
kubectl run broken-image --image=nginx:invalid-version
```

### Scenario 2: CrashLoopBackOff

```bash
kubectl run crash-pod \
  --image=busybox:1.36 \
  --restart=Always \
  --command -- sh -c 'exit 1'
```

Run the troubleshooter after the failure states appear:

```bash
python3 python/k8s_troubleshooter.py
```

### Example Failure Report

```text
[WARNING] broken-image
  - Pod phase: Pending
  - broken-image: ImagePullBackOff
  - broken-image is not ready

[WARNING] crash-pod
  - crash-pod: CrashLoopBackOff
  - crash-pod is not ready

--- POD HEALTH SUMMARY ---

Total pods: 5
Healthy pods: 3
Unhealthy pods: 2
Completed pods: 0

[WARNING] Cluster issues detected
```

### Cleanup Test Resources

```bash
kubectl delete pod broken-image crash-pod
```

---

## 📊 Linux Server Monitoring

The Bash monitoring script collects:

- CPU usage
- Memory usage
- Disk utilization
- System uptime
- Hostname and timestamp

Run the script inside the Minikube Linux node:

```bash
minikube cp bash/server_health.sh /tmp/server_health.sh

minikube ssh -- "bash /tmp/server_health.sh"
```

The script returns a failure exit code when root filesystem utilization exceeds 80%.

---

## 🔄 CI/CD Pipeline

The GitHub Actions pipeline automatically executes on pushes and pull requests targeting the main branch.

```mermaid
flowchart LR
    A[Checkout] --> B[Install Dependencies]
    B --> C[Validate Scripts]
    C --> D[Start Minikube]
    D --> E[Deploy Nginx]
    E --> F[Python Health Check]
    F --> G[Bash Health Check]
    G --> H[Cleanup]

    style A fill:#2088FF,color:#fff
    style C fill:#3776AB,color:#fff
    style D fill:#326CE5,color:#fff
    style E fill:#326CE5,color:#fff
    style F fill:#3776AB,color:#fff
    style G fill:#4EAA25,color:#fff
    style H fill:#16a34a,color:#fff
```

### Exit Codes

The Python troubleshooting script uses exit codes to communicate health check results to Bash and GitHub Actions.

| Exit Code | Status | Description |
|---|---|---|
| 0 | Success | Health checks passed |
| 1 | Warning | Infrastructure health issues detected |
| 2 | Error | Kubernetes API or configuration failure |

This allows the CI/CD pipeline to automatically fail when infrastructure problems are detected.

---

## 🎯 DevOps Skills Demonstrated

- Python scripting and API integration
- Bash scripting and task automation
- Kubernetes deployment and troubleshooting
- Linux system administration
- Infrastructure health monitoring
- CI/CD pipeline development
- Exception handling
- Failure simulation and validation
- Git version control
- Infrastructure automation

---

## 📋 Project Scope

This project simulates practical DevOps operations in a local and CI/CD testing environment.

The monitoring toolkit performs read-only Kubernetes health checks within the default namespace and verifies node readiness. GitHub Actions provisions a temporary Kubernetes cluster for deployment testing and removes it after execution.

---

## 🔮 Future Enhancements

- [ ] Multi-namespace Kubernetes monitoring
- [ ] Slack and email notifications
- [ ] JSON health report generation
- [ ] Python unit testing with pytest
- [ ] Prometheus and Grafana integration
- [ ] AWS EKS integration
- [ ] Automated incident reporting
- [ ] Automated remediation

---

## 👨‍💻 Author

**Mina Makram**

DevOps & Cloud Engineering

GitHub: [minabisa](https://github.com/minabisa)

---

⭐ If you find this project useful, consider giving the repository a star.
