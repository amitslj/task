---
title: Terraform ECS CD templates
tags:
  - CD
  - Templates
  - Harness
  - Terraform
---

!!! Note "Terraform ECS CD Templates"

    The Harness Terraform ECS CD templates catalog provides information about ECS Infra and CD standardized template solutions for Deployment and Infra creation.

## [AMQ Resources](../Terraform/amq_infra_tf.md)

This documentation provides guidance on creating AMQ resources.

## [Database Migration Service (DMS) Infra](../Terraform/dms_tf.md)

This document provides a comprehensive guide to setting up and managing AWS Database Migration Service (DMS) using Terraform and Harness CI/CD pipeline. It covers configurations, pipeline variables, execution scenarios, and infrastructure setup.

## [DocumentDB Disaster Recovery Resources](../Terraform/documentdb_dr_tf.md)

This pipeline allows manual execution of failover and switchover for AWS DocumentDB global clusters across regions. Failover is used during regional unavailability and may result in data loss due to replication lag, while switchover is a planned region switch with no data loss when both regions are healthy. Optional Route 53 support enables DNS-based endpoint resolution using the use_route53_for_db_endpoint flag, and all required infrastructure details are dynamically resolved to simplify configuration.

## [DocumentDB Infra](../Terraform/documentdb_infra_tf.md)

This documentation provides guidance on creating an AWS DocumentDB infrastructure using Terraform from an Harness Template. The infrastructure includes creation of DB Cluster[Regional/Global], associated DB Instances, DB Subnet Group, DB Parameter Group, Secrets Manager, KMS Key, Cloud Watch Log Group and associated Policy, Security Group, IAM Roles and associated policies for communicating both with Cloudwatch and DocumentDB services.

## [DynamoDB Infra](../Terraform/dynamodb_infra_tf.md)

This documentation provides guidance on creating S3 resources and managing it.

## [ECR integration in ECS](../Terraform/ecr_integration_ecs_tf.md)

This document provides guidance on the integration of Amazon Elastic Container Registry (ECR) into our CI/CD pipelines enabling seamless management of Docker container images for deployment within Amazon Elastic Container Service (ECS). 

## [ECS CD](../Terraform/ecs_service_deployment_tf.md)

The purpose of using harness terraform ECS CD template is to streamline and automate the deployment process for multiple services and environments. This approach offers several benefits.

## [ECS Infra](../Terraform/ecs_infra_tf.md)

This documentation provides guidance on creating an Elastic Container Service (ECS) infrastructure using Terraform. The infrastructure includes IAM roles, an ECS cluster, a load balancer, a target group, security groups, HTTPS listeners, listener rules, and Route 53 records.

## [EKS Infra](../Terraform/eks_infra_tf.md)

This documentation provides guidance on how to streamline and automate the deployment process for EKS cluster using the Harness account level template.

## [EventBridge Scheduler Infra](../Terraform/eventbridge_scheduler_tf.md)

This documentation offers instructions for setting up EventBridge Scheduler infrastructure utilizing SQS, SNS, dead letter queues, and their subscriptions implemented using Terraform.

## [IAM Role/Policy Creation](../Terraform/iam_role_policy_tf.md)

This documentation provides guidance on how to automate the creation and updating of IAM roles and policies using the Harness stgt-cd-iam-role-policy template.

## [KMS Infra](../Terraform/kms_infra_tf.md)

This documentation provides guidance on creating KMS infra.


## [Manage S3 Resources](../Terraform/s3_resources_tf.md)

This documentation provides guidance on creating S3 resources and managing it.

## [RDS Infra](../Terraform/rds_infra_tf.md)

This documentation provides guidance on creating an AWS RDS infrastructure using Terraform from an Harness Template. The infrastructure includes creation of DB Cluster[Regional/Global], associated DB Instances, DB Subnet Group, DB Parameter Group, Secrets Manager, KMS Key, Cloud Watch Log Group and associated Policy, Security Group, IAM Roles and associated policies for communicating both with Cloudwatch and RDS services.

## [Redis Cluster Infra](../Terraform/redis_infra_tf.md)

This documentation provides guidance on creating an AWS Redis infrastructure using Terraform from an Harness Template. The infrastructure includes creation of DB Cluster[Regional/Global], associated DB Instances, DB Subnet Group, DB Parameter Group, Secrets Manager, KMS Key, Cloud Watch Log Group and associated Policy, Security Group, IAM Roles and associated policies for communicating both with Cloudwatch and Redis services.

## [Route53](../Terraform/r53_tf.md)

This documentation provides guidance on creating Route 53 CNAME Records and Health checks.

## [Secretsmanager Resources](../Terraform/secretsmanager_tf.md)

This documentation provides guidance on creating Secrets Manager with STATIC secrets.

## [SNS Resources](../Terraform/sns_tf.md)

This documentation provides guidance on creating SNS resources.

## [Solace EKS Infra](../Terraform/solace_eks_infra_tf.md)

This documentation provides guidance on deploying an EKS cluster capable of supporting the Solace service, in any AWS region, account, and environment, seamlessly using the Harness account-level template.

## [SQS Resources](../Terraform/sqs_tf.md)

This documentation provides guidance on creating SQS resources.

## [Statefile S3 Bucket](../Terraform/s3_backend_tf.md)

This documentation provides guidance on creating statefile backend bucket to manage the terraform statefiles.

## [WIZ Infra](../Terraform/wiz_iac_scan_tf.md)

This documentation provides guidance on performing infrastructure-as-code (IaC) scans using WIZ, ensuring that security best practices are followed in your code deployments.







