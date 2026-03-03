---
title: Standard Product Tags for AWS Resources
tags:
  - Product Tags
  - IAC
  - Product Catalog
  - ACE Platform Engineering
---

## Overview

As part of the **AcePECloudNext** initiative, every AWS resource provisioned through **Harness standard templates** must include **mandatory product tags**. These tags ensure traceability, accountability, and operational insight for all cloud infrastructure across environments.

Tags serve as the foundation for:

- Resource ownership identification

- Automation traceability

- Cost attribution and chargeback

- Security compliance and posture analysis

- Policy enforcement via tagging-based controls (e.g., SCP, IAM conditions)

!!! danger "Important"

    Different teams have specific tag requirements. Failure to apply the required tags may result in non-compliance and potential security risks. All tags help in tracking/traceability of resource provisioning.

## Tags

### CDR Required Tags

These tags are **mandatory** for CDR (Cloud Data & Reporting) compliance:

**Tag Key**            | **Description**                                                           | **Example**                     | **Required by CDR**    |
-----------------------|---------------------------------------------------------------------------|---------------------------------|-----------------------|
`ApplicationCI`      | Logical name of the application or microservice                            | `cru`                             | Yes |
`env`                | Target environment                                                         | `dev`, `stg`, `prd`               | Yes |

### Platform Engineering Required Tags

These tags are **mandatory** for Platform Engineering automation and tracking:

**Tag Key**            | **Description**                                                           | **Example**                     | **Required by Platform Engineering** |
-----------------------|---------------------------------------------------------------------------|---------------------------------|-------------------------------------|
`TemplateName`       | Harness template name used for resource provisioning                       | `stgt-cd-ecs-infra`               | Yes |
`TemplateVersion`    | Version of the Harness template                                            | `v1.0.2`                          | Yes |
`PipelineName`       | Name of the Harness pipeline triggering the provisioning                   | `Cru-Infra-Deploy`                | Yes |
`PipelineSequenceID` | Harness execution ID (for traceability to a specific pipeline run)         | `124378`                          | Yes |
`TagSchemeVersion`   | Version identifier for tagging scheme (to track compliance initiatives)    | `AcePECloudNext`                  | Yes |

### Optional Tags

These tags are **optional** but recommended for enhanced tracking and automation:

**Tag Key**            | **Description**                                                           | **Example**                     | **Required**           |
-----------------------|---------------------------------------------------------------------------|---------------------------------|-----------------------|
`TerraformModuleName`      | The name of the terraform module used to provision the aws resource                            | `ecs`                             | No |
`TerraformModuleVersion`      | The version of the terraform module used to provision the aws resource                            | `v1.0.0`                             | No |
`CloudformationStackID`      | The cloudformation stack ID | `harness-emw-community-hub-alb-stack`                             | No |
`PlatformOwner`      | Platform team responsible for infrastructure automation                    | `AcePlatformEngineering`          | No |

### Tag Enforcement in Infrastructure Templates

#### Usage

!!! tip "Usage Guidelines"

    * These tags should be automatically applied by the standard Harness templates.
    * Do not manually modify or remove these tags unless explicitly instructed by the platform team.
    * Ensure that the values provided for each tag are accurate and consistent.
    * These tags are case-sensitive.

??? example "Expand to view sample terraform and cloudformation code using product tags"

    === ":fontawesome-brands-aws:{ .aws } main.tf"
    
    ```hcl
    variable "common_tags" {

      type = map(string)

      default = {

        ApplicationCI       = "cru"

        env                 = "prd"

        PlatformOwner       = "AcePlatformEngineering"

        TemplateName        = "stgt-cd-ecs-infra"

        TemplateVersion     = "v1.0.2"

        PipelineName        = "cru-Infra-Deploy"

        PipelineSequenceID  = "123456"

        TagSchemeVersion    = "AceCloudNext"

      }

    }

    resource "aws_s3_bucket" "sample" {

      bucket = "sample-bucket"

      tags = var.common_tags

    }
    ```

    === ":fontawesome-brands-aws:{ .aws } cloudformation.yaml"

    ```yaml

    Parameters:
      ApplicationCI:
        Type: String
      Environment:
        Type: String
      PlatformOwner:
        Type: String
      TemplateName:
        Type: String
      TemplateVersion:
        Type: String
      PipelineName:
        Type: String
      PipelineSequenceID:
        Type: String
      TagSchemeVersion:
        Type: String

    Resources:
      S3Bucket:
        Type: AWS::S3::Bucket
        Properties:
          BucketName: example-bucket
          Tags:
            - Key: ApplicationCI
              Value: !Ref ApplicationCI
            - Key: env
              Value: !Ref Environment
            - Key: PlatformOwner
              Value: !Ref PlatformOwner
            - Key: TemplateName
              Value: !Ref TemplateName
            - Key: TemplateVersion
              Value: !Ref TemplateVersion
            - Key: PipelineName
              Value: !Ref PipelineName
            - Key: PipelineSequenceID
              Value: !Ref PipelineSequenceID
            - Key: TagSchemeVersion
              Value: !Ref TagSchemeVersion
    ```

!!! success "standard product tags"

    ![product_tags](../images/product-tags.png)

### Harness Template Best Practices

- **Centralize tag definitions** in a single variable block or parameter file.

- Always use `${pipeline.name}` and `${pipeline.sequenceId}` for runtime resolution in Harness pipelines.

- Apply tags consistently across all resource blocks in your template.

- Perform validation in pre-deploy steps to ensure required tag values are passed.

### Benefits of Tag Standardization

- **Enhanced Traceability:** Easily track resources back to the application, environment, provisioning pipeline, and template used.

- **Security Auditing**: Enables tracking of which template/pipeline created which resource.

- **Cost Attribution**: Enhances granularity in cost analysis and chargeback models.

- **Automation Maturity**: Simplifies debugging and lifecycle management of cloud infrastructure.

- **Governance**: Helps in enforcing organizational policies and compliance mandates.

- **Operational Efficiency:** Streamlines resource management and troubleshooting.

### Compliance Guidelines

**Requirement**                               | **Status**       |
----------------------------------------------|------------------|
All resources have product tags                | Mandatory       |
Tags must be dynamically passed                | Mandatory       |
Resources must include TagSchemeVersion        | Mandatory       |
Legacy resources without tags must be flagged  | Recommended     |

!!! warning "Considerations"

    Ensure that your Harness templates are configured to automatically apply these tags during resource provisioning. Regularly review and audit your AWS resources to verify the presence and accuracy of these tags.

### Revision History

**Version** | **Date**      | **Author**            | **Notes**                 |
------------|---------------|-----------------------|---------------------------|
1.0.0   | 2025-04-10 | Arun Kumar Immadi | Initial tag specification for standardization |

### Summary

These tags are **non-negotiable** and must be applied to all AWS resources via Harness pipelines. This ensures robust governance, cost optimization, and traceability across environments and teams adopting to AcePECloudNext products.
