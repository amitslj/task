# Rate Limiting Plugins

Control API traffic with request limits using Kong's Rate Limiting and Rate Limiting Advanced plugins.

---

## Rate Limiting

Limit how many requests can be made within a given time period.

### Example Configuration

```hcl
{
  name       = "rate-limiting"
  enabled    = true
  scope      = "route"
  route_name = "httpbin-route"
  rate_limiting_config = {
    minute = 100
    policy = "local"
  }
}
```

### Configuration Parameters

| Parameter           | Required | Default   | Description |
|---------------------|----------|-----------|-------------|
| `second`            | No       | -         | Requests per second |
| `minute`            | No       | -         | Requests per minute |
| `hour`              | No       | -         | Requests per hour |
| `day`               | No       | -         | Requests per day |
| `policy`            | No       | "local"  | Policy (`local`, `redis`, `cluster`) |
| `fault_tolerant`    | No       | `true`    | Continue if storage is down |
| `hide_client_headers` | No    | `false`   | Hide rate limiting headers |
| `redis_host`        | No       | -         | Redis host |
| `redis_port`        | No       | `6379`    | Redis port |
| `redis_password`    | No       | -         | Redis password |

---

## Rate Limiting Advanced

Enhanced configuration options for granular control over request limits.

### Example Configuration

```hcl
{
  name          = "rate-limiting-advanced"
  enabled       = true
  scope         = "service"
  service_name  = "httpbin-service"
  rate_limiting_advanced_config = {
    limit               = [5]
    window_size         = [30]
    strategy            = "local"
    sync_rate           = -1
    hide_client_headers = false
  }
}
```

### Configuration Parameters

| Parameter            | Required | Default                          | Description |
|----------------------|----------|----------------------------------|-------------|
| `limit`              | Yes      | -                                | Array of request limits |
| `window_size`        | Yes      | -                                | Array of time windows (seconds) |
| `window_type`        | No       | "sliding"                       | Type of window |
| `strategy`           | No       | "local"                         | Strategy (`local`, `redis`, `cluster`) |
| `sync_rate`          | No       | -                                | Sync rate (seconds) |
| `namespace`          | No       | "kong_rate_limiting_counters"   | Namespace |
| `hide_client_headers`| No       | `false`                          | Hide rate limit headers |
| `redis.host`         | No       | -                                | Redis host |
| `redis.port`         | No       | `6379`                           | Redis port |
| `redis.password`     | No       | -                                | Redis password |

---

[Back to Plugins Overview](kong-plugins-overview.md)
