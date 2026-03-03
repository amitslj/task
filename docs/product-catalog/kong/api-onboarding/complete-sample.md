# Complete Kong Gateway Service Example

A full example structure for Kong Gateway service configuration, matching the `auto.tfvars` format.

## Example
```hcl
kong_gateway_service = {
  common = {
    env    = "dev"
    domain = "OperationsTechnology"
    svc_app_ci = "DXO"
    gw_app_ci  = "DXO"
  }
  service_config = {
    name             = "httpbin-service"
    path             = "/"
    port             = 443
    protocol         = "https"
    enabled          = true
    description      = "HTTPBin service"
    primary_upstream = "httpbin-upstream"
    upstream_config  = { ... }
    routes           = { ... }
    plugins          = [ ... ]
    dev_portal_config = { ... }
    certificates     = { ... }
    snis             = [ ... ]
  }
}
```

## Best Practices
- Use this as a template for onboarding new services.
- Keep configuration modular and well-documented.
