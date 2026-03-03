---
tags:
  - AWS
  - Lambda
  - Serverless
  - Cloudformation
  - CD
---

# Unified Lambda CD

## Overview

The Unified Lambda CD Standard Harness Template is a robust and flexible solution designed to streamline serverless Lambda deployments and Lambda function provisioning using AWS CloudFormation (CFN). It provides a unified approach to dynamically configure and deploy Lambda functions across multiple environments, regions, and application runtime. This template also supports the creation of Lambda execution IAM roles, security groups, and event rules, making it a comprehensive solution for managing Lambda resources.

!!! tip "Dynamic Configurations"

    The **Lambda CD Unified Harness Template** dynamically sources and renders configurations during deployment runtime.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] **App Configs Rendered from parameters.json**: Configuration variables (e.g., layers, plugins, subnets, environment variables) are fetched from the parameters.json file and dynamically injected into the serverless.yaml or CloudFormation template during runtime.
    
    - [x] **Dynamic Sourcing of Configs**: The parameters.json file is fetched from the app team's GitHub repository based on the environment, region, and service, enabling environment-specific and runtime-specific configurations without modifying core manifest files.
    
    - [x] **Lambda Runtime Customization**: App teams can define runtime-specific configurations (e.g., layers for Node.js vs. Python) in the parameters.json file, ensuring flexibility and adaptability for multiple lambda runtimes like Java, Node.js, .NET, and Python.
    
    - [x] **Unified Manifest Files**: A single serverless.yaml or CloudFormation .yaml file is used for all deployments, with dynamic configurations allowing the same manifest file to be reused across environments and lambda runtimes.

![Lambda CD Unified Workflow](../../../images/lambda-cd-hybrid-workflow.png)

!!! success "Template"

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [stgt-cd-lambda]: Click on the link to view the harness standard unified lambda cd template version v1.0.0[stable]

    [stgt-cd-lambda]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/settings/templates/stgtcdlambda/template-studio/Stage/?branch=main&versionLabel=v1.0.0

### Serverless Lambda Deployment

Serverless Lambda deployment is managed using the **Serverless Framework**. The deployment process is highly dynamic, with configuration variables sourced from the `parameters.json` file. This approach ensures that the same `serverless.yaml` manifest file can be reused across multiple environments, regions, and runtimes.

#### Key Features

!!! info "Mutli Service Resource Provisioning"

    [emoji search]: ../reference/icons-emojis.md#search

    The **Unified Lambda CD template** now supports **multi-service provisioning**, allowing you to deploy Lambda functions along with their IAM roles, security groups, and EventBridge rules independently for each microservice — all within a single AppCI pipeline.

    - [x] **Per-service stack isolation** for easier lifecycle management. <br/>
    - [x] **New input variables** with default values for seamless integration. <br/>
    - [x] **Supports customization** by overriding stack names per microservice. <br/>

##### Dynamic Configuration

- **Variables** such as **layers**, **plugins**, **subnets**, and **environment variables** are dynamically injected during runtime.
- Configuration is fetched from the `parameters.json` file based on the environment, region, and service.

##### Unified Manifest File

- A single `serverless.yaml` file is used for all serverless deployments.
- Supports multiple lambda runtimes (e.g., .NET, Java, Node.js, Python) with standardized naming conventions and product tags.

##### Runtime Customization

- App teams can customize the `parameters.json` file to include runtime-specific configurations.
- For example, different layers or plugins can be specified for Node.js, Dotnet, Java and Python lambda runtimes.

![Lambda CD Serverless Deploy](../../../images/lambda-cd-serverless-deploy.png)

---

### Lambda Function Provisioning using CloudFormation

Lambda function provisioning using **AWS CloudFormation** provides a structured and repeatable way to deploy Lambda functions. The CloudFormation template is generic and supports multiple runtimes, allowing app teams to customize it as per their requirements.

#### Key Features

##### Dynamic Configuration

- Variables such as **layers**, **subnets**, and **environment variables** are dynamically sourced from the `parameters.json` file during runtime.
- The CloudFormation template renders these variables dynamically, ensuring flexibility across environments and regions.

##### Unified CloudFormation Template

- A single `.yaml` CloudFormation template is used for all Lambda provisioning.
- Supports multiple runtimes and allows customization for specific use cases.

##### Runtime Customization

