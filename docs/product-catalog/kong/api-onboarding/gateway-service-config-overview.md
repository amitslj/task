---
title: Gateway Service Overview
tags:
  - Kong
  - Gateway Service
  - Product Catalog
---

# Kong Gateway Service Overview

Welcome! This page visually guides you through all major Kong Gateway configuration topics for API onboarding. Use the cards below to quickly access documentation, best practices, and sample configs.

<div class="grid cards" markdown>

- :fontawesome-solid-shield-halved:{ .lg .middle .text-blue } **Prerequisites**  
  Requirements before configuring Kong Gateway services and plugins.  
  [API Onboarding Prerequisites](./pre-requisite.md){ .md-button .md-button--primary }

- :fontawesome-solid-server:{ .lg .middle .text-green } **Service Config**  
  Define service properties: name, path, port, protocol, upstreams.  
  [Service Config](./gateway-service-config.md){ .md-button .md-button--primary }

- :fontawesome-solid-route:{ .lg .middle .text-orange } **Routes**  
  Configure how client requests are matched and forwarded to services.  
  [Routes](./gateway-service-config.md#step-3-set-up-routes){ .md-button .md-button--primary }

- :fontawesome-solid-diagram-project:{ .lg .middle .text-teal } **Upstreams**  
  Backend targets for traffic routing and load balancing.  
  [Upstreams](./gateway-service-config.md#step-4-set-up-upstream){ .md-button .md-button--primary }

- :fontawesome-solid-plug:{ .lg .middle .text-purple } **Plugins**  
  Middleware features for authentication, rate-limiting, caching, etc.  
  [Kong Plugins Overview](./kong-plugins-overview.md){ .md-button .md-button--primary }

- :fontawesome-solid-globe:{ .lg .middle .text-indigo } **Dev Portal Publishing**  
  Publish APIs and specs to the Kong Dev Portal, including access control and approval workflows.  
  [Dev Portal Config](./dev-portal-config.md){ .md-button .md-button--primary }

- :fontawesome-solid-certificate:{ .lg .middle .text-yellow } **Certificates & SNI**  
  Secure your services with SSL certificates and SNI mappings.  
  [Certificates & SNI Config](./certificates-sni-config.md){ .md-button .md-button--primary }

- :fontawesome-solid-file-contract:{ .lg .middle .text-gray } **OpenAPI Spec Linting**  
  Automated linting for OpenAPI specifications in the gateway pipeline.  
  [OpenAPI Spec Linting](./open-spec-linting.md){ .md-button .md-button--primary }

- :fontawesome-solid-list:{ .lg .middle .text-blue } **Complete Example**  
  A full example structure for Kong Gateway service configuration, matching the `auto.tfvars` format.  
  [Complete Sample Example](./complete-sample.md){ .md-button .md-button--primary }

</div>
