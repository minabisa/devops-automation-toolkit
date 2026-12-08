
#!/bin/bash

set -euo pipefail

cd "$(dirname "$0")/.."

echo "Checking Kubernetes connectivity..."
kubectl --context=minikube get nodes

echo "Deploying application..."
kubectl --context=minikube apply -f kubernetes/

echo "Checking rollout status..."
kubectl --context=minikube rollout status deployment/nginx-app --timeout=120s

echo "Running Python health checks..."
./venv/bin/python python/k8s_troubleshooter.py

echo "Deployment successful!"

