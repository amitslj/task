<!-- Kong Gateway Service Configuration Documentation -->

# Gateway Service Config Overview

See below for a summary and visual overview of Kong Gateway service configuration. For details, see [Gateway Service Config](gateway-service-config.md).

---

## Prerequisites

Before configuring Kong Gateway services, review the [API Onboarding Prerequisites](pre-requisite.md) for required setup, permissions, and dependencies.

---

# Kong Gateway Service Config

## 1. Introduction

Before you begin, review the [Prerequisites](../pre-requisite.md) for onboarding Kong Gateway services and plugins.

This document provides step-by-step instructions for onboarding refactored **Kong Gateway services** using **Terraform modules**.  
The guide follows the exact structure and format of the provided `auto.tfvars` file to ensure consistency in your Kong Gateway configuration.

---
## 2. Setting Up Gateway Services

---
### ✅ Step 1: Configure Common Settings

The first section in your `auto.tfvars` file defines the common settings for your Kong Gateway service:

```hcl
kong_gateway_service = {
  common = {
    env    = "dev"
    domain = "OperationsTechnology"
    svc_app_ci = "BJR"    # app_ci corresponding to the backend service
    gw_app_ci  = "ETM"    # app_ci corresponding to the kong gateway deployment
    region = "us-east-1"
  }
  service_config = {
    # Service configuration continues here...
  }
}
```

**📋 Common Field Descriptions**<br>

| Field        | Required | Type    | Description                                         | Example Value   |
|--------------|----------|---------|-----------------------------------------------------|-----------------|
| `env`        | ✅       | String  | Environment identifier                              | `dev`           |
| `domain`     | ✅       | String  | Domain grouping for the service                     | `operationstechnology` |
| `svc_app_ci` | ✅       | String  | Application identifier for the backend service      | `BJR`           |
| `gw_app_ci`  | ✅       | String  | Application identifier for Kong gateway             | `ETM`           |
| `region`     | ✅       | String  | AWS region where the service will be deployed       | `us-east-1`     |

> **Important Validation Rules:**
> - The `domain` value must be different from both `svc_app_ci` and `gw_app_ci` values.
> - The `domain` value must be different from the `app_ci` value when using the legacy app_ci field.
> - The `svc_app_ci` and `gw_app_ci` values can be identical (e.g., when the same team owns both the API and gateway).

---
### ✅ Step 2: Configure Services

The `service_config` block defines the core properties of your Kong Gateway service:

```hcl
service_config = {
  name             = "httpbin-service"
  path             = "/"
  port             = 443
  protocol         = "https"
  enabled          = true
  description      = "HTTPBin service"
  primary_upstream = "httpbin-upstream"
  # Additional configurations continue here...
  # upstream_config = {}
  # routes = {}
  # plugins = []
  # dev_portal_config = {}
}
```

| Field             | Description                                             |
|------------------|---------------------------------------------------------|
| `name`           | Unique identifier for the service                       |
| `path`           | Base path for the service                               |
| `port`           | Port number for service traffic                         |
| `protocol`       | Protocol used for communication (`http` / `https`)      |
| `enabled`        | Flag to enable or disable the service                   |
| `description`    | Human-readable description                              |
| `host` | Host, where this proxy service will redirect traffic          |

### 🛣️ Step 3: Set Up Routes

Configure routes to define how client requests are sent to your services:

```hcl
routes = {
  "httpbin-route" = {
    name       = "httpbin-route"
    paths      = ["/httpbin"]
    methods    = ["GET"]
    hosts      = ["httpbin.example.com"]
    protocols  = ["https","http"]
    strip_path = false
  }
  "other-route" = {
    name       = "other-route"
    paths      = ["/other"]
    methods    = ["POST"]
    hosts      = ["httpbin.example.com"]
    protocols  = ["https","http"]
    strip_path = false
  }
}
```
### 🔑 Key Route Parameters

#### 📌 Basic Properties
- **`name`**: Unique identifier for the route.
- **`paths`**: List of URL paths that should match the request.
- **`methods`**: HTTP methods to match (e.g., `GET`, `POST`, `PUT`, `DELETE`).
- **`hosts`**: Domain names that this route applies to.
- **`protocols`**: Supported protocols such as `http`, `https`, `grpc`, `grpcs`, `tcp`, or `tls`.

#### ⚙️ Request Handling
- **`strip_path`**: Determines whether to remove the matched path prefix before forwarding the request (`true` or `false`).
- **`headers`**: Request headers that must be present to match the route.

---
### 🏗️ Step 4: Set Up Upstream

Configure upstreams to define how Kong forwards requests to your backend services.

