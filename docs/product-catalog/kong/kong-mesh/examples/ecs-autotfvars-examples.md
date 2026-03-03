# ECS Auto.tfvars Infra Examples

This page provides comprehensive examples of `kong.auto.tfvars` and `pipeline_input.json` configurations for different Kong Mesh deployment scenarios on ECS.

---

## 1. Deploying Only Mesh Components (Single Zone with Single Region)

This is the simplest deployment configuration for Kong Mesh on ECS in a single region and single zone.

??? example "kong.auto.tfvars"
    
    ```hcl
    deploy_kong = {
      common = {
        env                  = "dev"
        is_micro_aws_account = true
        tech_area            = "operationstechnology"
        app_ci               = "dxo"
        region               = "us-east-1"
        enable_multi_region  = false
      }
      mesh = {
        create                   = true
        name                     = "mesh29"
        enable_delegated_gateway = false
        kuma_store_config = {
          type                          = "postgres"
          password_from_aws_sec_manager = "ual-operationstechnology-dxo-dev-mesh-postgres-creds"
        }
      }
    }
    ```

??? example "pipeline_input.json"
    
    ```json
    {
      "environments": {
        "dev": {
          "domain": "operationstechnology",
          "appci": "dxo",
          "account_id": "302263044255",
          "region": "us-east-1",
          "environment": "dev",
          "multi_region": false,
          "microaccount_suffix": true,
          "email_distribution": "nick.dinel@united.com",
          "create_kong_mesh_controlplane": true,
          "create_kong_mesh_policy": true,
          "deploy_kong_mesh_to_ecs": true,
          "kong_mesh_dp_cert_dn": "\\\\VED\\\\Policy\\\\CertificateAuthority\\\\UnitedAirlines\\\\United-Corp1_2Years\\\\Ace-Platform-Engineering\\\\Automated-NonProd\\\\Certs\\\\KongGateway\\\\konnect.dev.dxo.aws.ual.com",
          "kong_mesh_policy_folder": "dev/mesh_policy",
          "enable_mesh_transparent_proxy": true,
          "terraform_tfvars": "iac_tf/kong/ecs/stable-0/dev/kong.auto.tfvars",
          "terraform_version": "1.12.0"
        }
      }
    }
    ```

---

## 2. Deploying Mesh Components with Enabling Delegated Gateway

This configuration enables the delegated gateway feature for Kong Mesh, which allows external traffic to access mesh services.

??? example "kong.auto.tfvars"
    
    ```hcl
    deploy_kong = {
      common = {
        env                  = "dev"
        is_micro_aws_account = true
        tech_area            = "operationstechnology"
        app_ci               = "dxo"
        region               = "us-east-1"
        enable_multi_region  = false
      }
      mesh = {
        create                   = true
        name                     = "mesh29"
        enable_delegated_gateway = true
        kuma_store_config = {
          type                          = "postgres"
          password_from_aws_sec_manager = "ual-operationstechnology-dxo-dev-mesh-postgres-creds"
        }
      }
      gateway = {
        create           = true
        name             = "kongw29"
        push_cert_to_acm = false
      }
    }
    ```

??? example "pipeline_input.json"
    
    ```json
    {
      "environments": {
        "dev": {
          "domain": "operationstechnology",
          "appci": "dxo",
          "account_id": "302263044255",
          "region": "us-east-1",
          "environment": "dev",
          "multi_region": false,
          "microaccount_suffix": true,
          "email_distribution": "nick.dinel@united.com",
          "create_kong_mesh_controlplane": true,
          "create_kong_mesh_policy": true,
          "deploy_kong_mesh_to_ecs": true,
          "kong_mesh_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\Ace-Platform-Engineering\\Automated-NonProd\\Certs\\KongGateway\\konnect.dev.dxo.aws.ual.com",
          "kong_mesh_policy_folder": "dev/mesh_policy",
          "enable_mesh_transparent_proxy": true,
          "create_kong_gateway_controlplane": true,
          "deploy_kong_gateway_to_ecs": true,
          "kong_gw_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\Ace-Platform-Engineering\\Automated-NonProd\\Certs\\KongGateway\\konnect.dev.dxo.aws.ual.com",
          "terraform_tfvars": "iac_tf/kong/ecs/stable-0/dev/kong.auto.tfvars",
          "terraform_version": "1.12.0"
        }
      }
    }
    ```

