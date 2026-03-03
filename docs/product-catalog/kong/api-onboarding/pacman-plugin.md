# PACMAN Plugin for Kong Gateway

The **PACMAN Plugin** is a request callout plugin designed to provide dynamic authorization, role resolution, and metadata enrichment for upstream services within **Kong Gateway**. This plugin leverages multiple external services to determine whether a request should be allowed, and enriches the request with headers based on the user's roles, permissions, locations, applications, and more.

---

## How It Works

The PACMAN plugin is implemented using the [konnect_gateway_plugin_request_callout](https://registry.terraform.io/providers/Kong/konnect/latest/docs/resources/gateway_plugin_request_callout) resource and executes external HTTP callouts before a request is proxied to the upstream service.

Use of the PACMAN plugin is controlled by EA/Kong. In order to use this plugin, please reach out to Harold DSouza/Siva Badinehal. Once your use case is approved a Pacman profile will be created for you which encompasses all the required configuration for the plugin. You then reference that plugin as you would any plugin by providing the name, enabled, scope, and route name variables. The profile variable is used to pass your unique configuration profile (the value of this profile will be given to you by the EA team).

---

## How to Use the PACMAN Plugin

To configure this plugin, you define it through `*.auto.tfvars` using a pre-exisying profile passed via the `profiles` variable. This plugin block is added to the plugin list of your auto.tfvars as you would any other plugin. 

Each **profile** defines:
- The HTTP callouts to be made.
- Caching behavior.
- The Lua logic for enforcement.
- Supported protocols.

This makes the plugin reusable and consistent across services while ensuring that all use cases are properly vetted, approved and tested prior to release.

---

## Pacman Plugin Configuration

Below is a table of supported fields for the `pacman` plugin, including their purpose and usage guidelines.

| Field Name    | Type   | Required?         | Description                                                                 | Usage Example                              |
|---------------|--------|-------------------|-----------------------------------------------------------------------------|--------------------------------------------|
| `name`        | String | Yes               | The name of the plugin. Must be set to `"pacman"` for this plugin.          | `name = "pacman"`                          |
| `enabled`     | Bool   | Yes               | Enables or disables the plugin. Must be `true` or `false`.                  | `enabled = true`                           |
| `profile`     | String | Yes               | The profile configuration for the pacman plugin (e.g., `"mosaic"`).         | `profile = "mosaic"`                       |
| `scope`       | String | Yes               | The scope of the plugin. Must be either `"service"` or `"route"`.            | `scope = "service"` or `scope = "route"`   |
| `route_name`  | String | Conditional       | The name of the route when `scope = "route"`. Do not include if `scope = "service"`. | `route_name = "pacman-route"` (required if `scope = "route"`) |

## Notes
- **Conditional Requirement for `route_name`**:
  - If `scope = "route"`, `route_name` must be provided and cannot be `null`.
  - If `scope = "service"`, `route_name` can be omitted.
- **Unsupported Fields**: No other fields are allowed for the `pacman` plugin. Including any other fields will cause validation to fail.
- **Validation**: The plugin configuration is validated to ensure only the supported fields are included, and required fields are not `null`.

## Example `.auto.tfvars` Configuration at Route level

```hcl
    plugins = [
      {
        name       = "pacman"
        enabled    = true
        scope      = "route"
        route_name = "pacman-route"
        profile    = "mosaic"
      }
    ]
```


## Example `.auto.tfvars` Configuration at Service level

```hcl
    plugins = [
      {
        name       = "pacman"
        enabled    = true
        scope      = "service" #Note you can also omit this line entirely the default scope is service, or be explicit for clarity
        profile    = "mosaic"
      }
    ]
```