> **Note:** Always add `:443` with your host name. If omitted, Kong defaults to port `8000`.

```hcl
upstream_config = [
  {
    name = "my-rbh-hostname"
    upstream_targets = [
      {
        target = "HOST_NAME:443"
        weight = 100
      }
    ]
  },
  {
    name = "special-upstream"
    upstream_targets = [
      {
        target = "HOST_NAME:443"
        weight = 100
      }
    ]
  }
]
```

#### 🔑 Key Parameters

**Basic Properties:**

- **`name`**: Unique identifier for the upstream. Used for routing or plugins (e.g., route-by-header).
- **`upstream_targets`**: List of backend targets (`host:port`) that receive traffic for this upstream.

**Target Configuration (inside `upstream_targets`):**

- **`target`**: Hostname and port of the backend service (e.g., `rbh-target-host:8080`).
- **`weight`**: Load balancing weight for this target. Higher values receive more traffic (default: `100`).
- **`tags`**: *(Optional)* List of strings to categorize or filter targets (e.g., `["primary"]`, `["canary"]`).

**Healthchecks Configuration:**

- **`active`**: Configuration for active health checks that Kong performs periodically
  - **`healthy`**: Settings for marking targets as healthy
    - **`http_statuses`**: HTTP status codes considered healthy (e.g., `[200, 302]`)
    - **`successes`**: Number of successes needed to mark as healthy
    - **`interval`**: Frequency of active health checks in seconds
  - **`unhealthy`**: Settings for marking targets as unhealthy
    - **`http_statuses`**: HTTP status codes considered unhealthy (e.g., `[500, 503]`)
    - **`interval`**: Frequency of checks when in unhealthy state
    - **`http_failures`**: Number of HTTP failures needed to mark as unhealthy
    - **`timeouts`**: Number of timeouts needed to mark as unhealthy

- **`passive`**: Configuration for passive health checks based on actual traffic
  - **`healthy`**: Settings for marking targets as healthy
    - **`http_statuses`**: HTTP status codes considered healthy
    - **`successes`**: Number of successes needed to mark as healthy
  - **`unhealthy`**: Settings for marking targets as unhealthy
    - **`http_statuses`**: HTTP status codes considered unhealthy
    - **`http_failures`**: Number of HTTP failures needed to mark as unhealthy

---
### 🔄 Step 5: Configure Circuit Breakers Using Healthchecks

Circuit breakers in Kong Gateway enhance system reliability by detecting and isolating failing backend services, preventing cascading failures across your infrastructure. Unlike traditional plugins, Kong implements circuit breaking through its **health check subsystem**, which is configured as part of the upstream targets. This approach allows Kong to monitor the health of upstream services and dynamically route traffic away from unhealthy targets, ensuring high availability and resilience.

## Configuration Example

Below is an example of how to configure circuit breakers using health checks within an upstream configuration in Kong. 

```hcl
upstream_config = [
  {
    name = "my-service-upstream"
    upstream_targets = [
      {
        target = "backend-host.example.com:443"
        weight = 100  # Weight for load balancing (higher = more traffic)
      }
    ]
    healthchecks = {
      active = {
        healthy = {
          http_statuses = [200, 302]  # HTTP status codes indicating a healthy target
          successes     = 1           # Number of consecutive successful checks to mark as healthy
          interval      = 5           # Interval (seconds) between active health checks (0 = disabled)
        }
        unhealthy = {
          http_statuses = [500, 503]  # HTTP status codes indicating an unhealthy target
          interval      = 5           # Interval (seconds) for checking unhealthy targets
          http_failures = 1           # Number of HTTP failures to mark target as unhealthy
          timeouts      = 1           # Number of timeouts to mark target as unhealthy
        }
        type           = "http"       # Protocol for health checks (http, https, or tcp)
        http_path      = "/health"    # Endpoint for HTTP health checks (e.g., a health endpoint exposed by the service)
        timeout        = 1            # Timeout (seconds) for each health check request
        concurrency    = 10           # Number of concurrent health check probes
        headers        = {           # Optional custom headers for health check requests
          "X-Health-Check" = ["Kong"]
        }
      },
      passive = {
        healthy = {
          http_statuses = [200, 201]  # HTTP status codes indicating a healthy target in production traffic
          successes     = 3           # Number of consecutive successes to restore a broken circuit
        }
        unhealthy = {
          http_statuses = [500, 503]  # HTTP status codes indicating an unhealthy target
          http_failures = 3           # Number of HTTP failures to break the circuit
          tcp_failures  = 3           # Number of TCP connection failures to break the circuit
          timeouts      = 3           # Number of timeouts to break the circuit
        }
      },
      threshold = 0                   # Minimum % of healthy targets required (0 = use default behavior)
    }
  }
]
```

