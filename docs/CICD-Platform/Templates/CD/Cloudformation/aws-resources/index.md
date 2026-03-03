---
tags:
  - AWS
  - IAM
  - SNS
  - S3
  - SQS
  - Lambda
  - Route53
  - Kinesis
  - DynamoDB
  - Secrets
  - ECS
  - TargetGroup
---

# AWS Resources Provisioning

This documentation provides guidance on provisioning IAM, SNS, SQS, S3, Secrets, Kinesis, Route53, DynamoDB, Lambda, ECS and TargetGroup resources using AWS CloudFormation.

![AWS Resources Provisioning Workflow](../../../../images/aws_resources_cfn.png)

## Prerequisites

Before you begin, make sure you have the following prerequisites:

- An AWS IAM Harness Delegate Role created in the AWS account with the necessary permissions.
- Harness Connector needs to be created with harness CD delegate role.

The Standard harness AWS Resource Provisioning template will be using common infra manifest files to create the required aws resources. Click [here](https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/tree/feature/aws-resources) to the view the manifest files.

!!! tip "AWS Resource Provisioning Template"

    Please find the Harness Standard AWS Resource Provisioning Account Level Stage Template with stable version v1.0.0.

    [stgt-cd-cfn-aws-resources](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdcfnawsresources/template-studio/Stage/?branch=main&versionLabel=v1.0.0) - Click here to view the AWS Resource Provisioning Stage Template.

![AWS Resources Provisioning Pipeline Workflow](../../../../images/aws-resources-provisioning-template.png)

## [IAM Role and Access Policy](../iam.md)

This workflow outlines the process of dynamically attaching IAM policies to a single IAM role (ResourceManagerRole) based on the dynamically provisioned AWS resources. This ensures efficient and secure permission management.

Please click [here](../iam.md) to view the IAM Role and Access Policy Provisioning Documentation.

## [S3](../s3.md)

Amazon S3 is a highly scalable, durable, and secure object storage service designed to store and retrieve data from anywhere. It is ideal for a variety of use cases, including data archiving, backup, application data storage, and big data analytics. S3 supports unlimited storage and integrates seamlessly with other AWS services.

Please click [here](../s3.md) to view the S3 Bucket and IAM Access Policy Provisioning Documentation.

## [SQS](../sqs.md)

Amazon SQS is a fully managed message queuing service that decouples application components. It provides reliable, scalable, and secure communication between distributed systems, ensuring messages are processed asynchronously.

Please click [here](../sqs.md) to view the SQS Queue and IAM Access Policy Provisioning Documentation.

## [SNS](../sns.md)

Amazon SNS is a fully managed publish/subscribe (pub/sub) messaging service that allows applications, services, and devices to communicate via messages. It supports different protocols, including email, HTTP/HTTPS, and SMS, for flexible notifications and workflows.

Please click [here](../sns.md) to view the SNS Topic and IAM Access Policy Provisioning Documentation.

## [Secret Manager](../secrets.md)

AWS Secrets Manager helps securely store and manage secrets, such as database credentials, API keys, and other sensitive information. Secrets Manager supports automated secret rotation and integrates with AWS services like RDS, Lambda, and more.

Please click [here](../secrets.md) to view the Secret Manager Secrets and IAM Access Policy Provisioning Documentation.

## [Kinesis](../kinesis.md)

Amazon Kinesis is a service for processing real-time data streams. With CloudFormation, you can define a stream with its shard count and configure retention policies. </br>

Please click [here](../kinesis.md) to view the Kinesis Stream and IAM Access Policy Provisioning Documentation.

## [DynamoDB](../dynamodb.md)

Amazon DynamoDB is a NoSQL database service that delivers fast and predictable performance. With CloudFormation, you can define tables, keys, and throughput settings. </br>

Please click [here](../dynamodb.md) to view the DynamoDB Table and IAM Access Policy Provisioning Documentation.

## [Lambda](../lambda.md)

To provision Lambda AWS resource it creates the `Lambda Security group` and `Lambda Function` with standard naming convention and tags. </br>

Please click [here](../lambda.md) to view the Lambda Function and IAM Access Policy Provisioning Documentation.

## [ECS](../ecs.md)

ECS `Cluster` will be created using this AWS Resources Proviso template with standard naming and tagging. ECS is a highly scalable container orchestration service offered by AWS for deploying, managing, and scaling containerized applications. Security groups, a fundamental part of Amazon VPC, play a crucial role in securing your ECS resources. </br>

Please click [here](../ecs.md) to view the ECS Cluster and IAM Access Policy Provisioning Documentation.

## [Target Group](../targetGroup.md)

AWS Elastic Load Balancing (ELB) is a managed load balancing service that automatically distributes incoming application traffic across multiple targets. The Target Group is a logical container for these targets and provides routing based on criteria you specify. </br>

This CloudFormation template creates a Target Group named MyTargetGroup that listens on port 443 using the HTTPS protocol. It targets IP addresses (TargetType: ip) and is associated with a specific VPC (VpcId). </br>

