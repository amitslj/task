---
title: SQS
tags:
  - SQS
  - Cloudformation
  - AWS
  - IAC
  - Product Catalog
---

!!! abstract "AWS SQS"

    **Description:** This product will be provisioning AWS SQS Queue and IAM Access Policy with required permissions.

    **Owners:** Platform Engineering Team

    **Source Code Repo:** https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common

    **Harness Template:** Click [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdcfnawsresources/template-studio/Stage/?branch=main&versionLabel=v1.0.0) to view standard AWS Resource Provisioning Template.

    **Document Links:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Documentation]: Please click on the link for provisioning AWS SQS Resource Documentation.

    [Documentation]: ../../../CICD-Platform/Templates/CD/Cloudformation/sqs.md

    **Key Features:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Fully managed message queuing with support for standard and FIFO queues.
    - [x] Dynamic IAM policies for secure, resource-specific access.
    - [x] Dead-letter queue integration for debugging failed messages.
    - [x] Event-driven architecture with Lambda or SNS.
    - [x] Enforced standard naming and tagging policies.

    **Use Cases:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Decoupling microservices.
    - [x] Buffering and scaling high-traffic workloads.
    - [x] Orchestrating distributed tasks.
    - [x] Managing asynchronous communication between applications.

    **Compliance/Security:** Follows organization’s security standards and compliance requirements (Wiz).

    **Support/SLA:** 99.9% uptime, with support response within 4 hours during business days.

    **Intake Requests:** Click here to submit content requests via the [Content Request Form](https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/issues/new?assignees=svc-gscruap01_ual&labels=enhancement%2CECS+Infra%2CECS+CD%2CECS+Schedule+Task%2CAWS+Resources+Provisioning&projects=United-Airlines-Org%2F91&template=CFN_Template_Feature_Request.yaml&title=%5BHarness+AWS+Cloudformation+Template+Feature+Request%5D%3A+).

    **Roadmap/Further Plans:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Enable Drift Detection.
    - [x] Wiz Scan Policy Checks
    - [x] IAM Policy LifeCycle Management.
    - [x] Cloudformation manifest files lint checks.

    **Metrics/Reporting:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Number of projects using templates.
    - [x] Number of pipelines using the standard template for each version.

    **Change Log:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] v1.0.0 : Integrated SSM script to fetch and re-use aws resource configurations in the infra workflow.

    **Feedback:** Click here to [Provide feedback via Feedback Form](https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/issues/new?assignees=svc-gscruap01_ual&labels=feedback%2CECS+Infra%2CECS+CD%2CECS+Schedule+Task%2CAWS+Resources+Provisioning&projects=United-Airlines-Org%2F91&template=CFN_Template_Feedback.yaml&title=%5BHarness+ECS+Template+Feedback%5D%3A+).
