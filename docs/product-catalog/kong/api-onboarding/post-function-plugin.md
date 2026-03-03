# Post-Function Plugin

Run custom Lua code after a request has been processed by the upstream service.


---

## Example Configuration

```hcl
{
  name       = "post-function"
  enabled    = true
  scope      = "route"
  route_name = "httpbin-route"
  post_function_config = {
    header_filter = [<<EOF
return function(config)
  kong.response.set_header("X-Post-Function-Test", "This header was added by post-function plugin")
  kong.response.set_header("X-API-Version", "v1.0")
  kong.log.debug("Response status: " .. kong.response.get_status())
  return
end
EOF
    ]
  }
}
```

---

## Configuration Parameters

| Parameter      | Required | Default | Description                                      |
|---------------|----------|---------|--------------------------------------------------|
| `certificate`   | No       | -       | Lua code for TLS certificate phase               |
| `rewrite`       | No       | -       | Lua code for rewrite phase                       |
| `access`        | No       | -       | Lua code for access phase                        |
| `header_filter` | No       | -       | Lua code for header filter phase                 |
| `body_filter`   | No       | -       | Lua code for body filter phase                   |
| `log`           | No       | -       | Lua code for log phase                           |

> **Note:** Lua code should return a function and receives the plugin config as an argument.

## Post-Function Plugin enable_xmlua Parameter

The `enable_xmlua` parameter controls whether the `xmlua` Lua library is available in the untrusted Lua sandbox for custom Lua code in the post-function plugin. This allows you to enable or disable XML processing capabilities as needed for your deployment.

**Example:**
```hcl
common = {
  env          = "dev"
  enable_xmlua = true # or false
}
```

> **Note:**  
> To enable XML processing in your custom Lua code, you must set the `enable_xmlua` toggle in your **gateway deployment's** `auto.tfvars` file (not the gateway service deployment).  
> This ensures the `xmlua` library is available in the Lua sandbox for the post-function plugin. If not set or set to `false`, XML processing will not be available.

### enable_xmlua Parameter Usage
- Allowed values: `true` or `false`
- Default: If not provided, defaults to `false`
- Behavior:
  - If `enable_xmlua` is `true`, the environment variable will include both `kong.plugins.jwt.jwt_parser` and `xmlua`:
    ```hcl
    { name = "KONG_UNTRUSTED_LUA_SANDBOX_REQUIRES", value = "kong.plugins.jwt.jwt_parser,xmlua" }
    ```
  - If `enable_xmlua` is `false` or not set, only `kong.plugins.jwt.jwt_parser` will be included:
    ```hcl
    { name = "KONG_UNTRUSTED_LUA_SANDBOX_REQUIRES", value = "kong.plugins.jwt.jwt_parser" }
    ```

## Configuration Parameters

| Parameter      | Required | Default | Description                                      |
|----------------|----------|---------|--------------------------------------------------|
| `enable_xmlua` | No       | false   | Enables XML processing in Lua sandbox            |

___

[Back to Plugins Overview](kong-plugins-overview.md)
