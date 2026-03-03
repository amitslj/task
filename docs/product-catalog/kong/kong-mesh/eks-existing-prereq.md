# Kong Mesh Zone Mode - Additional Prerequisites

## Overview

This document covers **Kong Mesh specific prerequisites** when deploying in **zone mode** (`kuma_cp_mode = "zone"`, `bootstrap_cluster=false`). 

!!! danger "IMPORTANT: Existing Cluster Deployments Only"
    When `bootstrap_cluster = false`, the module assumes **ALL EKS cluster components are managed by other teams**. The module will ONLY deploy Kong Gateway/Mesh components and will NOT create any bootstrap infrastructure (Load Balancer Controller, Metrics Server, OTEL Collector, etc.).

!!! info "Why This Document Exists"
    Zone mode is unique to Kong Mesh deployments and requires mesh-specific webhook configurations that are NOT needed for Kong Gateway-only deployments. This guide ensures all prerequisites are in place before deploying to existing EKS clusters.

---

## What `bootstrap_cluster = false` Means

When you set `bootstrap_cluster = false`, the module:

- ❌ **WILL NOT** create AWS Load Balancer Controller
- ❌ **WILL NOT** create Metrics Server
- ❌ **WILL NOT** create External DNS
- ❌ **WILL NOT** create OTEL Collector
- ❌ **WILL NOT** create Cluster Autoscaler
- ❌ **WILL NOT** create any EKS add-ons or bootstrap components
- ✅ **WILL ONLY** deploy Kong Gateway and/or Kong Mesh components

!!! warning "Critical Requirement"
    **App teams or cluster operators MUST ensure all prerequisites exist before deploying this module.**

---

## Infrastructure Requirements

### EKS Node Sizing for Kong Gateway + Mesh Deployment

When deploying both Kong Gateway and Kong Mesh, ensure your EKS nodes meet the following minimum requirements:

#### Minimum Node Specifications

- **Instance Type:** `m5.2xlarge` or larger (8 vCPUs, 32 GB RAM)
- **Minimum Nodes:** 3 nodes for high availability
- **Recommended:** Use Cluster Autoscaler or Karpenter to scale between 3-10 nodes based on demand

#### Resource Breakdown per Node

- Kong Gateway dataplane: 1 vCPU request, 2 vCPU limit, 2Gi memory
- Kong Gateway backup: 1 vCPU request, 2 vCPU limit, 2Gi memory
- Kong Mesh sidecar per pod: ~0.5 vCPU, 512Mi memory
- Kong Mesh control plane: 1 vCPU, 2Gi memory
- Kong Mesh ingress/egress: 0.5 vCPU, 512Mi memory
- System pods (CoreDNS, kube-proxy, AWS node agents): ~1 vCPU

!!! warning "Why `m5.xlarge` (4 vCPU) is insufficient"
    - Only ~3.92 vCPU allocatable after system overhead and reserved resources
    - Gateway pods request 2 vCPU (1 request × 2 instances)
    - Mesh components require additional 1-2 vCPU
    - Leaves insufficient capacity for application workloads and mesh sidecars

#### Node Group Configuration Example

```hcl
# Recommended minimum for Kong Gateway + Mesh
node_groups = {
  kong_workloads = {
    instance_types = ["m5.2xlarge"]
    min_size       = 3
    max_size       = 10
    desired_size   = 3
    
    labels = {
      workload-type = "kong"
    }
    
    taints = []  # No taints unless dedicated nodes needed
  }
}
```

---

## Critical Prerequisites (REQUIRED - MUST BE PRE-EXISTING)

### 1. EKS Cluster Components (MUST exist before deploying module)

When `bootstrap_cluster = false`, other teams MUST have already configured:

#### MANDATORY Components

