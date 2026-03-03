---
tags:
  - AWS
  - SNS
---

# Provision SNS Topic and IAM Access Policy

Amazon SNS is a fully managed publish/subscribe (pub/sub) messaging service that allows applications, services, and devices to communicate via messages. It supports different protocols, including email, HTTP/HTTPS, and SMS, for flexible notifications and workflows.

!!! info "Create New SNS Topic"

    To Create new SNS topic enable `CreateSNS` input variable to `true`, the SNS topic will be created with standard naming convention `${AppCI}-${ServiceName}-${Env}-sns`. The SNS IAM policy will be added to the centralized aws resources IAM role.
    
    !!! note "SNS Metadata"
        
        * SNS Topic Name: `${AppCI}-${ServiceName}-${Env}-sns`
        * SNS Topic Iam Policy: `Harness-<AppCI>-SNSAccessRolePolicy-<AWS::Region>`
        * IAM Role Name: `Harness-<AppCI>-<Env>-AwsResource-<AWS::Region>`
        * Cloudformation Stack Name: `harness-<ApplicationCI>-<ServiceName>-<Environment>-<Region>-aws-sns`

To create new SNS topic, it needs below configuration details add to the parameters.json file.

!!! tip "Sample parameters.json file"

    Please go through the below sample parameters.json file which has sns topic configuration.

    ??? example "Expand to view sample parameters.json with sns topic configuration"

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
                "sns": {
                    "SNSCustomKey": "alias/aws/sns"
                }
            }
            ```

**Parameters and Refs**:

• `SNSCustomKey`: The ID of an AWS managed customer master key (CMK) for Amazon SNS or a custom CMK. For more information, see Key terms. </br>

??? "Expand to view Cloudformation yaml for SNS Topic"

    === ":fontawesome-brands-github:{ .github } sns.yaml"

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
            SNSCustomKey:
              Type: String
              Default: "alias/aws/sns"
            CreateSNSTopic:
              Type: String
              Default: "true"
              AllowedValues:
                - "true"
                - "false"

          Conditions:
            CreateSNSTopic:
              Fn::Equals:
                - !Ref CreateSNSTopic
                - true

          Resources:
            SNSTopic:
              Type: AWS::SNS::Topic
              Condition: CreateSNSTopic
              Properties:
                KmsMasterKeyId:
                  Ref: SNSCustomKey
                TopicName: !Sub '${AppCI}-${ServiceName}-${Env}-sns'
                Tags:
                  - Key: ApplicationCI
                    Value: !Ref AppCI
                  - Key: Env
                    Value: !Ref Env
                  - Key: ServiceName
                    Value: !Ref ServiceName
                  - Key: Name
                    Value: !Sub '${AppCI}-${ServiceName}-${Env}-sns'

          Outputs:
            SNSTopicArn:
              Description: A reference to the AWS SNS Topic
              Condition: CreateSNSTopic
              Value: !Ref SNSTopic
      ```

![SNS Provision](../../../images/aws-sns-provision.png)