---

## 3. Deploying Mesh Components (Multi-Zone in Single Region)

This configuration sets up multiple mesh zones within a single AWS region for better isolation and scalability.

??? example "kong.auto.tfvars"
    
    ```hcl
    deploy_kong = {
      common = {
        env                  = "dev"
        is_micro_aws_account = true
        tech_area            = "operationstechnology"
        app_ci               = "dxo"
        region               = "us-east-1"
        enable_multi_region  = false
      }
      mesh = {
        create                   = true
        name                     = "mesh29"
        enable_delegated_gateway = true
        enable_multizone_support = true
        kuma_store_config = {
          type                          = "postgres"
          password_from_aws_sec_manager = "ual-operationstechnology-dxo-dev-mesh-postgres-creds"
        }
      }
      gateway = {
        create           = true
        name             = "kongw29"
        push_cert_to_acm = false
      }
    }
    ```

??? example "pipeline_input.json"
    
    ```json
    {
      "environments": {
        "dev": {
          "domain": "operationstechnology",
          "appci": "dxo",
          "account_id": "302263044255",
          "region": "us-east-1",
          "environment": "dev",
          "multi_region": false,
          "microaccount_suffix": true,
          "email_distribution": "nick.dinel@united.com",
          "create_kong_mesh_controlplane": true,
          "create_kong_mesh_policy": true,
          "deploy_kong_mesh_to_ecs": true,
          "kong_mesh_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\Ace-Platform-Engineering\\Automated-NonProd\\Certs\\KongGateway\\konnect.dev.dxo.aws.ual.com",
          "kong_mesh_policy_folder": "dev/mesh_policy",
          "create_kong_gateway_controlplane": true,
          "deploy_kong_gateway_to_ecs": true,
          "kong_gw_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\Ace-Platform-Engineering\\Automated-NonProd\\Certs\\KongGateway\\konnect.dev.dxo.aws.ual.com",
          "terraform_tfvars": "iac_tf/kong/ecs/dxo-kong/dev/kong.auto.tfvars",
          "terraform_version": "1.12.0"
        }
      }
    }
    ```

---
## 4. Deploying Mesh Components (Multi-Zone in Multiple Regions)

This configuration deploys Kong Mesh across multiple AWS regions for high availability and disaster recovery.

??? example "kong.auto.tfvars"
    
    ```hcl
    deploy_kong = {
      common  = {
        env                  = "dev"
        is_micro_aws_account = true
        tech_area            = "OperationsTechnology"
        app_ci               = "dxo"
        region               = "us-east-1"
        selected_azs         = ["us-east-1a", "us-east-1c", "us-east-1d"]
        ## Replica region configuration
        ## Enable this if you want to deploy Kong Gateway in a replica region for disaster recovery
        enable_multi_region  = true
        replica_region       = "us-east-2"
        selected_azs_replica = ["us-east-2a", "us-east-2b", "us-east-2c"]
        dt_api_token         = "dt-api-token-nonprod"
      }
      mesh    = {
        create  = true
        enable_delegated_gateway = true
        enable_mesh_transparent_proxy = true
        enable_multizone_support  = true
        debug = true
        name    = "mesh01"
        image_versions = {
          kuma_dp_version             = "2.13.0"
          kuma_cp_version             = "2.13.0"
        }
      }
      gateway = {
        create  = true
        name    = "kongw01"
      }
    }
    ```

??? example "pipeline_input.json"
    
    ```json
    {
      "environments": {
        "dev": {
          "domain": "operationstechnology",
          "appci": "dxo",
          "account_id": "302263044255",
          "region": "us-east-1",
          "environment": "dev",
          "multi_region": true,
          "replica_region": "us-east-2",
          "microaccount_suffix": true,
          "email_distribution": "nick.dinel@united.com",
          "create_kong_mesh_controlplane": true,
          "create_kong_mesh_policy": true,
          "deploy_kong_mesh_to_ecs": true,
          "kong_mesh_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\Ace-Platform-Engineering\\Automated-NonProd\\Certs\\KongGateway\\konnect.dev.dxo.aws.ual.com",
          "kong_mesh_policy_folder": "dev/mesh_policy",
          "enable_mesh_transparent_proxy": true,
          "create_kong_gateway_controlplane": true,
          "deploy_kong_gateway_to_ecs": true,
          "kong_gw_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\Ace-Platform-Engineering\\Automated-NonProd\\Certs\\KongGateway\\konnect.dev.dxo.aws.ual.com",
          "terraform_tfvars": "iac_tf/kong/ecs/stable-0/dev/kong.auto.tfvars",
          "terraform_version": "1.12.0"
        }
      }
    }
    ```

