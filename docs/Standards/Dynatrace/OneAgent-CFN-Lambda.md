## One Agent Integration - Lambda using CFN template

Below steps are for integrating Dynatrace OneAgent with AWS Lambda using **cloudformation template**. This set up allows you to monitor your AWS Lambda functions with Dynatrace. Below are the installaton steps to achieve the oneaget integration.

## This will use Dynatrace OneAgent as a Lambda layer.

### Prerequisites/Assumptions

* Lambada Bucket and other resources available in the account. If not please, use our standard templates for creating lambdas with required aws resources

* Region specific Dynatrace OneAgent Lambda Layers available, if not refer below.

  **Reference Documentation**:

          https://www.dynatrace.com/support/help/shortlink/lambda-monitoring 

* Application sevice has been created in harness with required service variables.

* Request DT_PAAS_TOKEN from monitoring/observability team.

* Remove all DataDog related references in <lambda>.yaml.
          
### Add Layers in serverless.yaml file

#### Tech specific or common layers (Versions can be updated based on the Secuirity recommandations)

##### Common Layer

* arn:aws:lambda:${AWS::Region}:725887861453:layer:Dynatrace_OneAgent_1_309_1_20250207-041146_collector:1

##### Java

* arn:aws:lambda:${AWS::Region}:725887861453:layer:Dynatrace_OneAgent_1_309_29_20250227-083836_with_collector_java:1

##### Node JS

* arn:aws:lambda:${AWS::Region}:725887861453:layer:Dynatrace_OneAgent_1_309_2_20250207-044931_with_collector_nodejs:1

##### Python

* arn:aws:lambda:${AWS::Region}:725887861453:layer:Dynatrace_OneAgent_1_309_2_20250207-043417_with_collector_python:1

#### Layer-Dynatrace-OneAgent

This step will add the Layer-Dynatrace-OneAgent with wrapper.

    ```yaml
    LambdaFunction:
    Type: AWS::Lambda::Function
    DependsOn: JWTLayer
    Properties:
      Tags: 
        - Key: ApplicationCI
          Value: !Ref AppCI
        - Key: service # Datadog APM/XRAY tag values
          Value: !Sub ${AppCI}-${Resource}-oam-lambda-authorizer
        - Key: version # Datadog APM/XRAY tag values
          Value: !Ref ServiceVersion
        - Key: env # Datadog APM/XRAY tag values
          Value: !Ref AppEnv  
      TracingConfig: # This is required to enable xray.
        Mode: Active
      Layers:
          - !Ref JWTLayer
          - !Sub arn:aws:lambda:us-east-2:725887861453:layer:Dynatrace_OneAgent_1_293_2_20240517-042646_with_collector_python:1   
      FunctionName: !Sub ${AppCI}-${Resource}-oam-lambda-authorizer # If you change this, also change the log group name
      Environment: 
        Variables:
          ApplicationCI: !Sub ${AppCI}
          AccountId: !Sub ${AWS::AccountId}
          Region: !Sub ${AWS::Region}
          CACHED_PUBLIC_KEY: ""
          PUBLIC_KEY_EXPIRY: ""
          AWS_LAMBDA_EXEC_WRAPPER: /opt/dynatrace
          DT_TENANT: <+env.variables.activegate_id>
          DT_CLUSTER_ID: -1164714198
          DT_CONNECTION_BASE_URL: https://ag.<+env.name>.cyu.aws.ual.com:9999/e/<+env.variables.activegate_id>
          DT_CONNECTION_AUTH_TOKEN: <+secrets.getValue("DT_PAAS_TOKEN")>  
          DT_LOG_COLLECTION_AUTH_TOKEN: <+secrets.getValue("DT_PAAS_TOKEN")>  
          DT_OPEN_TELEMETRY_ENABLE_INTEGRATION: true
          DT_LOG_COLLECTION_ENDPOINT: https://ag.<+env.name>.cyu.aws.ual.com:9999/e/<+env.variables.activegate_id>/api/v2/logs/ingest
    ```

### Harness Pipelines & Repositories Reference

##### Sample CFN file

           https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/blob/feature/dockerlabels/OIDC/API-Gateway/Authorizer-lambda-dt.yaml
     
##### Sample Pipeline Reference

          https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/OperationsTechnology/projects/EII/pipelines/LambdaDT_POC/pipeline-studio?storeType=INLINE
    
### Validation and Monitor in Dynatrace

Once run the pipeline. This setup ensures the OneAgent installed.

After deployment, your lambda and service metrics should start appearing in the Dynatrace console.

#### Dynatrace URL

          https://ualpre.live.dynatrace.com

#### Sample Lambda Service Monitoring

         https://ualpre.live.dynatrace.com/ui/logs-events?gtf=yesterday&gf=all&sortDirection=desc&visibleColumns=timestamp&visibleColumns=status&visibleColumns=content&visibleColumns=tag&advancedQueryMode=false&isDefaultQuery=false&visualizationType=table#ZmV0Y2glMjBsb2dzJTIwJTJGJTJGJTJDJTIwc2NhbkxpbWl0R0J5dGVzJTNBJTIwNTAwJTJDJTIwc2FtcGxpbmdSYXRpbyUzQSUyMDEwMDAlMEElN0MlMjBmaWx0ZXIlMjBtYXRjaGVzVmFsdWUoY2xvdWQuYWNjb3VudC5pZCUyQyUyMCUyMjI1MDM5OTg4NzQyNCUyMiklMEElN0MlMjBzb3J0JTIwdGltZXN0YW1wJTIwZGVzYw==
          

!!! tip "Sample Cloudformation template for deploying lambda"

    Please go through the below CFN Template.

