# Route-by-Header Plugin

The Route-by-Header plugin allows Kong Gateway to route requests to different upstream services based on specific header values. This is useful for multi-tenant APIs, A/B testing, or custom routing logic based on client or user attributes. Use this plugin to dynamically direct traffic according to request headers, enabling advanced routing scenarios.

---

## Example Configuration

```hcl
{
  name    = "route-by-header"
  enabled = true
  scope   = "route"
  route_name = "other-route"
  route_by_header_config = {
    rules = [
      {
        condition = {
          "X-Special-Header" = "route-value"
        }
        upstream_name = "special-upstream"
      }
    ]
  }
}
```

---

## Example: Using with Pre-Function Plugin (for Uflifo)

```hcl
{
  name    = "pre-function"
  enabled = true
  scope   = "route"
  route_name = "other-route"
  pre_function_config = {
    access = [<<-EOT
      local xmlua = require("xmlua")
      local content_type = kong.request.get_header("Content-Type")
      local client_name = ''
      local req_body = nil

      if content_type == 'application/json' then
        req_body = kong.request.get_body()
        client_name = req_body.UflifoServiceRequest.UflifoInput.ClientName
      elseif content_type == 'application/xml' then
        req_body = xmlua.XML.parse(kong.request.get_raw_body())
        client_name_raw = req_body:search("/ns0:UflifoServiceRequest/ns0:UflifoInput/ns0:ClientName")
        client_name = client_name_raw:text()
      else
        client_name = 'default'
        kong.log("found nothing")
      end

      kong.service.request.set_header("x-upstream-header", client_name)
      return true
    EOT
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
          "x-upstream-header" = "UFINTERNAL"
        }
        upstream_name = "special-upstream"
      }
    ]
  }
}
```

> **Note:** If you need XML parsing with the `xmlua` library, ensure your data plane deployment is updated to include `xmlua` in the environment. Gateway owners should redeploy the data plane so `xmlua` is available for plugin execution.

---

## Configuration Parameters

| Parameter             | Required | Default | Description                                                    |
|-----------------------|----------|---------|----------------------------------------------------------------|
| `rules`               | Yes      | -       | List of header match rules and associated upstreams            |
| `rules.condition`     | Yes      | -       | Key-value map of headers to match (AND logic)                  |
| `rules.upstream_name` | Yes      | -       | Kong upstream to route to if rule matches                      |
| `route_name`          | Yes      | -       | Attach the plugin to a route                                   |
| `config`              | Yes      | -       | Plugin configuration block                                     |

---

[Back to Plugins Overview](kong-plugins-overview.md)
