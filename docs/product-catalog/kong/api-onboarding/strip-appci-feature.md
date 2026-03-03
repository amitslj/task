# Post-Function Plugin for AppCI Prefix Stripping

The Post-Function plugin provides automatic URI path transformation for Kong Gateway services. This plugin is specifically designed to strip AppCI prefixes from incoming request paths before forwarding them to upstream services. Enable this feature when your external API paths include the AppCI identifier but your backend services expect paths without this prefix.

---

## Use Case

When exposing APIs through Kong Gateway, you may need to include the AppCI in the public-facing URL for organizational routing purposes (e.g., `/dxo/api/endpoint`), but your backend services expect clean paths without the prefix (e.g., `/api/endpoint`). The Post-Function plugin automatically strips the AppCI prefix from the URI during the access phase before proxying to your upstream service.

**Example Scenario:**
- External request: `https://api.example.com/dxo/users/123`
- After transformation: Request proxied to upstream as `/users/123`
- Backend service receives: `/users/123`

---

## Configuration

Enable the Post-Function plugin by setting the `strip_appci` parameter to `true` in your service configuration. A single plugin instance will be automatically created at the service level if matching routes exist (routes whose paths start with `/${app_ci}` or `~/${app_ci}`).

### Basic Example - Standard Service

```hcl
kong_gateway_service = {
  common = {
    env    = "dev"
    domain = "DataAnalytics"
    svc_app_ci = "DXO"  # Used for AppCI matching
    region = "us-east-1"
  }
  
  service_config = {
    name        = "user-api"
    host        = "backend.internal.com"
    strip_appci = true  # Enable post-function plugin for AppCI stripping
    
    routes = {
      user-route = {
        name    = "User API Route"
        paths   = ["/dxo/users"]
        methods = ["GET", "POST"]
      }
      health-route = {
        name  = "Health Check"
        paths = ["/health"]
        methods = ["GET"]
      }
    }
  }
}
```

In this example:
- **Plugin Created**: Since `strip_appci = true` and there are routes matching `/dxo` pattern (user-route), a single post-function plugin instance is created at the service level
  - External path: `/dxo/users/123`
  - Transformed to: `/users/123`
  - Applies to all matching routes
- **Non-matching routes**: Routes like health-route that don't match the AppCI pattern are handled by standard Kong Gateway routing without AppCI stripping

### Regex Routes

Regex routes are fully supported. The Lua-based post-function plugin processes all matching routes using a common transformation logic.

```hcl
kong_gateway_service = {
  common = {
    env    = "dev"
    domain = "DataAnalytics"
    svc_app_ci = "CPR"
    region = "us-east-1"
  }
  
  service_config = {
    name        = "template-api"
    host        = "backend.internal.com"
    strip_appci = true  # Applies to both standard and regex routes
    
    routes = {
      # Regex route
      retrieve-request = {
        name    = "Retrieve Request"
        paths   = ["~/cpr/template/RetrieveRequest/(?<requestid>[^#?/]+)$"]
        methods = ["GET"]
      }
      
      # Regex route with multiple path segments
      user-orders = {
        name    = "User Orders"
        paths   = ["~/cpr/users/(?<userid>[0-9]+)/orders/(?<orderid>[a-z0-9]+)$"]
        methods = ["GET"]
      }
      
      # Standard route
      standard-route = {
        name    = "Standard Route"
        paths   = ["/cpr/customers"]
        methods = ["GET"]
      }
    }
  }
}
```

**Transformation Behavior:**
- External: `https://api.example.com/cpr/template/RetrieveRequest/12345`
- Matches regex: `~/cpr/template/RetrieveRequest/(?<requestid>[^#?/]+)$`
- Lua script strips `/cpr` prefix
- Transformed path: `/template/RetrieveRequest/12345`
- Proxied to backend: `https://backend.internal.com/template/RetrieveRequest/12345`

---

## How It Works

### Plugin Creation and Scope

Unlike traditional request-transformer plugins that apply at the route level, the post-function plugin for AppCI stripping:

1. **Service-Level Creation**: A single plugin instance is created at the service level (not per route)
2. **Conditional Creation**: The plugin is only created when:
   - `strip_appci` is set to `true` at the service level
   - At least one route exists with a path starting with `/${svc_app_ci}` or `~/${svc_app_ci}` (case-insensitive)
