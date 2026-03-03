# EKS Auto.tfvars Infra Examples

This page provides comprehensive examples of `kong.auto.tfvars` and `pipeline_input.json` configurations for different Kong Mesh deployment scenarios on EKS.

---

## 1. Deploying Only Mesh Components (Single Zone with Single Region)

This is the simplest deployment configuration for Kong Mesh on EKS in a single region and single zone.

??? example "kong.auto.tfvars"
    
    ```hcl
    deploy_kong_gateway = {
      common = {
        app_ci               = "dxo"
        env                  = "qa"
        region               = "us-east-1"
        is_micro_aws_account = true
        domain               = "OperationsTechnology"
        enable_multi_region  = false
      }

      gateway = {
        create = true
      }

      mesh = {
        create                   = true
        name                     = "mesh451"
        enable_delegated_gateway = false

        kong_mesh_zone_cp_config = {
          create = true
        }
      }

      eks_config = {
        create          = true
        cluster_version = "1.32"
        cluster_name    = "eks53"

        eks_managed_node_groups = {
          demo = {
            node_version   = "1.32"
            instance_types = ["t3.2xlarge"]
            min_size       = 2
            max_size       = 10
            desired_size   = 2
          }
        }

        bootstrap_cluster = {
          enable                         = true
          create_ingress_controller      = true
          create_cluster_autoscaler      = true
          create_metrics_server          = true
          create_external_dns            = true
          external_dns_route53_zone_name = "qa.dxo.aws.ual.com"
          create_wiz                     = false
          create_otel_collector          = true
          create_dynatrace               = true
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
          "appci": "eii",
          "account_id": "577547488995",
          "region": "us-east-1",
          "environment": "dev",
          "multi_region": false,
          "email_distribution": "sharath.neerumalla@united.com",
          "create_kong_mesh_controlplane": true,
          "create_kong_mesh_policy": true,
          "create_kong_gateway_controlplane": true,
          "kong_gw_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\IT-Score-EA_internal\\Automated-NonProd\\Certs\\konnect.dev.eii.aws.ual.com",
          "deploy_kong_mesh_to_eks": true,
          "deploy_kong_gateway_to_eks": true,
          "kong_mesh_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\IT-Score-EA_internal\\Automated-NonProd\\Certs\\konnect.dev.eii.aws.ual.com",
          "kong_mesh_policy_folder": "dev/mesh_policy",
          "terraform_tfvars": "iac_tf/kong/eks/eii-kong-mesh-r2z2/dev/kong.auto.tfvars",
          "terraform_version": "1.12.0"
        }
      }
    }
    ```

---

## 2. Deploying Mesh Components with Enabling Delegated Gateway

This configuration enables the delegated gateway feature for Kong Mesh, which allows external traffic to access mesh services through a dedicated gateway.

