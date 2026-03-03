# Pre-Function Plugin

Run custom Lua code before a request reaches the upstream service.

---

## Example Configuration

```hcl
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
}
```

---

## Configuration Parameters

| Parameter      | Required | Default | Description                                     |
|---------------|----------|---------|-------------------------------------------------|
| `certificate`  | No       | -       | Lua code for TLS certificate phase              |
| `rewrite`      | No       | -       | Lua code for rewrite phase                      |
| `access`       | No       | -       | Lua code for access phase                       |
| `header_filter`| No       | -       | Lua code for header filter phase                |
| `body_filter`  | No       | -       | Lua code for body filter phase                  |
| `log`          | No       | -       | Lua code for log phase                          |

> **Note:** Lua code should return a function and receives the plugin config as an argument.

---

[Back to Plugins Overview](kong-plugins-overview.md)
