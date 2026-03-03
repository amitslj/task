---
title: Gateway Upgrades Overview
tags:
  - Kong Gateway
  - Upgrades
  - Blue/Green
  - EKS
  - ECS
---

# 🔄 Kong Gateway Upgrades Overview

This guide provides a comprehensive approach to upgrading Kong Gateway infrastructure using **Blue/Green deployment strategies**. Our upgrade methodology ensures zero-downtime deployments with the ability to instantly rollback if issues arise.

---

## What is Blue/Green Deployment?

Blue/Green deployment is a release strategy that reduces downtime and risk by running two identical production environments:

- **Blue (Stable)**: Current production version serving most traffic
- **Green (New)**: New version receiving limited traffic for validation

Traffic is gradually shifted from Blue to Green using Route53 weighted routing, allowing safe testing and instant rollback capabilities.

---

## Upgrade Types

Kong Gateway upgrades are categorized into two main types:

### 1. **Dataplane Upgrades**
Updating Kong Gateway container/pod images (e.g., `v3.10.1` → `v3.11.0`) without changing underlying infrastructure.


### 2. **Infrastructure Upgrades**
Updating the underlying compute platform (EKS cluster Kubernetes version, ECS cluster configuration).

---

## Available Upgrade Patterns

<div class="grid cards" markdown>

-   :fontawesome-brands-docker:{ .lg .middle .text-blue } **ECS Dataplane Upgrades**

    ---

    Upgrade Kong Gateway container images on ECS Fargate with Blue/Green traffic shifting between regions.

    **Use Case**: Testing new Kong Gateway versions on ECS

    [View ECS Dataplane Guide](infrastructure-deployment/ecs-dataplane-upgrades.md){ .md-button .md-button--primary }

-   :simple-kubernetes:{ .lg .middle .text-indigo } **EKS Dataplane Upgrades**

    ---

    Upgrade Kong Gateway pod images on EKS with regional version control and phased traffic rollout.

    **Use Case**: Testing new Kong Gateway versions on Kubernetes

    [View EKS Dataplane Guide](infrastructure-deployment/eks-dataplane-upgrades.md){ .md-button .md-button--primary }

-   :simple-kubernetes:{ .lg .middle .text-purple } **EKS Cluster Upgrades**

    ---

    Upgrade Kubernetes control plane and worker nodes with Blue/Green cluster strategy across regions.

    **Use Case**: Upgrading EKS cluster version (e.g., `1.32` → `1.33`)

    [View EKS Cluster Guide](infrastructure-deployment/eks-cluster-upgrades.md){ .md-button .md-button--primary }

</div>

---

## Upgrade Decision Matrix

Use this matrix to determine which upgrade pattern applies to your scenario:

| Scenario | Upgrade Type | Deployment Platform | Guide |
|----------|--------------|---------------------|-------|
| Kong Gateway `v3.10.1` → `v3.11.0` on ECS | Dataplane | ECS Fargate | [ECS Dataplane](ecs-dataplane-upgrades.md) |
| Kong Gateway `3.10.1` → `3.11.0` on EKS | Dataplane | EKS | [EKS Dataplane](eks-dataplane-upgrades.md) |
| EKS `1.32` → `1.33` | Infrastructure | EKS | [EKS Cluster](eks-cluster-upgrades.md) |

---

## Feedback

Have suggestions for improving our upgrade processes? We'd love to hear from you!

[Submit Feedback](../feedback.md){ .md-button }