??? example "kong.auto.tfvars"
    
    ```hcl
    deploy_kong_gateway = {
      common = {
        app_ci               = "dxo"
        env                  = "qa"
        region               = "us-east-1"
        is_micro_aws_account = true
        domain               = "OperationsTechnology"
        enable_multi_region  = false
      }

      gateway = {
        create = true
      }

      mesh = {
        create                   = true
        name                     = "mesh451"
        enable_delegated_gateway = true

        kong_mesh_zone_cp_config = {
          create = true
        }
      }

      eks_config = {
        create          = true
        cluster_version = "1.32"
        cluster_name    = "eks53"

        eks_managed_node_groups = {
          demo = {
            node_version   = "1.32"
            instance_types = ["t3.2xlarge"]
            min_size       = 2
            max_size       = 10
            desired_size   = 2
          }
        }

        bootstrap_cluster = {
          enable                         = true
          create_ingress_controller      = true
          create_cluster_autoscaler      = true
          create_metrics_server          = true
          create_external_dns            = true
          external_dns_route53_zone_name = "qa.dxo.aws.ual.com"
          create_wiz                     = false
          create_otel_collector          = true
          create_dynatrace               = true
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
          "appci": "eii",
          "account_id": "577547488995",
          "region": "us-east-1",
          "environment": "dev",
          "multi_region": false,
          "email_distribution": "sharath.neerumalla@united.com",
          "create_kong_mesh_controlplane": true,
          "create_kong_mesh_policy": true,
          "create_kong_gateway_controlplane": true,
          "kong_gw_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\IT-Score-EA_internal\\Automated-NonProd\\Certs\\konnect.dev.eii.aws.ual.com",
          "deploy_kong_mesh_to_eks": true,
          "deploy_kong_gateway_to_eks": true,
          "kong_mesh_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\IT-Score-EA_internal\\Automated-NonProd\\Certs\\konnect.dev.eii.aws.ual.com",
          "kong_mesh_policy_folder": "dev/mesh_policy",
          "terraform_tfvars": "iac_tf/kong/eks/eii-kong-mesh-r2z2/dev/kong.auto.tfvars",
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
    deploy_kong_gateway = {
      common = {
        app_ci               = "dxo"
        env                  = "qa"
        region               = "us-east-1"
        is_micro_aws_account = true
        domain               = "OperationsTechnology"
        enable_multi_region  = false  # Single region
      }

      gateway = {
        create = true
      }

      mesh = {
        create                        = true
        name                          = "mesh01"  # 🔑 First zone
        enable_delegated_gateway      = true
        enable_multizone_support      = true  # 🔑 Enable multizone
        
        # Optional: Override for unique Route53 zone per mesh
        transparent_proxy_zone_name_override = "ual-dxo-use1-qa-mesh01-zone-cp.svc.mesh.local"
        
        kong_mesh_zone_cp_config = {
          create = true
        }
      }

      eks_config = {
        create          = true
        cluster_version = "1.32"
        cluster_name    = "eks-mesh01"  # 🔑 Unique cluster name

        eks_managed_node_groups = {
          demo = {
            node_version   = "1.32"
            instance_types = ["t3.2xlarge"]
            min_size       = 2
            max_size       = 10
            desired_size   = 2
          }
        }

        bootstrap_cluster = {
          enable                         = true
          create_ingress_controller      = true
          create_cluster_autoscaler      = true
          create_metrics_server          = true
          create_external_dns            = true
          external_dns_route53_zone_name = "qa.dxo.aws.ual.com"
          create_wiz                     = false
          create_otel_collector          = true
          create_dynatrace               = true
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
          "appci": "eii",
          "account_id": "577547488995",
          "region": "us-east-1",
          "environment": "dev",
          "multi_region": false,
          "email_distribution": "sharath.neerumalla@united.com",
          "create_kong_mesh_controlplane": true,
          "create_kong_mesh_policy": true,
          "create_kong_gateway_controlplane": true,
          "kong_gw_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\IT-Score-EA_internal\\Automated-NonProd\\Certs\\konnect.dev.eii.aws.ual.com",
          "deploy_kong_mesh_to_eks": true,
          "deploy_kong_gateway_to_eks": true,
          "kong_mesh_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\IT-Score-EA_internal\\Automated-NonProd\\Certs\\konnect.dev.eii.aws.ual.com",
          "kong_mesh_policy_folder": "dev/mesh_policy",
          "terraform_tfvars": "iac_tf/kong/eks/eii-kong-mesh-r2z2/dev/kong.auto.tfvars",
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
    deploy_kong_gateway = {
      common = {
        app_ci               = "dxo"
        env                  = "qa"
        region               = "us-east-1"
        replica_region       = "us-east-2"
        is_micro_aws_account = true
        domain               = "OperationsTechnology"
        enable_multi_region  = true
      }

      gateway = {
        create = true
      }

      mesh = {
        create                   = true
        name                     = "mesh451"
        enable_delegated_gateway = true

        kong_mesh_zone_cp_config = {
          create = true
        }
      }

      eks_config = {
        create          = true
        cluster_version = "1.32"
        cluster_name    = "eks53"

        bootstrap_cluster = {
          enable                         = true
          create_ingress_controller      = true
          create_cluster_autoscaler      = true
          create_metrics_server          = true
          create_external_dns            = true
          external_dns_route53_zone_name = "qa.dxo.aws.ual.com"
          create_wiz                     = false
          create_otel_collector          = true
          create_dynatrace               = true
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
          "appci": "eii",
          "account_id": "577547488995",
          "region": "us-east-1",
          "environment": "dev",
          "multi_region": true,
          "replica_region": "us-east-2",
          "email_distribution": "sharath.neerumalla@united.com",
          "create_kong_mesh_controlplane": true,
          "create_kong_mesh_policy": true,
          "create_kong_gateway_controlplane": true,
          "kong_gw_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\IT-Score-EA_internal\\Automated-NonProd\\Certs\\konnect.dev.eii.aws.ual.com",
          "deploy_kong_mesh_to_eks": true,
          "deploy_kong_gateway_to_eks": true,
          "kong_mesh_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\IT-Score-EA_internal\\Automated-NonProd\\Certs\\konnect.dev.eii.aws.ual.com",
          "kong_mesh_policy_folder": "dev/mesh_policy",
          "terraform_tfvars": "iac_tf/kong/eks/eii-kong-mesh-r2z2/dev/kong.auto.tfvars",
          "terraform_version": "1.12.0"
        }
      }
    }
    ```