---

## 5. Deploying Mesh Components with Transparent Proxy Enabled

This configuration enables transparent proxy mode, which automatically intercepts and routes traffic through the mesh without requiring application changes.

!!! note "More Details"
    For full setup instructions, pre-requisites, and multi-zone configuration, see [Transparent Proxy Support on ECS](../transparent-proxy-multi-zone-ecs.md).

### Single Zone

??? example "kong.auto.tfvars"

    ```hcl
    deploy_kong = {
      common  = {
        env                  = "dev"
        is_micro_aws_account = true
        tech_area            = "OperationsTechnology"
        app_ci               = "eii"
        region               = "us-east-1"
        selected_azs         = ["us-east-1a", "us-east-1c", "us-east-1d"]
      }
      mesh    = {
        create  = true
        name    = "kong-mesh"
        enable_delegated_gateway = true
        enable_mesh_transparent_proxy = true  # ← Add this line
        kuma_store_config = {
          type = "postgres"
          password_from_aws_sec_manager = "eii-dev-mesh-postgres-creds"
        }
      }
      gateway = {
        create  = true
        name    = "kong-gw"
        acm_domain_override = "kong-gateway.dev.eii.aws.ual.com"
      }
    }
    ```

??? example "pipeline_input.json"

    ```json
    {
      "environments": {
        "dev": {
          "domain": "operationstechnology",
          "appci": "dxo",
          "account_id": "302263044255",
          "region": "us-east-1",
          "environment": "dev",
          "multi_region": false,
          "email_distribution": "your-team@united.com",
          "create_kong_mesh_controlplane": true,
          "create_kong_mesh_policy": true,
          "deploy_kong_mesh_to_ecs": true,
          "enable_mesh_transparent_proxy": true,
          "kong_mesh_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\Ace-Platform-Engineering\\Automated-NonProd\\Certs\\KongGateway\\konnect.dev.dxo.aws.ual.com",
          "kong_mesh_policy_folder": "dev/mesh_policy",
          "create_kong_gateway_controlplane": true,
          "deploy_kong_gateway_to_ecs": true,
          "kong_gw_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\Ace-Platform-Engineering\\Automated-NonProd\\Certs\\KongGateway\\konnect.dev.dxo.aws.ual.com",
          "terraform_tfvars": "iac_tf/kong/ecs/dxo-kong/dev/kong.auto.tfvars",
          "terraform_version": "1.12.0"
        }
      }
    }
    ```

---

### Multi-Zone

??? example "kong.auto.tfvars"

    ```hcl
    deploy_kong = {
      common  = {
        env                  = "dev"
        is_micro_aws_account = true
        tech_area            = "OperationsTechnology"
        app_ci               = "dxo"
        region               = "us-east-1"
        enable_multi_region  = true
        selected_azs         = ["us-east-1a", "us-east-1c", "us-east-1d"]
      }
      mesh    = {
        create  = true
        enable_delegated_gateway      = true
        enable_mesh_transparent_proxy = true  # ← Add this line
        enable_multizone_support      = true  # ← Enable multi-zone
        name    = "mesh01"                    # ← Unique zone name
        route53_config  = { zone_name = "dev-ma.dxo.aws.ual.com" }

        kuma_store_config = {
          type = "postgres"

          # RDS secret containing all RDS instance details (host, port, username, password, etc.)
          password_from_aws_sec_manager = "ual-operationstechnology-dxo-dev-mesh-postgres-creds"

          # Unique database name - each mesh zone requires a unique database
          # Option 1: Same RDS instance - use unique db_name (e.g., mesh01_db, mesh02_db)
          # Option 2: Different RDS instances - create separate secrets and reference them
          db_name = "mesh01_db"
        }

        # Cluster name should match the 'name' field above (defaults to "kong-mesh" if not specified)
        ecs_cluster_fargate_config = { cluster_name = "mesh01" }

        # Load balancer name - maximum 3 characters due to AWS character limitations
        ecs_lb_config = { load_balancer_name = "m01" }
      }
      gateway = {
        create  = true
        name    = "kong-gw"
      }
    }
    ```

