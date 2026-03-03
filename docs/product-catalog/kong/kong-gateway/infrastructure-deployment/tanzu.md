# Kong Gateway on VMware Tanzu - Configuration Guide

## Overview

This document provides comprehensive configuration guidance for deploying **Kong Gateway** on **VMware Tanzu Kubernetes clusters** using our Terraform module.

The Tanzu template features:<br>
- 🏢 **Datacenter-aware configuration** - Automatic AVI/AKO settings based on DC + tier<br>
- 🔧 **Intelligent lookup system** - 8 pre-configured DC/tier combinations<br>
- ⚙️ **Zero hardcoding** - All environment-specific values derived from inputs<br>
- 🔐 **Secrets Manager integration** - Secure credential storage

> This guide is **focused exclusively on VMware Tanzu on-premise deployments**.  
> For AWS-based deployments, see [EKS](eks.md) or [ECS](ecs.md) documentation.

---

!!! warning "On-Premise Infrastructure"
    
    Unlike EKS/ECS templates which provision cloud infrastructure, this Tanzu template **assumes pre-existing Tanzu Kubernetes clusters** are already provisioned and accessible. The pipeline **only deploys Kong Gateway and AKO components** to your existing clusters.

---

!!! note "Prerequisites"

    - Review the [Pre-requisite Guide](../pre-requisite.md) for general Kong Gateway prerequisites
    - **Tanzu-specific prerequisites** are listed below
    - Ensure you have access to AWS Secrets Manager for credential storage

---

## Architecture Overview

```
┌────────────────────────────────────────────────────────────────────────┐
│                    VMware Tanzu Kubernetes Cluster                      │
│                         (Pre-existing Infrastructure)                   │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │                                                                    │  │
│  │  ┌──────────────────────┐      ┌────────────────────────────┐   │  │
│  │  │   AVI AKO (Primary)  │      │   Kong Gateway            │   │  │
│  │  │   L4/L7 Load Balancer│◄─────│   Data Plane Mode          │   │  │
│  │  │   Namespace: avi     │      │   Namespace: kong-gw       │   │  │
│  │  └──────────────────────┘      └────────────────────────────┘   │  │
│  │           │                              │                        │  │
│  │           │ (NodePortLocal)             │                        │  │
│  │  ┌──────────────────────┐      ┌────────────────────────────┐   │  │
│  │  │ AKO (Secondary)      │      │  External DNS              │   │  │
│  │  │ Namespace: avi-sec   │      │  Auto DNS Management       │   │  │
│  │  └──────────────────────┘      └────────────────────────────┘   │  │
│  │                                                                    │  │
│  └──────────────────────────────────────────────────────────────────┘  │
└────────────────────────────────────────────────────────────────────────┘
                           │                          │
                           │ (Secrets Only)          │ (Config Only)
                           ▼                          ▼
              ┌─────────────────────────┐  ┌──────────────────────┐
              │  AWS Secrets Manager    │  │  Kong Konnect        │
              │  AVI + Kong Credentials │  │  Control Plane       │
              └─────────────────────────┘  └──────────────────────┘
                           │                          │
                           ▼                          ▼
              ┌─────────────────────────┐  ┌──────────────────────┐
              │  AVI NSX-ALB Controller │  │  Kong Control Plane  │
              │  10.56.16.88 (NDC)      │  │  TLS/mTLS Auth       │
              │  10.40.16.88 (TUL)      │  │                      │
              └─────────────────────────┘  └──────────────────────┘
```

### Key Components

#### 1. **AVI AKO (Avi Kubernetes Operator)**
- **Purpose**: Provides L4/L7 load balancing via AVI NSX Advanced Load Balancer
- **Namespaces**: `avi-system` (primary), `avi-system-secondary` (secondary)
- **Features**:
  - Automatic service engine group management
  - NodePortLocal service type for direct pod communication
  - NSX-T integration for network segmentation
  - Datacenter-specific controller connections