---

## 5. Deploying Mesh Components in Pre-Existing EKS Clusters (Single Region)

This configuration deploys Kong Mesh to your existing EKS clusters in a single region without creating new infrastructure.

!!! warning "Prerequisites Required"
    Before using this configuration, you **MUST** review the [**EKS Existing Cluster Prerequisites Guide**](../eks-existing-prereq.md). This guide covers critical requirements including:
    
    - Kong Mesh mutating webhooks (manual installation required)
    - OpenTelemetry (OTEL) Collector setup
    - EKS node sizing requirements (minimum m5.2xlarge)
    - Pre-existing cluster components (Load Balancer Controller, Metrics Server, etc.)
    
    Failure to meet these prerequisites will result in deployment failures.

??? example "kong.auto.tfvars"
    
    ```hcl
    deploy_kong_gateway = {
      common = {
        app_ci               = "dxo"
        env                  = "qa"
        region               = "us-east-1"
        is_micro_aws_account = true
        domain               = "OperationsTechnology"
        enable_multi_region  = false
      }

      eks_config = { 
        create = false  # Don't create new clusters
        
        bootstrap_cluster = {  # ← Must be INSIDE eks_config
          enable                         = true
          create_ingress_controller      = true
          create_cluster_autoscaler      = true
          create_metrics_server          = true
          create_external_dns            = true
          external_dns_route53_zone_name = "qa.dxo.aws.ual.com"
          create_wiz                     = false
          create_otel_collector          = true
          create_dynatrace               = true
        }
      }

      gateway = {
        create                = true
        cluster_name          = "ual-dxo-use1-qa-eks-test01"   # Primary cluster
      }

      mesh = {
        create        = true
        cluster_name  = "ual-dxo-use1-qa-eks-test01"  # Must match gateway.cluster_name for primary
        name          = "mesh451"
        
        kong_mesh_zone_cp_config = {
          create = true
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
          "appci": "eii",
          "account_id": "577547488995",
          "region": "us-east-1",
          "environment": "dev",
          "multi_region": false,
          "email_distribution": "sharath.neerumalla@united.com",
          "create_kong_mesh_controlplane": true,
          "create_kong_mesh_policy": true,
          "create_kong_gateway_controlplane": true,
          "kong_gw_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\IT-Score-EA_internal\\Automated-NonProd\\Certs\\konnect.dev.eii.aws.ual.com",
          "deploy_kong_mesh_to_eks": true,
          "deploy_kong_gateway_to_eks": true,
          "kong_mesh_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\IT-Score-EA_internal\\Automated-NonProd\\Certs\\konnect.dev.eii.aws.ual.com",
          "kong_mesh_policy_folder": "dev/mesh_policy",
          "terraform_tfvars": "iac_tf/kong/eks/eii-kong-mesh-r2z2/dev/kong.auto.tfvars",
          "terraform_version": "1.12.0"
        }
      }
    }
    ```

---

## 6. Deploying Mesh Components in Pre-Existing EKS Clusters (Multi-Region)

This configuration deploys Kong Mesh to your existing EKS clusters across multiple regions for high availability.

!!! warning "Prerequisites Required"
    Before using this configuration, you **MUST** review the [**EKS Existing Cluster Prerequisites Guide**](../eks-existing-prereq.md). This guide covers critical requirements including:
    
    - Kong Mesh mutating webhooks (manual installation required for EACH region)
    - OpenTelemetry (OTEL) Collector setup in each region
    - EKS node sizing requirements (minimum m5.2xlarge per cluster)
    - Pre-existing cluster components in ALL regions
    - Multi-region specific considerations (unique zone names, cross-zone connectivity)
    
    Failure to meet these prerequisites will result in deployment failures.

