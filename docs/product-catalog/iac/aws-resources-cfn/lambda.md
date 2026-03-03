---
title: Lambda
tags:
  - Lambda
  - Cloudformation
  - AWS
  - IAC
  - Product Catalog
---

!!! abstract "AWS Lambda"

    **Description:** This product will be provisioning AWS Lambda Function and IAM Access Policy with required permissions.

    **Owners:** Platform Engineering Team

    **Source Code Repo:** https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common

    **Harness Template:** Click [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdcfnawsresources/template-studio/Stage/?branch=main&versionLabel=v1.0.0) to view standard AWS Resource Provisioning Template.

    **Document Links:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Documentation]: Please click on the link for provisioning AWS Lambda Resource Documentation.

    [Documentation]: ../../../CICD-Platform/Templates/CD/Cloudformation/lambda.md

    **Key Features:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Serverless compute with automatic scaling.
    - [x] Dynamic IAM roles for precise resource access control.
    - [x] Integration with other AWS services like S3, Kinesis, and DynamoDB.
    - [x] Enforced naming conventions and tagging policies for easier management.

    **Use Cases:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Event-driven workflows.
    - [x] Backend APIs for mobile or web apps.
    - [x] Real-time data processing and transformation.
    - [x] Automating CI/CD tasks.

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
