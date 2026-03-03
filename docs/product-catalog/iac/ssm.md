---
title: SSM
tags:
  - SSM
  - IAC
  - Product Catalog
---

!!! abstract "SSM"

    **Description:** The AWS CloudFormation SSM Parameters Template is designed to automate the creation and updating of AWS Systems Manager (SSM) parameters. This template simplifies the management of SSM parameters across different environments and ensures consistency and traceability through systematic tagging.

    **Owners:** Platform Engineering Team

    **Source Code Repo:** https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common

    **Harness Template:** Click [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdawsssmparameters/template-studio/Stage/?versionLabel=v1.0.1) to view standard rapid recovery templates.

    **Document Links:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [AWS-SSM]: Please go through the AWS SSM Paramters Provisioner documentation.

    [AWS-SSM]: ../../documentation/templates/stage/cd/stgt-cd-aws-ssm-parameters/README.md

    **Architecture Diagram:** WIP

    **Key Features:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] **Fetch Subnets**: Retrieves subnets across various availability zones, excluding zones 'a', 'b', and 'c'. Ensures at least three AppTier subnets are available.
    - [x] **Filter Subnets by Available IPs**: Identifies subnets with more than 50 available IPs. Randomly selects three subnets with sufficient IPs if more than three are available.
    - [x] **Check Subnet Count**: Fails if fewer than three subnets are available for AppTier. Optionally considers only AppTier subnets if EKS or DataTier subnets are not found.
    - [x] **Handle Missing Subnets**: Skips EKS or DataTier subnets if they are not present, but ensures AppTier has exactly three subnets.
    - [x] **Create or Update SSM Parameters**: Generates SSM parameters for AppTier, DataTier, and EKSTier subnets. Creates individual parameters for each subnet and lists of subnets.
    - [x] **Tagging**: Adds tags to SSM parameters including TemplateName, TemplateVersion, PlatformOwner, ApplicationCI, env, and ApplicationContactDL.
    - [x] **Colorized Output for Error Handling**: Uses red for error messages to enhance troubleshooting visibility.

    **Use Cases:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] AWS Resource Configuration is fetched during the run-time and SSM parameters are created to re-use.
    - [x] Fetched AWS Resource Configuration is available as output variables in the harness pipeline to refer them in the next stages in the pipeline.
    - [x] Supports multi region[`us-east-1` and `us-east-2`] specific AWS configurations.

    **Compliance/Security:** Follows organization’s security standards and compliance requirements (Wiz).

    **Support/SLA:** 99.9% uptime, with support response within 4 hours during business days.

    **Intake Requests:** Click here to submit content requests via the [Content Request Form](https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/issues/new/choose).

    **Roadmap/Further Plans:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Fetch ECS specific AWS resource configs to streamline the ECS CD deployment.

    **Metrics/Reporting:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Number of projects using templates.
    - [x] Number of pipelines using the standard template for each version.

    **Change Log:**

    **Feedback:** Click here to [submit feedback form](https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/issues/new/choose).

    **Training/Onboarding:** Please go through the below training videos.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [AWS SSM Params Demo](https://ual-my.sharepoint.com/personal/u392755_global_ual_com/_layouts/15/stream.aspx?id=%2Fpersonal%2Fu392755%5Fglobal%5Fual%5Fcom%2FDocuments%2FRecordings%2FDevOps%20%2B%20Platform%20Show%20and%20Tell%2D20240830%5F090430%2DMeeting%20Recording%2Emp4&referrer=StreamWebApp%2EWeb&referrerScenario=AddressBarCopied%2Eview%2E98e7ef85%2Df57f%2D4e5d%2D9188%2Dc13f7d2f41a6)