Please click [here](../targetGroup.md) to view the Target Group and IAM Access Policy Provisioning Documentation.

## [Route53](../route53.md)

To provision Route53 AWS resource it creates the `Loadbalancer` ,`Loadbalancer Security group`, `Route53 Record Set` with standard naming convention and tags. </br>

Please click [here](../route53.md) to view the Route53 Record Set and IAM Access Policy Provisioning Documentation.

## Input Variables

To trigger a AWS Resource Provisioning cloudformation standard template, the below input variables are required.

**Variable Name**    | **Value**                                                | **Description**
----------------------|----------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------
`CreateS3` | <+input>.allowedValues(true,false) | This variable specifies whether to Provision New S3 Bucket with IAM Access Policy attached to the centralized role.
`CreateSNS` | <+input>.allowedValues(true,false) | This variable specifies whether to Provision New SNS Topic with IAM Access Policy attached to the centralized role.
`CreateSQS` | <+input>.allowedValues(true,false) | This variable specifies whether to Provision New SQS Queue with IAM Access Policy attached to the centralized role.
`CreateSecret` | <+input>.allowedValues(true,false) | This variable specifies whether to Provision New Secret Manager Secret with IAM Access Policy attached to the centralized role.
`CreateKinesis` | <+input>.allowedValues(true,false) | This variable specifies whether to Provision New Kinesis Stream with IAM Access Policy attached to the centralized role.
`CreateEcsCluster` | <+input>.allowedValues(true,false) | This variable specifies whether to Provision New ECS Cluster with IAM Access Policy attached to the centralized role.
`CreateTargetGroup` | <+input>.allowedValues(true,false) | This variable specifies whether to Provision New Target Group with IAM Access Policy attached to the centralized role.
`CreateLambdaFunction` | <+input>.allowedValues(true,false) | This variable specifies whether to Provision New Lambda Function with IAM Access Policy attached to the centralized role.
`CreateRoute53RecordSet` | <+input>.allowedValues(true,false) | This variable specifies whether to Provision New Route53 record set with IAM Access Policy attached to the centralized role.
`CreateDynamoDB` | <+input>.allowedValues(true,false) | This variable specifies whether to Provision New DynamoDB Table with IAM Access Policy attached to the centralized role.
`Environment` | <+input> | This variable specifies the name of the environment to source the run-time environment variables from parameters.json.
`ServiceName` | <+input> | This variable specifies the name of the serviceName to source the run-time service variables from parameters.json.
`Region` | <+input> | This variable specifies the name of the region to source the run-time region variables from parameters.json.
`repoName` | <+input> | This variable specifies the name of the github repository where the parameters.json is located.
`branch` | <+input> | This variable specifies the name of the github repository where the parameters.json is located.
`Delegator` | <+input> | This variable specifies the name of the CD harness delegate specific to the team.

![AWS Resource Provisioning Input Variables-1](../../../../images/aws-resource-provision-inputs.png)

## Changelog

### v1.0.0 [STABLE]

Owners : Arun Kumar Immadi [<arunkumar.immadi@united.com>]; Bendoraitis, Jim [<Jim.Bendoraitis@united.com>]

This version is created by ACE Platform Engineering team. </br>

The [stgt-cd-cfn-aws-resources](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdcfnawsresources/template-studio/Stage/?branch=main&versionLabel=v1.0.0) template version `v1.0.0` defaults the usage of standardize AWS Resources Provisioning using Cloudformation with tagging and naming convention. This version has the below mentioned changes:

- Integrated [AWS SSM Params](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stawsssmparameters/template-studio/Step/?branch=main&versionLabel=v1.0.1) harness standard templates with version `v1.0.1` to automatically fetch the AWS resource configs. </br>
- Enable product tags for harness template, pipeline and version including `AcePECloudNext`. </br>
- Export custom step to export ecs application environment, region and service specific parameters to be rendered during run-time. </br>
- Enabled input variable to create IAM, S3, SQS, SNS, Secret Manager Secrets, Kinesis, Lambda, DynamoDB, ECS, Target Group and Route53.
- Dynamic IAM Access Policy Provisioned for each AWS resource and attached to the centralized AWS resources specific IAM role.

!!! info "External Links"

    Please find the Harness Standard AWS Resources Provisioning Account Level Templates with stable version v1.0.0.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Harness AWS Resources Provisioning Template-v1.0.0] - Click here to view the AWS Resource Provisioning stage template.
    - [x] [ECS Common Infra Repo] - Click here to view the Cloudformation manifest files github repository.
    - [x] [Harness AWS Resources Provisioning Sample Pipeline] - Click here to view the harness sample pipeline implementation for AWS resources provisioning. 

      [Harness AWS Resources Provisioning Template-v1.0.0]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdcfnawsresources/template-studio/Stage/?branch=main&versionLabel=v1.0.0

      [ECS Common Infra Repo]: https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common

      [Harness AWS Resources Provisioning Sample Pipeline]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/OperationsTechnology/projects/DXO/pipelines/awsresourcesprovisoning/executions/l1nmRsjoRkqY986TrzUaRQ/pipeline?storeType=INLINE
