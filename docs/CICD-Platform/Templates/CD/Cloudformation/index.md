---
title: Cloudformation CD templates
tags:
  - CD
  - Templates
  - Harness
  - Cloudformation
---

!!! Note "Cloudformation CD Templates"

    The Cloudformation CD templates catalog provides information about all the CD standardized template solutions for infra and deployments.

## [ECS CD](../../../../documentation/templates/stage/cd/stgt-cd-ecs/README.md)

The purpose of using harness cloudformation CD ECS template is to streamline and automate the deployment process for multiple services and environments. This approach offers several benefits.

## [ECS Infra CD](../../../../documentation/templates/stage/cd/stgt-cd-ecs-infra/README.md)

This Harness Cloudformation ECS CD infra Stage template provides guidance on creating an Elastic Container Service (ECS) infrastructure using AWS CloudFormation. The infrastructure includes IAM roles, an ECS cluster, a load balancer, a target group, security groups, HTTPS listeners, listener rules, and a Route 53 record set.

## [Lambda CD](./lambda-cd.md)

The Harness Standard **Lambda CD Hybrid Template** is a robust and flexible solution designed to support both **serverless deployments** and **Lambda function provisioning** using **AWS CloudFormation**.

## [ECS Blue Green Deployment](../../../../documentation/templates/stage/cd/stgt-cd-ecs-bg-swap/README.md)

This Harness Cloudformation ECS Blue Green Deployment template provides guidance with ELB configured for ECS Blue/Green deployment, the old and new versions of the service running behind the load balancer. The ELB uses two listeners, Prod and Stage, each forwarding to a different target group where ECS services are run. Blue/Green deployments are achieved by swapping listeners between the target groups, always pointing the Prod listener to the target group running the latest version.

## [ECS CD Schedule Task](../../../../documentation/templates/stage/cd/stgt-cd-ecs-schedule-task/README.md)

The documentation gives an overview about how to create a ecs CD schedule task using cloudformation task.

## [AWS Resources Provisioning](./aws-resources/index.md)

This documentation provides guidance on provisioning IAM, SNS, SQS, S3, Secrets, Kinesis, Route53, DynamoDB, Lambda, ECS and TargetGroup resources using AWS CloudFormation.

### [IAM Role](./iam.md)

This documentation provides guidance on provisioning Centralized IAM role with dynamic access Policies for the aws resources using AWS CloudFormation.

### [S3](./s3.md)

This documentation provides guidance on provisioning S3 Bucket and IAM Access Policy using AWS CloudFormation.

### [SQS](./sqs.md)

This documentation provides guidance on provisioning SQS Queue and IAM Access Policy using AWS CloudFormation.

### [SNS](./sns.md)

This documentation provides guidance on provisioning SNS Topic and IAM Access Policy using AWS CloudFormation.

### [Secret Manager](./secrets.md)

This documentation provides guidance on provisioning Secret Manager Secret and IAM Access Policy using AWS CloudFormation.

### [Kinesis](./kinesis.md)

This documentation provides guidance on provisioning Kinesis Stream and IAM Access Policy using AWS CloudFormation.

### [DynamoDB](./dynamodb.md)

This documentation provides guidance on provisioning DynamoDB Table and IAM Access Policy using AWS CloudFormation.

### [Lambda](./lambda.md)

This documentation provides guidance on provisioning Lambda Function and IAM Access Policy using AWS CloudFormation.

### [ECS](./ecs.md)

This documentation provides guidance on provisioning ECS Cluster and IAM Access Policy using AWS CloudFormation.

### [Target Group](./targetGroup.md)

This documentation provides guidance on provisioning Target Group and IAM Access Policy using AWS CloudFormation.

### [Route53](./route53.md)

This documentation provides guidance on provisioning Route53 Record Set and IAM Access Policy using AWS CloudFormation.

## [AWS SSM Parameters](../../../../documentation/templates/stage/cd/stgt-cd-aws-ssm-parameters/README.md)

This Harness Cloudformation AWS SSM Parameters Stage template provides guidance on creating/updating AWS Systems Manager (SSM) parameters with network and datadog configuration values which can be used in the ECS Infra Provisioning.

## [OAM OIDC ApiGateway](../../../../documentation/templates/pipeline/OIDC/README.md)

This documentation provides guidance on OIDC template and pipeline creation. The template includes Apigateway, Lambda authorizer for Apigateway, baseresources needed for OIDC(S3 bucket, Security groups and IAM roles), Authorizer source code upload to S3 bucket, pre & post network load balancers,target groups, HTTPS listeners and a Route 53 record set.

## [OpenSearch](../../../../Standards/OpenSearch/opensearch.md)

This documentation provides guidance on OpenSearch template and pipeline creation.
