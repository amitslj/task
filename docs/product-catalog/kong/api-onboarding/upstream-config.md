# Kong Gateway Upstream Configuration

Configure upstreams to define how Kong forwards requests to backend services.

## Example
```hcl
upstream_config = [
  {
    name = "my-rbh-hostname"
    upstream_targets = [
      {
        target = "HOST_NAME:443"
        weight = 100
      }
    ]
  }
]
```

## Key Parameters
| Field             | Description |
|-------------------|-------------|
| `name`            | Unique identifier for the upstream |
| `upstream_targets`| List of backend targets |
| `target`          | Hostname and port of backend |
| `weight`          | Load balancing weight |
| `tags`            | (Optional) Categorize/filter targets |

## Best Practices
- Always specify port (e.g., `:443`).
- Use weights for traffic distribution.
- Tag targets for canary or primary deployments.
