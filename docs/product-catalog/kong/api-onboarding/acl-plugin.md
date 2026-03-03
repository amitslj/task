# ACL Plugin (Access Control List)

Restrict access to services or routes based on pre-defined consumer group IDs. Only allowed on routes.

---

## Example Configuration

```hcl
{
  name    = "acl"
  enabled = true
  scope   = "route"
  route_name = "ROUTE_NAME"
  acl_config = {
    allow = ["${var.svc_app_ci_lower_case}-${var.service_name}-acl-id"]
    hide_groups_header = true
  }
}
```

---

## Configuration Parameters

| Parameter            | Required | Description                                      |
|---------------------|----------|--------------------------------------------------|
| `allow` or `deny`   | Yes      | List of group IDs to allow or deny                |
| `hide_groups_header`| No       | Hide group info from response headers             |

---

> **Note:**
> - By default, allows `${var.svc_app_ci_lower_case}-${var.service_name}-acl-id`.
> - A consumer group with the same name must exist as a prerequisite.

---

[Back to Plugins Overview](kong-plugins-overview.md)