- ✅ EKS Cluster with worker nodes
- ✅ VPC CNI plugin (EKS add-on)
- ✅ kube-proxy (EKS add-on)
- ✅ CoreDNS (EKS add-on)
- ✅ Pod Identity Agent (EKS add-on)
- ✅ EBS CSI Driver (EKS add-on with IRSA)
- ✅ Default StorageClass (gp3 recommended)
- ✅ **AWS Load Balancer Controller** (creates NLBs for Kong Gateway)
- ✅ **Metrics Server** (required for HPA on Kong Gateway)
- ✅ OIDC Provider (for IRSA authentication)
- ✅ VPC Subnet Tags (for Load Balancer Controller):
    - `kubernetes.io/role/elb = 1` (public subnets)
    - `kubernetes.io/role/internal-elb = 1` (private subnets)
    - `kubernetes.io/cluster/<cluster-name> = shared|owned`

#### RECOMMENDED Components

- ✅ External DNS (auto-creates Route53 records for Kong Gateway)
- ✅ ENI Configuration (max pods per node)
- ✅ Cluster Autoscaler or Karpenter (scales nodes for Kong workloads)
- ✅ **OpenTelemetry (OTEL) Collector** (Kong Mesh sends telemetry here)
- ✅ Dynatrace OneAgent (optional APM monitoring)
- ✅ Wiz Connector (security scanning)
- ✅ Harness CCM (cost management)

#### OPTIONAL Components

- KEDA (event-driven autoscaling)
- Kyverno (policy engine)
- AWS Secrets Store CSI Driver
- AWS Secret Config Provider

---

### 2. Kong Mesh Mutating Webhook (MANDATORY for Zone Mode)

!!! danger "CRITICAL: Required for Sidecar Injection"
    Without this webhook, sidecar injection will NOT work, even if namespaces are correctly labeled. Kubernetes admission controllers require the webhook to intercept pod creation and inject the sidecar container.

#### Purpose

Injects Kuma sidecar containers into pods when namespace is labeled with `kuma.io/sidecar-injection=enabled`

#### Why Required

The module does NOT create this webhook when `bootstrap_cluster = false`. You must create it manually.

#### Troubleshooting

If pods still don't get sidecars injected:

1. Verify namespace has label: `kubectl get ns <namespace> --show-labels | grep kuma.io/sidecar-injection`
2. Check webhook is called: `kubectl logs -n kong-mesh-system -l app=kong-mesh-control-plane | grep inject-sidecar`
3. Verify control plane is listening on port 443: `kubectl get svc -n kong-mesh-system kong-mesh-control-plane`

---

### 3. OpenTelemetry (OTEL) Collector (REQUIRED if not pre-existing)

!!! warning "Critical for Mesh Telemetry"
    Kong Mesh control plane and data planes are configured to send telemetry to OTEL Collector. Without it, mesh components will log connection errors.

#### Purpose

Collects traces and metrics from Kong Mesh and forwards to Dynatrace

#### Why Required

The module does NOT create this when `bootstrap_cluster = false`. Either:

- Other teams have already deployed it (verify it exists), OR
- You must manually install it before deploying Kong Mesh

#### Configuration (from Kong Terraform module)

```yaml
image: artifactorycloud.ual.com/v-docker/dynatrace/dynatrace-otel-collector:1.0.3

# Environment-specific endpoints
dev_endpoint: https://ualpre.live.dynatrace.com/api/v2/otlp
prod_endpoint: https://ual.live.dynatrace.com/api/v2/otlp
```

#### Installation

```bash
# Install OTEL Collector via Helm
helm repo add open-telemetry https://open-telemetry.github.io/opentelemetry-helm-charts
helm repo update

# Create namespace
kubectl create namespace observability

# Install collector
helm install otel-collector open-telemetry/opentelemetry-collector \
  --namespace observability \
  --set image.repository=artifactorycloud.ual.com/v-docker/dynatrace/dynatrace-otel-collector \
  --set image.tag=1.0.3 \
  --set config.exporters.otlphttp.endpoint=https://ualpre.live.dynatrace.com/api/v2/otlp \
  --set config.exporters.otlphttp.headers.Authorization="Api-Token ${DYNATRACE_API_TOKEN}"
```