#### 2. **Kong Gateway Data Plane**
- **Purpose**: API gateway in data plane mode
- **Namespace**: `kong-gw`
- **Features**:
  - DB-less mode (configuration via Konnect)
  - mTLS authentication with Kong Konnect Control Plane
  - ClusterIP service type (exposed via AKO Ingress)
  - Horizontal Pod Autoscaler (HPA) support

### Load Balancing Flow

1. **External Traffic** → AVI Load Balancer (via NSX-T)
2. **AVI** → Kong Gateway Pods (via NodePortLocal)
3. **Kong Gateway** → Upstream Services
4. **Kong Gateway** ↔ Kong Konnect (control plane sync, telemetry)

---

## Datacenter & Tier Configuration System

### Supported Datacenters

The template uses an **intelligent datacenter + tier lookup system** that automatically configures all AVI/AKO settings based on your inputs. This eliminates hardcoded values and enables seamless multi-DC deployments.

| DC Code | Full Name | Location | AVI Controller | Network Prefix |
|---------|-----------|----------|----------------|----------------|
| `ndc` | NDCNG | Chicago | 10.56.16.88 | 10.60.x.x / 10.61.x.x |
| `tul` | TULNG | Oklahoma | 10.40.16.88 | 10.44.x.x / 10.45.x.x |

### Supported Network Tiers

| Tier | Description | Use Case | NSX-T Segment | Domain |
|------|-------------|----------|---------------|--------|
| `devqa` | Development/QA | Non-production workloads | `/infra/tier-1s/DEVQA` | agd-devqa.ual.com |
| `corp` | Corporate | Internal production apps | `/infra/tier-1s/CORP` | agd.ual.com |
| `hsec` | High Security | Security-sensitive workloads | `/infra/tier-1s/HSEC` | agd.ual.com |
| `pci` | PCI Compliant | Payment card industry apps | `/infra/tier-1s/PCI` | agd.ual.com |

### Valid DC + Tier Combinations

| DC | Tier | VIP Network CIDR | Service Engine Group | Cloud Name | Domain |
|----|------|------------------|---------------------|------------|--------|
| **ndc** | devqa | 10.60.10.0/24 | NDCNG_DEV_SEG | NDCNG_DEV_CLOUD | agd-devqa.ual.com |
| **ndc** | corp | 10.60.74.0/24 | NDCNG_CORP_SEG | NDCNG_CORP_CLOUD | agd.ual.com |
| **ndc** | hsec | 10.61.10.0/24 | NDCNG_HSEC_SEG | NDCNG_HSEC_CLOUD | agd.ual.com |
| **ndc** | pci | 10.61.74.0/24 | NDCNG_PCI_SEG | NDCNG_PCI_CLOUD | agd.ual.com |
| **tul** | devqa | 10.44.10.0/24 | TULNG_DEV_SEG | TULNG_DEV_CLOUD | agd-devqa.ual.com |
| **tul** | corp | 10.44.74.0/24 | TULNG_CORP_SEG | TULNG_CORP_CLOUD | agd.ual.com |
| **tul** | hsec | 10.45.10.0/24 | TULNG_HSEC_SEG | TULNG_HSEC_CLOUD | agd.ual.com |
| **tul** | pci | 10.45.74.0/24 | TULNG_PCI_SEG | TULNG_PCI_CLOUD | agd.ual.com |

> **Automatic Configuration**: When you specify `dc = "ndc"` and `tier = "corp"`, the template automatically configures the NSX-T router, VIP network, service engine group, AVI controller host, and all other AVI/AKO settings for you!

---

## Tanzu-Specific Prerequisites

In addition to the [standard prerequisites](../pre-requisite.md), you'll need:

### 1. **Existing Tanzu Kubernetes Cluster**
- Cluster must be provisioned and accessible via Tanzu Mission Control or direct API
- Kubernetes version 1.21+
- Antrea CNI plugin installed (required for NodePortLocal)
- Cluster must have the `ako-watch=enabled` label capability