#### ⚙️ Key Circuit Breaker Parameters

**Active Health Checks (Proactive testing)**:
- `interval`: How often Kong sends health check requests (in seconds)
- `http_failures`: Number of HTTP failures needed to open the circuit
- `timeouts`: Number of request timeouts needed to open the circuit
- `http_path`: Path to use for health check requests
- `timeout`: Maximum time for health check responses

**Passive Health Checks (Real traffic monitoring)**:
- `http_failures`: Number of HTTP failures in real traffic to open the circuit
- `tcp_failures`: Number of TCP connection failures to open the circuit 
- `timeouts`: Number of request timeouts in real traffic to open the circuit
- `successes`: Number of successful requests needed to close the circuit

#### How Circuit Breaking Works

Kong’s circuit breaker mechanism leverages both **active** and **passive** health checks to monitor upstream targets and manage traffic routing. Here’s how it works:

1. **Active Health Checks**:
   - Kong proactively sends periodic health check requests to each upstream target (e.g., HTTP GET requests to `/health`).
   - If a target fails to meet the `healthy` criteria (e.g., returns a non-200/302 status or times out), it is marked as unhealthy based on the `unhealthy` criteria (e.g., `http_failures` or `timeouts`).
   - Once marked unhealthy, Kong stops routing traffic to that target, effectively "breaking the circuit."
   - Kong continues monitoring the target and restores it to the routing pool when it meets the `healthy` criteria again (e.g., one successful check with a 200/302 status).
   - **Key Consideration**: Active health checks are resource-intensive. Adjust the `interval` and `concurrency` settings to balance monitoring frequency with system performance.

2. **Passive Health Checks**:
   - Kong monitors real production traffic to detect unhealthy targets without sending additional requests.
   - If a target fails based on the `unhealthy` criteria (e.g., returns 500/503 errors or experiences timeouts for a specified number of requests), Kong marks it as unhealthy and stops routing traffic to it.
   - The circuit remains "open" (i.e., traffic is blocked) until the target meets the `healthy` criteria through production traffic (e.g., three consecutive successful responses with 200/201 status codes).
   - **Key Consideration**: Passive health checks rely on actual traffic, so they are less resource-intensive but may take longer to detect issues if traffic volume is low.

3. **Threshold**:
   - The `threshold` parameter specifies the minimum percentage of healthy targets required for the upstream to be considered operational. Setting it to `0` allows Kong to use its default behavior, which typically requires at least one healthy target for routing to continue.
   - If all targets become unhealthy and the threshold is not met, Kong may return an error (e.g., 503 Service Unavailable) to clients, depending on your configuration.

#### Additional Configuration Details

- **Health Check Types**:
  - Kong supports `http`, `https`, and `tcp` health checks. Use `http` or `https` for services with health endpoints, and `tcp` for simpler connection checks (e.g., ensuring a port is open).
  - For HTTP/HTTPS checks, ensure the `http_path` points to a reliable health endpoint that returns appropriate status codes (e.g., `/health` or `/status`).

- **Custom Headers**:
  - You can include custom headers in active health check requests (e.g., `X-Health-Check: Kong`) to differentiate them from regular traffic or to satisfy backend authentication requirements.

- **Timeout and Interval Tuning**:
  - The `timeout` parameter controls how long Kong waits for a health check response. Set it low (e.g., 1-2 seconds) for fast detection of failures, but ensure it’s realistic for your backend’s response time.
  - The `interval` for active checks determines how frequently Kong probes targets. Shorter intervals (e.g., 5 seconds) detect failures faster but increase load on both Kong and the backend.

- **Load Balancing Integration**:
  - Circuit breakers work in tandem with Kong’s load balancing. When a target is marked unhealthy, its `weight` is effectively ignored, and traffic is redistributed to healthy targets based on their weights.
  - Ensure your `upstream_targets` have appropriate weights to control traffic distribution when some targets are unhealthy.

- **Recovery Behavior**:
  - Once a target is marked unhealthy, Kong continues to monitor it via active or passive checks. The `healthy.successes` parameter (e.g., 1 for active, 3 for passive) determines how many successful responses are needed to restore the target.
  - Be cautious with low `successes` values, as transient successes could prematurely restore a still-unstable target.

#### Best Practices

1. **Balance Sensitivity and Stability**:
   - Set `http_failures`, `tcp_failures`, and `timeouts` to values that avoid false positives (e.g., marking a target unhealthy due to a single failure) while still detecting real issues quickly. For example, `3` is a common choice for passive checks to account for occasional network glitches.
   - Similarly, set `successes` high enough to ensure a target is truly stable before restoring it (e.g., `3` for passive checks).

