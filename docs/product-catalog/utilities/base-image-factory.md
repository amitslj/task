---
title: UAL Base Image Factory
tags:
  - Base Image Factory
  - Product Catalog
---

!!! abstract "Base Image Factory"

    **Description:** UAL Base Image factory, leveraging base images tailored for specific programming languages like Java, Node.js, and .NET, play a crucial role in enhancing security and reducing vulnerabilities and sourcing UAL certificate with standards.

    **Owners:** Platform Engineering Team

    **Source Code Repo:** https://github.com/United-Airlines-Org/EHA.Platform.Base-Image-Templates 

    **Harness Template:**  [stgt-baseimage-factory](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/PlatformEngineeringEHA/projects/Base_Image_Factory/settings/templates/stgtbaseimagefactory/template-studio/Stage/?versionLabel=v1.0.1)

    **Document Links:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Base-Image-Factory]: Please go through the user guide for UAL base image factory.

    [Base-Image-Factory]: ../../faqs-recipes/faqs/How-Tos/ual_base_image_factory.md

    **Architecture Diagram:** [WIP]

    **Key Features:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] **Low Vulnerability Images:** Images are regularly scanned and built with a focus on minimizing known vulnerabilities (e.g., WIZ vulnerabilities).

    - [x] **Automated Package Updates via Cron Job:** Integrated cron job to check for and apply critical updates to packages, ensuring continuous security patching.

    - [x] **Sourcing Root CA Certificates:** Base images are pre-configured with root CA certificates for secure communications over HTTPS and SSL/TLS.

    - [x] **Non-Root User Permissions:** Images are configured to use non-root users by default, reducing the risk of privilege escalation.

    - [x] **Security Compliance:** Images adhere to security standards such as CIS benchmarks and are continuously monitored for compliance.

    **Use Cases:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] **Consistent Image Creation Across Environments:** Use the factory to create standardized images for development, staging, and production environments, ensuring consistency and minimizing configuration drift.

    - [x] **Simplified Image Management:** Simplify the management of base images by automating updates, certificate sourcing, and user permission configurations, saving time and reducing human error.

    **Compliance/Security:** Scanning for vulnerabilities using Wiz

    **Support/SLA:** 99.5% uptime, with 8-hour response time for issues

    **Intake Requests:** Click here to submit content requests via the [Content Request Form](https://github.com/United-Airlines-Org/EHA.Platform.Base-Image-Templates/issues/new/choose).

    **Roadmap/Further Plans:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] UAL Root CA Certificates(Q4 2024)

    **Metrics/Reporting:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Number of AppCI’s using base images.

    **Change Log:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] (2024-09-10): Java JDK 17 base image has been updated to use UAL root CA certificates.

    **Feedback:** Click here to [Provide feedback via Feedback Form](https://github.com/United-Airlines-Org/EHA.Platform.Base-Image-Templates/issues/new/choose)

    **Training/Onboarding:** Click here to view [UAL Base Image Factory Recording](https://ual.sharepoint.com/:v:/r/sites/SCOREDevOps/Shared%20Documents/Platform%20Engineering/Platform%20Support/AHEAD-United%20-%20Base%20Image%20Factory%20KT%20Session-20240405_140810-Meeting%20Recording.mp4?csf=1&web=1&e=BlJpxa&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXcifX0%3D)
