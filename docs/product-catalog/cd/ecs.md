---
title: ECS
tags:
  - CD
  - ECS
  - Templates
  - Product Catalog
---

!!! abstract "ECS"

    **Description:** The purpose of using harness cloudformation CD ECS template is to streamline and automate the deployment process for multiple services and environments. This approach offers several benefits.

    **Owners:** Platform Engineering Team

    **Source Code Repo:** https://github.com/United-Airlines-Org/Harness.Contributors.DRY-Templates-Depot

    **Harness Template:** Click [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdecs/template-studio/Stage?versionLabel=v1.0.0&branch=main) to view standard ECS CD templates.

    **Document Links:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [ECS]: Please go through the standard harness ECS CD templates guide.

    [ECS]: ../../documentation/templates/stage/cd/stgt-cd-ecs/README.md

    **Architecture Diagram:** WIP

    **Key Features:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Centralized location for storing infra common cloudformation manifest files.
    - [x] Automated solution to fetch common, environment, region and service specific configs required for ECS CD.
    - [x] Enabled SSM parameters template to fetch the AWS VPC and Subnets for specific aws account and SSM parameters will be created to re-use.
    - [x] AWS Resource information will be available as output variables in the harness pipelines to be utilized during ECS deployment via harness service.

    **Use Cases:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] **Centralized Manifest Files**: Uses centralized taskDefinition.yaml and serviceDefinition.yaml files to manage application configurations and parameters.json file handles environment-specific, regional, and service-specific configurations.
    - [x] **Scalable to Multiple Environments and Regions**: Supports deployment across multiple environments, regions, and services from a single configuration source.
    - [x] **AWS SSM Integration**: Automatically fetches AWS resource configurations via an SSM template, and creates ssm parameters to store the resource configs simplifying ECS deployment setup.
    - [x] **Dynatrace Integration**: Integrates with Dynatrace to manage and monitor application logs and performance metrics in real-time.
    - [x] **Automated Rollback**: Automatically reverts to the previous stable version if the deployment fails.
    - [x] **Deployment Timeout**: Deployments are set to time out after 10 minutes to prevent prolonged or stuck processes.

    **Compliance/Security:** Follows organization’s security standards and compliance requirements.

    **Support/SLA:** 99.9% uptime, with support response within 4 hours during business days.

    **Intake Requests:** Click here to submit content requests via the [Content Request Form](https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/issues/new/choose).

    **Roadmap/Further Plans:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Golden CICD Pipeline Templates (Q4 2024) 
    - [x] Integrate EQA test suites (Q1 2025)

    **Metrics/Reporting:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Number of projects using templates.
    - [x] Number of pipelines using the standard template for each version.

    **Change Log:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] v1.0.5 (2024-08-15): Enhanced SSM script to fetch aws resource configurations.

    **Feedback:** Click here to [Provide feedback via Feedback Form](https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/issues/new?assignees=svc-gscruap01_ual&labels=support%2CECS+Infra%2CECS+CD&projects=United-Airlines-Org%2F91&template=ECS_Template_Support.yaml&title=%5BHarness+ECS+Template+Support%5D%3A+).

    **Training/Onboarding:** Click here to view [CD template demo](../../Trainings/Harness-Trainings/ecs-demo.md).
