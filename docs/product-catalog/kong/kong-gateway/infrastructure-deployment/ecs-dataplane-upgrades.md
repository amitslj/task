# 🔄 ECS Gateway Dataplane Upgrades (Blue/Green)

## Overview

This guide covers how to perform **Blue/Green dataplane upgrades** for Kong Gateway running on **ECS Fargate**. This approach allows you to test new Kong Gateway versions in one region while keeping the stable version running in another, enabling safe, phased rollouts with minimal risk.

---

## What is a Dataplane Upgrade?

A **dataplane upgrade** involves updating the Kong Gateway container image version (e.g., from `v3.10.1` to `v3.11.0`) without changing the underlying ECS infrastructure. This is different from infrastructure upgrades which would involve changes to ECS clusters, task definitions, or capacity providers.

---

## Blue/Green Deployment Strategy

The Blue/Green pattern for dataplane upgrades:

1. **Blue (Stable)**: Primary region runs the current stable Kong Gateway version
2. **Green (New)**: Replica region runs the new Kong Gateway version being tested
3. **Traffic Control**: Use Route53 weighted routing to gradually shift traffic
4. **Validation**: Monitor the new version with limited traffic before full rollout
5. **Rollback**: Instantly revert by adjusting Route53 weights if issues arise

---

## Prerequisites

- Multi-region deployment configured (`enable_multi_region = true`)
- Route53 hosted zone configured

---

## Configuration Examples

### Scenario 1: Default Configuration (Same Version Both Regions)

When you don't specify regional image tags, both regions use the same version:

```hcl
deploy_kong = {
  common = {
    env                  = "dev"
    is_micro_aws_account = true
    tech_area            = "operationstechnology"
    app_ci               = "dxo"
    region               = "us-east-1"
    enable_multi_region  = true
    replica_region       = "us-east-2"
  }
  
  gateway = {
    create = true
    name   = "kong-gw"
  }
}
```

**Result**: Both `us-east-1` and `us-east-2` deploy Kong Gateway `v3.10.1`

> **Note**: By default, Route53 creates weighted routing with 100/100 weight distribution (50% traffic each). You don't need to configure custom traffic weights unless you want a specific distribution.

---

### Scenario 2: Blue/Green with Different Versions Per Region

Test a new version in the replica region while keeping the primary stable:

```hcl
deploy_kong = {
  common = {
    env                  = "dev"
    is_micro_aws_account = true
    tech_area            = "operationstechnology"
    app_ci               = "dxo"
    region               = "us-east-1"
    enable_multi_region  = true
    replica_region       = "us-east-2"
  }
  
  gateway = {
    create = true
    name   = "kong-gw"
    
    # Regional overrides for Blue/Green testing
    kong_gw_image_tag_primary = "v3.10.1"  # Blue (Stable) - us-east-1
    kong_gw_image_tag_replica = "v3.11.0"  # Green (Test) - us-east-2
    
    route53_config = {
      zone_name   = "dev.dxo.aws.ual.com"
      record_name = "gateway"
      
      # Custom weighted routing for traffic control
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
}
```

**Result**: 
- Primary region (`us-east-1`): Kong Gateway `v3.10.1` receives 100% of traffic
- Replica region (`us-east-2`): Kong Gateway `v3.11.0` receives 0% of traffic

---

### Scenario 3: Upgrade Primary Region After Validation

Once the new version in the replica region is validated, upgrade the primary region with zero traffic for safe testing:

```hcl
deploy_kong = {
  common = {
    env                  = "dev"
    is_micro_aws_account = true
    tech_area            = "operationstechnology"
    app_ci               = "dxo"
    region               = "us-east-1"
    enable_multi_region  = true
    replica_region       = "us-east-2"
  }
  
  gateway = {
    create = true
    name   = "kong-gw"
    
    # Both regions now on new version
    kong_gw_image_tag_primary = "v3.11.0"  # Primary upgraded
    kong_gw_image_tag_replica = "v3.11.0"  # Replica already validated
    
    route53_config = {
      zone_name   = "dev.dxo.aws.ual.com"
      record_name = "gateway"
      
      # Send zero traffic to primary while it upgrades
      records = [
        {
          name                    = "gateway"
          type                    = "CNAME"
          ttl                     = 60
          records                 = ["us-east-1.gateway.dev.dxo.aws.ual.com"]
          set_identifier          = "us-east-1-gateway"
          weighted_routing_policy = { weight = 0 }    # No traffic during upgrade
        },
        {
          name                    = "gateway"
          type                    = "CNAME"
          ttl                     = 60
          records                 = ["us-east-2.gateway.dev.dxo.aws.ual.com"]
          set_identifier          = "us-east-2-gateway"
          weighted_routing_policy = { weight = 100 }  # All traffic to validated replica
        }
      ]
    }
  }
}
```