- App teams can define runtime-specific configurations in the `parameters.json` file.
- For example, different layers or subnets can be specified for Java vs. Python runtimes.

![Lambda CD Cloudformation Deploy](../../../images/lambda-cd-cfn-deploy.png)

---

### Dynatrace Integration

Lambda CD is integrated with dynatrace to monitor your AWS Lambda functions. The multiple environment configurations for `ActiveGateID` and `Endpoints` are dynamically handled in the template based on the environment variable provided.

!!! note "Dynatrace PAAS Token for multi environment"

    To deploy an lambda function with dyntrace integration, the harness secret `DT_PAAS_NPE_TOKEN` needs to be created at project level for lower environments like [`dev`, `qa` and `stg`] and `DT_PAAS_PRD_TOKEN` needs to be created for higher environments like [`Prd` or `Pre-prd`].

    The lambda manifest files `serverless.yaml` and `lambda-function.yaml` looks for an environment variable `<+env.variables.DT_PAAS_TOKEN>` for dynatrace token, using overrides at project settings you can create environment override variable for DT_PAAS_TOKEN variable and use the harness secret expression accordingly for respective environment.

    NPE:
    ![DT_NPE_TOKEN](../../../../Standards/images/dynatrace_paas_token_npe.png)

    PRD:
    ![DT_PRD_TOKEN](../../../../Standards/images/dynatrace_paas_token_prd.png)

    !!! warning "Dynatrace `ActiveGateID` and `NetworkZoneRegion`"
        
        Dynatrace `ActiveGateID` and `NetworkZoneRegion` are dynamically appended to the manifest files based on the environment and region.

        ```yaml
         Network Zone ID:
           • use1 for us-east-1 region
           • use2 for us-east-2 region
         Active Gate ID:
           • nic55601 for non-prod environments (e.g., dev, QA, staging)
           • sfz80352 for prod environments
        ```
    
    !!! info "Dynatrace Lambda Layers"
        
        Please go through the below dynatrace layers for different lambda runtimes. Use this layers arn based on the runtime in your parameters.json for lambda deployments.

        ```yaml
        
        #Common Layer

        "LambdaLayers": "arn:aws:lambda:us-east-1:725887861453:layer:Dynatrace_OneAgent_1_295_2_20240729-144402_collector:1",

        # Java

        "LambdaLayers": "arn:aws:lambda:us-east-1:725887861453:layer:Dynatrace_OneAgent_1_293_115_20240610-122119_with_collector_java:1",

        # Node JS

        "LambdaLayers": "arn:aws:lambda:us-east-1:725887861453:layer:Dynatrace_OneAgent_1_293_2_20240517-044149_with_collector_nodejs:1",

        # Python

        "LambdaLayers": "arn:aws:lambda:us-east-1:725887861453:layer:Dynatrace_OneAgent_1_293_2_20240517-042646_with_collector_python:1",

        ```

        >Note: Make sure to change the AWS region for `Java`, `Node` or `Python` dynatrace lambda layers either to `us-east-1` or `us-east-2` based on which region the lambda being deployed onto.

### Lambda Environment Variables

