# 🔄 EKS Cluster Upgrades (Blue/Green)

## Overview

This guide covers how to perform **Blue/Green cluster upgrades** for Kong Gateway running on **Amazon EKS**. This approach allows you to upgrade the Kubernetes control plane and worker nodes in one region while keeping the stable cluster version running in another, enabling safe, phased upgrades with minimal risk.

---

## What is a Cluster Upgrade?

An **EKS cluster upgrade** involves updating the Kubernetes control plane version and the associated worker node AMIs. This is different from:
- **Dataplane Upgrades**: Updating only Kong Gateway pod images (covered in [EKS Dataplane Upgrades](eks-dataplane-upgrades.md))
- **Node Group Scaling**: Adding/removing nodes without version changes

---

## Blue/Green Deployment Strategy

The Blue/Green pattern for cluster upgrades:

1. **Blue (Stable)**: Primary region runs the current stable Kubernetes version
2. **Green (New)**: Replica region upgrades to the new Kubernetes version
3. **Traffic Control**: Use Route53 weighted routing to gradually shift traffic
4. **Validation**: Test the new cluster version with limited traffic
5. **Rollback**: Instantly revert by adjusting Route53 weights if issues arise
6. **Complete**: Upgrade primary region once replica is validated

---

## Prerequisites

- Multi-region EKS deployment configured (`enable_multi_region = true`)
- Route53 hosted zone configured

---

## Kubernetes Version Skew Policy

AWS EKS follows Kubernetes version skew policies:

- **Control Plane to Worker Nodes**: Nodes can be up to 2 minor versions behind
  - Example: Control plane on `1.33` can have nodes on `1.33`, `1.32`, or `1.31`
- **Node Version Matching**: Nodes will automatically use cluster version if not explicitly set
- **Upgrade Path**: Must upgrade sequentially (e.g., `1.31` → `1.32` → `1.33`, cannot skip versions)

---

## Configuration Examples

### Scenario 1: Default Configuration (Same Cluster Version)

Both regions running the same Kubernetes version:

```hcl
deploy_kong_gateway = {
  common = {
    app_ci               = "dxo"
    env                  = "dev"
    region               = "us-east-1"
    is_micro_aws_account = "true"
    domain               = "operationstechnology"
  }
  
  gateway = {
    create = true
  }
  
  eks_config = {
    create          = true
    cluster_version = "1.32"
    cluster_name    = "kong"
    
    eks_managed_node_groups = {
      demo = {
        node_version   = "1.32"
        instance_types = ["m5.xlarge"]
        min_size       = 2
        max_size       = 10
        desired_size   = 2
      }
    }
    
    bootstrap_cluster = {
      enable                    = true
      create_ingress_controller = true
      create_cluster_autoscaler = true
      create_metrics_server     = true
      create_external_dns       = true
      create_wiz                = false
      create_otel_collector     = true
      create_dynatrace          = true
    }
  }
}
```

**Result**: EKS cluster running on Kubernetes `1.32`

> **Note**: For cluster upgrades, you need multi-region deployment. Add `enable_multi_region = true` and `replica_region = "us-east-2"` to the `common` block.

---

### Scenario 2: Blue/Green Cluster Upgrade (Upgrade Replica Region)

Upgrade the replica region to test the new Kubernetes version with zero traffic:

```hcl
deploy_kong_gateway = {
  common = {
    app_ci               = "dxo"
    env                  = "dev"
    region               = "us-east-1"
    is_micro_aws_account = "true"
    domain               = "operationstechnology"
    enable_multi_region  = true
    replica_region       = "us-east-2"
  }
  
  gateway = {
    create = true
    
    route53_config = {
      zone_name   = "dev.dxo.aws.ual.com"
      record_name = "gateway"
      
      # Send all traffic to primary while replica upgrades
      records = [
        {
          name                    = "gateway"
          type                    = "CNAME"
          ttl                     = 60
          records                 = ["us-east-1.gateway.dev.dxo.aws.ual.com"]
          set_identifier          = "us-east-1-gateway"
          weighted_routing_policy = { weight = 100 }  # 100% traffic on stable
        },
        {
          name                    = "gateway"
          type                    = "CNAME"
          ttl                     = 60
          records                 = ["us-east-2.gateway.dev.dxo.aws.ual.com"]
          set_identifier          = "us-east-2-gateway"
          weighted_routing_policy = { weight = 0 }  # 0% traffic for testing
        }
      ]
    }
  }
  
  eks_config = {
    create       = true
    cluster_name = "kong"
    
    # Regional cluster version overrides
    cluster_version_primary = "1.32"  # Blue (Stable) - us-east-1
    cluster_version_replica = "1.33"  # Green (Test) - us-east-2
    
    # Regional AMI types (AL2023 recommended for 1.33+)
    ami_type_primary = "AL2023_x86_64_STANDARD"
    ami_type_replica = "AL2023_x86_64_STANDARD"
    
    eks_managed_node_groups = {
      demo = {
        # node_version defaults to cluster version if not specified
        instance_types = ["m5.xlarge"]
        min_size       = 2
        max_size       = 10
        desired_size   = 2
      }
    }
    
    bootstrap_cluster = {
      enable                    = true
      create_ingress_controller = true
      create_cluster_autoscaler = true
      create_metrics_server     = true
      create_external_dns       = true
      create_wiz                = false
      create_otel_collector     = true
      create_dynatrace          = true
    }
  }
}
```

**Result**:
- Primary region (`us-east-1`): EKS `1.32` receives 100% of traffic
- Replica region (`us-east-2`): EKS `1.33` receives 0% of traffic (for validation)
- Node groups automatically use their respective cluster versions

---

### Scenario 3: Upgrade Primary Region After Validation

Once the new cluster version in the replica region is validated, upgrade the primary region with zero traffic:

```hcl
deploy_kong_gateway = {
  common = {
    app_ci               = "dxo"
    env                  = "dev"
    region               = "us-east-1"
    is_micro_aws_account = "true"
    domain               = "operationstechnology"
    enable_multi_region  = true
    replica_region       = "us-east-2"
  }
  
  gateway = {
    create = true
    
    route53_config = {
      zone_name   = "dev.dxo.aws.ual.com"
      record_name = "gateway"
      
      # Send all traffic to validated replica while primary upgrades
      records = [
        {
          name                    = "gateway"
          type                    = "CNAME"
          ttl                     = 60
          records                 = ["us-east-1.gateway.dev.dxo.aws.ual.com"]
          set_identifier          = "us-east-1-gateway"
          weighted_routing_policy = { weight = 0 }  # No traffic during upgrade
        },
        {
          name                    = "gateway"
          type                    = "CNAME"
          ttl                     = 60
          records                 = ["us-east-2.gateway.dev.dxo.aws.ual.com"]
          set_identifier          = "us-east-2-gateway"
          weighted_routing_policy = { weight = 100 }  # All traffic to validated cluster
        }
      ]
    }
  }
  
  eks_config = {
    create       = true
    cluster_name = "kong"
    
    # Both regions now on new version
    cluster_version_primary = "1.33"  # Primary upgraded
    cluster_version_replica = "1.33"  # Replica already validated
    
    ami_type_primary = "AL2023_x86_64_STANDARD"
    ami_type_replica = "AL2023_x86_64_STANDARD"
    
    eks_managed_node_groups = {
      demo = {
        instance_types = ["m5.xlarge"]
        min_size       = 2
        max_size       = 10
        desired_size   = 2
      }
    }
    
    bootstrap_cluster = {
      enable                    = true
      create_ingress_controller = true
      create_cluster_autoscaler = true
      create_metrics_server     = true
      create_external_dns       = true
      create_wiz                = false
      create_otel_collector     = true
      create_dynatrace          = true
    }
  }
}
```

