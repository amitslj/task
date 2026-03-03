---
title: How to create cloudformation stack from harness CD.
tags:
  - Cloudformation
  - AWS
  - Harness
---

## Purpose

How to create cloudformation stack from harness CD.

## Solution

!!! tip "Pre-Requisites"

    Please go through the pre-requisites to create cloudformation stack from harness CD.

    - [x] AppCI and Delegate needs to be on-boarded into harness.
    - [x] Harness CD Delegate IAM role needs to be created.
    - [x] Harness Connector needs to be created using harness CD delegate role.

To create cloudformation stack from harness CD pipeline, please follow below instructions steps.

* Create cloudformation stack in harness using step library `Cloudformation Create Stack` resource.

![cloudformation stack](../images/cloudformation-stack.png)

* Provide the harness connector details to authenticate into AWS account using delegate IAM role.

![Harness Connector](../images/harness-cloudformation-connector.png)

* Connect to the github repository to add the cloudformation stack template manifest file.

![Cloudformation file](../images/aws-cloudformation-file.png)

* The cloudformation stack name needs to start with `harness` prefix. [example: `harness-dev-dsd-iam`]

![Cloudformation stack name](../images/aws-cloudformation-stack-name.png)

* AWS IAM role name needs to start with `harness` prefix. [example: `harness-dsd-ECS-Execution-Role-us-east-2`]

![AWS IAM Role Name](../images/aws-iam-role-name.png)

* Now you should be able to successfully create cloudformation stack and resources.

![Harness Cloudformation Log](../images/harness-clouformation-log.png)

![AWS Cloudformation Stack](../images/aws-cloudformation-stack.png)
