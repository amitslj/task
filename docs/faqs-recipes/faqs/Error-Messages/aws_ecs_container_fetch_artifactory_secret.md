---
title: Resolve AWS ECS Container Fetch Artifactory Credentials due to network issue.
tags:
  - Harness
  - AWS
  - ECS
search:
  boost: 2
---

## Purpose

How to resolve AWS ECS Container Fetch Artifactory Secret Credentials due to network issue.

When you deploy your ECS application using harness CD pipeline, the container is failing to fetch the artifactory secret credentials from secret ARN [`arn:aws:secretsmanager:us-east-2:022904534727: secret:dal-artifactory-credentials-lower-G1cbX9`] to pull the images from artifactory cloud docker registry with error `unable to pull secrets or registry auth: execution resource retrieval failed: unable to get registry auth`.

```shell
ResourceInitializationError: unable to pull secrets or registry auth: execution resource retrieval failed: unable to get registry auth from asm: service call has been retried 5 time(s): failed to fetch secret arn:aws:secretsmanager:us-east-2:022904534727: secret:dal-artifactory-credentials-lower-G1cbX9 from secrets manager:
RequestCanceled: request context canceled caused by: context deadline exceeded. Please check your task network configuration.
```

![ECS Fetch Credentials](../images/ecs_fetch_credentials.png)

## Solution

To AWS ECS Container Fetch Artifactory Credentials due to network issue, please follow below instructions steps.

* If you are running into ECS Container Artifactory Secret Pull issues due to network configuration. Check the Loadbalancer and ecs security group inbound and egress rules as shown below.

Go through the standard cloudformation template manifest files for [loadbalancer](https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/blob/feature/iam-role/ecs-infra/alb.yaml#L171) and [ecs security](https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/blob/feature/iam-role/ecs-infra/ecs-cluster.yaml#L56) group rules.

**Loadbalancer Security Group:**

![Loadbalancer SG Ingress Rules](../images/loadbalancer_sg_ingress_rules.png)
![Loadbalancer SG Egress Rules](../images/loadbalancer_sg_egress_rules.png)

**ECS Security Group:**

![ECS Security Group Ingress Rules](../images/ecs_sg_ingress_rules.png)
![ECS Security Group Egress Rules](../images/ecs_sg_egress_rules.png)

* Make sure you're using `AppTier` subnets in your parameter.json file while deploying your application to ECS. As the ECS infra is created using `AppTier` subnets.

Here are the parameters used in the cloudformation manifest file for ECS Infra creation.
![AWS App Subnets](../images/aws_app_subnets.png)

Sample Subnets mentioned in the parameters.json file.
![Sample Parameters](../images/sample_parameters.png)

AWS VPN App Subnets from a sample account.
![AWS Account App Subnets](../images/aws_sample_app_subnets.png)

* Make sure the secretManager has `ListSecrets` policy action.

```json
SecretManagerAccessPolicy:
    Type: AWS::IAM::Policy
    Properties:
      PolicyName: !Sub Harness-${AppCI}-SecretManagerAccessRolePolicy-${AWS::Region}
      Roles:
        - !Ref ECSExecutionRole
        - !Ref ECSTaskRole
      PolicyDocument:
        Statement:
          - Effect: Allow
            Action:
              - "secretsmanager:CreateSecret"
              - "secretsmanager:DescribeSecret"
              - "secretsmanager:GetSecretValue"
              - "secretsmanager:ListSecretVersionIds"
              - "kms:Encrypt"
              - "kms:DescribeKey"
              - "secretsmanager:GetRandomPassword"
              - "secretsmanager:ListSecrets"
              - "secretsmanager:GetSecretValue"
              - "kms:Decrypt"
              - "ssm:GetParameters"
            Resource: "arn:aws:secretsmanager:us-east-2:022904534727:secret:dql-artifactory-credentials-lower-G1cbX9"
```

> Note: Make sure to use standard ECS Infra and ECS CD Templates to avoid any secret fetch error in ECS.

!!! question "Assistance"

    Please go through the sample parameters.json file below. If you still need assistance, please submit a github issue.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Github-Issue] - Click on the link to submit a new github issue for ECS infra template support.
    - [x] [Sample-Parameters-File] - Click on the link to view the sample parameters.json which is used for ECS CD deployment using harness.
    - [x] [ECS-CD-Doc] - Click on the link to view the standard ECS CD documentation. 
    - [x] [ECS-Infra-Doc] -  Click on the link to view the standard ECS Infra documetation.

    [Github-Issue]: https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/issues/new/choose
    [Sample-Parameters-File]: https://github.com/United-Airlines-Org/community-hub/blob/main/parameters.json
    [ECS-CD-Doc]: ../../../documentation/.harness/templates/stage/cd/stgt-cd-ecs/README.md
    [ECS-Infra-Doc]: ../../../documentation/.harness/templates/stage/cd/stgt-cd-ecs-infra/README.md 