**Result**: 
- Primary region (`us-east-1`): EKS `1.33` upgrades with 0% traffic
- Replica region (`us-east-2`): EKS `1.33` handles 100% traffic

---

### Scenario 4: Normalize Traffic Distribution

After both regions are upgraded and validated, return to equal traffic distribution:

```hcl
deploy_kong_gateway = {
  common = {
    app_ci               = "dxo"
    env                  = "dev"
    region               = "us-east-1"
    is_micro_aws_account = "true"
    domain               = "operationstechnology"
    enable_multi_region  = true
    replica_region       = "us-east-2"
  }
  
  gateway = {
    create = true
    
    route53_config = {
      zone_name   = "dev.dxo.aws.ual.com"
      record_name = "gateway"
      
      # Restore default 50/50 traffic distribution
      records = [
        {
          name                    = "gateway"
          type                    = "CNAME"
          ttl                     = 60
          records                 = ["us-east-1.gateway.dev.dxo.aws.ual.com"]
          set_identifier          = "us-east-1-gateway"
          weighted_routing_policy = { weight = 100 }
        },
        {
          name                    = "gateway"
          type                    = "CNAME"
          ttl                     = 60
          records                 = ["us-east-2.gateway.dev.dxo.aws.ual.com"]
          set_identifier          = "us-east-2-gateway"
          weighted_routing_policy = { weight = 100 }
        }
      ]
    }
  }
  
  eks_config = {
    create       = true
    cluster_name = "kong"
    
    # Both regions on new version
    cluster_version_primary = "1.33"
    cluster_version_replica = "1.33"
    
    ami_type_primary = "AL2023_x86_64_STANDARD"
    ami_type_replica = "AL2023_x86_64_STANDARD"
    
    eks_managed_node_groups = {
      demo = {
        instance_types = ["m5.xlarge"]
        min_size       = 2
        max_size       = 10
        desired_size   = 2
      }
    }
    
    bootstrap_cluster = {
      enable                    = true
      create_ingress_controller = true
      create_cluster_autoscaler = true
      create_metrics_server     = true
      create_external_dns       = true
      create_wiz                = false
      create_otel_collector     = true
      create_dynatrace          = true
    }
  }
}
```

**Result**: Both regions run EKS `1.33` with equal 50/50 traffic distribution

> **Note**: You can also remove the custom `records` configuration entirely to use the module's default behavior, which automatically creates 100/100 weighted routing.

---

## Traffic Management Notes

**Default Behavior**: 
- Module automatically creates weighted Route53 records with 100/100 weight (50% traffic each region)
- Both regions remain active and receive traffic

**Custom Traffic Distribution**:
- Use custom `records` in `route53_config` to control traffic weights
- Set region weight to `0` for zero-traffic upgrades
- Gradually increase weight after validation

**Zero Traffic Testing**:
- Upgrade replica with weight `0` to validate without production traffic
- Use internal testing and health checks to verify
- Once validated, upgrade primary with weight `0` while replica handles all traffic

---

## Rollback Strategy

### Instant Traffic Rollback (Route53)

If issues detected during testing:

```hcl
# Send all traffic back to stable cluster
records = [
  {
    set_identifier          = "us-east-1-eksgateway"
    weighted_routing_policy = { weight = 100 }  # All traffic to stable
  },
  {
    set_identifier          = "us-east-2-eksgateway"
    weighted_routing_policy = { weight = 0 }    # No traffic to upgraded cluster
  }
]
```

**Impact**: Traffic shifts within 60 seconds

### Cluster Version Rollback

**⚠️ Important**: You **cannot downgrade** an EKS cluster version. Once upgraded, the cluster stays at that version.

**Options if upgrade fails:**
1. **Route traffic away** from upgraded cluster
2. **Fix forward**: Update workloads to work with new version
3. **Rebuild cluster**: Destroy and recreate at old version (last resort)

**Prevention**: Always test upgrades thoroughly in lower environments first!