2. **Use Both Active and Passive Checks**:
   - Combine active and passive health checks for robust monitoring. Active checks proactively detect issues, while passive checks leverage real traffic to catch problems that might not appear in synthetic checks.

3. **Monitor Backend Health Endpoints**:
   - Ensure your backend services expose a reliable `/health` endpoint that accurately reflects their status. Avoid endpoints that are too slow or return ambiguous status codes.

4. **Test Configurations in Staging**:
   - Before deploying health check configurations in production, test them in a staging environment to validate thresholds and intervals. Misconfigured health checks can lead to unnecessary circuit breaking or missed failures.

5. **Logging and Monitoring**:
   - Kong health check status can be monitored via the Gateway dataplane logs available in Dynatrace which will provide additional insight into behaviour and potential issues. 

#### Troubleshooting Tips

- **Target Marked Unhealthy Unexpectedly**:
  - Check the backend’s health endpoint for intermittent failures or slow responses.
  - Increase `http_failures`, `tcp_failures`, or `timeouts` to make the circuit breaker less sensitive to transient issues.
  - Verify that the `http_path` and `http_statuses` align with your backend’s behavior.

- **Target Not Recovering**:
  - Ensure the `healthy.successes` value is achievable based on the backend’s response patterns.
  - Check the `interval` for active checks to ensure Kong is probing frequently enough.

- **No Traffic to Healthy Targets**:
  - Verify that the `threshold` is set appropriately (e.g., `0` or a low percentage) to allow traffic even if some targets are unhealthy.
  - Confirm that `upstream_targets` have non-zero weights and are correctly configured.

- **High Resource Usage**:
  - If active health checks are overloading your system, increase the `interval` or reduce `concurrency` to lower the probe frequency.

#### Relevant Documentation

For more details on configuring upstreams and health checks in Kong Gateway, refer to [Kong Health Checks Documentation](https://docs.konghq.com/gateway/latest/admin-api/healthchecks).


---
### 🧩 Step 6: Add Plugins

Enhance your Kong Gateway services with middleware functionality such as authentication, rate-limiting by configuring plugins. Plugins can be attached to:

- **Services**
- **Routes**

📘 For a complete step-by-step guide on how to add plugins to gateway services, refer to:

> **Related:** [Kong Plugins Overview](kong-plugins-overview.md)

---
### ✅ Step 7: Complete Example Structure

The complete structure follows the exact format shown in [auto.tfvars](https://github.com/United-Airlines-Org/ual-kong-default-structure-template/blob/main/iac_tf/kong/gateway-service/sample-services/dev/auto.tfvars) file:

**Example 1:**
```hcl
kong_gateway_service = {
  common = {
    env    = "dev"
    domain = "OperationsTechnology"
    svc_app_ci = "DXO"    # app_ci corresponding to the backend service
    gw_app_ci  = "DXO"    # app_ci corresponding to the kong gateway deployment
  }
  service_config = {
    name             = "httpbin-service"
    path             = "/"
    port             = 443
    protocol         = "https"
    enabled          = true
    description      = "HTTPBin service"
    primary_upstream = "httpbin-upstream"
    upstream_config  = { ... }
    routes           = { ... }
    plugins          = [ ... ]
  }
}
```

**Example 2:**
```hcl
kong_gateway_service = {
  common = {
    env    = "dev"
    domain = "OperationsTechnology"
    svc_app_ci = "BJR"    # app_ci corresponding to the backend service
    gw_app_ci  = "ETM"    # app_ci corresponding to the kong gateway deployment
  }
  service_config = {
    name             = "httpbin-service"
    path             = "/"
    port             = 443
    protocol         = "https"
    enabled          = true
    description      = "HTTPBin service"
    primary_upstream = "httpbin-upstream"
    upstream_config  = { ... }
    routes           = { ... }
    plugins          = [ ... ]
  }
}
```

---
### ✅ Step 8: Dev Portal Publishing

See [Dev Portal Config](dev-portal-config.md) for details on publishing APIs and specs to the Kong Dev Portal, including access control and approval workflows.

---
### 🔍 Step 9: Open Spec Linting

See [OpenAPI Spec Linting](open-spec-linting.md) for details on automated linting of OpenAPI specifications in the Gateway Service pipeline.

---
### 🔐 Step 10: Advanced Features (Certificates and SNIs)

See [Certificates & SNI Config](certificates-sni-config.md) for details on configuring certificates and SNI mappings for secure connections.
