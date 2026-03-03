# Common Settings

Configure the environment, domain, app identifiers, and region for your Kong Gateway service. These settings are defined in the `common` block of your `auto.tfvars` file and are required for every service onboarding.

---

## Example Configuration

```hcl
kong_gateway_service = {
  common = {
    env    = "dev"
    domain = "OperationsTechnology"
    svc_app_ci = "BJR"    # app_ci corresponding to the backend service
    gw_app_ci  = "ETM"    # app_ci corresponding to the kong gateway deployment
    region = "us-east-1"
  }
  service_config = {
    # Service configuration continues here...
  }
}
```

---

## Field Descriptions

| Field        | Required | Type    | Description                                         | Example Value   |
|--------------|----------|---------|-----------------------------------------------------|-----------------|
| `env`        | ✅       | String  | Environment identifier                              | `dev`           |
| `domain`     | ✅       | String  | Domain grouping for the service                     | `operationstechnology` |
| `svc_app_ci` | ✅       | String  | Application identifier for the kong gateway service | `BJR`           |
| `gw_app_ci`  | ✅       | String  | Application identifier for Kong gateway deployment  | `ETM`           |
| `region`     | ✅       | String  | AWS region where the service will be deployed       | `us-east-1`     |

---

[Back to Gateway Service Config Overview](gateway-service-config-overview.md)
