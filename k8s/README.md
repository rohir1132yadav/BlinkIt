# Kubernetes Deployment

## Prerequisites

- Kubernetes cluster (minikube, kind, or cloud provider)
- kubectl configured

## Building Docker Images

Before deploying to Kubernetes, build the Docker images:

```bash
# Build all service images
docker build -t blinkit-user-service:latest ./services/user-service
docker build -t blinkit-product-catalog-service:latest ./services/product-catalog-service
docker build -t blinkit-cart-order-service:latest ./services/cart-order-service
docker build -t blinkit-delivery-service:latest ./services/delivery-service
```

## For Minikube

If using minikube, load images into minikube:

```bash
minikube image load blinkit-user-service:latest
minikube image load blinkit-product-catalog-service:latest
minikube image load blinkit-cart-order-service:latest
minikube image load blinkit-delivery-service:latest
```

## Deployment

Deploy all services:

```bash
kubectl apply -f manifests/
```

## Check Status

```bash
kubectl get deployments
kubectl get services
kubectl get pods
```

## Access Services

With NodePort services:
- User Service: `http://<node-ip>:30001`
- Product Catalog Service: `http://<node-ip>:30002`
- Cart Order Service: `http://<node-ip>:30003`
- Delivery Service: `http://<node-ip>:30004`

For minikube:
```bash
minikube service user-service
minikube service product-catalog-service
minikube service cart-order-service
minikube service delivery-service
```
