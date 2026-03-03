---
title: OpenSearch Deployment Instruction Steps
tags:
  - Harness
  - OpenSearch
  - AWS
---

## Provisioning and Configuration

### Pre-Requisites

#### OpenSearch Readiness

1. Check for the tech area delegates.
2. Validate for the Harness project for running a pipeline.
3. Access request for Harness Active Directory (AD) groups at the project level (ServiceNow (SNOW) request). Get the AD group from the Harness project as given below.
![OpenSearch Pre-req](../images/opensearch-pre-req.png)

URL: [https://united.servicenow.com/hrportal?id=sc\_cat\_item&table=sc\_cat\_item&sys\_id=e70c824f1bda2450e94696c4bd4 bcb1a](https://united.service-now.com/hrportal?id=sc_cat_item&table=sc_cat_item&sys_id=e70c824f1bda2450e94696c4bd4bcb1a)
4. Validate for the Amazon Web Services (AWS) connector (connecting from Harness to AWS accounts).
5. Check for presence of initial environment infrastructure setup.

#### AWS Readiness

1. Establishment of the AppCI.
2. AWS account should be integrated with Datadog.
3. Creation of the Venafi certificate for both the regions for the Custom Domain URL [(opensearch.<<env>>.<<appci>>.aws.ual.com)](https://opensearch.dev.ekk.aws.ual.com/).
4. Submit a SNOW request for acquiring access to the required AWS account. URL: [https://united.servicenow.com/hrportal?id=sc\_cat\_item&table=sc\_cat\_item&sys\_id=e70c824f1bda2450e94696c4bd4 bcb1a](https://united.service-now.com/hrportal?id=sc_cat_item&table=sc_cat_item&sys_id=e70c824f1bda2450e94696c4bd4bcb1a)
5. Make sure the portfolio AWS account is enabled with Datadog for the following resources:
    * AWS Simple Storage Service (S3)
    * AWS Simple Queue Service (SQS)
    * Elastic Container Service (ECS)
    * OpenSearch

If it is not enabled or failing to generate metrics for above resources, please submit a SNOW request to Cloud Engineering team.

## Set up the Harness Pipeline

Create a harness pipeline in the respective project of the Harness with the name as ‘OpenSearch Logging CD’ using the existing template [stgt-opensearch-logging](https://app.harness.io/ng/account/H6rHO8vtQYKelD\_wgjnMpA/settings/resources/templates/stgteaopensearchresources/template-studio/Pipeline/?versionLabel=v1.1&branch=main) and version v1.1

* Create a new Harness pipeline.
![OpenSearch Create Pipeline](../images/opensearch-create-pipeline.png)

* Select Opensearch template while creating the harness pipeline.
![OpenSearch Existing Template](../images/opensearch-create-using-template.png)

* OpenSearch template workflow.
![OpenSearch Template workflow](../images/opensearch-pipeline-workflow.png)

## Provisioning OpenSearch and Ingest Pipeline

Components provisioned with this Ingest pipeline deployment in Virginia (us-east-1) and Ohio (us-east-2) regions.

Stages involved in provisioning the OpenSearch cluster and ingestion:

1. AWS Systems Manager (SSM) update.
2. OpenSearch cluster
3. Base resources:
    * Identity and Access Management (IAM) roles
    * SQS
    * S3
    * ECS Cluster
4. Security Assertion Markup Language (SAML) configuration:
    * SAML enablement
    * Backend role mapping
5. Fluentd ECS Deploy
6. Outbound Connection Alias for Replication (us-east-1 & us-east-2)
7. CloudWatch (CW) alarm (auto-scaling)
8. S3-XRole

Procedure to be followed to provision OpenSearch cluster and ingest flow:

1. Create an input set `OS-Multi-Region-Deploy` providing all the details as per the below table:

### Pipeline input stages and variables

| Name | Description |
| --- | --- |
| awsconnector | Connector from Harness to AWS account |
| account_id | AWS Account ID |
| Environment | Deployment environment |
| delegate | Harness delegate |
| HostedzoneId | Hosted zone id |
| DomainName | “os-domain” – predefined |
| SubDomainNameWithDot | Portfolio level appci (ex: ekk) |
| Customendpoint | opensearch.<env>.<appci>.aws.ual.com – predefined format |
| ssmupdate | Retrieve the SSM parameters from AWS account (VPC, Subnet,Security groups) |
| osclustereast1 | OpenSearch cluster stage |
| ossge1 | Security group east1 |
| oscluestere1 | OpenSearch cluster east1 |
| osclustereast2 | OpenSearch cluster east2 |
| ossge2 | Security group east2 |
| oscluestere2 | OpenSearch cluster stage |
| baseresources | Base resources stage east1 |
| s3buckete1 | S3 bucket east1 |
| sqse1 | SQS east1 |
| iamrolee1 | IAM role east1 |
| ecsclustere1 | ECS cluster east1 |
| baseresourcesohio | Base resources stage east2 |
| iamrolee2 | IAM role east2 |
| Name | Description |
| sqse2 | SQS east2 |
| s3buckete2 | S3 bucket east2 |
| ecsclustere2 | ECS cluster east2 |
| ecsdeploye1 | ECS Deploy east1 |
| ecsdeploye2 | ECS Deploy east2 |
| cwalarm | Cloudwatch alarm stage |
| cwalarme1 | Cloudwatch alarm east1 |
| cwalarme2 | Cloudwatch alarm east2 |
| crossaccountrole | Cross account role creation |
| samlconfigva | SAML configuration east1 |
| samlconfigoh | SAML configuration east2 |
| replication_east1 | Connection alias for east1 (used for replication) |
| replication_east2 | Connection alias for east2 (used for replication) |
| EnableWarmNodes | Enable/Disable the Warm storage (True/False) |
| DataNodeCount | Number of Hot storage data nodes |
| ColdEnabled | Enable/Disable the Warm storage (True/False) |
| EBSVolumeSize | Size in GB (12288 is the maximum per node) |
| WarmNodeCount | Number of Warm nodes |

Example of the OpenSearch cluster follows:

* Create an input set providing the details.
![OpenSearch Inputset](../images/opensearch-inputset.png)

* Keep all the stages to `True`.
![OpenSearch Inputset True](../images/opensearch-all-stages-true.png)

* Provide data for input variables.
![OpenSearch Inputset data var](../images/opensearch-data-input-vars.png)

* Provide data for input variables.
![OpenSearch Inputset data var-2](../images/opensearch-data-input-vars-2.png)

* Provide data for input variables.
![OpenSearch Inputset data var-3](../images/opensearch-provide-data-input-vars-3.png)

* Provide data for input variables.
![OpenSearch Inputset data var-4](../images/opensearch-provide-data-input-vars-4.png)

* Provide data for input variables.
![OpenSearch Inputset data var-5](../images/opensearch-provide-data-input-vars-5.png)

* Provide data for input variables.
![OpenSearch Inputset data var-6](../images/opensearch-provide-data-input-vars-6.png)

* Provide data for input variables.
![OpenSearch Inputset data var-7](../images/opensearch-provide-data-input-vars-7.png)

Run the pipeline which will finish the setup of all the resources specified above in both the regions as per the naming standards.

Along with the above resources, ingest pipeline will cover setting up of the following:

* Route 53 weighted records pointing to east1 & east2 OpenSearch virtual private cloud (VPC) clusters.
* Event triggering from S3 to SQS.
* Auto-scaling of the Fluentd containers based on the number of SQS messages for processing.
* Enabling SAML integration.
* Policies for cross-cluster access. • Creation of assume roles for S3.
* Enable S3 configurations for pushing metrics to Datadog.
* Creation of connection alias for both the regions.

Note: When ‘ecs deploy’ stage is selected the ‘os cluster’ stage should be selected (since cluster endpoint will be forwarded from ‘os-cluster’ to ‘ecs-deploy’).

## S3 Bucket

Creation of the S3 bucket will be done by the base resources stage of the ingest pipeline.

Naming standards:

* `<os-AppCI>-kelk-<region>-os-bucket>`

Folder structure:

* `/appci/service/date/hour`

## SQS Provisioning

Creation of the SQS will be done by the base resources stage of the Ingest pipeline.

Naming standards:

* `<os-AppCI>-kelk-os-sqs-queue`

## Fluentd Custom Image

These tables show plugins included in Fluentd and environmental variables:

### Plugins included

|  |  |
| --- | --- |
| Plugin (version) | Purpose |
| fluent-plugin-opensearch(1.0.9) | Required to send your logs to OpenSearch, which will in turn create indices. |
| fluent-plugin-genhashvalue (1.1) | It helps to generate hash(md5/sha1/sha256/sha512) value. |
| fluent-plugin-s3 | S3 output plugin buffers event logs in local file and upload it to S3 periodically. S3 input plugin reads data from S3 periodically. |
| fluent-plugin-concat | Used to concat multiple event messages. |
| fluent-plugin-grok-parser | Support Logstash-inspired Grok format for parsing logs. |
| Fluent-plugin-rewrite-tag-filter | Re-emit a record with rewrited tag when a value matches/unmatches with the regular expression. |
| Fluent-plugin-parser-cri | Fluentd parser plugin to parse Kubernetes Container Runtime Interface (CRI )logs. |
| fluent-plugin-record-modifier | Filter plugin for modifying event record. |
| fluent-plugin-multi-format-parser | Use multiple <pattern>s to specify multiple parser formats. |
| Typhoeus | It can be handled for HTTP keepalive. |

### Configuration environmental variables

|  |  |  |  |
| --- | --- | --- | --- |
| Variable – Key | Value | Description |
| FORWARD_TAG_PREFIX |  |  |  |
| HTTP_IN_PORT | 8080 |  |  |
| REWRITE_TAG_LOG_LEVEL | info |  |  |
| S3_IN_LOG_LEVEL | info |  |  |
| S3_ADD_OBJECT_METADATA | true |  |  |
| S3_IN_STORE_AS | gzip |  |  |
| S3_IN_BUCKET_NAME | logging-<env>-<region>-<aws acc no> |  |
| S3_IN_BUCKET_REGION | us-east-1 |  |
| S3_IN_QUEUE_NAME | logging- <env>-<region><aws acc no> |  |
| S3_IN_WAIT_TIME_SEC | 10 |  |
| AWS_ELASTICSEARCH_BULK_MESSAGE | 4MB |  |
| AWS_ELASTICSEARCH_COMPRESSION_LEVEL | default_compression |  |
| AWS_ELASTICSEARCH_REQUEST_TIMEOUT | 120s |  |
| AWS_ELASTICSEARCH_URL | <<OS Cluster Endpoint>> |  |
| AWS_ELASTICSEARCH_REGION | us-east-1 |  |
| AWS_ELASTICSEARCH_BUFFER_TOTAL_LIMIT_SIZE | 8GB |  |
| AWS_ELASTICSEARCH_BUFFER_CHUNK_LIMIT_SIZE | 4MB |  |
| AWS_ELASTICSEARCH_BUFFER_CHUNK_FULL_TH RESHOLD | 0.85 |  |
| AWS_ELASTICSEARCH_BUFFER_QUEUE_LIMIT_LE NGTH | 4,000 |  |
| AWS_ELASTICSEARCH_BUFFER_FLUSH_THREAD_C OUNT | 4 |  |
| AWS_ELASTICSEARCH_BUFFER_FLUSH_INTERVAL | 2s |  |
| AWS_ELASTICSEARCH_BUFFER_OVERFLOW_ACTI ON | drop_oldest_chunk |  |
| AWS_ELASTICSEARCH_BUFFER_RETRY_WAIT | 1 |  |
| AWS_ELASTICSEARCH_BUFFER_RETRY_MAX_TIMES | 5 |  |
| ELASTICSEARCH_RELOAD_CONNECTIONS | false |  |
| AWS_ELASTICSEARCH_BUFFER_NUM_THREADS | 12 |  |
| AWS_ELASTICSEARCH_BUFFER_FLUSH_AT_SHUTD OWN | true |  |
| AWS_ELASTICSEARCH_BUFFER_FLUSH_MODE | interval |  |
| ELASTICSEARCH_RECONNECT_ON_ERROR | true |  |
|ELASTICSEARCH\_RELOAD\_ON\_FAILURE | true | |

Note: Configurations included to enable auto-discovery and to push metrics to Datadog.

## DR Setup

Cross-cluster replication always happens from Leader cluster (us-east-1) to Follower cluster (us-east-2), as depicted in the following diagram:

* DR setup cross-cluster replication
![OpenSearch DR](../images/opensearch-dr-setup.png)

## Post-Deployment

1. Validation of all the resources as per the naming standards & checklist (section 1.8 & 1.9).
2. Submit SNOW request for Security Assertion Markup Language (SAML) integration to Oracle Access Manager (OAM) team. URL: [https://united.servicenow.com/hrportal?id=sc\_cat\_item&table=sc\_cat\_item&sys\_id=d77c006447057514c1517351e3 6d43f1](https://united.service-now.com/hrportal?id=sc_cat_item&table=sc_cat_item&sys_id=d77c006447057514c1517351e36d43f1)
    **Details to be provided**:
      * AWS account number
      * AppCI
      * Provider ID (custom domain URL)
      * Assertion Consumer Service (ACS) URL ([opensearch.<<env>>.<<appci>>.aws.ual.com](https://opensearch.dev.ekk.aws.ual.com/)
      /\_dashboards/\_opendistro/\_security/saml/acs)

3. Internal/External

## Naming Standards

| Resource | Naming |
| --- | --- |
| OS Cluster: | <os-AppCI>-kelk-os-cluster |
| S3 Bucket Name: | <os-AppCI>-kelk-<region>-os-bucket |
| Fluentd Service: | <os-AppCI>-kelk-os-fluentd-service |
| SQS Queue: | <os-AppCI>-kelk-os-sqs-queue |
| Domain Name: | <os-AppCI>-kelk-<region>-os-domain |
| Alarms: | <os-AppCI>-kelk-os-sqs-depth-alarm |
| Log Group: | <os-AppCI>-kelk-os-loggroup |
| S3 cross account role: | CrossAccount-Role-KELK |
| Security Group: | sg-055e001cce3717b14 |
| DNS: | opensearch.<env>.<os-AppCI>aws.ual.com |
| FluentBit ECS Role: | Harness-<env>-kelk-os-EcsExecutionRole |
| Connection alias: | <APPCI>-kelk-os-oh-alias |

## Validation Checklist after Provisioning

1. Validate the S3 bucket and name as per the standards.
2. Check for the event trigger configuration to S3.
3. Check for the creation of S3 Filter for the Metrics.
4. Validate the S3 cross-account role creation.
5. IAM roles.
6. Validate the SQS and name as per the standards.
7. Validate the CW alarm for auto-scaling configuration of Fluentd ECS service.
8. Validate the SAML configuration.
9. Validate the Harness execution role mapping to the backend role in Kibana.
10. Validate the Fluentd task logs for any errors.
11. Environment variables for the Fluentd instances.
12. Datadog configurations for the Fluentd instances.
13. Validate the Master, Data and UltraWarm nodes for the Amazon Elastic Block Storage (EBS) volumes configured.
14. Validate the enablement of the Cold storage.
15. Validate the creation of the connection alias.
16. Validate the metrics in Datadog dashboard for all the services: Fluent Bit, S3, SQS, Fluentd, and OpenSearch. (in case of any issue a request needs to be submitted with Cloud Engineering team)
17. Validate the R53 CNAME records for both the clusters and the weightage.
18. Validate the OpenSearch Dashboard access.

External Links:
  
* [stgt-opensearch-logging](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgteaopensearchresources/template-studio/Pipeline/?versionLabel=v1.1&branch=main)

* [Github repo](https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/tree/feature/os-stg-fluentd)
