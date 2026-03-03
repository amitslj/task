---
title: C-CI
tags:
  - CI
  - C
  - Templates
  - Product Catalog
---

!!! abstract "C-CI"

    **Description:** The C CI template is designed to streamline the Continuous Integration (CI) process for C language projects using multiple build systems including Make, CMake, and Autotools. It provides a standardized structure and predefined configuration that helps automate the build, test, security scanning, and containerization processes. This template supports both library and application development workflows, ensuring consistent and reliable C project builds across the platform.

    **Owners:** Platform Engineering Team

    **Source Code Repo:** https://github.com/United-Airlines-Org/Harness.Contributors.DRY-Templates-Depot

    **Harness Template:** Click [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcic/template-studio/Stage/?branch=main&versionLabel=v1.0.1) to view standard c-ci templates.

    **Document Links:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [C-CI]: Please go through the standard harness C-CI templates guide.

    [C-CI]: ../../documentation/templates/stage/ci/stgt-ci-c/README.md

    **Architecture Diagram:**

    <div style="width: 640px; height: 480px; margin: 10px; position: relative;"><iframe allowfullscreen frameborder="0" style="width:640px; height:480px" src="https://lucid.app/documents/embedded/placeholder-c-ci-diagram" id="cCiDiagram"></iframe></div>

    **Key Features:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Multi-build system support (Make, CMake, Autotools) with automatic detection.
    - [x] Standard naming convention check in alignment with veracode/sonarqube/artifactory and follows tagging standards.
    - [x] Enabled Security Integration with major CI/CD tools (e.g., Veracode, Wiz, SonarQube).
    - [x] Support for both static and shared library builds.
    - [x] Cross-platform compilation support (Linux, Windows, macOS).
    - [x] Automated testing framework integration (CUnit, Check, Unity).
    - [x] Memory leak detection and static analysis.
    - [x] Colorized highlight output.
    - [x] Enhanced error handling and build diagnostics.

    **Use Cases:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] System Programming Applications: Automates the build, test, and deployment process for system-level C applications, ensuring reliable delivery of performance-critical software.
    - [x] Library Development: Supports both static and shared library builds with proper versioning, packaging, and distribution to artifactory.
    - [x] Embedded Systems Development: Provides cross-compilation support and toolchain management for embedded C applications.
    - [x] Security and Compliance: With Wiz, Veracode, and Sonar scans, the pipeline ensures that C code meets security and quality standards, addressing vulnerabilities and memory safety issues early in the lifecycle.
    - [x] Legacy Code Modernization: Helps modernize existing C codebases with automated testing, security scanning, and containerization.
    - [x] Containerized Application Delivery: Automates the creation and publishing of Docker images with minimal runtime footprint, essential for deploying C applications in containerized environments.
    - [x] Multi-Stage Build Validation: Ensures the C code passes through multiple layers of validation (compilation, testing, static analysis, security scans) before being deployed, improving overall code quality and security.

    **Build System Support:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] **Make**: Traditional Makefile-based builds with dependency tracking.
    - [x] **CMake**: Modern cross-platform build system with out-of-source builds.
    - [x] **Autotools**: GNU Autotools (autoconf/automake) for portable builds.
    - [x] **Custom Scripts**: Support for custom build scripts and configurations.

    **Testing Framework Integration:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] **CUnit**: C Unit Testing Framework integration.
    - [x] **Check**: Unit testing framework for C with fork support.
    - [x] **Unity**: Lightweight unit testing framework.
    - [x] **Custom Test Runners**: Support for project-specific test frameworks.

    **Compliance/Security:** Follows organization's security standards and compliance requirements (Veracode and Wiz). Includes memory safety checks, buffer overflow detection, and static analysis for common C vulnerabilities.

    **Support/SLA:** 99.9% uptime, with support response within 4 hours during business days.

    **Intake Requests:** Click here to submit content requests via the [Content Request Form](https://github.com/United-Airlines-Org/community-hub/issues/new/choose).

    **Roadmap/Further Plans:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Enabling CI Security Gating (Q4 2024)
    - [x] Golden CICD Pipeline Templates (Q4 2024) 
    - [x] Defined CICD Support Path (Q4 2024)
    - [x] Cross-compilation toolchain support (Q1 2025)
    - [x] Advanced memory profiling integration (Q1 2025)

    **Metrics/Reporting:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Number of projects using templates.
    - [x] Number of pipelines using the standard template for each version.
    - [x] Build success rates and performance metrics.
    - [x] Security vulnerability detection and remediation tracking.

    **Change Log:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] v1.0.1 (2024-12-01): Initial C language CI template with multi-build system support.

    **Feedback:** Click here to [Provide feedback via Feedback Form](https://github.com/United-Airlines-Org/community-hub/issues/new?assignees=v123604_ual&labels=feedback&projects=&template=feedback.md&title=%5BPlatform+Community+Hub+Feedback%5D+).

    **Training/Onboarding:** Click here to view [CI&CD template demo](https://platform.ual.com/Trainings/Harness-Trainings/harness_ci_templates_demo/).