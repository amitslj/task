---
title: kong
tags:
  - ACE Platform Engineering
  - Product Catalog
  - Kong
---

<div style="background-color:#ffcccc; color:#660000; padding:12px 18px; border-radius:6px; font-size:16px; margin-bottom:20px;">
  <strong>🚨 Important:</strong> Teams preparing for production deployments should review the new 
  <a href="/product-catalog/kong/release-strategy/" style="color:#660000; font-weight:bold; text-decoration:underline;">Release Strategy</a> 
  and 
  <a href="/product-catalog/kong/pin-module-versions/" style="color:#660000; font-weight:bold; text-decoration:underline;">Module Versioning</a> 
  pages.
</div>

<p align="center">
  <img src="./Images/latestkong.jpeg" alt="Kong Banner" />
</p>

## Overview

This section of the product catalog provides comprehensive resources for working with **Kong Gateway** and **Kong Mesh**, including onboarding processes, design patterns, training materials, and frequently asked questions.

<!-- Hidden but ToC-visible headings -->
<div style="display: none">
### Kong Gateway
### Kong Mesh
### Design Patterns
### Konnect Onboarding
### API Onboarding
### Training
### Insomnia
### FAQ & Issues
</div>

<div class="grid cards" markdown>

-   :fontawesome-solid-server:{ .lg .middle .text-blue } **Kong Gateway**

    ---

    Resources and templates for setting up and managing Kong Gateway, including introduction and deployment prerequisites.

    [Introduction](./kong-gateway/introduction.md){ .md-button .md-button--primary }
    <br>
    [Pre-requisite](./kong-gateway/pre-requisite.md){ .md-button }

    **Infrastructure Deployment**  
    [ECS](./kong-gateway/infrastructure-deployment/ecs.md){ .md-button }  
    [EKS](./kong-gateway/infrastructure-deployment/eks.md){ .md-button }

-   :fontawesome-solid-network-wired:{ .lg .middle .text-green } **Kong Mesh**

    ---

    Learn how to use Kong Mesh to enable secure, reliable communication across your services.

    [Introduction](./kong-mesh/introduction.md){ .md-button .md-button--primary }
    <br>
    [Pre-requisite](./kong-mesh/pre-requisite.md){ .md-button }

    **Infrastructure Deployment**  
    [ECS](./kong-mesh/infrastructure-deployment/ecs.md){ .md-button }  
    [EKS](./kong-mesh/infrastructure-deployment/eks.md){ .md-button }

-   :fontawesome-solid-chart-line:{ .lg .middle .text-purple } **Design Patterns**

    ---

    Explore reusable patterns and best practices for implementing Kong Gateway and Mesh in enterprise environments.

    [Kong Gateway](./design-patterns/kong-gateway.md){ .md-button .md-button--primary }
    <br>
    [Kong Mesh](./design-patterns/kong-mesh.md){ .md-button }

-   :fontawesome-solid-globe:{ .lg .middle .text-purple } **Konnect Onboarding**

    ---

    Steps to onboard new APIs into the Kong platform including integration guidance, standards, and validation steps.

    [View More](./konnect-onboarding.md){ .md-button .md-button--primary }

-   :fontawesome-solid-book:{ .lg .middle .text-red } **API Onboarding**

    ---

    Steps to onboard new APIs into the Kong platform including integration guidance, standards, and validation steps.

    [View More](./api-onboarding/api-onboarding.md){ .md-button .md-button--primary }

-   :fontawesome-solid-chart-line:{ .lg .middle .text-purple } **Observability**

    ---

    Monitor Kong Gateway and Mesh with Dynatrace dashboards for lower and higher environments.

    [Lower Environment Dashboard](./observability.md#lower-environment-dashboard){ .md-button .md-button--primary }
    <br>
    [Higher Environment Dashboard](./observability.md#higher-environment-dashboard){ .md-button }

-   :fontawesome-solid-book:{ .lg .middle .text-red } **Training**

    ---

    Access training modules, live demos, and self-paced content to upskill on Kong Gateway and Mesh.

    [View More](./training.md){ .md-button .md-button--primary }

-   :fontawesome-solid-vial:{ .lg .middle .text-teal } **Insomnia**

    ---

    Use Insomnia to test, debug, and collaborate on APIs managed through Kong.

    [View More](./insomnia.md){ .md-button .md-button--primary }

-   :fontawesome-solid-question:{ .lg .middle .text-gray } **FAQ's**

    ---

    Welcome to the FAQ and How-To section of the Kong Gateway documentation.

    [View More](./faq-issues.md){ .md-button .md-button--primary } 
    
-   :fontawesome-solid-wrench:{ .lg .middle .text-gray } **Troubleshooting Guide**

    ---

    Browse frequently encountered issues and their solutions, along with answers to common questions.

    [View More](./troubleshooting-guide.md){ .md-button .md-button--primary }

-   :fontawesome-solid-bug:{ .lg .middle .text-gray } **Report an Issue**

    ---

    Report any issue's or bugs.

    [Submit](https://forms.office.com/r/0FhwsxqShh?origin=lprLink){ .md-button .md-button--primary }

-   :fontawesome-solid-rocket:{ .lg .middle .text-red } **Release Strategy**

    ---

    Guidance for planning safe, consistent, and predictable release cycles for Kong deployments.

    [View More](./release-strategy.md){ .md-button .md-button--primary }

-   :fontawesome-solid-code-branch:{ .lg .middle .text-blue } **Module Versioning**

    ---

    Standards and expectations for versioning modules across environments to ensure compatibility and stability.

    [View More](./pin-module-versions.md){ .md-button .md-button--primary }

</div>

---

!!! info "💡 We Want Your Feedback!"
    Help us improve the **PE Kong Pipelines and Design Pattern** by sharing your thoughts.  
    It only takes a minute and helps us a lot!

    [📝 Submit Feedback](https://forms.office.com/r/WFZ0TEHaQZ?origin=lprLink){ .md-button .md-button--primary }
```
