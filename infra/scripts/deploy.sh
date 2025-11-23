#!/bin/bash
set -e

echo "Deploying Hotel Suite..."

# Apply Secrets (Placeholder)
# kubectl apply -f infra/k8s/secrets.yaml

# Apply Deployments
kubectl apply -f infra/k8s/backend-deployment.yaml
kubectl apply -f infra/k8s/frontend-deployment.yaml

# Apply Services and Ingress
kubectl apply -f infra/k8s/ingress.yaml

echo "Deployment completed successfully!"
