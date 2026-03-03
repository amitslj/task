# 🚀 Getting Started

This section helps you set up the foundational components needed to work with the **Kong API Management Platform** at United Airlines across ECS, EKS, and Konnect environments.

## ✅ Prerequisites

Before you begin, make sure you have completed the necessary prerequisites for your target deployment type:

- 📘 [Gateway Prerequisites](../kong/kong-gateway/pre-requisite.md)
- 📘 [Mesh Prerequisites](../kong/kong-mesh/pre-requisite.md)

---

## 🧱 Design Patterns

Choose the design pattern that aligns with your architecture:

- 📦 [Kong ECS Gateway](../kong/kong-gateway/infrastructure-deployment/ecs.md)  
  Gateway deployment on Amazon ECS using Fargate.

- ☸️ [Kong EKS Gateway](../kong/kong-gateway/infrastructure-deployment/eks.md)  
  Gateway deployment on Amazon EKS (Kubernetes).

- 🧬 [Kong ECS Mesh](../kong/kong-mesh/infrastructure-deployment/ecs.md)  
  Mesh deployment using Kuma sidecars on ECS.

- 🌐 [Kong EKS Mesh](../kong/kong-mesh/infrastructure-deployment/eks.md)  
  Service Mesh deployment using Kong Mesh on EKS with sidecar injection.

- 🌐 [Konnect OnBoarding](../kong/konnect-onboarding.md)  
  Onboard to Konnect for creating system accounts, Teams, Control planes, Global Plugins.

---

## 🔌 API & Konnect Onboarding

Once your Gateway or Mesh is deployed, onboard your APIs and register services:

- 🛠️ [API Onboarding Guide](../kong/api-onboarding/api-onboarding.md)  
  Step-by-step instructions to onboard APIs into the Kong Gateway (services, routes, plugins).

---
