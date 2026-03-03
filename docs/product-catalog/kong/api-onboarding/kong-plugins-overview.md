---
title: Kong Plugins Overview
tags:
  - Kong
  - Plugins
  - Product Catalog
---

## Kong Gateway Plugins Catalog

Explore all available Kong Gateway plugins, their configuration guides, and best practices. Click any card below to view detailed documentation for each plugin.

<div class="grid cards" markdown>

-   :fontawesome-solid-shield-halved:{ .lg .middle .text-blue } **Access Control List (ACL)**

    ---

    Restrict access to services/routes based on consumer group IDs.

    [ACL Plugin](acl-plugin.md){ .md-button .md-button--primary }

-   :fontawesome-solid-user-lock:{ .lg .middle .text-purple } **OpenID Connect**

    ---

    Add authentication via OpenID Connect protocol (OAuth 2.0 flows).

    [OpenID Connect](openid-connect-plugin.md){ .md-button .md-button--primary }

-   :fontawesome-solid-gauge-high:{ .lg .middle .text-orange } **Rate Limiting**

    ---

    Limit requests per time period to control traffic. Includes advanced options for granular control.

    [Rate Limiting Plugins](rate-limiting-plugins.md){ .md-button .md-button--primary }

-   :fontawesome-solid-flask:{ .lg .middle .text-teal } **Canary**

    ---

    Route traffic to canary versions for gradual rollouts and testing.

    [Canary Plugin](canary-plugin.md){ .md-button .md-button--primary }

-   :fontawesome-solid-cloud:{ .lg .middle .text-indigo } **Proxy Cache Advanced**

    ---

    Response caching with Redis/memory strategies and customization.

    [Proxy Cache Advanced](proxy-cache-advanced-plugin.md){ .md-button .md-button--primary }

-   :fontawesome-solid-code:{ .lg .middle .text-green } **Pre-Function**

    ---

    Run custom Lua code before requests reach upstream services.

    [Pre-Function](pre-function-plugin.md){ .md-button .md-button--primary }

-   :fontawesome-solid-code-branch:{ .lg .middle .text-green } **Post-Function**

    ---

    Run custom Lua code after upstream response.

    [Post-Function](post-function-plugin.md){ .md-button .md-button--primary }

-   :fontawesome-brands-aws:{ .lg .middle .text-yellow } **AWS Lambda**

    ---

    Invoke AWS Lambda functions as part of request/response flow.

    [AWS Lambda](aws-lambda-plugin.md){ .md-button .md-button--primary }

-   :fontawesome-solid-route:{ .lg .middle .text-red } **Route-by-Header**

    ---

    Route traffic based on request header values (Enterprise-only).

    [Route-by-Header](route-by-header-plugin.md){ .md-button .md-button--primary }

-   :fontawesome-solid-bolt:{ .lg .middle .text-red } **Circuit Breaker**

    ---

    Protect services by detecting failures and preventing cascading issues.

    [Circuit Breaker](circuit-breaker.md){ .md-button .md-button--primary }

-   :fontawesome-solid-ghost:{ .lg .middle .text-yellow } **Pacman**

    ---

    Legacy plugin for authentication and authorization.

    [Pacman Plugin](pacman-plugin.md){ .md-button .md-button--primary }

-   :fontawesome-solid-arrows-rotate:{ .lg .middle .text-cyan } **Request Transformer Advanced**

    ---

    Automatically strip AppCI prefixes from URI paths before proxying to upstream.

    [Request Transformer Advanced](request-transformer-advanced-plugin.md){ .md-button .md-button--primary }

-   :fontawesome-solid-list:{ .lg .middle .text-gray } **Complete Sample Example**

    ---

    See a full plugins block with real values for reference.

    [Complete Sample Example](plugin-complete-sample.md){ .md-button .md-button--primary }

</div>

---
!!! info "💡 Need help?"
    For general plugin configuration structure, see [Gateway Service Plugin Config](gateway-service-plugin-config.md). For real-world examples, check the [auto.tfvars sample](https://github.com/United-Airlines-Org/ual-kong-default-structure-template/blob/main/iac_tf/kong/gateway-service/sample-services/dev/auto.tfvars).
