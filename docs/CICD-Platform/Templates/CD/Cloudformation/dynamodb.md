---
tags:
  - AWS
  - DynamoDB
---

# Provision DynamoDB Table and IAM Access Policy

Amazon DynamoDB is a NoSQL database service that delivers fast and predictable performance. With CloudFormation, you can define tables, keys, and throughput settings. </br>

!!! info "Create New DynamoDB"

    To Create new DynamoDB enable `CreateKinesis` input variable to `true`, the DynamoDB table will be created with standard naming convention `<AppCI>-<ServiceName>-<DBTableName>`. The DynamoDB IAM policy will be added to the centralized aws resources IAM role.

    !!! note "DynamoDB Metadata"
        
        * DynamoDB Table Name: `<AppCI>-<ServiceName>-<DBTableName>`
        * DynamoDB Iam Policy: `Harness-<AppCI>-DynamoDBAccessRolePolicy-<AWS::Region>`
        * IAM Role Name: `Harness-<AppCI>-<Env>-AwsResource-<AWS::Region>`
        * Cloudformation Stack Name: `harness-<ApplicationCI>-<ServiceName>-<Environment>-<Region>-aws-ecs`

![DynamoDB CFN Stack](../../../images/dynamodb-cfn-stack.png)

To create new DynamoDB Table, it needs below configuration details add to the parameters.json file.

