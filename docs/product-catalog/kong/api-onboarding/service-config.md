# Kong Gateway Service Configuration

This guide covers the core properties for configuring Kong Gateway services using Terraform modules. It follows the structure of the `service_config` block in your `auto.tfvars` file.

## Example
```hcl
service_config = {
  name             = "httpbin-service"
  create           = true
  path             = "/"
  port             = 443
  protocol         = "https"
  enabled          = true
  description      = "HTTPBin service"
  primary_upstream = "httpbin-upstream"
  # Additional configurations continue here...
}
```

## Parameter Table
| Field             | Description                                                      |
|-------------------|------------------------------------------------------------------|
| `name`            | Unique identifier for the service                                |
| `create`          | Defaults to true when not set. Use false to destroy service      |
| `path`            | Base path for the service                                        |
| `port`            | Port number for service traffic                                  |
| `protocol`        | Protocol used for communication (`http` / `https`)               |
| `enabled`         | Flag to enable or disable the service                            |
| `description`     | Human-readable description                                       |
| `host`            | Host, where this proxy service will redirect traffic             |

## Best Practices
- Use descriptive names for services.
- Always specify the correct protocol and port.
- Document the purpose of each service in the `description` field.

## Gateway Service Removal
- We do not directly expose any Terraform destroy step. In order to remove a configured gateway service, simply set the create toggle above to false. Rerunning the pipeline will then trigger removal of all resources associated with the gateway service. 