??? example "pipeline_input.json"

    ```json
    {
      "environments": {
        "dev": {
          "domain": "operationstechnology",
          "appci": "dxo",
          "account_id": "302263044255",
          "region": "us-east-1",
          "environment": "dev",
          "multi_region": true,
          "email_distribution": "your-team@united.com",
          "create_kong_mesh_controlplane": true,
          "create_kong_mesh_policy": true,
          "deploy_kong_mesh_to_ecs": true,
          "enable_mesh_transparent_proxy": true,
          "kong_mesh_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\Ace-Platform-Engineering\\Automated-NonProd\\Certs\\KongGateway\\konnect.dev.dxo.aws.ual.com",
          "kong_mesh_policy_folder": "dev/mesh_policy",
          "create_kong_gateway_controlplane": true,
          "deploy_kong_gateway_to_ecs": true,
          "kong_gw_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\Ace-Platform-Engineering\\Automated-NonProd\\Certs\\KongGateway\\konnect.dev.dxo.aws.ual.com",
          "terraform_tfvars": "iac_tf/kong/ecs/dxo-kong/dev/kong.auto.tfvars",
          "terraform_version": "1.12.0"
        }
      }
    }
    ```

---

## 6. Deploying Mesh Components in Pre-Existing ECS Clusters

This configuration deploys Kong Mesh data plane services to your existing ECS clusters without creating new infrastructure.

??? example "kong.auto.tfvars Configuration"

    ```hcl
    deploy_kong = {
      common = {
        env                  = "dev"
        is_micro_aws_account = true
        domain               = "operationstechnology"
        app_ci               = "dxo"
        region               = "us-east-1"
        ## Replica region configuration
        ## Enable this if you want to deploy Kong Gateway in a replica region for disaster recovery
        enable_multi_region  = false
        replica_region       = "us-east-2"
        ## Dynatrace API token
        dt_api_token         = "dt-api-token-nonprod"
      }
      mesh = {
        create                       = true
        enable_delegated_gateway     = true
        use_existing_clusters        = true
        existing_cluster_arns = [
          "arn:aws:ecs:us-east-1:302263044255:cluster/ual-dxo-shared-use1-dev-s1",
          "arn:aws:ecs:us-east-1:302263044255:cluster/ual-dxo-shared-use1-dev-s2"
        ]
        enable_mesh_transparent_proxy = true
        enable_multizone_support      = true
        debug                         = true
        name                          = "m09"
        log_type                      = "dynatrace"
        transparent_proxy_zone_name_override = "dev-ma.dxo.aws.ual.com"
        kuma_store_config = {
          type                          = "postgres"
          password_from_aws_sec_manager = "ual-operationstechnology-dxo-dev-mesh-postgres-creds"
          zone_db_names = {
            ual-dxo-shared-use1-dev-s1 = "dxo_dev_use1_kong_mesh"
            ual-dxo-shared-use1-dev-s2 = "dxo_mesh_db_s2"
          }
        }
        ecs_cluster_fargate_config = { cluster_name = "m09" }
        ecs_lb_config = {
          load_balancer_name         = "m09"
          enable_deletion_protection = false
        }
        kong_mesh_zone_cp_config = {
          create = true
        }
      }
    }
    ```