**Result**: 
- Primary region (`us-east-1`): Kong Gateway `v3.11.0` upgrades with 0% traffic
- Replica region (`us-east-2`): Kong Gateway `v3.11.0` handles 100% traffic

---

### Scenario 4: Normalize Traffic Distribution

After both regions are upgraded and validated, return to default equal traffic distribution:

```hcl
deploy_kong = {
  common = {
    env                  = "dev"
    is_micro_aws_account = true
    tech_area            = "operationstechnology"
    app_ci               = "dxo"
    region               = "us-east-1"
    enable_multi_region  = true
    replica_region       = "us-east-2"
  }
  
  gateway = {
    create = true
    name   = "kong-gw"
    
    # Both regions on new version
    kong_gw_image_tag_primary = "v3.11.0"
    kong_gw_image_tag_replica = "v3.11.0"
    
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
}
```

**Result**: Both regions run Kong Gateway `v3.11.0` with equal 50/50 traffic distribution

> **Note**: You can also remove the custom `records` configuration entirely to use the module's default behavior, which automatically creates 100/100 weighted routing

---

## Traffic Management Notes

**Default Behavior**: 
- Module automatically creates weighted Route53 records with 100/100 weight (50% traffic each region)
- Both regions remain active and receive traffic

**Custom Traffic Distribution**:
- To test with minimal traffic (e.g., 10%), provide custom `records` in `route53_config`
- Set replica region weight to `10` and primary to `90` for 10% testing traffic
- After validation, adjust weights or return to default equal distribution

**Zero Traffic Testing**:
- To send zero traffic to replica during upgrade, set weight to `0`
- Monitor the region with health checks and internal testing
- Gradually increase weight (10% → 25% → 50%) as confidence grows

---

## Upgrade Workflow

### Step 1: Deploy New Version to Replica Region
- Use Scenario 2 configuration with `kong_gw_image_tag_replica = "v3.11.0"`
- Set Route53 weight to `0` for replica (zero traffic) or `10` for minimal testing
- Monitor ECS task health and CloudWatch logs

### Step 2: Validate in Replica Region
- Run health checks and internal tests
- Monitor metrics: latency, error rates, resource utilization
- Duration: 1-3 days depending on confidence level

### Step 3: Gradually Increase Traffic (Optional)
- Adjust Route53 weights: 0 → 10% → 25% → 50%
- Monitor each increment for 1-2 days
- Compare performance between regions

### Step 4: Upgrade Primary Region
- Use Scenario 3 configuration with both regions on `v3.11.0`
- Primary region receives update with rolling ECS task replacement
- Monitor primary region upgrade completion

### Step 5: Normalize Configuration
- Remove regional overrides if desired
- Use default `image_versions.kong_gateway_version = "v3.11.0"`
- Both regions now on same version with equal traffic

---

## Rollback Strategy

### Instant Rollback (Route53)

If issues are detected, immediately shift traffic back:

```hcl
# Emergency: Send all traffic to stable version
records = [
  {
    name                    = "gateway"
    type                    = "CNAME"
    ttl                     = 60
    records                 = ["us-east-1.gateway.dev.dxo.aws.ual.com"]
    set_identifier          = "us-east-1-gateway"
    weighted_routing_policy = { weight = 100 }  # All traffic to stable
  },
  {
    name                    = "gateway"
    type                    = "CNAME"
    ttl                     = 60
    records                 = ["us-east-2.gateway.dev.dxo.aws.ual.com"]
    set_identifier          = "us-east-2-gateway"
    weighted_routing_policy = { weight = 0 }    # No traffic to new version
  }
]
```

**Impact**: Traffic shifts within 60 seconds (Route53 TTL)

### Full Rollback (Revert Image)

To completely remove the new version:

```hcl
# Remove regional overrides
kong_gw_image_tag_replica = "v3.10.1"  # Revert to stable

# Or remove the override entirely to use default
```