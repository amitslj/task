---
title: NodeJs-CI
tags:
  - CI
  - NodeJs
  - Templates
  - Product Catalog
---

!!! abstract "NodeJs-CI"

    **Description:** The NodeJS CI template enables building of stacks based on JavaScript. The build functionality works by installing the dependent NPM packages, and then invoking the build using package.json. The contents of dist/ folder and containerized version of it are made available as a docker image and published to artifactory cloud[`artifactorycloud.ual.com/l-docker`] docker container registry for CD usage and reference..

    **Owners:** Platform Engineering Team

    **Source Code Repo:** https://github.com/United-Airlines-Org/Harness.Contributors.DRY-Templates-Depot

    **Harness Template:** Click [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcinodejs/template-studio/Stage/?branch=main&versionLabel=v1.0.1) to view standard nodejs-ci templates.

    **Document Links:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [NodeJs-CI]: Please go through the standard harness NodeJs-CI templates guide.

    [NodeJs-CI]: ../../documentation/templates/stage/ci/stgt-ci-nodejs/README.md

    **Architecture Diagram:**

    <div style="width: 640px; height: 480px; margin: 10px; position: relative;"><iframe allowfullscreen frameborder="0" style="width:640px; height:480px" src="https://lucid.app/documents/embedded/c4c485b5-0df2-484d-b25b-dd47cb79d7c0" id="xrjkvneAIGkp"></iframe></div>

    **Key Features:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Standard naming convention check in alignment with veracode/sonarqube/artifactory and follows tagging standards.
    - [x] Enabled Security Integration with major CI/CD tools (e.g., Veracode, Wiz, SonarQube).
    - [x] Colorized highlight output.
    - [x] Enhanced error handling.

    **Use Cases:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Continuous Integration Pipeline :Automates the build, test, and artifact upload process for nodejs applications, ensuring faster and reliable delivery.
    - [x] Security and Compliance :With Wiz, Veracode, and Sonar scans, the pipeline ensures that code meets security and quality standards, addressing vulnerabilities early in the lifecycle.
    - [x] Artifact Management: Supports artifact versioning and publishing, allowing for easy rollback and reuse of builds.
    - [x] Containerized Application Delivery: Automates the creation and publishing of Docker images, essential for deploying nodejs applications in containerized environments (Kubernetes, Docker Swarm, etc.)
    - [x] Multi-Stage Build Validation: Ensures the nodejs code passes through multiple layers of validation (tests, scans, builds) before being deployed, improving overall code quality and security.

    **Compliance/Security:** Follows organization’s security standards and compliance requirements (Veracode and Wiz).

    **Support/SLA:** 99.9% uptime, with support response within 4 hours during business days.

    **Intake Requests:** Click here to submit content requests via the [Content Request Form](https://github.com/United-Airlines-Org/community-hub/issues/new/choose).

    **Roadmap/Further Plans:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Enabling CI Security Gating (Q4 2024)
    - [x] Golden CICD Pipeline Templates (Q4 2024) 
    - [x] Defined CICD Support Path (Q4 2024)

    **Metrics/Reporting:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Number of projects using templates.
    - [x] Number of pipelines using the standard template for each version.

    **Change Log:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] v1.0.5 (2024-08-15): Enhanced CI Workflow with security gating workflow.

    **Feedback:** Click here to [Provide feedback via Feedback Form](https://github.com/United-Airlines-Org/community-hub/issues/new?assignees=v123604_ual&labels=feedback&projects=&template=feedback.md&title=%5BPlatform+Community+Hub+Feedback%5D+).

    **Training/Onboarding:** Click here to view [CI&CD template demo](https://platform.ual.com/Trainings/Harness-Trainings/harness_ci_templates_demo/).