??? example "kong.auto.tfvars"
    
    ```hcl
    deploy_kong_gateway = {
      common = {
        app_ci               = "dxo"
        env                  = "qa"
        region               = "us-east-1"
        replica_region       = "us-east-2"
        is_micro_aws_account = true
        domain               = "OperationsTechnology"
        enable_multi_region  = true
      }

      eks_config = { 
        create = false  # Don't create new clusters
        
        bootstrap_cluster = {  # ← Must be INSIDE eks_config
          enable                         = true
          create_ingress_controller      = true
          create_cluster_autoscaler      = true
          create_metrics_server          = true
          create_external_dns            = true
          external_dns_route53_zone_name = "qa.dxo.aws.ual.com"
          create_wiz                     = false
          create_otel_collector          = true
          create_dynatrace               = true
        }
      }

      gateway = {
        create                = true
        cluster_name          = "ual-dxo-use1-qa-eks-test01"   # Primary cluster
        cluster_name_replica  = "ual-dxo-use2-qa-eks-test01"   # Replica cluster
      }

      mesh = {
        create        = true
        cluster_name  = "ual-dxo-use1-qa-eks-test01"  # Must match gateway.cluster_name for primary
        name          = "mesh451"
        
        kong_mesh_zone_cp_config = {
          create = true
        }
      }
    }
    ```

??? example "pipeline_input.json"
    
    ```json
    {
      "environments": {
        "qa": {
          "domain": "operationstechnology",
          "appci": "dxo",
          "account_id": "302263044255",
          "region": "us-east-1",
          "environment": "qa",
          "multi_region": true,
          "replica_region": "us-east-2",
          "microaccount_suffix": true,
          "email_distribution": "nick.dinel@united.com",
          "create_kong_mesh_controlplane": true,
          "create_kong_mesh_policy": true,
          "deploy_kong_mesh_to_eks": true,
          "kong_mesh_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\Ace-Platform-Engineering\\Automated-NonProd\\Certs\\KongGateway\\konnect.qa.dxo.aws.ual.com",
          "kong_mesh_policy_folder": "qa/mesh_policy",
          "create_kong_gateway_controlplane": true,
          "deploy_kong_gateway_to_eks": true,
          "kong_gw_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\Ace-Platform-Engineering\\Automated-NonProd\\Certs\\KongGateway\\kong-gateway.qa.dxo.aws.ual.com",
          "terraform_tfvars": "iac_tf/kong/eks/dxo-kong/qa/kong.auto.tfvars",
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

**Gateway Block Parameters:**

- `create` - Boolean to create gateway infrastructure
- `cluster_name` - EKS cluster name for primary region
- `cluster_name_replica` - EKS cluster name for replica region

**Mesh Block Parameters:**

- `create` - Boolean to create mesh infrastructure
- `name` - Mesh name identifier
- `cluster_name` - EKS cluster name (for existing clusters)
- `enable_delegated_gateway` - Enable delegated gateway mode
- `enable_multizone_support` - Enable multi-zone mesh
- `transparent_proxy_zone_name_override` - Override Route53 zone name for transparent proxy
- `kong_mesh_zone_cp_config.create` - Create zone control plane

**EKS Config Block Parameters:**

- `create` - Boolean to create new EKS cluster
- `cluster_version` - Kubernetes version
- `cluster_name` - EKS cluster name
- `eks_managed_node_groups` - Node group configurations
    - `node_version` - Kubernetes node version
    - `instance_types` - EC2 instance types
    - `min_size` - Minimum nodes
    - `max_size` - Maximum nodes
    - `desired_size` - Desired node count
- `bootstrap_cluster` - Cluster bootstrap configuration
    - `enable` - Enable bootstrap
    - `create_ingress_controller` - Install NGINX ingress
    - `create_cluster_autoscaler` - Install cluster autoscaler
    - `create_metrics_server` - Install metrics server
    - `create_external_dns` - Install external DNS
    - `external_dns_route53_zone_name` - Route53 zone for external DNS
    - `create_wiz` - Install Wiz security scanner
    - `create_otel_collector` - Install OpenTelemetry collector
    - `create_dynatrace` - Install Dynatrace monitoring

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
| `create_kong_gateway_controlplane` | ⛔ | Boolean | Create Kong Gateway Control Plane?            | `true`                                       |
| `deploy_kong_mesh_to_eks` | ⛔     | Boolean | Deploy Kong Mesh Dataplane to EKS?           | `true`                                       |
| `kong_gw_dp_cert_dn`       | ⛔       | String  | mTLS Cert DN path for Konnect                   | `\\VED\\Policy\\...\\konnect.dev...`    |
| `terraform_tfvars`         | ✅       | String  | Path to Terraform .auto.tfvars file             | `iac_tf/kong/eks/dxo-kong/dev/kong.auto.tfvars` |

---

## 📦 EKS Kubernetes Manifest Example for Kong Mesh

Below is a complete reference to Kubernetes manifests you can use to deploy your application with Kong Mesh sidecar injection on EKS:

### 🔧 Complete Kubernetes Deployment YAML

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: kuma-demo
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: redis
  namespace: kuma-demo
spec:
  selector:
    matchLabels:
      app: redis
  replicas: 1
  template:
    metadata:
      labels:
        app: redis
        kuma.io/sidecar-injection: enabled
    spec:
      containers:
        - name: redis
          image: "redis"
          ports:
            - name: tcp
              containerPort: 6379
          lifecycle:
            preStop: # delay shutdown to support graceful mesh leave
              exec:
                command: ["/bin/sleep", "30"]
            postStart:
              exec:
                command: ["/usr/local/bin/redis-cli", "set", "zone", "local"]
---
apiVersion: v1
kind: Service
metadata:
  name: redis
  namespace: kuma-demo
  labels:
    app: redis
spec:
  selector:
    app: redis
  ports:
  - protocol: TCP
    port: 6379
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: demo-app
  namespace: kuma-demo
spec:
  selector:
    matchLabels:
      app: demo-app
  replicas: 1
  template:
    metadata:
      labels:
        app: demo-app
        kuma.io/sidecar-injection: enabled
    spec:
      containers:
        - name: demo-app
          image: "kumahq/kuma-demo"
          env:
            - name: REDIS_HOST
              value: "redis.kuma-demo.svc.cluster.local"
            - name: REDIS_PORT
              value: "6379"
            - name: APP_VERSION
              value: "1.0"
            - name: APP_COLOR
              value: "#efefef"
          ports:
            - name: http
              containerPort: 5000
---
apiVersion: v1
kind: Service
metadata:
  name: demo-app
  namespace: kuma-demo
  labels:
    app: demo-app
spec:
  selector:
    app: demo-app
  ports:
  - protocol: TCP
    appProtocol: http
    port: 5000
```

