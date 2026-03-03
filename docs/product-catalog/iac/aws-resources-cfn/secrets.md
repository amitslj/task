---
title: Secret Manager
tags:
  - Secret Manager
  - Cloudformation
  - AWS
  - IAC
  - Product Catalog
---

!!! abstract "AWS Secret Manager"

    **Description:** This product will be provisioning AWS Secret Manager Secrets and IAM Access Policy with required permissions.

    **Owners:** Platform Engineering Team

    **Source Code Repo:** https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common

    **Harness Template:** Click [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdcfnawsresources/template-studio/Stage/?branch=main&versionLabel=v1.0.0) to view standard AWS Resource Provisioning Template.

    **Document Links:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Documentation]: Please click on the link for provisioning AWS Secret Manager Resource Documentation.

    [Documentation]: ../../../CICD-Platform/Templates/CD/Cloudformation/secrets.md

    **Key Features:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Secure storage and automated rotation of secrets.
    - [x] Dynamic IAM access policies for retrieving secrets securely.
    - [x] Integration with AWS services like Lambda and RDS.
    - [x] Enforced tagging and naming conventions for tracking.
    - [x] Compliance with encryption and auditing standards.

    **Use Cases:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Storing database credentials and API keys.
    - [x] Automating secrets rotation for enhanced security.
    - [x] Securing sensitive application configurations.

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
