---
title: EKS Module
tags:
  - IAC
  - Terraform
  - EKS
  - Kubernetes
  - AWS
  - ACE Platform Engineering
  - Product Catalog
---

## Module Information

### Source Repository

**GitHub Repository**: [ual.tf-module-aws-eks](https://github.com/United-Airlines-Org/ual.tf-module-aws-eks)

This Terraform module provisions a complete Amazon EKS (Elastic Kubernetes Service) cluster with production-ready defaults, including control plane configuration, IAM roles, VPC networking, and optional bootstrap add-ons.

### Module Overview

The EKS module is designed to simplify the deployment of secure, compliant EKS clusters while following United Airlines infrastructure standards. It abstracts complex Kubernetes and AWS configurations, requiring only simple `auto.tfvars` inputs.

### Key Features

- **Secure-by-default**: Private API endpoint, KMS-backed encryption, fine-grained IAM access
- **Production-ready**: Managed add-ons, IRSA support, opinionated security groups
- **Bootstrap capabilities**: Optional turnkey installation of common platform add-ons (ALB, ExternalDNS, KEDA, Kyverno, Karpenter, Metrics Server, CSI/Secret plugins, Datadog, Dynatrace, Wiz)
- **Compliance**: Built-in validations, UAL naming standards, mandatory tagging
- **Flexibility**: Supports EKS Managed Node Groups and Karpenter for node provisioning

### Requirements

| Name | Version |
|------|---------|
| terraform | >= 1.3.2 |
| aws | >= 5.95 |
| tls | >= 3.0 |
| time | >= 0.9 |
| helm | ~> 2.17 |
| kubectl | = 2.1.3 |

### Prerequisites

- AWS credentials configured with permissions to manage EKS, IAM, EC2, CloudWatch, Route53, and KMS
- Access to United Airlines Helm repository (Artifactory) if using bootstrap add-ons
- If enabling integrations, have the appropriate tokens/URLs ready (Dynatrace, Wiz, Datadog, OTEL) - these are automatically injected via Harness in production deployments

---

## Table of Contents

- [Getting Started](#getting-started)
- [Basic Usage](#basic-usage)
- [Configuration Reference](#configuration-reference)
- [Examples](#examples)
- [Bootstrap Add-ons](#bootstrap-add-ons)
- [Node Groups](#node-groups)
- [Access Management](#access-management)
- [Validations and Constraints](#validations-and-constraints)
- [VPC and Networking](#vpc-and-networking)
- [Permissions Boundary and IAM](#permissions-boundary-and-iam)
- [Default EKS Add-ons](#default-eks-add-ons)
- [Implementation Details](#implementation-details)
- [Outputs](#outputs)
- [Troubleshooting](#troubleshooting)

---

## Getting Started

### Step-by-Step Instructions

1. **Provide inputs via a `*.tfvars` file** (see examples in the [Examples](#examples) section)

2. **Initialize Terraform**:
   ```bash
   terraform init
   ```

3. **Review the execution plan**:
   ```bash
   terraform plan -var-file="deploy_eks.auto.tfvars"
   ```

4. **Apply the configuration**:
   ```bash
   terraform apply -var-file="deploy_eks.auto.tfvars"
   ```

5. **Configure local kubectl** once the cluster is created:
   ```bash
   # Get the kubectl config command from Terraform output
   terraform output -json eks_cluster_info | jq -r .kubectl_config_command
   
   # Or manually run:
   aws eks update-kubeconfig --name <cluster-name> --region <region>
   ```

### Module Structure

The EKS module is organized as follows:

- `main.tf`: Core EKS and `aws-auth` module invocations
- `variables.tf`: Structured input definition for common and eks_config
- `outputs.tf`: Cluster access and metadata output
- `locals.tf`: Reusable derived variables and naming standards
- `data.tf`: Data sources for EKS cluster, authentication, and K8s checks
- `providers.tf`: Kubernetes and Helm provider configuration
- `validations.tf`: Input validation and assertion logic using `check` blocks
- `versions.tf`: Required Terraform and provider versions

---

## Basic Usage

### Minimal Configuration

The simplest way to deploy an EKS cluster is to provide the required common configuration and enable cluster creation:

```hcl
deploy_eks = {
  common = {
    env                  = "dev"
    is_micro_aws_account = true
    tech_area            = "OperationsTechnology"
    app_ci               = "dxo"
    region               = "us-east-1"
    selected_azs         = ["us-east-1a", "us-east-1c", "us-east-1d"]
  }
  
  eks_config = {
    create       = true
    cluster_name = "my-eks-cluster"
  }
}
```

### With Managed Node Groups

To deploy an EKS cluster with managed node groups:

```hcl
deploy_eks = {
  common = {
    env                  = "dev"
    is_micro_aws_account = true
    tech_area            = "OperationsTechnology"
    app_ci               = "dxo"
    region               = "us-east-1"
    selected_azs         = ["us-east-1a", "us-east-1c", "us-east-1d"]
  }
  
  eks_config = {
    create       = true
    cluster_name = "my-eks-cluster"
    
    eks_managed_node_groups = {
      main = {
        ami_type       = "AL2023_x86_64_STANDARD"
        instance_types = ["m5.xlarge"]
        min_size       = 2
        max_size       = 10
        desired_size   = 2
      }
    }
  }
}
```

---

## Configuration Reference

### Common Configuration

The `common` block contains environment-wide metadata and regional configuration:

| Variable | Description | Required | Example |
|----------|-------------|----------|---------|
| `env` | Environment identifier | Yes | `"dev"`, `"qa"`, `"stg"`, `"prd"` |
| `is_micro_aws_account` | Whether this is a micro AWS account | Yes | `true` or `false` |
| `tech_area` | Technology domain | Yes | `"OperationsTechnology"`, `"data"`, `"apps"` |
| `app_ci` | Application CI identifier (1-3 lowercase letters) | Yes | `"dxo"`, `"abc"` |
| `region` | AWS region for deployment | Yes | `"us-east-1"`, `"us-east-2"` |
| `selected_azs` | List of availability zones (minimum 2) | Yes | `["us-east-1a", "us-east-1c", "us-east-1d"]` |

### EKS Configuration

The `eks_config` block contains cluster-specific settings:

#### Core Settings

| Variable | Description | Default | Example |
|----------|-------------|---------|---------|
| `create` | Whether to provision the EKS cluster | `false` | `true` |
| `cluster_name` | Name of the EKS cluster (max 7 characters) | `""` | `"my-eks"` |
| `cluster_version` | Kubernetes version | `null` (latest) | `"1.33"` |
| `cluster_endpoint_private_access` | Enable private API endpoint | `true` | `true` |
| `cluster_ip_family` | IP family (`ipv4` or `ipv6`) | `"ipv4"` | `"ipv4"` |

#### Security Settings

| Variable | Description | Default |
|----------|-------------|---------|
| `create_kms_key` | Whether to create a KMS key for encryption | `true` |
| `enable_kms_key_rotation` | Enable KMS key rotation | `true` |
| `cluster_encryption_config` | Secret encryption config | `{ resources = ["secrets"] }` |
| `enable_irsa` | Enable IAM Roles for Service Accounts | `true` |
| `enable_cluster_creator_admin_permissions` | Grant creator cluster-admin access | `false` |

#### Logging

| Variable | Description | Default |
|----------|-------------|---------|
| `cluster_enabled_log_types` | Control plane log types | `["audit", "api", "authenticator"]` |
| `create_cloudwatch_log_group` | Create CloudWatch log group | `true` |
| `cloudwatch_log_group_retention_in_days` | Log retention period | `90` |

#### Networking

| Variable | Description | Default |
|----------|-------------|---------|
| `subnet_ids` | Subnets for nodes | `[]` (auto-discovered from VPC) |
| `control_plane_subnet_ids` | Subnets for control plane | `[]` (auto-discovered from VPC) |
| `vpc_id` | VPC ID for cluster | `null` (auto-discovered) |

---

## Examples

### Example 1: Basic EKS Cluster with Managed Node Groups

```hcl
deploy_eks = {
  common = {
    env                  = "dev"
    is_micro_aws_account = true
    tech_area            = "OperationsTechnology"
    app_ci               = "dxo"
    region               = "us-east-1"
    selected_azs         = ["us-east-1a", "us-east-1c", "us-east-1d"]
  }
  
  eks_config = {
    create          = true
    cluster_name    = "mvp-eks"
    cluster_version = "1.33"  # Note: 1.33+ requires AL2023
    
    eks_managed_node_groups = {
      demo = {
        ami_type       = "AL2023_x86_64_STANDARD"  # Required for 1.33+, recommended for all versions
        instance_types = ["m5.xlarge"]
        min_size       = 2
        max_size       = 10
        desired_size   = 2
      }
    }
  }
}
```

### Example 2: EKS Cluster with Bootstrap Add-ons

```hcl
deploy_eks = {
  common = {
    env                  = "dev"
    is_micro_aws_account = true
    tech_area            = "OperationsTechnology"
    app_ci               = "dxo"
    region               = "us-east-1"
    selected_azs         = ["us-east-1a", "us-east-1c", "us-east-1d"]
  }
  
  eks_config = {
    create       = true
    cluster_name = "mvp-eks"
    
    eks_managed_node_groups = {
      demo = {
        ami_type       = "AL2023_x86_64_STANDARD"
        instance_types = ["m5.xlarge"]
        min_size       = 2
        max_size       = 10
        desired_size   = 2
      }
    }
    
    bootstrap_cluster = {
      enable                    = true
      create_ingress_controller = true
      create_external_dns       = true
      create_metrics_server     = true
      create_cluster_autoscaler = true
      create_keda               = true
      create_kyverno            = true
      create_aws_secrets_store  = true
    }
  }
}
```

### Example 3: EKS Cluster with Karpenter

```hcl
deploy_eks = {
  common = {
    env                  = "dev"
    is_micro_aws_account = true
    tech_area            = "OperationsTechnology"
    app_ci               = "dxo"
    region               = "us-east-1"
    selected_azs         = ["us-east-1a", "us-east-1c", "us-east-1d"]
  }
  
  eks_config = {
    create       = true
    cluster_name = "mvp-eks"
    
    # Minimal node group for Karpenter controller
    eks_managed_node_groups = {
      karpenter = {
        ami_type       = "AL2023_x86_64_STANDARD"
        instance_types = ["m5.xlarge"]
        min_size       = 2
        max_size       = 3
        desired_size   = 2
        labels = {
          "karpenter.sh/controller" = "true"
        }
      }
    }
    
    bootstrap_cluster = {
      enable            = true
      create_karpenter  = true
      create_metrics_server = true
    }
  }
}
```

!!! warning "Karpenter vs Cluster Autoscaler"
    Karpenter and Cluster Autoscaler are mutually exclusive. Only enable one at a time.

### Example 4: Production EKS Cluster with Full Observability

```hcl
deploy_eks = {
  common = {
    env                  = "prd"
    is_micro_aws_account = true
    tech_area            = "OperationsTechnology"
    app_ci               = "dxo"
    region               = "us-east-1"
    selected_azs         = ["us-east-1a", "us-east-1c", "us-east-1d"]
  }
  
  eks_config = {
    create          = true
    cluster_name    = "prd-eks"
    cluster_version = "1.33"
    
    # Enhanced logging
    cluster_enabled_log_types = ["audit", "api", "authenticator", "controllerManager", "scheduler"]
    cloudwatch_log_group_retention_in_days = 365
    
    # Security
    enable_cluster_creator_admin_permissions = false
    enable_kms_key_rotation = true
    
    eks_managed_node_groups = {
      main = {
        ami_type       = "AL2023_x86_64_STANDARD"
        instance_types = ["m5.2xlarge"]
        min_size       = 3
        max_size       = 20
        desired_size   = 5
      }
    }
    
    bootstrap_cluster = {
      enable                    = true
      create_ingress_controller = true
      create_external_dns       = true
      external_dns_route53_zone_name = "prd-ma.dxo.aws.ual.com"
      create_metrics_server     = true
      create_cluster_autoscaler = true
      create_keda               = true
      create_kyverno            = true
      create_wiz                = true
      create_otel_collector     = true
      create_dynatrace          = true
      create_harness_ccm        = true
      create_aws_secrets_store  = true
    }
  }
}
```

---

## Bootstrap Add-ons

The module supports optional bootstrap of common platform add-ons via Helm. These are controlled through the `bootstrap_cluster` block.

### Available Add-ons

| Add-on | Variable | Description |
|--------|----------|-------------|
| **AWS Load Balancer Controller** | `create_ingress_controller` | Manages AWS Application Load Balancers for Kubernetes ingress |
| **External DNS** | `create_external_dns` | Automatically manages Route53 DNS records for Kubernetes services |
| **Metrics Server** | `create_metrics_server` | Provides resource metrics for Kubernetes autoscaling |
| **Cluster Autoscaler** | `create_cluster_autoscaler` | Automatically adjusts cluster size based on demand |
| **Karpenter** | `create_karpenter` | Advanced node autoscaler with spot instance support |
| **KEDA** | `create_keda` | Kubernetes Event-driven Autoscaling |
| **Kyverno** | `create_kyverno` | Kubernetes policy engine |
| **Wiz Connector** | `create_wiz` | Security scanning and compliance |
| **Dynatrace Operator** | `create_dynatrace` | Observability and monitoring |
| **OTEL Collector** | `create_otel_collector` | OpenTelemetry metrics collection |
| **Datadog Agent** | `create_datadog` | Monitoring and APM |
| **Harness CCM** | `create_harness_ccm` | Cost management integration |
| **AWS Secrets Store CSI Driver** | `create_aws_secrets_store` | Integrate AWS Secrets Manager with Kubernetes |

### Bootstrap Configuration Example

```hcl
bootstrap_cluster = {
  enable                    = true
  create_ingress_controller = true
  create_external_dns       = true
  external_dns_route53_zone_name = "dev-ma.dxo.aws.ual.com"
  create_metrics_server     = true
  create_cluster_autoscaler = true
  create_keda               = true
  create_kyverno            = true
  create_wiz                = true
  create_otel_collector     = true
  create_dynatrace          = true
  create_harness_ccm        = true
  create_aws_secrets_store  = true
  
  # Optional: Specify Helm chart versions
  helm_chart_version = {
    aws-load-balancer  = "1.11.0"
    external-dns       = "1.16.0"
    cluster-autoscaler = "9.44.0"
    karpenter          = "1.8.1"
  }
}
```

### Required Variables for Bootstrap Add-ons

Some add-ons require additional sensitive variables. These are provided as **root-level variables** (outside the `deploy_eks` block).

!!! info "Secrets Management via Harness"
    **All secrets are automatically injected via Harness** for all deployments (production, staging, development, etc.). You do not need to provide these values manually when using Harness pipelines.

!!! note "Local Testing Only"
    The following variables are **only required when running Terraform locally for testing purposes**. When testing locally, provide these values via:
    - Environment variables (e.g., `export TF_VAR_artifactory_username="..."`)
    - Secure variable files (e.g., `secrets.auto.tfvars` - ensure this file is in `.gitignore`)

#### Artifactory Credentials

Required for private Helm charts when using bootstrap add-ons:

| Variable | Description | Required When |
|----------|-------------|---------------|
| `artifactory_username` | Username for private Docker/Helm registry | Using any bootstrap add-on |
| `artifactory_password` | Password for private Docker/Helm registry | Using any bootstrap add-on |
| `helm_repository` | Helm repository URL | Using any bootstrap add-on (default: `https://artifactorycloud.ual.com/artifactory/v-helm`) |

#### Integration Tokens

The following variables are required only when enabling specific add-ons:

**Wiz Integration** (if `create_wiz = true`):
- `wiz_client_id` - Client ID for Wiz integration
- `wiz_client_token` - Client token for Wiz integration

**Dynatrace Integration** (if `create_dynatrace = true`):
- `dynatrace_api_token` - Dynatrace API token
- `dynatrace_data_ingest_token` - Dynatrace ingest token for metrics/logs/traces
- `dynatrace_url` - Base URL for Dynatrace API (default: `https://nic55601.live.dynatrace.com/api`)

**OTEL Collector** (if `create_otel_collector = true`):
- `otel_api_token` - API token for OTEL collector
- `otel_collector_url` - OTEL collector endpoint URL (default: `https://ualpre.live.dynatrace.com/api/v2/otlp`)

**Datadog Integration** (if `create_datadog = true`):
- `datadog_apikey` - Datadog API key
- `datadog_appkey` - Datadog APP key

**Harness CCM** (if `create_harness_ccm = true`):
- `harness_api_key` - Harness API key for CCM integration

#### Example for Local Testing

```hcl
# Only required for local testing - not needed in Harness deployments
artifactory_username = "your-username"
artifactory_password = "your-password"
helm_repository      = "https://artifactorycloud.ual.com/artifactory/v-helm"

# Only if enabling specific add-ons
wiz_client_id        = "your-client-id"
wiz_client_token      = "your-client-token"
dynatrace_api_token  = "your-api-token"
dynatrace_data_ingest_token = "your-ingest-token"
datadog_apikey       = "your-api-key"
datadog_appkey       = "your-app-key"
harness_api_key      = "your-harness-api-key"
```

!!! warning "Sensitive Variables"
    All integration tokens and credentials are marked as sensitive. When testing locally, provide them via environment variables or secure variable files (e.g., `secrets.auto.tfvars`). **Never commit these values to version control** - ensure sensitive files are in `.gitignore`.

---

## Node Groups

### EKS Managed Node Groups

EKS Managed Node Groups provide a simple way to provision and manage EC2 instances for your cluster.

#### Basic Node Group Configuration

```hcl
eks_managed_node_groups = {
  main = {
    ami_type       = "AL2023_x86_64_STANDARD"
    instance_types = ["m5.xlarge"]
    min_size       = 2
    max_size       = 10
    desired_size   = 2
  }
}
```

#### Node Group Options

| Variable | Description | Default |
|----------|-------------|---------|
| `ami_type` | AMI type for nodes | `"AL2_x86_64"` (see [AMI Type Requirements](#ami-type-requirements) below) |
| `instance_types` | List of EC2 instance types | `["m5.xlarge"]` |
| `min_size` | Minimum number of nodes | `2` |
| `max_size` | Maximum number of nodes | `10` |
| `desired_size` | Desired number of nodes | `2` |
| `node_version` | Kubernetes version for nodes | Cluster version |
| `labels` | Kubernetes labels for nodes | `{}` |
| `taints` | Kubernetes taints for nodes | `[]` |

#### AMI Type Requirements

The module supports two AMI types for EKS nodes:

- **Amazon Linux 2 (AL2)**: `AL2_x86_64` or `AL2_ARM_64`
- **Amazon Linux 2023 (AL2023)**: `AL2023_x86_64_STANDARD` or `AL2023_ARM_64_STANDARD`

!!! warning "Kubernetes 1.33+ Requirement"
    **From Kubernetes version 1.33 onwards, only AL2023 is supported.** If you specify `cluster_version = "1.33"` or higher, you **must** use `ami_type = "AL2023_x86_64_STANDARD"` (or `AL2023_ARM_64_STANDARD` for ARM).

!!! tip "Recommendation"
    **We strongly recommend using AL2023 for all new clusters**, regardless of Kubernetes version. Amazon Linux 2 (AL2) is deprecated and will not receive long-term support. AL2023 provides:
    - Better security posture
    - Improved performance
    - Long-term support and updates
    - Compatibility with future Kubernetes versions

**AMI Type Selection Guide:**

| Kubernetes Version | Supported AMI Types | Recommended |
|-------------------|---------------------|--------------|
| < 1.33 | AL2, AL2023 | AL2023 |
| >= 1.33 | AL2023 only | AL2023 (mandatory) |

**Example Configuration:**

```hcl
# Recommended: Use AL2023 for all clusters
eks_managed_node_groups = {
  main = {
    ami_type       = "AL2023_x86_64_STANDARD"  # Recommended
    instance_types = ["m5.xlarge"]
    min_size       = 2
    max_size       = 10
    desired_size   = 2
  }
}

# Kubernetes 1.33+ - AL2023 is mandatory
eks_config = {
  cluster_version = "1.33"
  eks_managed_node_groups = {
    main = {
      ami_type = "AL2023_x86_64_STANDARD"  # Required for 1.33+
      # ... other settings
    }
  }
}
```

#### Multiple Node Groups

You can define multiple node groups for different workloads:

```hcl
eks_managed_node_groups = {
  general = {
    ami_type       = "AL2023_x86_64_STANDARD"
    instance_types = ["m5.xlarge"]
    min_size       = 2
    max_size       = 10
    desired_size   = 2
  }
  
  compute = {
    ami_type       = "AL2023_x86_64_STANDARD"
    instance_types = ["c5.2xlarge"]
    min_size       = 1
    max_size       = 5
    desired_size   = 1
    labels = {
      workload-type = "compute-intensive"
    }
  }
  
  memory = {
    ami_type       = "AL2023_x86_64_STANDARD"
    instance_types = ["r5.2xlarge"]
    min_size       = 1
    max_size       = 5
    desired_size   = 1
    labels = {
      workload-type = "memory-intensive"
    }
  }
}
```

### Managed Node Group Defaults

When `eks_config.eks_managed_node_groups` is provided, the following defaults are applied unless overridden via `eks_managed_node_group_defaults`:

- **Subnets**: App-tier subnets from the consumed VPC module
- **Permissions boundary**: `AppPolicy_Harness` in the current account (if present)
- **Security groups**: Baseline VPC SG attached to node groups
- **User data**: Bootstrap enabled, with EKS-managed pre-bootstrap version detection
- **EBS root volume**: 75 GiB gp3, 3000 IOPS, 150 MB/s, encrypted, delete on termination
- **SSM**: `AmazonSSMManagedInstanceCore` attached for remote access and Session Manager

Override via `deploy_eks.eks_config.eks_managed_node_group_defaults` or per-group attributes.

### Karpenter

Karpenter provides more advanced node provisioning capabilities compared to Cluster Autoscaler:

- **Fast provisioning**: Nodes provisioned in seconds
- **Spot instance support**: Built-in spot instance handling
- **Multi-instance types**: Automatically selects optimal instance types
- **Cost optimization**: Better bin-packing and instance selection

!!! note "Karpenter vs Cluster Autoscaler"
    - Karpenter and Cluster Autoscaler are mutually exclusive
    - Karpenter requires at least one small node group for the controller
    - Karpenter automatically tags node security groups and subnets for discovery

When `create_karpenter = true`, the module will:

1. Create Karpenter controller IAM role with necessary permissions
2. Create node IAM role for Karpenter-provisioned nodes
3. Set up SQS queue for spot instance interruption handling
4. Install Karpenter Helm chart with proper configuration
5. Create default NodePool and EC2NodeClass resources
6. Automatically tag node security group and private subnets for discovery

**Important**: The module automatically adds the following tags when Karpenter is enabled:
- `karpenter.sh/discovery: <cluster-name>` tag to both the node security group and private subnets for proper discovery
- `kubernetes.io/role/internal-elb: 1` tag to private subnets for internal load balancer functionality

---

## Access Management

### Cluster Access

The module supports multiple methods for granting cluster access:

#### 1. Cluster Creator Admin Access

Automatically grant the Terraform caller cluster-admin access:

```hcl
eks_config = {
  enable_cluster_creator_admin_permissions = true
}
```

!!! note "Access Entry vs ConfigMap"
    Administrator access is implemented using EKS Access Entries and `AmazonEKSClusterAdminPolicy`, not `aws-auth` ConfigMap.

#### 2. Auto-Discovery of Admin Roles

The module automatically discovers IAM roles matching the pattern `^{ENV}_MA-.*{APP_CI}.*`:

- **Pattern**: `^{ENV}_MA-.*{APP_CI}.*`
- **Example**: `DEV_MA-OperationsTechnology_DXO_CloudEng-L0`
- **Default**: Automatically includes `HarnessCDDelegateRole` for Harness CD integration

This regex auto-discovery prevents the need to hardcode environment-specific role names.

#### 3. Additional Admin Roles

Grant access to additional IAM roles:

```hcl
eks_config = {
  additional_admin_role_names = [
    "MyCustomAdminRole"
  ]
}
```

!!! note "HarnessCDDelegateRole"
    The module automatically includes `HarnessCDDelegateRole` for Harness CD integration. If this role doesn't exist in your account, the auto-discovery will skip it gracefully.

### Accessing the Cluster

After deployment, configure your local kubectl using the command from the [Getting Started](#getting-started) section or from the Terraform output (see [Outputs](#outputs) section).

---

## Validations and Constraints

The module enforces input constraints to prevent misconfiguration:

- `common.env` must be one of: `dev`, `qa`, `stg`, `prd`
- `common.region` must be one of: `us-east-1`, `us-east-2`
- `common.app_ci` must be 1–3 lowercase letters (`^[a-z]{1,3}$`)
- `common.selected_azs` must include at least two AZs
- `eks_config.cluster_name` must be 7 characters or fewer
- `eks_config.cluster_ip_family` must be `ipv4` or `ipv6`

---

## VPC and Networking

This module consumes VPC metadata from an external VPC data module referenced in `vpc.tf` and expects the VPC to already exist with appropriate tagging:

- **Source**: `git::https://github.com/United-Airlines-Org/ual.tf-module-aws-vpc_POC?ref=main`
- **Consumed outputs**: VPC ID/CIDR, app/data/eks subnet IDs, route table IDs, and a baseline security group ID
- **Security groups**: Cluster and node security groups are created/managed here unless you provide existing IDs

Security group defaults include attaching the VPC baseline security group to the control plane and node groups.

---

## Permissions Boundary and IAM

This module references a permissions boundary policy named `AppPolicy_Harness` when creating cluster and node IAM roles. Ensure this policy exists in the target account or override by setting your own permissions boundary or disabling the default:

- **Cluster IAM role boundary override**: Set `deploy_eks.eks_config.iam_role_permissions_boundary` to a specific policy ARN, or omit the variable to use the default `AppPolicy_Harness`
- **Node IAM role boundary override**: Set `deploy_eks.eks_config.eks_managed_node_group_defaults.iam_role_permissions_boundary` to a specific policy ARN, or omit to use the default

---

## Default EKS Add-ons

When `eks_config.create = true`, the module configures managed add-ons with safe defaults:

- **kube-proxy** (most recent version)
- **vpc-cni** (most recent version; resolve conflicts on update = OVERWRITE)
- **aws-ebs-csi-driver** (most recent version)
- **coredns** (most recent version) - included automatically only when managed node groups are defined

You can merge/override via `eks_config.cluster_addons` and `eks_config.cluster_addons_timeouts`.

Common keys include: `kube-proxy`, `vpc-cni`, `aws-ebs-csi-driver`, and `coredns` (automatically when node groups present). You may also set `before_compute = true` for add-ons that must precede node provisioning.

---

## Implementation Details

### EBS CSI Driver IRSA

The EBS CSI driver IAM role is created at the **root module level** (in `ebs_csi_irsa.tf`) to avoid circular dependencies:

- **Problem**: EKS cluster addons need the role ARN during creation, but the bootstrap module (which creates IRSA roles) depends on the cluster existing first
- **Solution**: Create the EBS CSI role alongside the cluster, not after it
- **Pattern**: Matches Kong and Solace module approaches for addon-critical IAM roles

### Provider Configuration Pattern

Kubernetes, Helm, and Kubectl providers use a priority-based configuration to handle both creation and destruction scenarios:

1. **Module outputs** (preferred) - Available from Terraform state, avoids cycles
2. **Data sources with depends_on** - For initial cluster creation  
3. **Data sources without depends_on** - For destroy-only scenarios

### Bootstrap Lifecycle Control

The bootstrap module count is controlled by both `eks_config.create` and `bootstrap_cluster.enable`:

| `create` | `enable` | Result | Use Case |
|----------|----------|--------|----------|
| `true` | `true` | Creates/updates cluster + bootstrap | Normal operation |
| `true` | `false` | Creates cluster only | Cluster without bootstrap |
| `false` | `true` | Destroys bootstrap, keeps cluster | Remove bootstrap from existing cluster |
| `false` | `false` | Everything destroyed or not created | Clean state |

!!! warning "Important"
    If cluster is already fully destroyed, set **both** `create = false` AND `enable = false` to avoid data source lookup errors.

### Helm Chart Version Handling

All bootstrap Helm charts use safe accessor patterns with `try()` and fallback defaults to prevent errors when `helm_chart_version` map doesn't include all keys.


---

## Outputs

The module provides the following output:

### `eks_cluster_info`

Contains essential connection details for the created cluster:

- `name`: Cluster name
- `arn`: Cluster ARN
- `endpoint`: Cluster API endpoint
- `region`: AWS region
- `certificate_authority`: Base64 encoded certificate authority data
- `console_url`: AWS Console link to the cluster
- `kubectl_config_command`: Command to configure kubectl

**Example usage**:
```bash
# Get the kubectl config command
terraform output -json eks_cluster_info | jq -r .kubectl_config_command

# Get the cluster endpoint
terraform output -json eks_cluster_info | jq -r .endpoint
```

!!! note "Output Encapsulation"
    Detailed outputs from the internal `modules` EKS implementation are intentionally encapsulated. If you need additional values, read them via data sources or consider extending root outputs.

---

## Troubleshooting

### Common Issues

#### Missing Permissions Boundary

**Symptom**: IAM role creation fails with permissions boundary error

**Solution**: Ensure `AppPolicy_Harness` exists in the target account, or override with a different permissions boundary policy ARN:

```hcl
eks_config = {
  iam_role_permissions_boundary = "arn:aws:iam::ACCOUNT_ID:policy/YourCustomPolicy"
  eks_managed_node_group_defaults = {
    iam_role_permissions_boundary = "arn:aws:iam::ACCOUNT_ID:policy/YourCustomPolicy"
  }
}
```

#### VPC Metadata Missing

**Symptom**: Subnet/Security Group IDs not found

**Solution**: Ensure the VPC module is applied and exposes expected outputs. The EKS module consumes VPC metadata from the VPC data source.

#### Helm Chart Pull Unauthorized

**Symptom**: 401/403 errors when installing bootstrap add-ons

**Solution**: Provide Artifactory credentials:

```hcl
artifactory_username = "your-username"
artifactory_password = "your-password"
```

#### Access Denied to Cluster

**Symptom**: `kubectl` commands return "forbidden"

**Solution**: 
1. Run the kubectl config command from Terraform output
2. Enable `enable_cluster_creator_admin_permissions = true`
3. Add your IAM role via `additional_admin_role_names`

#### Localhost Connection Refused

**Symptom**: `localhost connection refused` errors during apply

**Solution**: This is normal during initial creation. The module uses data sources with proper `depends_on` to handle this automatically. Wait for the cluster to be fully created.

#### Circular Dependency with Add-ons

**Symptom**: Addon IAM roles fail to create

**Solution**: Critical addon roles (like EBS CSI) are created at the root level before the cluster, not in the bootstrap module. This is handled automatically.

### Getting Help

For additional support:

- Review the [module README](https://github.com/United-Airlines-Org/ual.tf-module-aws-eks)
- Check [Terraform Troubleshooting Guide](../troubleshooting.md)
- Contact the Platform Engineering team

---

## Additional Resources

- [Module Source Repository](https://github.com/United-Airlines-Org/ual.tf-module-aws-eks)
- [Terraform Introduction](../introduction-to-terraform.md)
- [Terraform Best Practices](../iac-best-practices.md)
- [Module Inventory](../module-inventory.md)

