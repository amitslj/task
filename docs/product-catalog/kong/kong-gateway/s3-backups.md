# Kong Gateway Control Plane Outage Management

This README provides an overview of the **Control Plane Outage Management** feature in Kong Gateway, which enhances Data Plane resilience during Control Plane outages. This feature allows new Data Plane nodes to be provisioned and configured automatically using a fallback configuration stored in an S3 bucket, ensuring high availability for critical deployments.

For detailed documentation, refer to the [Kong Developer Documentation](https://developer.konghq.com/gateway/cp-outage/).

## Overview

Kong Gateway supports high availability by enabling Data Plane resilience during a Control Plane outage. This is achieved by designating one or more backup nodes with read/write access to an S3 bucket. These backup nodes push valid Kong Gateway configurations to the data store. When a Control Plane outage occurs, new Data Plane nodes can pull the latest configuration from the data store, configure themselves, and start proxying requests. This ensures we can recover from outages or scale our gateway dataplanes regardless of whether the Control Plane is reachable or not.

## How It Works

1. **Normal Operation**: The Control Plane configures Data Plane nodes using a configuration file.
2. **Control Plane Outage**:

   * New Data Plane nodes detect that the Control Plane is unreachable.
   * The nodes fetch the configuration from the designated S3 bucket.
   * The nodes configure themselves, cache the configuration, and begin proxying requests.
   * The nodes continuously attempt to reconnect to the Control Plane.
3. **Storage Access**: The configuration is only fetched from the storage during node creation. Subsequent operations rely on the cached configuration unless the Control Plane is restored.
4. **Backup Node Role**: A designated backup node writes configurations to the storage.

## Configuration

Data Plane resilience is configured automatically when dataplanes are deployed using the Platform Engineering 1-Click pipeline. No additional user configuration is required unless you wish to **disable** backups.

The toggle for this behavior differs slightly between **ECS** and **EKS** gateway deployments.

---

# ECS Deployment Toggle

ECS gateway deployments use the `s3_backup` toggle inside the `gateway` block in the `auto.tfvars` file.

| Parameter   | Description                                                                              |
| ----------- | ---------------------------------------------------------------------------------------- |
| `s3_backup` | Enables configuration export to S3 (default: `true`). Set to `false` to disable backups. |

### Example (ECS)

```hcl
deploy_kong = {
  common  = {
    env                  = "dev"
    is_micro_aws_account = true
    tech_area            = "OperationsTechnology"
    app_ci               = "dxo"
    region               = "us-east-1"
    selected_azs         = ["us-east-1a", "us-east-1c", "us-east-1d"]
    enable_multi_region  = true
    replica_region       = "us-east-2"
    selected_azs_replica = ["us-east-2a", "us-east-2b", "us-east-2c"]
    dt_api_token         = "dt-api-token-nonprod"
  }
  gateway = {
    create  = true 
    name    = "kongwname"
    # Adding this toggle will disable backups
    s3_backup = false
    ecs_lb_config = { 
      enable_deletion_protection = false
      }
    ecs_cluster_fargate_config = {
      cluster_name = "kongwname"
    }
  }
}
```

---

# EKS Deployment Toggle

EKS gateway deployments use the same `s3_backup`  toggle inside the `gateway` block in the `auto.tfvars` file.

| Parameter   | Description                                                                              |
| ----------- | ---------------------------------------------------------------------------------------- |
| `s3_backup` | Enables configuration export to S3 (default: `true`). Set to `false` to disable backups. |

### Example (EKS)

```hcl
deploy_kong_gateway = {
  common = {
    app_ci               = "dxo"
    env                  = "dev"
    region               = "us-east-1"
    is_micro_aws_account = "true"
    domain               = "OperationsTechnology"
    selected_azs         = ["us-east-1a", "us-east-1b", "us-east-1c"]
  }
  gateway = {
    create = true
    # Adding this toggle will disable backups
    s3_backup = false
  }
}
```

---


