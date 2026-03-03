# Kong Gateway Routes Configuration

Define how client requests are sent to your services using the `routes` block in your Terraform configuration.

## Example
```hcl
routes = {
  "httpbin-route" = {
    name       = "httpbin-route"
    paths      = ["/httpbin"]
    methods    = ["GET"]
    hosts      = ["httpbin.example.com"]
    protocols  = ["https","http"]
    strip_path = false
  }
}
```

## Key Route Parameters
| Field        | Description |
|--------------|-------------|
| `name`       | Unique identifier for the route |
| `paths`      | List of URL paths to match |
| `methods`    | HTTP methods to match |
| `hosts`      | Domain names for the route |
| `protocols`  | Supported protocols |
| `strip_path` | Remove matched path prefix |
| `headers`    | Required request headers |

## Best Practices
- Use specific paths and methods for security.
- Set `strip_path` according to backend requirements.
- Document all custom headers used for routing.
