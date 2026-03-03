# Canary Plugin

The Canary plugin enables gradual, controlled rollouts of new service versions in Kong Gateway. It allows you to route a subset of traffic to a canary (secondary) upstream, making it ideal for testing new releases, minimizing risk, and targeting specific user groups. Canary deployments help teams validate changes in production with real traffic before a full rollout.

---

## Supported Canary Strategies

- **Percentage-Based:** Route a fixed percentage of traffic to the canary upstream.
- **Header-Based:** Route traffic to the canary only when a specific HTTP header is present in the request.
- **Time-Based:** Gradually shift traffic from the primary upstream to the canary over a defined time window.

---

## Example Configurations

### Percentage-Based Canary
Route a set percentage of requests to the canary upstream. Useful for progressive rollouts and monitoring impact on a small portion of users.

```hcl
plugins = [
  {
    name       = "canary"
    route_name = "eii-route"
    scope      = "route"
    enabled    = true
    canary_config = {
      percentage        = 20
      duration = 3600
      upstream_host     = "special-host"
      upstream_port     = 8000
      upstream_uri      = "test"
      upstream_fallback = false
      steps             = 5
    }
  }
]
```

### Header-Based Canary
Route requests to the canary only when a specific HTTP header (e.g., `X-Canary`) is present. Useful for targeting beta testers, internal users, or specific clients.

```hcl
plugins = [
  {
    name       = "canary"
    route_name = "eii-route"
    scope      = "route"
    enabled    = true
    canary_config = {
      canary_by_header_name = "X-Canary"
      duration = 3600
      hash                  = "header"
      hash_header           = "X-User-ID"
      groups                = ["beta-testers"]
      upstream_host         = "special-host"
      upstream_port         = 8000
      upstream_uri          = "test"
      upstream_fallback     = false
    }
  }
]
```

### Time-Based Canary
Gradually shift traffic to the canary upstream over a specified time window. Useful for scheduled rollouts and minimizing sudden impact.

```hcl
plugins = [
  {
    name       = "canary"
    route_name = "eii-route"
    scope      = "route"
    enabled    = true
    canary_config = {
      start              = 1700000000
      duration           = 3600
      upstream_host      = "special-host"
      upstream_port      = 8000
      upstream_uri       = "test"
      upstream_fallback  = false
      steps              = 5
    }
  }
]
```

---

## Configuration Parameters
| Parameter                | Type         | Required | Default | Description |
|--------------------------|--------------|----------|---------|-------------|
| `duration`               | number       | No       | 3600    | Duration in seconds for canary rollout |
| `percentage`             | number       | No       | -       | Percentage of traffic to route to canary |
| `canary_by_header_name`  | string       | No       | -       | HTTP header for header-based canary routing |
| `upstream_host`          | string       | No       | -       | Hostname of canary upstream |
| `upstream_port`          | number       | No       | -       | Port of canary upstream |
| `upstream_uri`           | string       | No       | -       | Path on canary upstream |
| `upstream_fallback`      | bool         | No       | false   | Fallback to upstream if canary fails |
| `hash`                   | string       | No       | -       | Hash method for routing |
| `hash_header`            | string       | No       | -       | HTTP header to hash when using hash-based routing |
| `groups`                 | list(string) | No       | -       | Groups allowed to access canary |
| `time_based`             | object       | No       | -       | Time-based canary configuration |
| `time_based.start`       | number       | No       | -       | Start timestamp for time-based rollout |
| `time_based.steps`       | number       | No       | -       | Number of steps for time-based rollout |

---

## Best Practices & Notes
- Use only one strategy per canary plugin block (percentage, header, or time-based).
- Always delete the existing canary plugin before switching strategies to avoid leftover configuration.
- Ensure `upstream_host` and `upstream_port` are reachable from Kong data plane.
- Canary deployments help reduce risk by exposing new changes to a limited audience first.

---

[Back to Plugins Overview](kong-plugins-overview.md)