#### Verification

```bash
# Check collector is running
kubectl get pods -n observability

# Check collector is receiving telemetry
kubectl logs -n observability -l app.kubernetes.io/name=opentelemetry-collector
```

---

## Recommended Prerequisites

### 4. Kong Gateway (for Delegated Gateway functionality)

#### Purpose

Acts as mesh ingress/egress gateway when integrated with Kong Mesh

#### Prerequisites for Mesh Integration

- Namespace must have label: `kuma.io/sidecar-injection=enabled`
- Gateway pods must have annotation: `kuma.io/gateway=enabled`
- Mutating webhook must be installed (see #2 above)

#### Configuration Example

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: kong-gw
  labels:
    kuma.io/sidecar-injection: enabled
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: gateway-dataplane-kong
  namespace: kong-gw
spec:
  template:
    metadata:
      annotations:
        kuma.io/gateway: enabled
        kuma.io/service-account-token-volume: gateway-dataplane-kong-token
```

#### Expected Result

- Gateway pod will have 2 containers: `proxy` (Kong) + `kuma-sidecar` (mesh)
- Dataplane resource will be created automatically
- Gateway will appear in Konnect Mesh Manager under "Delegated Gateways"

---

## Pre-Deployment Checklist for Existing Clusters

Before deploying this module with `bootstrap_cluster = false`, verify ALL of the following exist in your cluster:

### Infrastructure Components (Managed by Other Teams)

- [ ] EKS cluster is running (minimum version 1.28+)
- [ ] Worker nodes are available with sufficient capacity (m5.2xlarge or larger)
- [ ] All 5 EKS add-ons installed: VPC CNI, kube-proxy, CoreDNS, Pod Identity Agent, EBS CSI Driver
- [ ] Default StorageClass exists: `kubectl get sc | grep default`
- [ ] OIDC Provider configured: Check EKS console or `aws eks describe-cluster`
- [ ] VPC subnets properly tagged for load balancers
- [ ] AWS Load Balancer Controller installed: `kubectl get deployment -n kube-system aws-load-balancer-controller`
- [ ] Metrics Server installed: `kubectl get deployment -n kube-system metrics-server`
- [ ] External DNS installed (optional): `kubectl get deployment -n kube-system external-dns`
- [ ] OTEL Collector installed (optional but recommended): `kubectl get pods -n observability`

### Kong Mesh Specific (You Must Create)

- [ ] Kong Mesh mutating webhook installed (see section #2)
- [ ] Webhook verification passed: Test pod gets sidecar injected

### Cluster Capacity (Verify Resources Available)

- [ ] Sufficient CPU/memory for Kong Gateway pods (500m CPU, 2Gi memory minimum per replica)
- [ ] Sufficient CPU/memory for Kong Mesh control plane (1 CPU, 2Gi memory)
- [ ] Cluster autoscaler or Karpenter configured (if dynamic scaling needed)

### Network Connectivity

- [ ] Pods can reach Konnect (outbound HTTPS to Konnect endpoints)
- [ ] Pods can reach external services (if Kong Gateway proxies external APIs)
- [ ] Security groups allow NLB traffic to Kong Gateway pods

---

## Installation Order (Kong Mesh Specific)

Follow this sequence to ensure proper deployment:

1. **Verify all infrastructure prerequisites exist** (see checklist above)
2. **Install Mutating Webhook** (critical - blocks sidecar injection if missing)
3. **Verify OTEL Collector exists** (or install it if other teams haven't)
4. **Deploy Kong Gateway/Mesh via Terraform module** (with `bootstrap_cluster = false`)
5. **Label application namespaces:** `kubectl label namespace <ns> kuma.io/sidecar-injection=enabled`
6. **Verify sidecar injection** works on test deployments

---

## Zone Mode vs Standalone Mode

| Component | Standalone Mode (`bootstrap_cluster=true`) | Zone Mode (`bootstrap_cluster=false`) |
|-----------|----------------------------------|----------------------------|
| Mutating Webhook | Auto-created by module | **Manual installation REQUIRED** |
| Validating Webhook | Auto-created by module | **Manual installation REQUIRED** |
| OTEL Collector | Created if `create_otel_collector=true` | **Module ignores flag - must pre-exist** |
| AWS Load Balancer Controller | Created if `create_alb_controller=true` | **Module ignores flag - must pre-exist** |
| Metrics Server | Created if `create_metrics_server=true` | **Module ignores flag - must pre-exist** |
| External DNS | Created if `create_external_dns=true` | **Module ignores flag - must pre-exist** |
| Cluster Autoscaler | Created if `create_cluster_autoscaler=true` | **Module ignores flag - must pre-exist** |
| EKS Add-ons | May be created by module | **Must be managed by other teams** |

!!! info "Key Insight"
    When `bootstrap_cluster = false`, ALL `create_*` flags in the Terraform module are **IGNORED**. The module assumes these components already exist and are managed by other teams.

### Module Only Deploys

- Kong Gateway Helm chart (in specified namespace)
- Kong Mesh control plane (in `kong-mesh-system` namespace)
- Associated Kubernetes resources (Services, ServiceAccounts, ConfigMaps, Secrets)

### Module Does NOT Deploy When `bootstrap_cluster = false`

- Any EKS add-ons
- Any cluster-level controllers (Load Balancer Controller, Metrics Server, etc.)
- Any observability components (OTEL Collector, Dynatrace)
- Mutating/Validating webhooks for Kong Mesh

---

## Common Issues

### Issue: Pods don't get sidecar injected

**Symptoms:**

- Namespace has `kuma.io/sidecar-injection=enabled` label
- Pods only have 1 container (application container)
- No `kuma-sidecar` container

**Root Cause:** Mutating webhook not installed

**Solution:** Install webhook using script in section #2

---

### Issue: Control plane logs "connection refused" to OTEL

**Symptoms:**

- Control plane logs: `dial tcp: connection refused`
- Telemetry errors in mesh components

**Root Cause:** OTEL Collector not running

**Solution:** Install OTEL Collector using script in section #3

---

### Issue: Pods stuck in Pending (Insufficient cpu/memory)

**Symptoms:**

- Pods: `0/N nodes available: Insufficient cpu`
- Node group at max capacity

**Root Cause:** No cluster autoscaler or max nodes reached

**Solution:**

1. Install cluster autoscaler
2. Increase node group max size in Terraform
3. Use larger instance types (e.g., m5.2xlarge instead of m5.xlarge)

---

### Issue: Gateway showing in Gateway Manager but not Mesh Control Plane

**Symptoms:**

- Gateway connected to Konnect Gateway Manager
- Gateway NOT appearing in Mesh Manager → Delegated Gateways

**Root Cause:** Gateway pod missing mesh sidecar

**Solution:**

1. Verify mutating webhook installed
2. Add namespace label: `kubectl label namespace kong-gw kuma.io/sidecar-injection=enabled`
3. Add pod annotation in deployment: `kuma.io/gateway=enabled`
4. Restart gateway: `kubectl rollout restart deployment -n kong-gw <gateway-deployment>`
5. Verify 2 containers: `kubectl get pod -n kong-gw <pod> -o jsonpath='{.spec.containers[*].name}'`

---

## References

- [Kong Mesh Documentation](https://docs.konghq.com/mesh/)
- [Kuma Sidecar Injection](https://kuma.io/docs/latest/networking/transparent-proxying/)
- [Zone Mode Configuration](https://docs.konghq.com/mesh/latest/production/cp-deployment/zoned-deployment/)
- [General Kong Mesh Prerequisites](pre-requisite.md)