---

## 🚀 Deploy Your Application on EKS with Kong Mesh

### 📋 Prerequisites

Before deploying, ensure you have:

- ✅ **EKS cluster** provisioned and configured
- ✅ **Kong Mesh Control Plane** deployed (via the pipeline above)
- ✅ **kubectl** configured to connect to your EKS cluster

---

### ✅ Deploy Application Manifests

Apply the Kubernetes manifests to deploy your application:

```bash
# Save the YAML content above to a file
cat > demo-app-deployment.yaml << 'EOF'
# Copy the complete YAML from the section above
EOF

# Apply the manifests to deploy your application
kubectl apply -f demo-app-deployment.yaml

# Verify deployment status
kubectl get all -n kuma-demo

# Check that pods are running with sidecars (should show 2/2 containers)
kubectl get pods -n kuma-demo
```

---

## 🔍 Key Properties Explained

| **Property**                    | **Description**                                                                 |
|---------------------------------|---------------------------------------------------------------------------------|
| **Namespace Labels**            | `kuma.io/sidecar-injection: enabled` - Enables automatic sidecar injection     |
| **Pod Labels**                  | `kuma.io/sidecar-injection: enabled` - Per-pod sidecar injection control       |
| **Resource Limits**             | CPU/Memory limits for proper resource management in EKS                        |
| **Lifecycle Hooks**             | `preStop` delays for graceful mesh leave, `postStart` for initialization       |
| **Health Checks**               | Liveness and readiness probes for Kubernetes health management                 |
| **Service Types**               | `ClusterIP` for internal communication, `LoadBalancer` for external access     |
| **Ingress Configuration**       | AWS Load Balancer Controller annotations for ALB integration                   |
| **Traffic Policies**            | Kong Mesh policies for service-to-service communication control               |

---

### 🔧 Troubleshooting Common Issues

| **Issue**                       | **Solution**                                                                    |
|---------------------------------|---------------------------------------------------------------------------------|
| **Sidecar not injected**        | Check namespace labels and Kong Mesh control plane status                      |
| **Pod startup failures**        | Verify resource limits and Kong Mesh connectivity                              |
| **Service discovery issues**    | Check DNS resolution and service mesh configuration                            |
| **External access problems**    | Verify ALB controller installation and ingress annotations                     |
| **Policy not working**          | Check TrafficPermission and mesh policies are correctly applied               |

---

!!! info "Need Help?"
    For detailed guidance, troubleshooting steps, and best practices, please visit the  
    [FAQ Section](../../faq-issues.md) or [Troubleshooting Guide](../../troubleshooting-guide.md).