3. **Single Instance**: Exactly one plugin instance handles all matching routes, reducing configuration overhead
4. **Access Phase**: The plugin runs during Kong's access phase, before the request is proxied to the upstream service

### Path Transformation Logic

The post-function plugin uses Lua scripting to process incoming request paths. The transformation logic:

1. **Identifies the AppCI prefix** in the request path by finding the first two slashes (`/app_ci/`)
2. **Extracts the path after the prefix** (everything after the second `/`)
3. **Replaces the request path** for the upstream service call
4. **Handles edge cases**:
   - Empty paths default to `/`
   - Ensures paths start with `/` for proper upstream routing

The Lua script executes during the access phase for all matching routes, providing consistent path transformation across your service.

### Automatic Plugin Instance Naming

When a post-function plugin is created, it follows this naming convention:
```
{svc_app_ci}-{standardized_service_name}-postFunction-svc-plugin
```

Example: `DXO-user-api-postFunction-svc-plugin`

This naming convention makes it easy to identify AppCI-stripping plugins in your Kong Gateway configuration.

---

## Configuration Parameters

| Parameter         | Required | Type    | Scope   | Default | Description |
|------------------|----------|---------|---------|---------|-------------|
| `strip_appci`    | No       | bool    | Service | `false` | Enables the post-function plugin for AppCI prefix stripping. When enabled, creates a single plugin instance at the service level if at least one route's path starts with `/${svc_app_ci}` or `~/${svc_app_ci}`. |
| `svc_app_ci`     | Yes*     | string  | Common  | *(none)* | **Required when `strip_appci` is true**. The service-level Application Component Identifier used to match and transform route paths. Matching is case-insensitive. |

*`svc_app_ci` must be provided in the `common` configuration if `strip_appci` is set to `true`.

---

## Validation Rules

The module enforces the following validation rules to prevent misconfigurations:

1. **svc_app_ci Required**: If `strip_appci` is set to `true`, the `svc_app_ci` must be provided in the common configuration and must not be empty.
   
   ```
   Error: strip_appci is enabled but svc_app_ci is not provided
   ```

2. **Path Pattern**: Routes must have at least one path defined to be evaluated for plugin application.

3. **Case Handling**: AppCI matching is case-insensitive (using `lower()` function), ensuring `/DXO`, `/dxo`, and `/Dxo` all match when `svc_app_ci = "dxo"`.

4. **Plugin Creation**: The post-function plugin is only created if:
   - `strip_appci = true`
   - At least one route has a path starting with `/${svc_app_ci}` or `~/${svc_app_ci}`

---

## Advanced Configuration

### Multiple Routes with Mixed Patterns

You can have a service with routes matching different patterns. The post-function plugin applies its transformation logic to all routes whose paths start with the AppCI prefix:

```hcl
service_config = {
  name        = "mixed-api"
  host        = "backend.internal.com"
  strip_appci = true
  
  routes = {
    # Plugin applies - path starts with /dxo
    api-route = {
      name       = "API Route"
      paths      = ["/dxo/api"]
      methods    = ["GET"]
    }
    
    # Plugin applies - path starts with /dxo (regex)
    admin-route = {
      name       = "Admin Route"
      paths      = ["~/dxo/admin/(?<id>[0-9]+)"]
      methods    = ["POST"]
    }
    
    # Plugin does not apply - path doesn't start with /dxo
    status-route = {
      name       = "Status Route"
      paths      = ["/status"]
      methods    = ["GET"]
    }
    
    # Plugin does not apply - path doesn't start with /dxo
    metrics-route = {
      name       = "Metrics Route"
      paths      = ["/metrics"]
      methods    = ["GET"]
    }
  }
}
```

**Plugin Behavior:**
- The single post-function plugin instance processes requests for `api-route` and `admin-route`
- `status-route` and `metrics-route` use standard Kong Gateway routing without path transformation
- All routes within the same service can coexist with different routing patterns

### Plugin Naming and Tagging

The automatically created post-function plugin follows this naming convention:
```
{svc_app_ci}-{standardized_service_name}-postFunction-svc-plugin
```

Example plugin name: `DXO-user-api-postFunction-svc-plugin`

