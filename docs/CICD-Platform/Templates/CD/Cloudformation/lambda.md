---
tags:
  - AWS
  - Lambda
---

# Provision Lambda Function and IAM Access Policy

To provision Lambda AWS resource it creates the `Lambda Security group` and `Lambda Function` with standard naming convention and tags. </br>

!!! info "Create New Lambda"

    To Create new Lambda enable `CreateLambda` input variable to `true`, the lambda function will be created with standard naming convention `${AppCI}-${ServiceName}-${Env}-lambda`. The lambda IAM policy will be added to the centralized aws resources IAM role.
    
    !!! note "Lambda Metadata"
        
        * Lambda Function Name: `<AppCI>-<ServiceName>-<Env>-lambda`
        * Lambda Iam Policy: `Harness-<AppCI>-LambdaAccessRolePolicy-<AWS::Region>`
        * IAM Role Name: `Harness-<AppCI>-<Env>-AwsResource-<AWS::Region>`
        * Cloudformation Stack Name: `harness-<ApplicationCI>-<ServiceName>-<Environment>-<Region>-aws-lambda`

![lambda CFN Stack](../../../images/aws-lambda-cfn-stack.png)

## Lambda Security Group

Amazon EC2 Lambda Security Groups act as virtual firewalls for your Amazon EC2 instances to control incoming and outgoing traffic. By defining rules, you can specify which traffic is allowed or denied. </br>

This CloudFormation template creates a security group with ingress rules that allow ports 443 and 8000 from the specified IP address ranges (10.0.0.0/8 and 100.0.0.0/8). It also has an egress rule that allows all outbound traffic. </br>

By creating an AWS EC2 Security Group with defined ingress and egress rules, you can control network traffic and enhance the security of your EC2 instances. Customizing the CloudFormation template allows you to tailor the rules to your specific requirements. </br>

## Lambda Function

AWS Lambda is a serverless compute service that runs code in response to events and automatically manages the compute resources. In CloudFormation, you can define a Lambda function along with its runtime environment, handler, permissions, and triggers. </br>

**Parameters and Refs**:

• `AWS Network Configs`: The AppSubnetA, AppSubnetB, AppSubnetC and VpcID will be automatically fetched using `SSM Parameters` automation script. </br>

??? "Expand to view Cloudformation yaml for Lambda Function"

    === ":fontawesome-brands-github:{ .github } lambda.yaml"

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
          SubnetA:
            Type: AWS::SSM::Parameter::Value<AWS::EC2::Subnet::Id>
            Default: /ual/env-values/AppSubnetA
          SubnetB:
            Type: AWS::SSM::Parameter::Value<AWS::EC2::Subnet::Id>
            Default: /ual/env-values/AppSubnetB
          SubnetC:
            Type: AWS::SSM::Parameter::Value<AWS::EC2::Subnet::Id>
            Default: /ual/env-values/AppSubnetC
          VPC:
            Type: AWS::SSM::Parameter::Value<AWS::EC2::VPC::Id>
            Default: /ual/env-values/VpcId
          LambdaRoleArn:
            Type: String
          CreateLambdaFunction:
            Type: String
            Default: "true"
            AllowedValues:
              - "true"
              - "false"

        Conditions:
          CreateLambdaFunction:
            Fn::Equals:
              - !Ref CreateLambdaFunction
              - true

        Resources:
          LambdaSecurityGroup:
            Type: AWS::EC2::SecurityGroup
            Condition: CreateLambdaFunction
            Properties:
              GroupDescription: Dedicated Security Group for Lambda Load Balancer
              GroupName: !Sub '${AppCI}-${ServiceName}-${Env}-lambda-sg'
              Tags:
                - Key: Name
                  Value: !Sub '${AppCI}-${ServiceName}-${Env}-lambda-sg'
                - Key: ApplicationCI
                  Value: !Ref AppCI
                - Key: ServiceName
                  Value: !Ref ServiceName
                - Key: Env
                  Value: !Ref Env
              VpcId: !Ref VPC
              SecurityGroupIngress:
                - IpProtocol: tcp
                  FromPort: 443
                  ToPort: 443
                  CidrIp: 10.0.0.0/8
                - IpProtocol: tcp
                  FromPort: 443
                  ToPort: 443
                  CidrIp: 100.0.0.0/8
              SecurityGroupEgress:
                - IpProtocol: tcp
                  FromPort: 0
                  ToPort: 65535
                  CidrIp: 0.0.0.0/0

          LambdaFunction:
            Type: AWS::Lambda::Function
            Condition: CreateLambdaFunction
            DependsOn: LambdaSecurityGroup
            Properties:
              FunctionName: !Sub '${AppCI}-${ServiceName}-${Env}-lambda'
              Role: !Ref LambdaRoleArn
              Code:
                ZipFile: |
                  import base64
                  import boto3
                  import json
                  import requests
                  import os
                  import time
                  from requests_aws4auth import AWS4Auth
                  region = os.environ.get('awsRegion')
                  print("Region=" + region)
                  sourcesystem = "ENZ"
                  print("SourceSystem=" + sourcesystem)
                  service = 'es'
                  credentials = boto3.Session().get_credentials()
                  awsauth = AWS4Auth(credentials.access_key, credentials.secret_key, region, service, session_token=credentials.token)
              Handler: index.handler
              Runtime: python3.9
              Timeout: 600
              VpcConfig:
                SecurityGroupIds:
                  - !GetAtt LambdaSecurityGroup.GroupId
                SubnetIds:
                  - !Ref SubnetA
                  - !Ref SubnetB
                  - !Ref SubnetC
              Tags:
                - Key: Name
                  Value: !Sub '${AppCI}-${ServiceName}-${Env}-lambda'
                - Key: ApplicationCI
                  Value: !Ref AppCI
                - Key: Env
                  Value: !Ref Env
                - Key: ServiceName
                  Value: !Ref ServiceName

        Outputs:
          LambdaSecurityGroupID:
            Description: A reference to the AWS Lambda SecurityGroup ID
            Condition: CreateLambdaFunction
            Value: !Ref LambdaSecurityGroup
          LambdaFunctionArn:
            Description: A reference to the AWS Lambda Function
            Condition: CreateLambdaFunction
            Value: !GetAtt LambdaFunction.Arn
      ```

![Lambda AWS resources](../../../images/aws-lambda-resource.png)