### 2. **Kubernetes Cluster Access**
You'll need three pieces of information to authenticate to your Tanzu cluster:

| Credential | Description | Format | How to Obtain |
|------------|-------------|--------|---------------|
| `kube_host` | Kubernetes API server URL | `https://cluster-api.example.com:6443` | From kubeconfig or Tanzu CLI |
| `kube_ca` | Cluster CA certificate | Base64-encoded string | From kubeconfig: `cat ~/.kube/config \| grep certificate-authority-data` |
| `kube_token` | Authentication token | Long JWT string | Create service account or use existing token |

!!! warning "Kubernetes Service Account - Required Prerequisite"
    
    Before deploying Kong Gateway to Tanzu, you must create a Kubernetes service account with appropriate permissions and store the credentials in AWS Secrets Manager.
    
    **Secret Storage Requirements:**
    
    - **Secret Name Format**: `tanzu-{cluster_name}-service-account-credentials`
    - **Secret Location**: AWS Secrets Manager
    - **Secret Contents** (JSON format):
      ```json
      {
        "username": "sample-user-name",
        "password": "..."
      }
      ```
    - **IAM Permissions**: Ensure your deployment pipeline has permissions to read from Secrets Manager
    
    **Example Secret Name**: `tanzu-wndcpoccorpetxkng-service-account-credentials`

### 3. **AVI Controller Access**
- AVI credentials must be stored in AWS Secrets Manager
- Secret name format: `tanzu-{cluster_name}-avi-credentials`
- Secret must contain `username` and `auth_token` for AVI Controller
- IAM permissions to read from Secrets Manager

### 4. **vSphere Namespace**
- Your Tanzu cluster's vSphere namespace name
- Example: `vndcpocetx`
- This is used for organizing resources in vSphere and will be provided by the vmware team when your cluster is provisioned

### 5. **Network Prerequisites**
- Ensure your Tanzu cluster can reach:
  - Kong Konnect Control Plane endpoints
  - AVI NSX-ALB Controller (datacenter-specific)
  - Your backend services/APIs

---

## Configuration Files

> **📝 Note:**  
> Use **lowercase letters** for all input values such as domain names, app identifiers, and datacenter codes.  
> This maintains consistency and prevents issues in case-sensitive systems.

### 📁 `kong.auto.tfvars` Configuration

```hcl

# Kong Gateway Deployment Configuration
deploy_tanzu_kong_gateway = {
  common = {
    env    = "dev"
    domain = "opstech"
    app_ci = "eyo"        # Exactly 3 lowercase alphanumeric chars
    dc     = "ndc"        # Valid: ndc or tul
  }

  gateway = {
    tier                 = "devqa"             # REQUIRED: devqa, corp, hsec, or pci
    cluster_name         = "wndcpoccorpetxkng" # REQUIRED: Your Tanzu cluster name
    vsphere_namespace    = "vndcpocetx"        # REQUIRED: vSphere namespace
    kong_gw_helm_version = "2.42.0"
    kong_gw_image        = "kong/kong-gateway"
    kong_gw_image_tag    = "3.10"
    create               = true
    min_replicas         = 2
    max_replicas         = 10
    cpu_utilization      = 80
    
    tanzu_service_account = {
      credentials_secret = "tanzu-wndcpoccorpetxkng-service-account-credentials"
      region             = "us-east-1"
    }
    
    resources = {
      requests = {
        cpu    = "2"
        memory = "4Gi"
      }
      limits = {
        cpu    = "4"
        memory = "8Gi"
      }
    }
  }

  ako = {
    create           = true
    ako_helm_version = "2.1.2"
  }
}

```

---

### Key Configuration Variables Explained

#### **Common Section**
- `env`: Environment (dev, qa, stg, prd)
- `domain`: Your domain name
- `app_ci`: Application CI identifier (must be exactly 3 characters)
- `dc`: Datacenter code (ndc or tul)