Each plugin instance is automatically tagged with:
- `domain` (if provided in common configuration)
- `svc_app_ci` (Service-level Application Component Identifier)
- `kong-gateway` (standard tag)
- `post-function` (plugin type identifier)

---

## Behavior Notes

1. **Case Sensitivity**: AppCI matching is case-insensitive (using `lower()` function)
2. **Path Requirement**: Only routes with at least one path defined are evaluated for matching
3. **First Path Only**: For routes with multiple paths, only the first path is checked against the AppCI pattern
4. **Empty Path Handling**: Path transformation ensures the result always starts with `/`; empty results default to `/`
5. **Scope**: Plugin is created and applied at the service level, processing all matching routes
6. **Single Instance**: Only one plugin instance is created per service, regardless of how many routes match
7. **Automatic Management**: Plugin lifecycle is fully managed by Terraform - no manual intervention needed
8. **Lua-Based**: The transformation uses Lua scripting for consistent, reliable path processing
9. **Access Phase**: Plugin runs during Kong's access phase, before upstream proxying
10. **No Configuration Overrides**: Unlike request-transformer plugins, the post-function plugin doesn't require per-route transformer_uri configuration

---

## When NOT to Use

Do not enable `strip_appci` if:
- Your backend services expect the AppCI prefix in the path
- Your routes don't follow the `/${svc_app_ci}/path` or `~/${svc_app_ci}/pattern` convention
- You need complex URI manipulation beyond simple prefix stripping (consider custom Lua plugins instead)
- The AppCI identifier is not the first path segment in your routes

For more advanced transformations, consider using custom pre-function or post-function plugins with specialized Lua scripts.

---

## Troubleshooting

### Plugin Not Creating

**Problem**: `strip_appci` is `true` but no plugin is created

**Possible Causes**:
1. No routes have paths starting with `/${svc_app_ci}` or `~/${svc_app_ci}`
   - Check: Do any of your route paths begin with `/dxo`, `~/dxo`, `/esd`, `~/esd`, etc.?
2. `svc_app_ci` is not provided or is empty
   - Check: Is `svc_app_ci` defined in your `common` configuration and non-empty?
3. No routes are defined in the service
   - Check: Does your service have at least one route defined?
4. Case mismatch
   - Note: Matching is case-insensitive, but verify your route paths use the correct AppCI identifier

**Solution**: Verify that:
- `strip_appci = true` is set
- `svc_app_ci` is provided and non-empty in common configuration
- At least one route path starts with the AppCI identifier
- Route paths are properly formatted

### Paths Not Being Stripped

**Problem**: Request paths are not being transformed as expected

**Possible Causes**:
1. The route path doesn't start with the AppCI identifier
   - Example: `strip_appci = true`, `svc_app_ci = "dxo"`, but route path is `/api/users` instead of `/dxo/api/users`
2. The plugin was not created because no routes matched the pattern
   - Check Kong Gateway logs to confirm plugin creation

**Solution**: 
1. Verify route paths begin with the AppCI identifier: `/dxo/...` or `~/dxo/...`
2. Check Kong Gateway control plane to confirm the plugin instance exists
3. Review request logs to see the incoming path and plugin behavior

### Routes with Non-AppCI Paths Not Working

**Problem**: Routes that don't start with the AppCI prefix are not receiving traffic

**Expected Behavior**: This is by design. Routes not matching the AppCI pattern use standard Kong Gateway routing without path transformation.

**Solution**: Verify that:
- Non-matching routes are properly configured
- Upstream services are reachable at the expected paths
- No other plugins are interfering with request routing

### Plugin Lifecycle Issues

**Problem**: Plugin is not being updated or removed when configuration changes

**Solution**: Ensure Terraform state is properly synchronized:
```bash
terraform apply  # To create/update the plugin
terraform destroy  # To remove the plugin
```

The plugin lifecycle is automatically managed by Terraform.

---

## Related Configuration

- [Routes Config](routes-config.md) - Learn about route configuration
- [Gateway Service Config](gateway-service-config.md) - Complete service configuration reference
- [Common Settings](common-settings.md) - AppCI and other common parameters
- [Post-Function Plugin](post-function-plugin.md) - Understanding Kong post-function plugins
- [Pre-Function Plugin](pre-function-plugin.md) - For custom request processing logic

---

## Migration Guide

