---
tags:
  - AWS
  - SQS
---

# Provision SQS Queue and IAM Access Policy

Amazon SQS is a fully managed message queuing service that decouples application components. It provides reliable, scalable, and secure communication between distributed systems, ensuring messages are processed asynchronously.

!!! info "Create New SQS Queue"

    To Create new SQS queue enable `CreateSQS` input variable to `true`, the SQS queue will be created with standard naming convention `${AppCI}-${ServiceName}-${Env}-sqs`. The SQS IAM policy will be added to the centralized aws resources IAM role.
    
    !!! note "SQS Metadata"
        
        * SQS Queue Name: `${AppCI}-${ServiceName}-${Env}-sqs`
        * SQS Queue Iam Policy: `Harness-<AppCI>-SQSAccessRolePolicy-<AWS::Region>`
        * IAM Role Name: `Harness-<AppCI>-<Env>-AwsResource-<AWS::Region>`
        * Cloudformation Stack Name: `harness-<ApplicationCI>-<ServiceName>-<Environment>-<Region>-aws-sqs`

![SQS CFN Stack](../../../images/aws-resource-cfn-sqs.png)

To create new SQS queue, it needs below configuration details add to the parameters.json file.

!!! tip "Sample parameters.json file"

    Please go through the below sample parameters.json file which has sqs queue configuration.

    ??? example "Expand to view sample parameters.json with sqs queue configuration"

        === ":fontawesome-brands-aws:{ .json } parameters.json"

            ``` json
                {
                "common": {
                  "AppCI": "cru"

                },
                "regions": {
                    "dev": {
                        "us-east-2": {
                            "Region": "us-east-2"
                          }
                    }
                },
                "environments": {
                  "dev": {
                    "JAVA_ENVIRONMENT": "dev"
                  }
                },
                "services": {
                  "helloworld": {
                    "ServiceName": "helloworld"
                  }
                },
                "sqs": {
                    "SQSCustomKey": "alias/aws/sqs"
                }
            }
            ```

**Parameters and Refs**:

• `SQSCustomKey`: This variable specifies the ID of an AWS Key Management Service (KMS) for Amazon SQS, or a custom KMS. To use the AWS managed KMS for Amazon SQS, specify a (default) alias ARN, alias name (for example alias/aws/sqs), key ARN, or key ID. </br>

??? "Expand to view Cloudformation yaml for SQS Queue"

    === ":fontawesome-brands-github:{ .github } sqs.yaml"

      ```yaml
          ---
          AWSTemplateFormatVersion: "2010-09-09"
          Parameters:
            AppCI:
              Type: String
            ServiceName:
              Type: String
            Env:
              Type: String
              AllowedValues:
                - dev
                - qa
                - stg
                - prd
            SQSCustomKey:
              Type: String
              Default: "alias/aws/sqs"
            CreateSQSQueue:
              Type: String
              Default: "true"
              AllowedValues:
                - "true"
                - "false"

          Conditions:
            CreateSQSQueue:
              Fn::Equals:
                - !Ref CreateSQSQueue
                - true

          Resources:
            SQSQueue:
              Type: AWS::SQS::Queue
              Condition: CreateSQSQueue
              Properties:
                KmsMasterKeyId: !Ref SQSCustomKey
                QueueName: !Sub '${AppCI}-${ServiceName}-${Env}-sqs'
                Tags:
                  - Key: ApplicationCI
                    Value: !Ref AppCI
                  - Key: Env
                    Value: !Ref Env
                  - Key: ServiceName
                    Value: !Ref ServiceName
                  - Key: Name
                    Value: !Sub '${AppCI}-${ServiceName}-${Env}-sqs'

          Outputs:
            SQSQueueArn:
              Description: A reference to the AWS SQS Queue
              Condition: CreateSQSQueue
              Value: !GetAtt SQSQueue.Arn
      ```

![SQS Provision](../../../images/aws-sqs-provision.png)
