# Kong pipeline_input.json - Variables Reference

This document provides a comprehensive reference for all variables that can be passed via the kong_pipeline_input.json file which controls the behaviour of the Kong 1-Click pipeline. using these variables you can fine tune which pipeline stages are executed to suit your needs and which pipeline features are enabled. 

## Variables Table

| Input Variable | Required | Default | Valid Values / Format | Description |
|----------------|----------|---------|----------------------|-------------|
| `domain` | Yes | - | Lowercase letters (a-z) and digits (0-9) | Domain identifier. Must contain only lowercase alphanumeric characters. Must be different from `appci`. |
| `appci` | Yes | - | Exactly 3 lowercase letters (a-z) | Application CI identifier. Must be exactly three lowercase letters. Must be different from `domain`. |
| `account_id` | Yes | - | 12-digit numeric value | AWS Account ID. Must be exactly 12 digits. |
| `region` | Yes | - | `us-east-1` or `us-east-2` | AWS region where resources will be deployed. |
| `environment` | Yes | - | `dev`, `qa`, `stg`, or `prd` | Deployment environment type. |
| `create_kong_mesh_controlplane` | No | `false` | `true` or `false` | Flag to create Kong Mesh control plane. When set to `true`, requires `kong_mesh_dp_cert_dn`. When set to false, the "Deploy Kong Control Plane" stage is skipped. |
| `create_kong_mesh_policy` | No | `false` | `true` or `false` | Flag to create Kong Mesh policy. Only evaluated when `create_kong_mesh_controlplane` is `true`. When set to `true`, requires `mesh_policy_folder`. Toggle this to true when creating new Mesh policy for pushing to your mesh. Leave false if mesh or custom mesh policy is not required. |
| `create_kong_gateway_controlplane` | No | `false` | `true` or `false` | Flag to create Kong Gateway control plane. When set to `true`, requires `kong_gw_dp_cert_dn`. When set to false, the "Deploy Kong Control Plane" stage is skipped. |
| `enable_mesh_transparent_proxy` | No | `false` | `true` or `false` | Flag to enable mesh transparent proxy. Automatically set to `false` if `create_kong_mesh_controlplane` is `false`. Should be true when an ECS mesh deployment is required. Not needed for EKS. |
| `deploy_kong_gateway_to_eks` | No | `false` | `true` or `false` | Flag to deploy Kong Gateway to EKS cluster. This will trigger the Terraform steps. |
| `email_distribution` | Yes | - | Valid united.com email | Email distribution address. Must be a valid email ending with @united.com (case-insensitive). |
| `kong_mesh_dp_cert_dn` | Conditional | - | Valid certificate DN path | Certificate DN for Kong Mesh data plane. Required when `create_kong_mesh_controlplane` is `true`. Must start with `\VED\Policy\` and follow certificate naming conventions. |
| `kong_gw_dp_cert_dn` | Conditional | - | Valid certificate DN path | Certificate DN for Kong Gateway data plane. Required when `create_kong_gateway_controlplane` is `true`. Must start with `\VED\Policy\` and follow certificate naming conventions. |
| `mesh_policy_folder` | Conditional | - | Valid path (alphanumeric, underscores, slashes) | Folder path for mesh policies. Required when `create_kong_mesh_policy` is `true`. Cannot contain consecutive slashes. |
| `konnect_environment` | No | `prod` | `sandbox` or `prod` | Konnect environment to use for deployment. |
| `terraform_refresh` | Yes | - | `true` or `false` | Flag to enable Terraform state refresh during apply. |
| `terraform_targets` | Yes | - | List of non-empty strings | List of Terraform resource targets to apply. Must be a list containing at least one non-empty string. |

## Validation Rules

### Certificate DN Format
Certificate DN paths (`kong_mesh_dp_cert_dn` and `kong_gw_dp_cert_dn`) must follow these rules:
- Start with `\VED\Policy\`
- Contain at least 4 path segments
- Path segments (except the last) must contain only: letters, numbers, @, ., _, -, and spaces
- The last segment must contain a dot (.) and valid characters
- Example: `\VED\Policy\Certificates\Kong\mesh-dataplane.example.com`

### Policy Folder Format
Policy folder paths (`mesh_policy_folder`') must:
- Contain only alphanumeric characters, underscores, and forward slashes
- Not contain consecutive slashes (`//`)
- Not be empty or whitespace-only
- Example: `policies/mesh/production`

### Conditional Requirements
- **Mesh Configuration**: When `create_kong_mesh_controlplane` is `true`:
  - `kong_mesh_dp_cert_dn` becomes required
  - `create_kong_mesh_policy` can be set to `true`, which then requires `mesh_policy_folder`

- **Gateway Configuration**: When `create_kong_gateway_controlplane` is `true`:
  - `kong_gw_dp_cert_dn` becomes required
  - `create_gateway_policy` can be set to `true`, which then requires `gateway_policy_folder`

- **Transparent Proxy**: When `create_kong_mesh_controlplane` is `false`:
  - `enable_mesh_transparent_proxy` is automatically forced to `false`

### Special Validation Rules
- `domain` and `appci` must have different values
- All boolean flags accept case-insensitive `true` or `false` values

## Usage Example

```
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
      "create_kong_mesh_controlplane": false,
      "create_kong_mesh_policy": false,
      "deploy_kong_mesh_to_ecs": false,
      "kong_mesh_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\Ace-Platform-Engineering\\Automated-NonProd\\Certs\\KongGateway\\konnect.dev.dxo.aws.ual.com",
      "kong_mesh_policy_folder": "dev/mesh_policy",
      "enable_mesh_transparent_proxy": false,
      "create_kong_gateway_controlplane": false,
      "deploy_kong_gateway_to_ecs": true,
      "kong_gw_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\Ace-Platform-Engineering\\Automated-NonProd\\Certs\\KongGateway\\konnect.dev.dxo.aws.ual.com",
      "terraform_tfvars": "iac_tf/kong/ecs/nick-0/dev/kong.auto.tfvars",
      "terraform_version": "1.12.0",
      "terraform_module_version": "features/fix-s3-wiz-gateway-issue"
    }
  }
}

```