??? example "Expand to view sample Authorizer-lambda-dt.yaml"

    === ":fontawesome-brands-aws:{ .aws } Authorizer-lambda-dt.yaml"

        ```yaml

        AWSTemplateFormatVersion: '2010-09-09'
        Description: The Cloud Formation Template Creates a Lambda Function.

        Parameters:
          AppCI:
            Type: String
            Default: <+<+project.tags.ApplicationCI>.toLowerCase()>
            Runtime:
            Type: String
            Default: "python3.11"
       
          Resource:
            Type: String
            Default: <+pipeline.variables.Resource>
            AllowedValues:
              - apigw
              - appsync    
          MemorySize:
            Type: Number
            Default: <+stage.variables.MemorySize>
            MinValue: 128
            MaxValue: 3008
          Timeout:
            Type: Number
            Default: 300 
          S3Key:
            Type: String
            Default: APIGateway/apigw-jwt-authorizer-<+pipeline.variables.Zip_version>.zip

          ServiceVersion:
            Type: String
            Default: <+stage.variables.ServiceVersion>
          Handler:
            Type: String
            Default: <+stage.variables.Handler>

          SubnetA:
            Type: AWS::SSM::Parameter::Value<AWS::EC2::Subnet::Id>
            Default: /ual/env-values/AppSubnetA
          SubnetB:
            Type: AWS::SSM::Parameter::Value<AWS::EC2::Subnet::Id>
            Default: /ual/env-values/AppSubnetB
          SubnetC:
            Type: AWS::SSM::Parameter::Value<AWS::EC2::Subnet::Id>
            Default: /ual/env-values/AppSubnetC
            
          AppEnv:
            Type: String
            Default: <+pipeline.variables.AppEnv>
          Region:
            Type: String
            Default: <+pipeline.variables.Region>
    
        Resources:
        
          LogGroup:
            Type: AWS::Logs::LogGroup
            Properties:
              LogGroupName: !Sub /aws/lambda/${AppCI}-${Resource}-oam-lambda-authorizer
              RetentionInDays: 90
              
          JWTLayer:
            Type: AWS::Lambda::LayerVersion
            Properties:
              CompatibleArchitectures: 
                - x86_64
              CompatibleRuntimes: 
                - python3.11
                - python3.9
              Content: 
                S3Bucket:
                  Fn::ImportValue: !Sub ${AppCI}-oidc-lambda-bucket
                S3Key: APIGateway/jwt.zip
              Description: JWT lambda layer for OAM OIDC Authorization
              LayerName: jwt-layer
        
         
          LambdaFunction:
            Type: AWS::Lambda::Function
            DependsOn: JWTLayer
            Properties:
              Tags: 
                - Key: ApplicationCI
                  Value: !Ref AppCI
                - Key: env 
                  Value: !Ref AppEnv            
              TracingConfig: # This is required to enable xray.
                Mode: Active
              Layers:
                  - !Ref JWTLayer
                  - !Sub arn:aws:lambda:us-east-2:725887861453:layer:Dynatrace_OneAgent_1_293_2_20240517-042646_with_collector_python:1
                  # - !Sub arn:aws:lambda:us-east-1:725887861453:layer:Dynatrace_OneAgent_1_295_2_20240729-144402_collector:1
                 
              FunctionName: !Sub ${AppCI}-${Resource}-oam-lambda-authorizer
              Environment: 
                Variables: 
                  ApplicationCI: !Sub ${AppCI}
                  AccountId: !Sub ${AWS::AccountId}
                  Region: !Sub ${AWS::Region}
                  CACHED_PUBLIC_KEY: ""
                  PUBLIC_KEY_EXPIRY: ""
                  AWS_LAMBDA_EXEC_WRAPPER: /opt/dynatrace
                  DT_TENANT:  <+env.variables.activegate_id>
                  DT_CLUSTER_ID: -1164714198
                  DT_CONNECTION_BASE_URL: [https://ualpre.live.dynatrace.com](https://ag.<+env.name>.cyu.aws.ual.com:9999/e/<+env.variables.activegate_id>)
                  DT_CONNECTION_AUTH_TOKEN: <+secrets.getValue("DT_PAAS_TOKEN")> 
                  DT_LOG_COLLECTION_AUTH_TOKEN: <+secrets.getValue("DT_PAAS_TOKEN")> 
                  DT_OPEN_TELEMETRY_ENABLE_INTEGRATION: true
                  DT_LOG_COLLECTION_ENDPOINT: https://ag.<+env.name>.cyu.aws.ual.com:9999/e/<+env.variables.activegate_id>/api/v2/logs/ingest
                  
              Handler: !Ref Handler # Name of the function to kickoff when the lambda starts
              Runtime: !Ref Runtime # Must match the options from here https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html
              Description: !Sub 'Oidc authorizer Lambda Function for ${AppCI} Application'
              MemorySize: !Ref MemorySize
              Timeout: !Ref Timeout
              VpcConfig:
                SecurityGroupIds:
                  - Fn::ImportValue: !Sub ${AppCI}-oidc-lambda-security-group 
                SubnetIds:
                  - !Ref SubnetA
                  - !Ref SubnetB
                  - !Ref SubnetC

              Role: !Sub arn:aws:iam::${AWS::AccountId}:role/Harness-${AppCI}-oidc-LambdaRole
                # Fn::ImportValue: !Sub ${AppCI}-oidc-lambda-role-arn
              Code:
                S3Bucket:
                  Fn::ImportValue: !Sub ${AppCI}-oidc-lambda-bucket
                S3Key: !Ref S3Key
        ``` 