#### **Gateway Section**
- `tier`: **REQUIRED** - Network tier (devqa, corp, hsec, pci) - drives AVI/AKO configuration
- `cluster_name`: **REQUIRED** - Name of your Tanzu Kubernetes cluster
- `vsphere_namespace`: **REQUIRED** - vSphere namespace for the cluster
- `min_replicas` / `max_replicas`: Autoscaling boundaries
- `cpu_utilization`: Target CPU % for autoscaling (default: 75)
- `resources`: Pod resource requests and limits

#### **AKO Section**
- `create`: Whether to deploy AKO (default: true)
- `ako_helm_version`: AKO Helm chart version
- `min_replicas` / `max_replicas`: AKO autoscaling settings

---

## How the DC + Tier Lookup Works

When you provide `dc = "ndc"` and `tier = "corp"`, the template automatically configures:

### AVI Network Settings
- **NSX-T Tier-1 Router**: `/infra/tier-1s/CORP`
- **VIP Network**: `VMN_NDCNG_CORP_AVI-VIP_NSX_10.60.74.0_24_CORP`
- **CIDR**: `10.60.74.0/24`
- **Default Domain**: `agd.ual.com`

### AVI Controller Settings
- **Service Engine Group**: `NDCNG_CORP_SEG`
- **Controller Version**: `30.2.5`
- **Cloud Name**: `NDCNG_CORP_CLOUD`
- **Controller Host**: `10.56.16.88`
- **Tenant Name**: `admin`
- **Username**: `ako-admin`

### Additional AVI Settings (Auto-Configured)
- **L7 Service Type**: NodePortLocal
- **L4 Default LB Controller**: false
- **RBAC PSP Enable**: false
- **CRD Operator**: false
- **CNI Plugin**: antrea
- **Namespace Selector**: ako-watch=enabled

### AVI Credentials
- **Secret Name**: `tanzu-{cluster_name}-avi-credentials`
- **Location**: AWS Secrets Manager
- **Contents**: AVI Controller username and auth token

---

## Important Validation Rules

The template includes comprehensive validation to prevent misconfigurations:

### ✅ Valid Inputs

| Field | Valid Values | Example |
|-------|--------------|---------|
| `env` | dev, qa, stg, prd | `dev` |
| `app_ci` | Exactly 3 lowercase alphanumeric chars | `eyo` |
| `dc` | ndc, tul | `ndc` |
| `tier` | devqa, corp, hsec, pci | `corp` |
| `dc + tier` | One of 8 valid combinations (see table above) | `ndc_corp` |

### ❌ Invalid Examples

```hcl
# ❌ INVALID - app_ci too long
app_ci = "myapp"  # Must be exactly 3 chars

# ❌ INVALID - dc not supported
dc = "ord"  # Must be ndc or tul

# ❌ INVALID - tier typo
tier = "dev"  # Must be devqa, corp, hsec, or pci

# ❌ INVALID - dc+tier combination doesn't exist
dc   = "ndc"
tier = "invalid"  # This combination has no config in lookup map
```

---

## 🔍 Deployment Verification

After deployment, verify the components are running correctly:
- Accurate values in `pipeline_input.json` for safe and successful deployment
- Proper Kubernetes cluster credentials (kube_host, kube_ca, kube_token)

---

## 🔍 Deployment Verification

After deployment, verify the components are running correctly:

### Check AKO Deployment

```bash
# Check AKO pods in primary namespace
kubectl get pods -n avi-system

# Check AKO logs
kubectl logs -n avi-system -l app.kubernetes.io/name=ako

# Verify AKO ConfigMap
kubectl get configmap -n avi-system avi-k8s-config -o yaml
```

### Check Kong Gateway Deployment

```bash
# Check Kong Gateway pods
kubectl get pods -n kong-gw

# Verify service is ClusterIP (not LoadBalancer)
kubectl get svc -n kong-gw

# Check Kong Gateway logs
kubectl logs -n kong-gw -l app=kong-gateway

# Verify Kong can reach Konnect CP
kubectl logs -n kong-gw -l app=kong-gateway | grep "connected to control plane"
```