??? example "pipeline_input.json Configuration"

    ```json
    {
      "environments": {
        "dev": {
          "domain": "operationstechnology",
          "appci": "dxo",
          "account_id": "302263044255",
          "region": "us-east-1",
          "environment": "dev",
          "multi_region": false,
          "microaccount_suffix": true,
          "email_distribution": "nick.dinel@united.com",
          "create_kong_mesh_controlplane": true,
          "create_kong_mesh_policy": true,
          "deploy_kong_mesh_to_ecs": true,
          "kong_mesh_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\Ace-Platform-Engineering\\Automated-NonProd\\Certs\\KongGateway\\konnect.dev.dxo.aws.ual.com",
          "kong_mesh_policy_folder": "dev/mesh_policy",
          "enable_mesh_transparent_proxy": true,
          "create_kong_gateway_controlplane": true,
          "deploy_kong_gateway_to_ecs": true,
          "kong_gw_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\Ace-Platform-Engineering\\Automated-NonProd\\Certs\\KongGateway\\konnect.dev.dxo.aws.ual.com",
          "terraform_tfvars": "iac_tf/kong/ecs/stable-0/dev/kong.auto.tfvars",
          "terraform_version": "1.12.0"
        }
      }
    }
    ```

---

## Configuration Parameters Reference

### Terraform Configuration (`kong.auto.tfvars`)

**Common Block Parameters:**

- `app_ci` - Application CI identifier
- `env` - Environment name (dev, qa, prod)
- `region` - Primary AWS region
- `replica_region` - Secondary AWS region (required if multi_region is true)
- `is_micro_aws_account` - Boolean flag for micro account
- `domain` - Domain/technology area
- `enable_multi_region` - Enable multi-region deployment
- `selected_azs` - List of availability zones for primary region
- `selected_azs_replica` - List of availability zones for replica region
- `dt_api_token` - Dynatrace API token secret name

**Mesh Block Parameters:**

- `create` - Boolean to create mesh infrastructure
- `name` - Mesh name identifier
- `enable_delegated_gateway` - Enable delegated gateway mode
- `enable_mesh_transparent_proxy` - Enable transparent proxy
- `enable_multizone_support` - Enable multi-zone mesh
- `debug` - Enable debug mode
- `deploy_to_existing_cluster` - Deploy to existing ECS cluster
- `image_versions` - Container image versions (kuma_dp_version, kuma_cp_version)
- `kuma_store_config` - Database configuration for mesh control plane

**Gateway Block Parameters:**

- `create` - Boolean to create gateway infrastructure
- `name` - Gateway name identifier
- `push_cert_to_acm` - Push certificates to AWS Certificate Manager

### Pipeline Configuration (`pipeline_input.json`)

| Field                        | Required | Type    | Description                                     | Example Value                                |
|-----------------------------|----------|---------|-------------------------------------------------|----------------------------------------------|
| `domain`                    | ✅       | String  | Domain the service belongs to                   | `operationstechnology`                       |
| `appci`                     | ✅       | String  | AppCI Identifier                                | `dxo`                                        |
| `account_id`                | ✅       | String  | AWS Account ID                                  | `302263044255`                               |
| `region`                    | ✅       | String  | AWS Region                                      | `us-east-1`                                  |
| `environment`              | ✅       | String  | Deployment Environment                          | `dev`                                        |
| `multi_region`             | ⛔       | Boolean | Multi-region setup (STG/PRD only)               | `false`                                      |
| `email_distribution`       | ✅       | String  | Email DL for pipeline alerts                    | `YourTeamEmail@united.com`                   |
| `create_kong_mesh_controlplane` | ⛔ | Boolean | Create Kong Mesh Control Plane?                | `true`                                       |
| `create_kong_mesh_policy`  | ⛔       | Boolean | Create Kong Mesh policies?                      | `true`                                       |
| `deploy_kong_mesh_to_ecs`  | ⛔       | Boolean | Deploy Kong Mesh Dataplane to ECS?              | `true`                                       |
| `kong_mesh_dp_cert_dn`     | ⛔       | String  | Cert DN path for konnect Cert                   | `\VED\Policy\...\konnect.dev...`         |
| `kong_mesh_policy_folder`  | ⛔       | String  | Folder for Kong Mesh policies                   | `dev/mesh_policy`                            |
| `terraform_tfvars`         | ✅       | String  | Path to Terraform .auto.tfvars file             | `iac_tf/kong/ecs/dxo-kong/dev/kong.auto.tfvars` |

---

# Onboarding an Application to Kong Mesh

Once the Kong Mesh infrastructure setup is complete, you can proceed with onboarding your application to the mesh by following the steps below.

1. **Build Your Application Using CI Pipelines**  
   Start by packaging your application using the team's standard CI pipeline (e.g., Harness CI).  
   Ensure the image is published to your container registry in **JFrog Artifactory** and is ready for deployment.

