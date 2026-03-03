---
tags:
  - AWS
  - IAM
---

# Provision AWS Resource Specific IAM Role and Access Policies

This workflow outlines the process of dynamically attaching IAM policies to a single IAM role (ResourceManagerRole) based on the dynamically provisioned AWS resources. This ensures efficient and secure permission management.

!!! info "IAM Role and Dynamic Policy Attachment"

    A centralized IAM role with dynamic policy attachment streamlines permissions management by attaching specific IAM policies based on AWS resources provisioned through input flags in the Harness pipeline. When a flag (e.g., CreateS3, CreateLambda) is set to true, the corresponding resource is provisioned, and its required policy is dynamically attached to the centralized IAM role. This approach ensures the role adheres to the principle of least privilege, granting only the necessary permissions for selected resources, enhancing security, scalability, and automation.
    
    !!! note "IAM Metadata"
        
        * IAM Role Name: `Harness-<AppCI>-<Env>-AwsResource-<AWS::Region>`
        * Cloudformation Stack Name: `harness-<ApplicationCI>-<ServiceName>-<Environment>-<Region>-aws-iam`

## IAM Role Creation

A single IAM role (`Harness-${AppCI}-${Env}-AwsResource-${AWS::Region}`) is created to manage permissions for all provisioned resources. This role acts as a central entity for assigning resource-specific permissions.

??? "Expand to view Cloudformation yaml for Centralized AWS Resources IAM Role"

    === ":fontawesome-brands-github:{ .github } iam-role.yaml"

       ```yaml
            IAMRole:
              Type: AWS::IAM::Role
              Properties:
                RoleName: !Sub Harness-${AppCI}-${Env}-AwsResource-${AWS::Region}
                PermissionsBoundary: !Sub arn:aws:iam::${AWS::AccountId}:policy/AppPolicy_Harness
                AssumeRolePolicyDocument:
                  Version: '2012-10-17'
                  Statement:
                    - Sid: StatementEcsTrust
                      Effect: Allow
                      Principal:
                        Service: ecs-tasks.amazonaws.com
                      Action: sts:AssumeRole
                    - Sid: StatementLambdaTrust
                      Effect: Allow
                      Principal:
                        Service:
                          - lambda.amazonaws.com
                      Action: sts:AssumeRole
                    - Sid: StatementSchedulerTrust
                      Effect: Allow
                      Principal:
                        Service: scheduler.amazonaws.com
                      Action: sts:AssumeRole
                    - Sid: StatementCloudformationTrust
                      Effect: Allow
                      Principal:
                        Service: cloudformation.amazonaws.com
                      Action: 'sts:AssumeRole'
                    - Sid: StatementAutoscalingTrust
                      Effect: Allow
                      Principal:
                        Service: ecs.application-autoscaling.amazonaws.com
                      Action: sts:AssumeRole
                    - Effect: Allow
                      Principal:
                        AWS:
                          Fn::If:
                            - IsDev
                            - !Ref DevPrimaryNodeInstanceRole
                            - Fn::If:
                                - IsQa
                                - !Ref QaPrimaryNodeInstanceRole
                                - Fn::If:
                                    - IsStg
                                    - !Ref StgPrimaryNodeInstanceRole
                                    - Fn::If:
                                        - IsPrd
                                        - !Ref PrdPrimaryNodeInstanceRole
                                        - ""
                      Action: 'sts:AssumeRole'
                    - Effect: Allow
                      Principal:
                        AWS:
                          Fn::If:
                            - IsDev
                            - !Ref DevSecondaryNodeInstanceRole
                            - Fn::If:
                                - IsQa
                                - !Ref QaSecondaryNodeInstanceRole
                                - Fn::If:
                                    - IsStg
                                    - !Ref StgSecondaryNodeInstanceRole
                                    - Fn::If:
                                        - IsPrd
                                        - !Ref PrdSecondaryNodeInstanceRole
                                        - ""
                      Action: 'sts:AssumeRole'
                    - Effect: Allow
                      Principal:
                        Service: cloudformation.amazonaws.com
                      Action: 'sts:AssumeRole'
                    - Effect: Allow
                      Principal:
                        Service: cloudwatch.amazonaws.com
                      Action: 'sts:AssumeRole'
                ManagedPolicyArns:
                  - arn:aws:iam::aws:policy/AmazonECS_FullAccess
                  - arn:aws:iam::aws:policy/CloudWatchFullAccess
                  - arn:aws:iam::aws:policy/service-role/AmazonEC2ContainerServiceRole
                  - arn:aws:iam::aws:policy/service-role/AmazonECSTaskExecutionRolePolicy
                  - arn:aws:iam::aws:policy/AWSStepFunctionsFullAccess
                Tags:
                  - Key: ApplicationCI
                    Value: !Ref AppCI
                  - Key: Env
                    Value: !Ref Env
       ```