!!! tip "Environment Variables"

    You can pass comma separated environment variables to serverless.yaml using a JSON-formatted string. If your environment variable values contain spaces, commas, URLs, or special characters, use JSON escape sequences., they must be properly escaped. Click on this [endpoint](https://www.freeformatter.com/json-escape.html#before-output) to escape using `json formatter`.

    ```yaml
    "EnvironmentVariables": "{Environment: \"dev\",USERNAME: \"ProdPDadmin\",BUCKET: \"eep-ciam-dev-us-east-2-009160064785\",URL: \"https:\/\/ext-pingdirectory.prod-ual.us1.ping.cloud\/directory\/v1\/dc=united,dc=com\/subtree?limit=100&searchScope=wholeSubtree&includeAttributes=UALMPNumber,mail,businessCategory,telephoneNumber,givenName,sn\"}"
    ```

### Sample `Harness Service` and `parameters.json` file

#### Parameters and Harness Service

The parameters.json file needs to be available in the application teams repository with common, environment, region and service specific aws parameters. Based on the service and environment and region variables provided as an input the python script will be exporting all the aws parameters during the run-time and will source those parameters to the ecs deployment manifest files using harness CD ecs template.

??? example "Expand to view sample parameters.json and harness service"

    === ":fontawesome-brands-aws:{ .aws } Harness Service"

        ``` yaml
        service:
        name: dxo-lambda
        identifier: DXO_Test_Lambda
        orgIdentifier: OperationsTechnology
        projectIdentifier: DXO
        serviceDefinition:
          spec:
            manifests:
              - manifest:
                  identifier: serverlessyaml
                  type: ServerlessAwsLambda
                  spec:
                    store:
                      type: Github
                      spec:
                        connectorRef: account.UnitedGithubCloud
                        gitFetchType: Branch
                        paths:
                          - lambda-cd/
                        repoName: EHA.Plaform.Harness-Infra-Common
                        branch: main
            artifacts:
              primary:
                primaryArtifactRef: LambdaArtifactPath
                sources:
                  - spec:
                      connectorRef: account.JFrog_Artifactory_Cloud
                      artifactDirectory: LambdaCI/btn/bisdataprocessor/
                      artifactPath: <+input>
                      repository: l-generic-artifacts
                      repositoryFormat: generic
                    identifier: LambdaArtifactPath
                    type: ArtifactoryRegistry
            variables:
              - name: AppCI
                type: String
                description: ""
                value: <+stage.spec.execution.steps.export.output.outputVariables.AppCI>
              - name: ServiceName
                type: String
                description: ""
                value: <+stage.spec.execution.steps.export.output.outputVariables.ServiceName>
              - name: Environment
                type: String
                description: ""
                value: <+stage.spec.execution.steps.export.output.outputVariables.Environment>
              - name: Region
                type: String
                description: ""
                value: <+stage.spec.execution.steps.export.output.outputVariables.Region>
              - name: LambdaRuntime
                type: String
                description: ""
                value: <+stage.spec.execution.steps.export.output.outputVariables.LambdaRuntime>
              - name: LambdaVersionFunction
                type: String
                description: ""
                value: <+stage.spec.execution.steps.export.output.outputVariables.LambdaVersionFunction>
              - name: LambdaHandlerName
                type: String
                description: ""
                value: <+stage.spec.execution.steps.export.output.outputVariables.LambdaHandlerName>
              - name: LambdaLayers
                type: String
                description: ""
                value: <+stage.spec.execution.steps.export.output.outputVariables.LambdaLayers>
              - name: ProvisionedConcurrency
                type: String
                description: ""
                value: <+stage.spec.execution.steps.export.output.outputVariables.ProvisionedConcurrency>
              - name: ReservedConcurrency
                type: String
                description: ""
                value: <+stage.spec.execution.steps.export.output.outputVariables.ReservedConcurrency>
              - name: LambdaMemorySize
                type: String
                description: ""
                value: <+stage.spec.execution.steps.export.output.outputVariables.LambdaMemorySize>
              - name: LambdaTimeout
                type: String
                description: ""
                value: <+stage.spec.execution.steps.export.output.outputVariables.LambdaTimeout>
              - name: LambdaSecurityGroupID
                type: String
                description: ""
                value: <+stage.spec.execution.steps.CreateLambdaSecurityGroup.output.LambdaSecurityGroupId>
              - name: LambdaIamRoleArn
                type: String
                description: ""
                value: <+stage.spec.execution.steps.CreateLambdaIamRole.output.IamRoleArn>
              - name: AppSubnets
                type: String
                description: ""
                value: <+stage.spec.execution.steps.aws_ssm_config_fetch.output.outputVariables.AppSubnets>
              - name: EnvironmentVariables
                type: String
                description: ""
                value: <+stage.spec.execution.steps.export.output.outputVariables.EnvironmentVariables>
              - name: ActiveGateID
                type: String
                description: ""
                value: <+stage.spec.execution.steps.export.output.outputVariables.ActiveGateID>
              - name: S3Bucket
                type: String
                description: ""
                value: <+stage.spec.execution.steps.export.output.outputVariables.S3Bucket>
              - name: S3Key
                type: String
                description: ""
                value: <+stage.spec.execution.steps.export.output.outputVariables.S3Key>
          type: ServerlessAwsLambda
        tags: {}    
        ```


    === ":fontawesome-brands-github:{ .github } parameters.json"

        ``` json
        {
            "common": {
              "AppCI": "dxo",
              "ProjectName": "sample",
              "LambdaRuntime": "python3.9",
              "LambdaVersionFunction": "false",
              "LambdaHandlerName": "index.handler",
              "LambdaLayers": "arn:aws:lambda:us-east-1:725887861453:layer:Dynatrace_OneAgent_1_305_2_20241105-141606_with_collector_python:1",
              "LambdaPlugins": "serverless-deployment-bucket,serverless-plugin-utils,serverless-dotnet",
              "ProvisionedConcurrency": "",
              "ReservedConcurrency": "",
              "LambdaMemorySize": "1024",
              "LambdaTimeout": "900",
              "LambdaContainerPort": "443",
              "LambdaEventExpression": "cron(0 13 * * ? *)",
              "LambdaS3BucketKmsKeyId": "12345678-aaaa-bbbb-cccc-123456789abc",
              "S3Bucket": "dsd-lifecyclepol-test-bucket",
              "S3Key": "lambda/dxo-node-service-v0.0.6.zip",
              "SqsQueueName": "cru-helloworld-dev-sqs",
              "KinesisStreamName": "dxo-helloworld-kinesis",
              "KinesisBatchSize": "10",
              "KinesisStartingPosition": "LATEST",
              "MskClusterName": "harness-epi-infra-iam-msk-topic-access-stack/6be2b1c0-f8e6-11ef-a1cd-12178398f891",
              "MskBatchSize": "10",
              "MskStartingPosition": "LATEST",
              "MskTopicName": "EPI.CIR.QA.CUSTLOYALTY.TOPIC",
              "S3BucketName": "dxo-helloworld-bucket",
              "S3FileSuffix": ".zip"
            },
            "regions": {
                "dev": {
                    "us-east-2": {
                        "Region": "us-east-2"
                      }
                },
                "qa": {
                    "us-east-2": {
                        "Region": "us-east-2"
                      }
                }
            },
            "environments": {
              "dev": {
                "Environment": "dev",
                "EnvironmentVariables": "{ASPNETCORE_ENVIRONMENT: \"dev\",Version: \"1.0.0,new\"}"
              },
              "qa": {
                "Environment": "qa",
                "EnvironmentVariables": "{ASPNETCORE_ENVIRONMENT: \"dev\",Version: \"1.0.0,new\"}"
              }
            },
            "services": {
              "helloworld-serverless": {
                "ServiceName": "helloworld-srvless"
              },
              "helloworld-cfn": {
                "ServiceName": "helloworld-cfn"
              }
            }
        }  
        ```

!!! warning "Override Parameters"

    You can override the `LambdaIamRoleArn` and `LambdaSecurityGroupID` from your parameters.json file to use existing resource configs. 
    To use the values from `parameters.json` file then you need to update the harness service variables expressions.

    ``` yaml
    - name: LambdaSecurityGroupID
      type: String
      description: "Lambda Security Group ID for Deployment"
      value: <+stage.spec.execution.steps.export.output.outputVariables.LambdaSecurityGroupID>
    - name: LambdaIamRoleArn
      type: String
      description: "Lambda IAM role arn with required permissions"
      value: <+stage.spec.execution.steps.export.output.outputVariables.LambdaIamRoleArn>
    ```

    >Note: If the parameters are not mentioned in the [parameters.json] file, the default values will be used.

  [parameters.json]: https://github.com/United-Airlines-Org/harness-helloworld-java/blob/dev/ar-serverless-lambda-cd/parameters.json

### Input Variables

**Variable Name**    | **Value**                                                | **Description**
----------------------|----------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------
`LambdaIAMStackName` | harness-<+stage.variables.Environment>-<+<+project.tags.ApplicationCI>.toLowerCase()>-lambda-iam | This variable specifies the lambda IAM role clouformation stack name. For multi service resource provision use this variable expressions [harness-<+stage.variables.Environment>-<+<+project.tags.ApplicationCI>.toLowerCase()>-<+stage.variables.ServiceName>-lambda-iam]
`LambdaSecurityGroupStackName` | harness-<+stage.variables.Environment>-<+<+project.tags.ApplicationCI>.toLowerCase()>-lambda-sg | This variable specifies the lambda security group clouformation stack name. For multi service resource provision use this variable expressions [harness-<+stage.variables.Environment>-<+<+project.tags.ApplicationCI>.toLowerCase()>-<+stage.variables.ServiceName>-lambda-sg]
`LambdaFunctionStackName` | Harness-<+<+project.tags.ApplicationCI>.toLowerCase()>-<+stage.variables.ServiceName>-<+env.name> | This variable specifies the lambda function clouformation stack name. For multi service resource provision use this variable expressions [harness-<+stage.variables.Environment>-<+<+project.tags.ApplicationCI>.toLowerCase()>-<+stage.variables.ServiceName>-lambdaFunction]
`LambdaEventRuleStackName` | harness-<+stage.variables.Environment>-<+<+project.tags.ApplicationCI>.toLowerCase()>-lambda-eventRule-<+stage.variables.CreateLambdaEventRule> | This variable specifies the lambda event rule clouformation stack name. For multi service resource provision use this variable expressions [harness-<+stage.variables.Environment>-<+<+project.tags.ApplicationCI>.toLowerCase()>-<+stage.variables.ServiceName>-lambda-eventRule-<+stage.variables.CreateLambdaEventRule>]
`LambdaFunctionDeploymentType` | Serverless | This variable specifies the lambda deployment type if it's a serverless of cfn based.
`CreateLambdaIAMRole` | Lambda | This variable specifies to create lambda IAM role with dynamic access policies for selected resources to execute lambda function with required permissions. Select `false` to skip Lambda IAM role creation.
`CreateLambdaSecurityGroup` | true | This variable specifies to create security group for lambda on remain by setting it to true or false.
`CreateLambdaEventRule` | EventsRule | This variable specifies to create event rule to trigger lambda function. You can choose from the drop down selection. [ `EventRule,S3,SQS,MSK,Kinesis,false`]
`HarnessDelegateRoleArn` | <+input> | This variable specifies the Harness Delegate role arn to fetch the aws resource configs.[example arn:aws:iam::197736338348:role/HarnessCDDelegateRole]
`Environment` | <+input> | This variable specifies the name of the environment to source the run-time environment variables from parameters.json.
`ServiceName` | <+input> | This variable specifies the name of the serviceName to source the run-time service variables from parameters.json.
`Region` | <+input> | This variable specifies the name of the region to source the run-time region variables from parameters.json.
`GithubRepoName` | <+input> | This variable specifies the name of the github repository where the parameters.json is located.
`GithubBranchName` | <+input> | This variable specifies the name of the github repository where the parameters.json is located.

!!! note "Sample Lambda CD template input variables"

    ![Lambda CD Input Variables](../../../images/lambda-cd-template-input-variables.png)

### AWS Resource Creation for Lambda Deployment

#### 1. **Lambda Execution IAM Role with Dynamic Policies**

The process of creating an IAM role for AWS Lambda execution and the dynamic policy generation mechanism based on the `CreateLambdaIAMRole` parameter. The IAM role is designed to grant the necessary permissions to AWS Lambda functions based on selected AWS services.

To enable AWS Lambda functions to interact with AWS services, an IAM role is created with a trust relationship that allows Lambda to assume the role. The permissions attached to this role are dynamically generated based on the services specified in the `CreateLambdaIAMRole` parameter.

![Lambda CD IAM Role Parameter](../../../images/lambda_iam_role_param.png)

##### Dynamic Policy Creation

The `CreateLambdaIAMRole` parameter is a comma-separated string that specifies which AWS services the Lambda function should access. Based on this input, the IAM policies are generated dynamically to ensure that only the necessary permissions are granted.  

**Parameter-Based Selection**

- The `CreateLambdaIAMRole` parameter allows users to select the required AWS services.  
- This selection is provided as a comma-separated list (e.g., `Lambda,S3,SQS`).  

**Conditional Policy Creation**:  

- The template evaluates the provided services and enables only the required policies.  
- Conditions are used to determine whether a specific service is included in the parameter.  

**Ensuring Safe Index Selection**

- The list of selected services is split into individual values.  
- Safe handling techniques are applied to prevent errors due to missing or incorrect indexes.  

The `CreateLambdaIAMRole` parameter is integrated into the Harness pipeline as a drop-down selection. Users can select one or multiple AWS services, and the corresponding IAM policies are automatically created.

###### **Example Usage in Harness**

If a user selects `Lambda,S3`, the IAM role will include permissions for:

- Invoking Lambda functions </br>
- Accessing S3 buckets </br>

![Lambda CD IAM Role Parameter](../../../images/lambda_iam_role_policy_select.png)

![Lambda CD IAM Role Policy Output](../../../images/lambda_iam_role_policy_output.png)

###### Benefits of This Approach

- **Least Privilege Access**: Only required permissions are granted.  
- **Scalability**: New AWS services can be easily added to the system.  
- **Automation**: The process eliminates the need for manual IAM policy updates.  
- **Security**: Ensures that the Lambda function has only the permissions it needs.

###### Summary

- An IAM role is created for Lambda execution.  
- The policies attached to the role are dynamically determined based on the `CreateLambdaIAMRole` parameter.  
- CloudFormation evaluates the selected services and generates policies accordingly.  
- The Harness pipeline provides an easy-to-use dropdown for service selection.  
- The implementation ensures secure, scalable, and automated policy management.

#### 2. **Security Group**

**Condition**:

- The security group is created if the `CreateLambdaSecurityGroup` variable is set to `true` in the Harness pipeline.

![Lambda CD SecurityGroup Parameter](../../../images/lambda_securityGroup_input.png)

**Behavior**:

- If `true`, a new security group is created, and its ID is dynamically passed to the Lambda manifest files.
- If `false`, an existing security group ID can be specified in the `parameters.json` file.

**Use Case**:

- Provides the option to use either a new or existing security group for Lambda functions.

![Lambda CD SecurityGroup Output](../../../images/lambda_securityGroup_output.png)

#### 3. **Event Rule**

**Condition**:

- Event rules are created based on the `CreateEventRule` variable in the Harness pipeline.

![Lambda CD EventRule Parameter](../../../images/lambda_eventRule_input.png)

**Supported Event Sources**:

- AWS Event Rule
- SQS
- S3
- MSK
- Kinesis

**Behavior**:

- If `true`, an event rule is created based on the selected event source.
- If `false`, event rule creation is disabled.

**Use Case**:

- Enables or disables event-driven triggers for Lambda functions based on pipeline configuration.

![Lambda CD EventRule Output](../../../images/lambda_eventRule_output.png)

### Changelog

### v1.0.0 [STABLE]

Owners : Arun Kumar Immadi [<arunkumar.immadi@united.com>]

- **Unified Deployment Support**: Introduced support for both **serverless deployments** (using the Serverless Framework) and **Lambda function provisioning** (using AWS CloudFormation).
- **Dynamic Configuration**: Added dynamic sourcing of variables (e.g., layers, plugins, subnets) from the `parameters.json` file, enabling runtime and environment-specific configurations.
- **Unified Manifest Files**: Implemented a unified manifest files for serverless deployment [`serverless.yaml`] and lambda function [`lambda-function.yaml`] provisioning using cloudformation. Supporting multiple lambda runtimes (e.g., .NET, Java, Node.js, Python) for sourcing custom `plugins` and `layers`.
- **Conditional Resource Creation**: Added support for conditional creation of **IAM roles**, **security groups**, and **event rules** based on pipeline variables, providing flexibility in resource management.
- **Dynamic IAM Role Policy Selection**: Implemented logic to dynamically create IAM policies for AWS resources based on the `CreateLambdaIAMRole` parameter, which accepts a comma-separated list of services. The logic ensures only selected services have corresponding IAM policies while preventing errors from nonexistent indices.
- **Runtime Customization**: Enabled runtime-specific configurations (e.g., layers, plugins) in the `parameters.json` file, allowing app teams to customize deployments for different runtimes seamlessly.

!!! info "Lambda CD Template Support"

    Please go through the sample harness pipelines and lambda CD manifest files as mentioned below and if you still need assistance, please submit a github issue.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Sample-Harness-Pipelines]- Click on the link to view the sample harness pipeline for lambda CD deployment.
    - [x] [Infra-Common-Github-Repo] - Click on the link to view the sample dotnet code.
    - [x] [Create-Github-Issue] - Click on the link to submit a new github issue for Lambda CD Template bugfix, support or enhancements.

    [Create-Github-Issue]: https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/issues
    [Sample-Harness-Pipelines]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/OperationsTechnology/projects/DXO/pipelines/lambdacd/executions/QcSIc64sSF-MFrZUkDFmuA/pipeline?storeType=INLINE
    [Infra-Common-Github-Repo]: https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/tree/main/lambda-cd
