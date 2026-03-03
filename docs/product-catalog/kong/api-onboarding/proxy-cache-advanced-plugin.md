# Proxy Cache Advanced Plugin

The Proxy Cache Advanced plugin allows Kong Gateway to cache API responses, improving performance and reducing backend load. It supports both in-memory and Redis-based caching strategies, with extensive configuration options for cache control, TTL, and content types. Use this plugin to optimize response times and reduce repeated backend calls for frequently accessed data.

---

## Example Configuration

```hcl
{
    name    = "proxy-cache-advanced"
    enabled = true
    scope   = "service"
    redis_username_arn = "arn:aws:secretsmanager:us-east-1:205930634688:secret:ual-kong-redis-uname-O6v54e"
    redis_password_arn = "arn:aws:secretsmanager:us-east-1:205930634688:secret:ual-kong-redis-uname-pwd-4nOYxh"
    proxy_cache_advanced_config = {
      redis = {
        host = "127.0.0.1"
        port = 6379
        database = 0
        ssl = false
        ssl_verify = false
        timeout = 2000
        connect_timeout = 1000
        read_timeout = 1000
        send_timeout = 1000
        keepalive_pool_size = 30
        cluster_addresses = [
          "clustercfg.nosql-etm-redis-etm-us-east-1-dev.wymcmk.use1.cache.amazonaws.com:9736"
        ]
        cluster_max_redirections = 5
        cluster_nodes = [
          {
            ip = "clustercfg.nosql-etm-redis-etm-us-east-1-dev.wymcmk.use1.cache.amazonaws.com"
            port = 9736
          }
        ]
      }
    }
}
```

---

## Example: Shared Redis Instance

```hcl
{
  name    = "proxy-cache-advanced"
  enabled = true
  scope   = "service"
  use_shared_redis_secrets = true
  proxy_cache_advanced_config = {
    redis = {
      host = "127.0.0.1"
      port = 6379
      database = 0
      ssl = false
      ssl_verify = false
      timeout = 2000
      connect_timeout = 1000
      read_timeout = 1000
      send_timeout = 1000
      keepalive_pool_size = 30
      cluster_addresses = [
        "clustercfg.nosql-etm-redis-etm-us-east-1-dev.wymcmk.use1.cache.amazonaws.com:9736"
      ]
      cluster_max_redirections = 5
      cluster_nodes = [
        {
          ip = "clustercfg.nosql-etm-redis-etm-us-east-1-dev.wymcmk.use1.cache.amazonaws.com"
          port = 9736
        }
      ]
    }
  }
}
```

---

## Configuration Parameters

| Parameter                  | Required | Default         | Description                                               |
|---------------------------|----------|------------------|-----------------------------------------------------------|
| `strategy`                | Yes      | -                | Cache strategy (`memory`, `redis`)                        |
| `cache_ttl`               | No       | `300`            | Time to live for cached content (seconds)                 |
| `cache_control`           | No       | `false`          | Respect `Cache-Control` headers                           |
| `content_type`            | No       | -                | Content types to cache                                    |
| `response_code`           | No       | `[200]`          | HTTP response codes to cache                              |
| `request_method`          | No       | `["GET", "HEAD"]`| HTTP methods to cache                                     |
| `vary_headers`            | No       | -                | Headers that affect cache key generation                  |
| `vary_query_params`       | No       | -                | Query params that affect cache key generation             |
| `memory.dictionary_name`  | No       | `"kong_cache"`   | Dictionary name for memory strategy                       |
| `redis.*`                 | No       | -                | Redis configuration parameters                            |
| `use_shared_redis_secrets`| No       | `false`          | Use shared Redis secrets                                  |
| `redis_username_arn`      | No       | -                | Redis username secret ARN                                 |
| `redis_password_arn`      | No       | -                | Redis password secret ARN                                 |

---

[Back to Plugins Overview](kong-plugins-overview.md)
