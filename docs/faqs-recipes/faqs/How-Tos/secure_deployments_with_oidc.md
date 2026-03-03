---
title: Secure AWS Deployments with OIDC
tags:
  - Harness
  - OIDC
  - Security
---

## Introduction

In the current scenario, any project level pipeline has the ability to provision resources in any United AWS account when used with the correct IAM role. For example, from an AirportOps projects, it is possible to use an IAM role of customer technology and provision resources within Customer Technology AWS account. There arises a need to reduce blast radius of this impact by constraining the projects in a particular techarea to only provision resources in their respective AWS account whether prod or non-prod.

This runbook is intended to help secure the AWS cloud deployments using the OIDC authentication with Harness provider in the deployment pipelines. To secure the deployments follow the steps outlined in the below Runbook.

## Runbook

!!! tip "Self serviceable Workflow"
    To assist with the addition of Harness OIDC Identity provider to the AWS account and updating the AppCI IAM role with the trust relation (i.e. `step 1` and `step 2` below), there is a self serviceable workflow available via Harness IDP as described in the section [below](#idp-workflow)

1. Add the Harness OIDC provider in the destination AWS account of the Application CI, under **Identity and access Management** >> **Identity Providers**

`app.harness.io/ng/api/oidc/account/H6rHO8vtQYKelD_wgjnMpA`

![Use OIDC](../../../CICD-Platform/Delegates/images/aws_oidc_provider.png)

!!! tip "How to add the provider?"
    Note that the above image is for illustration purpose only. In the actual dev/qa/stage/production environments, the OIDC provider can be added to the account only by an assumed role (usually the `HarnessCDDelegateRole`) using `command line interface` or automation. It is recommended to follow the general practice used for creation of these AWS resources in your respective projects.
2. In the destination AWS account of Application CI, for the IAM role that is assumed (generally of the format Harness-`AppCI`-role) to provision account resources and deployments, update the trust relationship with the above federated OIDC provider. Sample snippet below

!!! note "Trust Relation"
    === ":fontawesome-brands-aws:{ .aws } json snippet"
        ```
        {
            "Effect": "Allow",
            "Principal": {
                "Federated": "arn:aws:iam::<aws_account_id>:oidc-provider/app.harness.io/ng/api/oidc/account/H6rHO8vtQYKelD_wgjnMpA"
            },
            "Action": "sts:AssumeRoleWithWebIdentity",
            "Condition": {
                "StringEquals": {
                    "app.harness.io/ng/api/oidc/account/H6rHO8vtQYKelD_wgjnMpA:sub": "account/H6rHO8vtQYKelD_wgjnMpA:org/<harness_org_id>:project/<harness_project_id>",
                    "app.harness.io/ng/api/oidc/account/H6rHO8vtQYKelD_wgjnMpA:aud": "sts.amazonaws.com"
                }
            }
        }

        ```

- `<aws_account_id>` :arrow_right: is the account ID of the destination AWS account where the resource is provisioned and deployed
- `<harness_org_id>` :arrow_right: is the Organization ID in Harness **example: Loyalty**
- `<project_id>` :arrow_right: is the project ID under the Organization **example: EKO under Loyalty**

3.Create an AWS Connector within the project scope, choosing option Use OIDC for credentials and provide the IAM role ARN of the destination AWS account
![Connector](../../../CICD-Platform/Delegates/images/aws_connector_oidc_2.png)

4.In the deployment pipeline if you are using Cloud Formation Create and Terraform Plan harness components in the step of a pipeline, under optional configuration choose AWS connector that is created in the above step.

!!! tip "What is supported?"
    Only the following swimlanes are supported for deployment using the AWS Connector with OIDC authentication
     - `ECS`
     - `Kubernetes`
     - `CloudFormation`
     - `Terraform`

## Self Service with IDP {#idp-workflow}

1. Navigate to the [OIDC Component Registration in Harness IDP](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/idp/create/templates/default/OIDC-Component-Registration) and fill the details and click on next as shown in the screen shot below
![IDP Workflow](../images/oidc_idp_1.png)

2. Choose the appropriate AD group from the drop down as shown in the screen shot shown below and click on review
![AD group](../images/oidc_idp_2.png)

3. Submit the request

4. You will receive an email with details on the pipeline execution status as shown below
![Email](../images/oidc_idp_3.png)

5. Once the IAM role trust relationship is updated, you will receive another email notification after successful addition.

## Support

For any assistance or questions on this runbook, open a [Jira Service Management ticket](https://united-dt.atlassian.net/servicedesk/customer/portal/2039/create/2886) with the harness ops team.