![AWS Resources Provisioning Pipeline Workflow](../../../images/iam-cfn-stack.png)

## Dynamic Policy Attachment

Dynamic policy attachment is a mechanism that allows you to attach specific IAM policies to an IAM role based on dynamically provisioned AWS resources. Rather than creating separate IAM roles or attaching all possible policies upfront, this approach evaluates user-defined conditions (e.g., input flags) and attaches only the necessary policies to a single IAM role.

This method follows the principle of least privilege, granting permissions only for the resources being provisioned, ensuring security and operational efficiency.

`Centralized IAM Role`: A single IAM role (e.g., ResourceManagerRole) is created to manage permissions for all resources. This reduces the overhead of creating multiple roles.

`Conditional Policy Attachment:` Each resource-specific IAM policy is defined in the template but is only attached to the role when the corresponding resource is selected for provisioning.

`Flag-Based Provisioning:` Input flags in a pipeline or CloudFormation parameters determine whether a resource is created. These flags also trigger the conditional attachment of policies.

### How This Workflow Helps and Streamlines Policy Management

**Centralized Role Management:**
• A single IAM role (ResourceManagerRole) is used for all resources, reducing the complexity of managing multiple roles.

**Dynamic Permissions:**
• Only the necessary policies are attached, ensuring that the IAM role follows the principle of least privilege. This minimizes security risks associated with over-permissioning.

**Improved Scalability:**
• Adding new resources (e.g., DynamoDB, Kinesis) only requires defining new policies and conditions in the CloudFormation template. No changes to the IAM role itself are needed.

**Enhanced Flexibility:**
• Users can provision resources dynamically through input flags, tailoring the deployment to specific requirements without manual intervention.

**Reduced Manual Overhead:**
• Automates the process of policy attachment, eliminating the need to manually create and attach policies for each resource.

**Audit and Compliance:**
• Since policies are attached based on conditions, it is easier to track and audit which permissions were granted and why, aiding in compliance efforts.