!!! tip "Sample parameters.json file"

    Please go through the below sample parameters.json file which has dynamodb table configuration.

    ??? example "Expand to view sample parameters.json with dynamodb table configuration"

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
                "dynamoDB": {
                    "ReplicaRegion": "us-east-2",
                    "DeletionProtection": "false",
                    "PrimaryAttributeType": "S" ,
                    "SecondaryAttributeType": "N",
                    "PrimaryAttributeName": "partitionId" , 
                    "SecondaryAttributeName": "sortKey",
                    "DBTableName": "test-db",
                    "TableToCreate": "DynamoDb"
                }
            }
            ```

**Parameters and Refs**:

• `DBTableName`: A name for the table. If you don't specify a name, AWS CloudFormation generates a unique physical ID and uses that ID for the table name. </br>

• `TableToCreate`: The type of the DB table needs to be created. [DynamoDb, PrimaryKeyOnlyDynamoDb, TTLDynamoDb] </br>

• `DeletionProtection`: Determines if a table is protected from deletion. When enabled, the table cannot be deleted by any user or process. This setting is disabled by default. </br>

• `ReplicaRegion`: Replicating your DynamoDB tables automatically across your choice of AWS Regions. </br>

• `PrimaryAttributeType`: The data type for the attribute. The attribute is of type String(S). </br>

• `PrimaryAttributeName`: The name of the primary attribute. A simple primary key, composed of one attribute known as the partition key. </br>

• `SecondaryAttributeType`: The data type for the attribute. The attribute is of type Number(N). </br>

• `SecondaryAttributeName`: The name of the secondary attribute. The sort key of an item is also known as its range attribute. </br>

??? "Expand to view Cloudformation yaml for DynamoDB Table"

    === ":fontawesome-brands-github:{ .github } dynamodb.yaml"

       ```yaml
              ---
              AWSTemplateFormatVersion: '2010-09-09'
              Description: DynamoDB Global Table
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
                ReplicaRegion:
                  Type: String
                  Default: "us-east-1"
                DBTableName:
                  Type: String
                  Default: "test-db"
                TTLDBTableName:
                  Type: String
                  Default: "test-db1"
                PrimaryDBTableName:
                  Type: String
                  Default: "test-db2"
                PrimaryAttributeName:
                  Type: String
                  Default: "S"
                PrimaryAttributeType:
                  Type: String
                  Default: "partitionId"
                SecondaryAttributeName:
                  Type: String
                  Default: "N"
                SecondaryAttributeType:
                  Type: String
                  Default: "sortKey"
                DeletionProtection:
                  Type: String
                  Default: "false"
                TTLAtributeName:
                  Type: String
                  Default: "ttl"
                TableToCreate:
                  Type: String
                  AllowedValues:
                    - DynamoDb
                    - PrimaryKeyOnlyDynamoDb
                    - TTLDynamoDb

              Conditions:
                CreateDynamoDb: !Equals [!Ref TableToCreate, "DynamoDb"]
                CreatePrimaryKeyOnlyDynamoDb: !Equals [!Ref TableToCreate, "PrimaryKeyOnlyDynamoDb"]
                CreateTTLDynamoDb: !Equals [!Ref TableToCreate, "TTLDynamoDb"]

              Resources:
                DynamoDb:
                  Type: AWS::DynamoDB::GlobalTable
                  Condition: CreateDynamoDb
                  Properties:
                    TableName: !Sub  '${AppCI}-${ServiceName}-${DBTableName}'
                    AttributeDefinitions:
                      - AttributeName: !Ref PrimaryAttributeName
                        AttributeType: !Ref PrimaryAttributeType
                      - AttributeName: !Ref SecondaryAttributeName
                        AttributeType: !Ref SecondaryAttributeType
                    BillingMode: PAY_PER_REQUEST
                    KeySchema:
                      - AttributeName: !Ref PrimaryAttributeName
                        KeyType: HASH
                      - AttributeName: !Ref SecondaryAttributeName
                        KeyType: RANGE
                    Replicas:
                      - Region:
                          Ref: AWS::Region
                        Tags:
                          - Key: ApplicationCI
                            Value: !Ref AppCI
                          - Key: Env
                            Value: !Ref Env
                          - Key: ServiceName
                            Value: !Ref ServiceName
                          - Key: Name
                            Value: !Sub '${AppCI}-${ServiceName}-${DBTableName}'
                        ContributorInsightsSpecification:
                          Enabled: true
                        DeletionProtectionEnabled: !Ref DeletionProtection
                        PointInTimeRecoverySpecification:
                          PointInTimeRecoveryEnabled: true
                        TableClass: STANDARD
                      - Region: !Ref ReplicaRegion
                        Tags:
                          - Key: ApplicationCI
                            Value: !Ref AppCI
                          - Key: Env
                            Value: !Ref Env
                          - Key: ServiceName
                            Value: !Ref ServiceName
                          - Key: Name
                            Value: !Sub '${AppCI}-${ServiceName}-${DBTableName}'
                        ContributorInsightsSpecification:
                          Enabled: true
                        DeletionProtectionEnabled: !Ref DeletionProtection
                        PointInTimeRecoverySpecification:
                          PointInTimeRecoveryEnabled: true
                        TableClass: STANDARD
                    SSESpecification:
                      SSEEnabled: true
                      SSEType: KMS
                    StreamSpecification:
                      StreamViewType: NEW_IMAGE

                DynamoDbTTL:
                  Type: AWS::DynamoDB::GlobalTable
                  Condition: CreateTTLDynamoDb
                  Properties:
                    TableName: !Sub  '${AppCI}-${ServiceName}-${TTLDBTableName}'
                    AttributeDefinitions:
                      - AttributeName: !Ref PrimaryAttributeName
                        AttributeType: !Ref PrimaryAttributeType
                      - AttributeName: !Ref SecondaryAttributeName
                        AttributeType: !Ref SecondaryAttributeType
                    BillingMode: PAY_PER_REQUEST
                    KeySchema:
                      - AttributeName: !Ref PrimaryAttributeName
                        KeyType: HASH
                      - AttributeName: !Ref SecondaryAttributeName
                        KeyType: RANGE
                    Replicas:
                      - Region:
                          Ref: AWS::Region
                        Tags:
                          - Key: ApplicationCI
                            Value: !Ref AppCI
                          - Key: Env
                            Value: !Ref Env
                          - Key: ServiceName
                            Value: !Ref ServiceName
                          - Key: Name
                            Value: !Sub '${AppCI}-${ServiceName}-${TTLDBTableName}'
                        ContributorInsightsSpecification:
                          Enabled: true
                        DeletionProtectionEnabled: !Ref DeletionProtection
                        PointInTimeRecoverySpecification:
                          PointInTimeRecoveryEnabled: true
                        TableClass: STANDARD
                      - Region: !Ref ReplicaRegion
                        Tags:
                          - Key: ApplicationCI
                            Value: !Ref AppCI
                          - Key: Env
                            Value: !Ref Env
                          - Key: ServiceName
                            Value: !Ref ServiceName
                          - Key: Name
                            Value: !Sub '${AppCI}-${ServiceName}-${TTLDBTableName}'
                        ContributorInsightsSpecification:
                          Enabled: true
                        DeletionProtectionEnabled: !Ref DeletionProtection
                        PointInTimeRecoverySpecification:
                          PointInTimeRecoveryEnabled: true
                        TableClass: STANDARD
                    SSESpecification:
                      SSEEnabled: true
                      SSEType: KMS
                    StreamSpecification:
                      StreamViewType: NEW_IMAGE
                    TimeToLiveSpecification:
                      AttributeName: !Ref TTLAtributeName
                      Enabled: true

                DynamoDbPrimary:
                  Type: AWS::DynamoDB::GlobalTable
                  Condition: CreatePrimaryKeyOnlyDynamoDb
                  Properties:
                    TableName: !Sub '${AppCI}-${ServiceName}-${PrimaryDBTableName}'
                    AttributeDefinitions:
                      - AttributeName: !Ref PrimaryAttributeName
                        AttributeType: !Ref PrimaryAttributeType
                    BillingMode: PAY_PER_REQUEST
                    KeySchema:
                      - AttributeName: !Ref PrimaryAttributeName
                        KeyType: HASH
                    Replicas:
                      - Region:
                          Ref: AWS::Region
                        Tags:
                          - Key: ApplicationCI
                            Value: !Ref AppCI
                          - Key: Env
                            Value: !Ref Env
                          - Key: ServiceName
                            Value: !Ref ServiceName
                          - Key: Name
                            Value: !Sub '${AppCI}-${ServiceName}-${PrimaryDBTableName}'
                        ContributorInsightsSpecification:
                          Enabled: true
                        DeletionProtectionEnabled: !Ref DeletionProtection
                        PointInTimeRecoverySpecification:
                          PointInTimeRecoveryEnabled: true
                        TableClass: STANDARD
                      - Region: !Ref ReplicaRegion
                        Tags:
                          - Key: ApplicationCI
                            Value: !Ref AppCI
                          - Key: Env
                            Value: !Ref Env
                          - Key: ServiceName
                            Value: !Ref ServiceName
                          - Key: Name
                            Value: !Sub '${AppCI}-${ServiceName}-${PrimaryDBTableName}'
                        ContributorInsightsSpecification:
                          Enabled: true
                        DeletionProtectionEnabled: !Ref DeletionProtection
                        PointInTimeRecoverySpecification:
                          PointInTimeRecoveryEnabled: true
                        TableClass: STANDARD
                    SSESpecification:
                      SSEEnabled: true
                      SSEType: KMS
                    StreamSpecification:
                      StreamViewType: NEW_IMAGE

              Outputs:
                DynamoDbTableArn:
                  Description: A reference to the AWS DynamoDB table
                  Condition: CreateDynamoDb
                  Value: !GetAtt DynamoDb.Arn

                DynamoDbTableTTLArn:
                  Description: A reference to the AWS DynamoDB table
                  Condition: CreateTTLDynamoDb
                  Value: !GetAtt DynamoDbTTL.Arn

                DynamoDbPrimaryArn:
                  Description: A reference to the AWS DynamoDB table
                  Condition: CreatePrimaryKeyOnlyDynamoDb
                  Value: !GetAtt DynamoDbPrimary.Arn
       ```

![DynamoDB Table](../../../images/dynamodb-resource.png)
