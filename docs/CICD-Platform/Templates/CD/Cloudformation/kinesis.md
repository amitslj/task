---
tags:
  - AWS
  - Kinesis
---

# Provision Kinesis Stream and Access Policy

Amazon Kinesis is a service for processing real-time data streams. With CloudFormation, you can define a stream with its shard count and configure retention policies. </br>

!!! info "Create New Kinesis Stream"

    To Create new Kinesis Stream enable `CreateKinesis` input variable to `true`, the kinesis stream will be created with standard naming convention `<AppCI>-<ServiceName>-kinesis`. The Kinesis IAM policy will be added to the centralized aws resources IAM role.

    !!! note "Kinesis Metadata"
        
        * Kinesis Stream Name: `<AppCI>-<ServiceName>-kinesis`
        * Kinesis Iam Policy: `Harness-<AppCI>-KinesisAccessRolePolicy-<AWS::Region>`
        * IAM Role Name: `Harness-<AppCI>-<Env>-AwsResource-<AWS::Region>`
        * Cloudformation Stack Name: `harness-<ApplicationCI>-<ServiceName>-<Environment>-<Region>-aws-ecs`

![Kinesis CFN Stack](../../../images/kinesis-cfn-stack.png)

To create new Kinesis Stream, it needs below configuration details add to the parameters.json file.

!!! tip "Sample parameters.json file"

    Please go through the below sample parameters.json file which has kinesis stream configuration.

    ??? example "Expand to view sample parameters.json with kinesis stream configuration"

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
                "kinesis": {
                    "StreamMode": "ON_DEMAND",
                    "KmsKey": "alias/aws/kinesis",
                    "ShardCount": "4",
                    "StreamRetentionPeriodHours": "168" 
                }
            }
            ```

**Parameters and Refs**:

• `StreamMode`: Specifies the capacity mode to which you want to set your data stream. Currently, in Kinesis Data Streams, you can choose between an on-demand capacity mode and a provisioned capacity mode for your data streams. </br>

• `KmsKey`: The GUID for the customer-managed AWS KMS key to use for encryption. This value can be a globally unique identifier, a fully specified Amazon Resource Name (ARN) to either an alias or a key, or an alias name prefixed by "alias/".You can also use a master key owned by Kinesis Data Streams by specifying the alias aws/kinesis. </br>

• `ShardCount`: The number of shards that the stream uses. For greater provisioned throughput, increase the number of shards. </br>

• `RetentionPeriodHours`: The number of hours for the data records that are stored in shards to remain accessible. The default value is 24. </br>

??? "Expand to view Cloudformation yaml for Kinesis Stream"

    === ":fontawesome-brands-github:{ .github } kinesis.yaml"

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
                    - dev-ma
                    - qa
                    - qa-ma
                    - stg
                    - prd
                    - prd-ma
                KMSKey:
                  Type: String
                StreamMode:
                  Type: String
                StreamRetentionPeriodHours:
                  Type: String
                CreateKinesisStream:
                  Type: String
                  Default: "true"
                  AllowedValues:
                    - "true"
                    - "false"

              Conditions:
                CreateKinesisStream:
                  Fn::Equals:
                    - !Ref CreateKinesisStream
                    - true

              Resources:
                KinesisStream:
                  Type: AWS::Kinesis::Stream
                  Properties:
                    Name: !Sub '${AppCI}-${ServiceName}-kinesis'
                    RetentionPeriodHours: !Ref StreamRetentionPeriodHours
                    StreamEncryption:
                      EncryptionType: KMS
                      KeyId: !Ref KMSKey
                    StreamModeDetails:
                      StreamMode: !Ref StreamMode
                    Tags:
                      - Key: ApplicationCI
                        Value: !Ref AppCI
                      - Key: Env
                        Value: !Ref Env
                      - Key: ServiceName
                        Value: !Ref ServiceName
                      - Key: Name
                        Value: !Sub '${AppCI}-${ServiceName}-kinesis'
              Outputs:
                KinesisStreamArn:
                  Description: A reference to the AWS KinesisStream Arn
                  Condition: CreateKinesisStream
                  Value: !GetAtt KinesisStream.Arn
       ```

![Kinesis Stream](../../../images/kinesis-resource.png)