??? "Expand to view Cloudformation yaml for Centralized AWS Resources IAM Role and policies"

    === ":fontawesome-brands-github:{ .github } iam-role.yaml"

       ```yaml
            ---
            AWSTemplateFormatVersion: "2010-09-09"
            Parameters:
              AppCI:
                Type: String
              Env:
                Type: String
                AllowedValues:
                  - dev
                  - qa
                  - stg
                  - prd
              CreateDynamoDB:
                Type: String
                Default: "true"
                AllowedValues:
                  - "true"
                  - "false"
              CreateKinesisStream:
                Type: String
                AllowedValues:
                  - "true"
                  - "false"
              CreateS3Bucket:
                Type: String
                AllowedValues:
                  - "true"
                  - "false"
              CreateSecret:
                Type: String
                AllowedValues:
                  - "true"
                  - "false"
              CreateSQSQueue:
                Type: String
                AllowedValues:
                  - "true"
                  - "false"
              CreateSNSTopic:
                Type: String
                AllowedValues:
                  - "true"
                  - "false"
              CreateEcsCluster:
                Type: String
                AllowedValues:
                  - "true"
                  - "false"
              CreateTargetGroup:
                Type: String
                AllowedValues:
                  - "true"
                  - "false"
              CreateLambdaFunction:
                Type: String
                AllowedValues:
                  - "true"
                  - "false"
              CreateRoute53RecordSet:
                Type: String
                AllowedValues:
                  - "true"
                  - "false"
              DevPrimaryNodeInstanceRole:
                Type: String
                Description: Delegate Node Instance role specific to Dev Environment us-east-1
                Default: arn:aws:iam::022904534727:role/harness-dry-eksnodegroup-cdnonprod-useast1-prd-role
              DevSecondaryNodeInstanceRole:
                Type: String
                Description: Delegate Node Instance role specific to Dev Environment us-east-2
                Default: arn:aws:iam::022904534727:role/harness-dry-eksnodegroup-cdnonprod-useast2-prd-role
              QaPrimaryNodeInstanceRole:
                Type: String
                Description: Delegate Node Instance role specific to Qa Environment us-east-1
                Default: arn:aws:iam::022904534727:role/harness-dry-eksnodegroup-cdnonprod-useast1-prd-role
              QaSecondaryNodeInstanceRole:
                Type: String
                Description: Delegate Node Instance role specific to Qa Environment us-east-2
                Default: arn:aws:iam::022904534727:role/harness-dry-eksnodegroup-cdnonprod-useast2-prd-role
              StgPrimaryNodeInstanceRole:
                Type: String
                Description: Delegate Node Instance role specific to Stg Environment us-east-1
                Default: arn:aws:iam::022904534727:role/harness-dry-eksnodegroup-cdstage-useast1-prd-role
              StgSecondaryNodeInstanceRole:
                Type: String
                Description: Delegate Node Instance role specific to Stg Environment us-east-2
                Default: arn:aws:iam::022904534727:role/harness-dry-eksnodegroup-cdstage-useast2-prd-role
              PrdPrimaryNodeInstanceRole:
                Type: String
                Description: Delegate Node Instance role specific to Prd Environment us-east-1
                Default: arn:aws:iam::022904534727:role/harness-dry-eksnodegroup-cdprod-useast1-prd-role
              PrdSecondaryNodeInstanceRole:
                Type: String
                Description: Delegate Node Instance role specific to Prd Environment us-east-2
                Default: arn:aws:iam::022904534727:role/harness-dry-eksnodegroup-cdprod-useast2-prd-role

            Conditions:
              IsDev:
                Fn::Equals:
                  - !Ref Env
                  - dev
              IsQa:
                Fn::Equals:
                  - !Ref Env
                  - qa
              IsStg:
                Fn::Equals:
                  - !Ref Env
                  - stg
              IsPrd:
                Fn::Equals:
                  - !Ref Env
                  - prd
              IsNotDev: !Not [{Condition: IsDev}]
              CreateKinesisStream:
                Fn::Equals:
                  - !Ref CreateKinesisStream
                  - true
              CreateSQSQueue:
                Fn::Equals:
                  - !Ref CreateSQSQueue
                  - true
              CreateS3Bucket:
                Fn::Equals:
                  - !Ref CreateS3Bucket
                  - true
              CreateSNSTopic:
                Fn::Equals:
                  - !Ref CreateSNSTopic
                  - true
              CreateSecret:
                Fn::Equals:
                  - !Ref CreateSecret
                  - true
              CreateDynamoDB:
                Fn::Equals:
                  - !Ref CreateDynamoDB
                  - true
              CreateEcsCluster:
                Fn::Equals:
                  - !Ref CreateEcsCluster
                  - true
              CreateTargetGroup:
                Fn::Equals:
                  - !Ref CreateTargetGroup
                  - true
              CreateLambdaFunction:
                Fn::Equals:
                  - !Ref CreateLambdaFunction
                  - true
              CreateRoute53RecordSet:
                Fn::Equals:
                  - !Ref CreateRoute53RecordSet
                  - true

            Resources:
              IAMRole:
                Type: AWS::IAM::Role
                Properties:
                  RoleName: !Sub Harness-${AppCI}-${Env}-AwsResource-${AWS::Region}
                  PermissionsBoundary: !Sub arn:aws:iam::${AWS::AccountId}:policy/AppPolicy_Harness
                  AssumeRolePolicyDocument:
                    Version: '2012-10-17'
                    Statement:
                      - Sid: StatementEcsTrust
                        Effect: Allow
                        Principal:
                          Service: ecs-tasks.amazonaws.com
                        Action: sts:AssumeRole
                      - Sid: StatementLambdaTrust
                        Effect: Allow
                        Principal:
                          Service:
                            - lambda.amazonaws.com
                        Action: sts:AssumeRole
                      - Sid: StatementSchedulerTrust
                        Effect: Allow
                        Principal:
                          Service: scheduler.amazonaws.com
                        Action: sts:AssumeRole
                      - Sid: StatementCloudformationTrust
                        Effect: Allow
                        Principal:
                          Service: cloudformation.amazonaws.com
                        Action: 'sts:AssumeRole'
                      - Sid: StatementAutoscalingTrust
                        Effect: Allow
                        Principal:
                          Service: ecs.application-autoscaling.amazonaws.com
                        Action: sts:AssumeRole
                      - Effect: Allow
                        Principal:
                          AWS:
                            Fn::If:
                              - IsDev
                              - !Ref DevPrimaryNodeInstanceRole
                              - Fn::If:
                                  - IsQa
                                  - !Ref QaPrimaryNodeInstanceRole
                                  - Fn::If:
                                      - IsStg
                                      - !Ref StgPrimaryNodeInstanceRole
                                      - Fn::If:
                                          - IsPrd
                                          - !Ref PrdPrimaryNodeInstanceRole
                                          - ""
                        Action: 'sts:AssumeRole'
                      - Effect: Allow
                        Principal:
                          AWS:
                            Fn::If:
                              - IsDev
                              - !Ref DevSecondaryNodeInstanceRole
                              - Fn::If:
                                  - IsQa
                                  - !Ref QaSecondaryNodeInstanceRole
                                  - Fn::If:
                                      - IsStg
                                      - !Ref StgSecondaryNodeInstanceRole
                                      - Fn::If:
                                          - IsPrd
                                          - !Ref PrdSecondaryNodeInstanceRole
                                          - ""
                        Action: 'sts:AssumeRole'
                      - Effect: Allow
                        Principal:
                          Service: cloudformation.amazonaws.com
                        Action: 'sts:AssumeRole'
                      - Effect: Allow
                        Principal:
                          Service: cloudwatch.amazonaws.com
                        Action: 'sts:AssumeRole'
                  ManagedPolicyArns:
                    - arn:aws:iam::aws:policy/AmazonECS_FullAccess
                    - arn:aws:iam::aws:policy/CloudWatchFullAccess
                    - arn:aws:iam::aws:policy/service-role/AmazonEC2ContainerServiceRole
                    - arn:aws:iam::aws:policy/service-role/AmazonECSTaskExecutionRolePolicy
                    - arn:aws:iam::aws:policy/AWSStepFunctionsFullAccess
                  Tags:
                    - Key: ApplicationCI
                      Value: !Ref AppCI
                    - Key: Env
                      Value: !Ref Env

              IamAccesPolicy:
                Type: AWS::IAM::Policy
                Properties:
                  PolicyName: !Sub Harness-${AppCI}-IamAccessRolePolicy-${AWS::Region}
                  Roles:
                    - !Ref IAMRole
                  PolicyDocument:
                    Statement:
                      - Effect: Allow
                        Action:
                          - 'iam:PassRole'
                        Resource: '*'

              DynamoDBAccessPolicy:
                Type: AWS::IAM::Policy
                Condition: CreateDynamoDB
                Properties:
                  PolicyName: !Sub Harness-${AppCI}-DynamoDBAccessRolePolicy-${AWS::Region}
                  Roles:
                    - !Ref IAMRole
                  PolicyDocument:
                    Statement:
                      - Effect: Allow
                        Action:
                          - 'dynamodb:DescribeTable'
                          - 'dynamodb:Query'
                          - 'dynamodb:Scan'
                          - 'dynamodb:PutItem'
                          - 'dynamodb:UpdateItem'
                          - 'dynamodb:DeleteItem'
                          - 'dynamodb:GetItem'
                          - 'dynamodb:GetShardIterator'
                          - 'dynamodb:ListStreams'
                        Resource: !Sub arn:aws:dynamodb:*:${AWS::AccountId}:table/${AppCI}*-* 

              SecretManagerAccessPolicy:
                Type: AWS::IAM::Policy
                Condition: CreateSecret
                Properties:
                  PolicyName: !Sub Harness-${AppCI}-SecretManagerAccessRolePolicy-${AWS::Region}
                  Roles:
                    - !Ref IAMRole
                  PolicyDocument:
                    Version: "2012-10-17"
                    Statement:
                      - Sid: ReadSecrets
                        Effect: Allow
                        Action:
                          - secretsmanager:DescribeSecret
                          - secretsmanager:GetResourcePolicy
                          - secretsmanager:GetSecretValue
                          - secretsmanager:ListSecrets
                          - secretsmanager:ListSecretVersionIds
                        Resource:
                          - !Sub arn:${AWS::Partition}:secretsmanager:${AWS::Region}:${AWS::AccountId}:secret:${AppCI}/*
                          - !Sub arn:${AWS::Partition}:secretsmanager:${AWS::Region}:${AWS::AccountId}:secret:${AppCI}-*
                      - Sid: DecryptSecrets
                        Effect: Allow
                        Action:
                          - kms:DescribeKey
                          - kms:Decrypt
                        Resource:
                          - !Sub arn:aws:kms:${AWS::Region}:${AWS::AccountId}:key/*
                          - !Sub arn:aws:kms:${AWS::Region}:${AWS::AccountId}:alias/*

              SQSAccessPolicy:
                Type: AWS::IAM::Policy
                Condition: CreateSQSQueue
                Properties:
                  PolicyName: !Sub Harness-${AppCI}-SQSAccessRolePolicy-${AWS::Region}
                  Roles:
                    - !Ref IAMRole
                  PolicyDocument:
                    Statement:
                      - Effect: Allow
                        Action:
                          - 'sqs:ChangeMessageVisibility'
                          - 'sqs:ChangeMessageVisibilityBatch'
                          - 'sqs:CreateQueue'
                          - 'sqs:DeleteMessage'
                          - 'sqs:DeleteMessageBatch'
                          - 'sqs:GetQueueAttributes'
                          - 'sqs:GetQueueUrl'
                          - 'sqs:ListDeadLetterSourceQueues'
                          - 'sqs:ListQueueTags'
                          - 'sqs:ListQueues'
                          - 'sqs:PurgeQueue'
                          - 'sqs:ReceiveMessage'
                          - 'sqs:SendMessage'
                          - 'sqs:SendMessageBatch'
                          - 'sqs:SetQueueAttributes'
                          - 'sqs:TagQueue'
                          - 'sqs:UntagQueue'
                        Resource: !Sub arn:aws:sqs:*:${AWS::AccountId}:*

              SNSAccessPolicy:
                Type: AWS::IAM::Policy
                Condition: CreateSNSTopic
                Properties:
                  PolicyName: !Sub Harness-${AppCI}-SNSAccessRolePolicy-${AWS::Region}
                  Roles:
                    - !Ref IAMRole
                  PolicyDocument:
                    Statement:
                      - Effect: Allow
                        Action:
                          - 'sns:Publish'
                          - 'sns:GetTopicAttributes'
                          - 'Sns:CreateTopic'
                          - 'sns:ListSubscriptionsByTopic'
                          - 'sns:Subscribe'
                          - 'SNS:ListTopics'
                        Resource: !Sub arn:aws:sns:*:${AWS::AccountId}:*

              ECSAccessPolicy:
                Type: AWS::IAM::Policy
                Condition: CreateEcsCluster
                Properties:
                  PolicyName: !Sub Harness-${AppCI}-ECSAccessRolePolicy-${AWS::Region}
                  Roles:
                    - !Ref IAMRole
                  PolicyDocument:
                    Statement:
                      - Effect: Allow
                        Action:
                          - ecs:RunTask
                        Resource: !Sub arn:${AWS::Partition}:ecs:${AWS::Region}:${AWS::AccountId}:task-definition/${AppCI}-*

              S3AccessPolicy:
                Type: AWS::IAM::Policy
                Condition: CreateS3Bucket
                Properties:
                  PolicyName: !Sub Harness-${AppCI}-S3AccessRolePolicy-${AWS::Region}
                  Roles:
                    - !Ref IAMRole
                  PolicyDocument:
                    Statement:
                      - Effect: Allow
                        Action:
                          - 's3:DeleteObject'
                          - 's3:DeleteObjectTagging'
                          - 's3:GetBucketLocation'
                          - 's3:GetBucketLogging'
                          - 's3:GetMetricsConfiguration'
                          - 's3:GetObject'
                          - 's3:ListBucket'
                          - 's3:PutObject'
                        Resource: !Sub arn:aws:s3:::${AppCI}*

              KinesisAccessIAMPolicy:
                Type: AWS::IAM::Policy
                Condition: CreateKinesisStream
                Properties:
                  PolicyName: !Sub Harness-${AppCI}-KinesisAccessRolePolicy-${AWS::Region}
                  Roles:
                    - !Ref IAMRole
                  PolicyDocument:
                    Statement:
                      - Effect: Allow
                        Action:
                          - kinesis:DescribeStream
                          - kinesis:PutRecord
                          - kinesis:PutRecords
                          - kinesis:GetShardIterator
                          - kinesis:GetRecords
                          - kinesis:ListShards
                          - kinesis:DescribeStreamSummary
                          - kinesis:RegisterStreamConsumer
                          - kinesis:SubscribeToShard
                          - kinesis:DescribeStreamConsumer
                        Resource: !Sub arn:aws:kinesis:${AWS::Region}:${AWS::AccountId}:stream/${AppCI}*

              LambdaPolicy:
                Type: AWS::IAM::Policy
                Condition: CreateLambdaFunction
                Properties:
                  PolicyName: !Sub Harness-${AppCI}-LambdaAccessRolePolicy-${AWS::Region}
                  Roles:
                    - !Ref IAMRole
                  PolicyDocument:
                    Statement:
                      - Effect: Allow
                        Action:
                          - lambda:InvokeFunction
                          - lambda:InvokeFunctionUrl
                          - lambda:GetFunction
                          - ec2:CreateNetworkInterface
                          - ec2:DescribeNetworkInterfaces
                          - ec2:DeleteNetworkInterface
                        Resource: 
                           - !Sub arn:aws:lambda:${AWS::Region}:${AWS::AccountId}:function:${AppCI}*
                           - arn:aws:ec2:*:*:*

            Outputs:
              IamRoleArn:
                Description: A reference to the AWS IAM Role
                Value: !GetAtt IAMRole.Arn
       ```

![AWS Resources Provisioning Pipeline Workflow](../../../images/iam-role-policy.png)
