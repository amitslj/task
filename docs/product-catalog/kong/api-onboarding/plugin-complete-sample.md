# Complete Sample Example

A full example of a Kong Gateway plugins block with real values. Use this as a reference for your own configuration.

---

## Example Plugins Block

```hcl
plugins = [
    {
      name       = "rate-limiting"
      enabled    = true
      scope      = "route"
      route_name = "httpbin-route"
      rate_limiting_config = {
        minute = 100
        policy = "local"
      }
    },
    {
      name       = "rate-limiting-advanced"
      enabled    = true
      scope      = "service"
      rate_limiting_advanced_config = {
        limit               = [5]
        window_size         = [30]
        strategy            = "local"
        sync_rate           = -1
        hide_client_headers = false
      }
    },
    {
      name    = "acl"
      enabled = true
      scope   = "route"
      route_name = "httpbin-route"
      acl_config = {
        allow = ["appCi-ServiceName-acl-id"]
        hide_groups_header = true
      }
    },
    {
      name             = "openid-connect"
      enabled          = true
      scope            = "service"
      client_id_arn    = "arn:aws:secretsmanager:us-east-1:302263044255:secret:entra-connect-client-id-6V4Hzn"
      client_secret_arn = "arn:aws:secretsmanager:us-east-1:302263044255:secret:entra-connect-client-secret-3wRHhO"
      plugin_suffix    = "pkce"
      openid_connect_config = {
        implementation_type = "EntraPkce"
      }
    },
      {
      name       = "canary"
      route_name = "eii-route"
      scope      = "route"
      enabled    = true
      canary_config = {
        duration = 3600
        percentage    = 20
        upstream_host = "special-host"
        upstream_port = 8000
        upstream_uri  = "test"

      }
    },
    {
      name    = "proxy-cache-advanced"
      enabled = true
      scope   = "service"
      redis_username_arn = "arn:aws:secretsmanager:us-east-1:302263044255:secret:redis_user_name-nsw34x"
      redis_password_arn = "arn:aws:secretsmanager:us-east-1:302263044255:secret:redis_password-L8gGjN"
      proxy_cache_advanced_config = {
        strategy = "redis",
        cache_ttl = 300,
        cache_control = true,
        content_type = ["application/json", "text/plain", "application/xml"],
        response_code = [200, 301, 302],
        request_method = ["GET", "HEAD"],
        vary_headers = ["Accept-Encoding"],
        vary_query_params = ["q", "page"],
        memory = {
          dictionary_name = "kong_cache"
        },
        redis = {
          host = "clustercfg.nosql-dxo-redis-kong-us-east-1-dev.gsxdkd.use1.cache.amazonaws.com",
          port = 9736,
          ssl = false,
          ssl_verify = false,
          timeout = 2000,
          connect_timeout = 1000,
          read_timeout = 1000,
          send_timeout = 1000,
          keepalive_pool_size = 30
        }
      }
    },
    {
      name       = "pre-function"
      enabled    = true
      scope      = "route"
      route_name = "httpbin-route"
      pre_function_config = {
        access = [<<EOF
return function(config)
  kong.log.err("Access phase function")
  if kong.request.get_header("X-Skip-Auth") ~= "true" then
    kong.service.request.set_header("X-Authenticated", "true")
  else
    kong.response.exit(418, { message = "I'm a teapot" })
  end
  return
end
EOF
        ]
      }
    },
   {
      name    = "pre-function"
      enabled = true
      scope   = "route"
      route_name = "other-route"
      pre_function_config = {
        access = [
          "local body = kong.request.get_body(); if body and body.special_header then kong.service.request.set_header('X-Special-Header', body.special_header) end"
        ]
      }
    },
    {
      name    = "route-by-header"
      enabled = true
      scope   = "route"
      route_name = "other-route"
      route_by_header_config = {
        rules = [
          {
            condition     = {
              "X-Special-Header" = "route-value"
            }
            upstream_name = "special-upstream"
          }
        ]
      }
    }
  ]
```

---

> Example with real values can be found here: [auto.tfvars](https://github.com/United-Airlines-Org/ual-kong-default-structure-template/blob/main/iac_tf/kong/gateway-service/sample-services/dev/auto.tfvars)

[Back to Plugins Overview](kong-plugins-overview.md)