2. **Define the Sidecar in Your ECS Deployment Manifest**  
   Update your **ECS task definition** to include the `kuma-dp` sidecar alongside your application container.  
   This configuration ensures your workload is registered with the mesh at runtime and automatically participates in mesh traffic routing.

3. **Configure IAM Roles, Secrets, and Mesh Variables**  
   Ensure the correct IAM roles are assumed, secrets are injected for registry access and TLS validation,  
   and runtime mesh variables are configured properly.

---

### 🔧 Working Example: Sample NGINX workload with Kuma Sidecar

This CloudFormation template defines an **ECS Fargate task** with two containers:

- `nginx`: A sample web application container  
- `kuma-dp`: A Kuma dataplane sidecar container for service mesh functionality

#### Configuration Inputs Required in the Sample Template

**IAM Role ARNs**

| Parameter         | Description                                        | Example                                             |
|------------------|----------------------------------------------------|-----------------------------------------------------|
| ExecutionRoleArn | ECS execution role for pulling images, writing logs, etc. | `arn:aws:iam::<account_id>:role/<role-name>`       |
| TaskRoleArn      | Role assumed by the containers for accessing secrets or AWS resources | `arn:aws:iam::<account_id>:role/<role-name>`       |

**Secret ARNs**

| Parameter                  | Description                                         | Example                                              |
|---------------------------|-----------------------------------------------------|------------------------------------------------------|
| RepositoryCredentials     | Secret for pulling private container image (Artifactory) | `arn:aws:secretsmanager:<region>:<account_id>:secret:<secret-name>` |
| KUMA_CONTROL_PLANE_CA_CERT | Secret containing the control plane CA cert chain   | `arn:aws:secretsmanager:<region>:<account_id>:secret:<secret-name>` |

**Kuma Runtime Templated Variables**

| Variable     | Description                    | Example Value                |
|--------------|--------------------------------|------------------------------|
| `dpname`     | Name of this dataplane instance| `nginx-dp-001` or `hostname -s` |
| `mesh`       | Kuma mesh name                 | `operationstechnology-dxo-mesh` |
| `address`    | Container's private IP         | `10.0.1.12` or `hostname -i` |
| `port`       | Envoy sidecar port             | `15000`                      |
| `servicePort`| Application container port     | `80`                         |
| `service`    | Logical service name in Kuma   | `nginx-service`              |
| `protocol`   | Protocol type (http, grpc, etc.)| `http`                       |

## ECS Task Definition Example for Kong Mesh

Below is a reference to a sample task definition file you can use to onboard your application with Kuma sidecar:

📄 **Task Definition YAML**:  
[GitHub: Sample Reference File → taskdefinition.yml](https://github.com/United-Airlines-Org/ual.iac-kong-esd/blob/main/taskdefinition.yml)

---

### 🔍 Key Properties Explained

| **Property**         | **Description**                                                                 |
|----------------------|---------------------------------------------------------------------------------|
| **Family**           | Name for the task definition revision.                                         |
| **Cpu, Memory**      | Example: `256` vCPU units & `512 MiB` memory.                                  |
| **NetworkMode**      | `awsvpc` – Each task gets its own ENI and security groups.                      |
| **ExecutionRoleArn** | Allows ECS agent to pull images and fetch secrets/logs.                         |
| **TaskRoleArn**      | In‑task IAM permissions (e.g., calling AWS APIs from your app).                |
| **ContainerDefinitions** | Array of containers in the task (e.g., `demo-app` + `kuma-dp`).          |
| **Secrets**          | Pulls sensitive data (e.g., CA cert) at runtime via Secrets Manager.           |
| **Environment**      | Passes the dataplane YAML template with Mustache‑style placeholders.           |
| **EntryPoint & Command** | Bootstraps `kuma-dp run`, injects values into the template, and registers with the mesh. |
| **LogConfiguration** | Streams container logs to **CloudWatch Logs**.                                 |

---

!!! info "Need Help?"
    For detailed guidance, troubleshooting steps, and best practices, please visit the  
    [FAQ Section](../../faq-issues.md) or [Troubleshooting Guide](../../troubleshooting-guide.md).