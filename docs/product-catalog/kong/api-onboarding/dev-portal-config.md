# Kong Dev Portal Configuration

Publish APIs and specs to the Kong Dev Portal using the `dev_portal_config` block.

## Example
The `dev_portal_config` block should be placed inside the `service_config` block of your Kong Gateway Service configuration:

```hcl
kong_gateway_service = {
  common = {
    // common configuration
  }
  service_config = {
    name = "my-service"
    // other service configuration parameters
    
    dev_portal_config = {
      publish_to_portal = true
      oas_file_name     = "openspec.yaml"
      api_name          = "HTTPBin API Service"
  # Set the subscription manager environment. Allowed values: "dev", "qa", "stg", "prod" (default: "prod")
  subscription_manager_env = "dev"
    }
  }
}
```

## OpenAPI Specification Requirements

The OpenAPI specification file is required for publishing to the Dev Portal:

- The spec file must be located within the `/specs` directory of your service folder
- Both YAML (.yaml, .yml) and JSON (.json) formats are supported
- The file must be valid according to OpenAPI standards

Example file structure:
```
my-service/
└── specs/
    └── openspec.yaml
```

## Publishing Process Overview

When you enable `publish_to_portal`, the module performs the following steps:

1. **Environment Discovery**: Identifies control planes and services across environments (DEV, QA, STG, PRD)
2. **OpenAPI Processing**: Parses and enhances your OpenAPI spec with required security schemes and server URLs
3. **API Management**: Creates or updates the API in Konnect with proper metadata
4. **Implementation Linking**: Associates your Gateway Service with the API
5. **Portal Publishing**: Publishes the API to the Developer Portal with subscription management documents

## OpenAPI Spec Extensions

The publishing script recognizes these custom extensions in your OpenAPI spec:

- **x-allowed-env**: Comma-separated list of environments where the API is available (default: "stg,prd")
- **x-allowed-consumers**: Comma-separated list of consumer groups with access to the API
- **x-require-approval**: Whether subscriptions require manual approval ("true" or "false")

Example OpenAPI extension:
```yaml
info:
  title: My API
  version: 1.0.0
  x-allowed-consumers: "GroupA,GroupB"
  x-require-approval: "true"
  x-allowed-env: "dev,qa,stg,prd"
```

---
## Gateway Service and API Linking

When you publish to the Dev Portal, the module automatically handles linking your Gateway Service implementation to the published API. This process involves:

- **API Creation/Identification**: The module first checks if an API with the specified name exists in Konnect
- **Gateway Service Association**: After the API is published to the portal, the module associates your Kong Gateway Service with the API
- **Control Plane ID Verification**: The module verifies that the control plane ID matches between existing APIs and your current deployment
- **Environment Discovery**: The module automatically discovers your services across environments (DEV, QA, STG, PRD)

> **Important**: If an API already exists with the same name but a different control plane ID, the deployment will fail with an error message. This prevents accidental overwrites of APIs deployed from different control planes.

### Server URL Generation


##### Control Plane Consistency
### Implementation Environment Selection

The highest available non-production environment is used for API implementation linking:
1. STG (if available)
2. QA (if available)
3. DEV (if available)
4. Defaults to STG if only PRD is specified

---

## Parameter Table
| Attribute         | Type            | Required | Default | Description |
|-------------------|----------------|----------|---------|-------------|
| `publish_to_portal` | Boolean       | Yes      | false   | Publish API to Dev Portal |
| `oas_file_name`     | String        | Yes      |         | OpenAPI spec file name (relative to ${path.root}/specs) |
| `api_name`          | String        | Yes      |         | API display name |
| `subscription_manager_env` | String | No | "prod" | Environment for subscription manager. Allowed: "dev", "qa", "stg", "prod" |

## Portal Environment Details

The module automatically determines which Dev Portal environment to use:

- For DEV environment: Portal ID `a75ad92a-4da4-4c95-a3f8-45ca94c9a871`
- For other environments (QA/STG/PRD): Portal ID `91b6c7df-0003-41f9-a7d9-d8bba105937a`

## Subscription Management

The module automatically creates a "Subscribe Here" document with a link to the subscription manager. This link includes:

- API identifier
- Return URL back to the portal (https://apihub.united.com)
- Control plane and service IDs for environment mapping
- Consumer group restrictions
- Approval workflow requirements

The subscription management URL (https://apism.ual.com) is automatically included in the generated documentation.

---
### Note on `subscription_manager_env`
The `subscription_manager_env` parameter must be set to one of the following values: `dev`, `qa`, `stg`, or `prod`. Any other value is invalid and may result in deployment errors.