If you're upgrading from the previous Request Transformer Advanced plugin implementation to the new Post-Function plugin approach:

1. **Remove transformer_uri Fields**: The post-function plugin doesn't use per-route `transformer_uri` configuration. Remove these fields from your route definitions:
   ```hcl
   # OLD - Remove these
   route = {
     paths           = ["~/dxo/api/(?<id>[0-9]+)"]
     transformer_uri = "/api/$1"  # DELETE THIS LINE
   }
   
   # NEW - Simpler configuration
   route = {
     paths = ["~/dxo/api/(?<id>[0-9]+)"]
   }
   ```

2. **Update to use svc_app_ci**: The new implementation uses `svc_app_ci` instead of `app_ci`:
   ```hcl
   # OLD
   common = {
     app_ci = "DXO"
   }
   
   # NEW
   common = {
     svc_app_ci = "DXO"
   }
   ```

3. **Enable strip_appci**: Ensure your service has the `strip_appci` flag enabled:
   ```hcl
   service_config = {
     strip_appci = true  # Enable the post-function plugin
   }
   ```

4. **Test Gradually**: 
   - Enable on non-production environments first
   - Verify that request paths are correctly transformed
   - Check upstream service logs to confirm expected paths

5. **Monitor Behavior**: 
   - Watch Kong Gateway control plane logs
   - Verify upstream services receive requests with expected paths
   - Confirm no double-transformation or path stripping issues

---

## Example: Complete Service with strip_appci

```hcl
kong_gateway_service = {
  common = {
    env    = "dev"
    domain = "OperationsTechnology"
    svc_app_ci = "DXO"  # Service-level AppCI identifier
    region = "us-east-1"
  }
  
  service_config = {
    name        = "customer-api"
    host        = "customer-service.internal.example.com"
    port        = 443
    protocol    = "https"
    strip_appci = true  # Enable post-function plugin for AppCI stripping
    
    routes = {
      # Standard route - transforms /dxo/customers/* to /customers/*
      customers = {
        name    = "Customers Route"
        paths   = ["/dxo/customers"]
        methods = ["GET", "POST", "PUT", "DELETE"]
      }
      
      # Standard route - transforms /dxo/orders/* to /orders/*
      orders = {
        name    = "Orders Route" 
        paths   = ["/dxo/orders"]
        methods = ["GET", "POST"]
      }
      
      # Regex route - post-function plugin handles the transformation
      customer-lookup = {
        name    = "Customer Lookup by ID"
        paths   = ["~/dxo/customers/(?<customerId>[0-9]+)$"]
        methods = ["GET"]
      }
      
      # Regex route with multiple path segments
      order-items = {
        name    = "Order Items"
        paths   = ["~/dxo/orders/(?<orderId>[a-z0-9-]+)/items/(?<itemId>[0-9]+)$"]
        methods = ["GET", "PUT", "DELETE"]
      }
      
      # Non-matching route - passes through unchanged, no plugin applied
      health = {
        name    = "Health Check"
        paths   = ["/health"]
        methods = ["GET"]
      }
    }
    
    plugins = [
      {
        name    = "rate-limiting"
        enabled = true
        scope   = "service"
        rate_limiting_config = {
          rate_limit_per_second = 100
        }
      }
    ]
  }
}
```

### Transformation Behavior:

**Standard Routes** (automatically transformed):
- `/dxo/customers/*` → `/customers/*`
- `/dxo/orders/*` → `/orders/*`

**Regex Routes** (Lua-processed):
- `~/dxo/customers/12345` → `/customers/12345`
- `~/dxo/orders/abc-123/items/456` → `/orders/abc-123/items/456`

**Non-Matching Routes** (standard Kong Gateway routing):
- `/health` → `/health` (no transformation)

### Plugin Details:

- **Single Plugin Instance**: One post-function plugin is created at the service level
- **Plugin Name**: `DXO-customer-api-postFunction-route-plugin`
- **Plugin Scope**: Service-level, processing all matching routes
- **Execution Phase**: Access phase (before upstream proxying)
- **Applies To**: All routes with paths starting with `/dxo` or `~/dxo`
- **Rate Limiting**: Applies to all routes at the service level
- **Tags**: `OperationsTechnology`, `DXO`, `kong-gateway`, `post-function`