### Check AVI Ingress

```bash
# Check Ingress resource
kubectl get ingress -n kong-gw

# Verify Ingress has been assigned a VIP
kubectl describe ingress -n kong-gw
```

### Check Horizontal Pod Autoscaler

```bash
# Check HPA status
kubectl get hpa -n kong-gw
kubectl get hpa -n avi-system
```

### Verify DNS Resolution

```bash
# Test DNS resolution for your gateway hostname
# Format: gateway.{env}.{app_ci}.{domain}
# Example: gateway.dev.eyo.agd-devqa.ual.com

nslookup gateway.dev.eyo.agd-devqa.ual.com
```

---

## Troubleshooting

### Common Issues

#### 1. **AKO Pods Not Starting**

```
Error: Failed to connect to AVI Controller
```

**Solution:**
- Verify AVI credentials are correct in AWS Secrets Manager
- Secret name format: `tanzu-{cluster_name}-avi-credentials`
- Ensure IAM permissions allow reading from Secrets Manager
- Check AVI Controller is reachable from Tanzu cluster
- Verify datacenter (ndc/tul) matches your cluster location

#### 2. **Invalid DC + Tier Combination**

```
Error: The combination of dc 'xyz' and tier 'abc' is not configured
```

**Solution:**
- Review the [valid DC + tier combinations](#valid-dc--tier-combinations) table
- Ensure `dc` is either `ndc` or `tul`
- Ensure `tier` is one of: `devqa`, `corp`, `hsec`, `pci`
- Check for typos in your tfvars file

#### 3. **Kong Gateway Cannot Connect to Konnect**

```
Error: Unable to connect to control plane
```

**Solution:**
- Verify mTLS certificates are correct in AWS Secrets Manager
- Check network connectivity from Tanzu cluster to Kong Konnect endpoints
- Ensure control plane ID exists and is correct
- Verify Konnect access token is valid

#### 4. **Authentication Failures**

```
Error: Unauthorized - failed to authenticate to Kubernetes API
```

**Solution:**
- Verify `kube_token` is valid and not expired
- Service account tokens should be long-lived (8760h recommended)
- Test token manually:
  ```bash
  curl -k -H "Authorization: Bearer $KUBE_TOKEN" $KUBE_HOST/api/v1/namespaces
  ```

#### 5. **AVI Ingress Not Getting VIP**

**Solution:**
- Check AKO logs for errors
- Verify namespace has label: `ako-watch=enabled`
- Ensure service is type ClusterIP (not LoadBalancer)
- Check AVI Controller has available VIPs in the configured network
- Verify NSX-T Tier-1 router configuration matches your tier

#### 6. **Helm Chart Pull Failures**

```
Error: failed to download chart
```

**Solution:**
- Verify Artifactory credentials are correct
- Test Artifactory access:
  ```bash
  helm repo add ual-helm https://artifactorycloud.ual.com/artifactory/v-helm \
    --username $ARTIFACTORY_USERNAME \
    --password $ARTIFACTORY_PASSWORD
  ```

---

## Security Considerations

### Secrets Management
- All sensitive credentials stored in AWS Secrets Manager
- Never commit credentials to Git
- Use IAM roles for AWS authentication
- Rotate tokens and credentials regularly

### Network Isolation
- Kong Gateway uses ClusterIP services (not publicly exposed)
- AVI Load Balancer provides controlled external access
- NSX-T network segmentation by tier
- mTLS for control plane communication

### RBAC
- Kubernetes service accounts with minimal permissions
- AKO uses dedicated service account
- Kong Gateway uses dedicated service account

---

## Additional Resources

- [VMware Tanzu Documentation](https://tanzu.vmware.com/tanzu)
- [AVI NSX Advanced Load Balancer](https://avinetworks.com/docs/)
- [Kong Konnect Documentation](https://docs.konghq.com/konnect/)
- [Terraform Module Repository](https://github.com/United-Airlines-Org/ual.tf-module-aws-kong)
