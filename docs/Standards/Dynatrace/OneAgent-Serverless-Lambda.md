## One Agent Integration - Serverless Lambda

Integrating Dynatrace OneAgent with AWS Lambda using serverless.yaml file involves a series of steps. This set up allows you to monitor your AWS Lambda functions with Dynatrace. Below are the installaton steps to achieve the oneaget integration.

## This will use Dynatrace OneAgent as a Lambda layer instead of using the Serverless plugin.

### Prerequisites/Assumptions

* Installed the Serverless Framework.

* Serverless Project is available

* Region specific Dynatrace OneAgent Lambda Layers available, if not refer below.

  **Reference Documentation**:

          https://www.dynatrace.com/support/help/shortlink/lambda-monitoring
 

* Application sevice has been created in harness with required service variables.

* Request DT_PAAS_TOKEN from monitoring/observability team.

* Remove all DataDog related references in serverless.yaml.
          
### Add Layers in serverless.yaml file

#### Tech specific or common layers (Versions can be updated based on the Secuirity recommandations)

##### Common Layer

* arn:aws:lambda:us-east-1:725887861453:layer:Dynatrace_OneAgent_1_295_2_20240729-144402_collector:1

##### Java

* arn:aws:lambda:${AWS::Region}:725887861453:layer:Dynatrace_OneAgent_1_293_115_20240610-122119_with_collector_java:1

##### Node JS

* arn:aws:lambda:${AWS::Region}:725887861453:layer:Dynatrace_OneAgent_1_293_2_20240517-044149_with_collector_nodejs:1

##### Python

* arn:aws:lambda:us-east-1:725887861453:layer:Dynatrace_OneAgent_1_293_2_20240517-042646_with_collector_python:1

#### Layer-Dynatrace-OneAgent

This step will add the Layer-Dynatrace-OneAgent with wrapper.

    ```yaml
    functions:
      Serverless:
        handler: <+serviceVariables.handlerName>
        name: <+serviceVariables.appci>-<+service.name>-<+env.name>
        role: arn:aws:iam::<+env.variables.account_id>:role/Harness-<+serviceVariables.appci>-<+serviceVariables.projectName>-<+service.name>-<+env.name>-us-east-1-role
        description:
        memorySize: <+serviceVariables.memorySize>
        timeout: <+serviceVariables.timeout>
        layers: 
          - !Sub arn:aws:lambda:us-east-1:725887861453:layer:Dynatrace_OneAgent_1_295_2_20240729-144402_collector:1
        environment:
          DT_TENANT: <+env.variables.activegate_id>
          DT_CLUSTER_ID: -1164714198
          DT_CONNECTION_BASE_URL: https://ag.<+env.name>.cyu.aws.ual.com:9999/e/<+env.variables.activegate_id>
          DT_CONNECTION_AUTH_TOKEN: <+secrets.getValue("DT_PAAS_TOKEN")>  
          DT_LOG_COLLECTION_AUTH_TOKEN: <+secrets.getValue("DT_PAAS_TOKEN")>  
          DT_OPEN_TELEMETRY_ENABLE_INTEGRATION: true
          DT_LOG_COLLECTION_ENDPOINT: https://ag.<+env.name>.cyu.aws.ual.com:9999/e/<+env.variables.activegate_id>/api/v2/logs/ingest
    ```

### Harness Pipelines & Repositories Reference

#### Application teams who are using/adopted serverless deployment templetes, they can update serverless yaml with Dynatrace changes accordingly.

##### Serverless Lambda Template

###### Template

          https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/settings/templates/stgtserverlesslambdacd/template-studio/Stage?versionLabel=0.0.1

#### Application teams who are deploying first time can try with below information

##### Sample Serverless file
   
          https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/blob/feature/dockerlabels/lambda-api/serverless.yaml
     
##### Sample Pipeline Reference

          https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/OperationsTechnology/projects/EII/pipelines/LambdaDT_POC/pipeline-studio?storeType=INLINE

##### Sample Repository Reference

          https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/tree/feature/dockerlabels/lambda-api

##### Sample Service Reference

###### DotNet with Oneagent

          https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/OperationsTechnology/projects/EII/services/LambdaDTNetpoc
          
**Note: For .NET, Copy the JSON snippet into a file named dtconfig.json located in the root folder of your AWS Lambda Functions deployment. Please check below for reference**.

          https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/blob/feature/dockerlabels/lambda-api/dtconfig.json

###### Java

          https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/OperationsTechnology/projects/EII/services/dtlambdapoc?tab=configuration
    
### Validation and Monitor in Dynatrace

Once the serverless yaml is modified/created, you can run the pipeline. This setup ensures the OneAgent lambda layer wrapper installed.

After deployment, your lambda and service metrics should start appearing in the Dynatrace console.

#### Dynatrace URL

          https://ualpre.live.dynatrace.com

#### Sample Service Monitoring

         https://ualpre.live.dynatrace.com/ui/entity/SERVICE-889C72F27A8842C1?gtf=-30d%20to%20now&gf=all&sessionId=SPW5jDF-mwHS-uXb
          

!!! tip "Sample Serverless Lambda Dynatrace One-Agent Layer Files"

    Please go through the below full Dynatrace One-Agent lambda serverless File.

??? example "Expand to view sample serverless.yaml"

    === ":fontawesome-brands-aws:{ .aws } serverless.yaml"

        ```yaml
        service:  Harness-<+serviceVariables.appci>-<+serviceVariables.projectName>-<+service.name>
        frameworkVersion: '3'
        provider:
          name: aws
          runtime: <+serviceVariables.runtime>
          deploymentMethod: direct
          profile: default
          versionFunctions: <+serviceVariables.versionFunctions>
          deploymentPrefix: harness-<+serviceVariables.appci>
          vpc:
            securityGroupIds:
              <+stage.variables.BaselineSGID>
            subnetIds:
              ${split(${self:custom.subnets}, ',')}    
          tags:
            ApplicationCI: <+serviceVariables.appci>
            EnvironmentId: <+env.name>
          stackName: ${self:service}-<+env.name>
          stackTags:
            ApplicationCI: <+serviceVariables.appci>
        functions:
          Serverless:
            handler: <+serviceVariables.handlerName>
            name: <+serviceVariables.appci>-<+service.name>-<+env.name>
            role: arn:aws:iam::<+env.variables.account_id>:role/Harness-<+serviceVariables.appci>-<+serviceVariables.projectName>-<+service.name>-<+env.name>-<+env.region>-role
            description:
            memorySize: <+serviceVariables.memorySize>
            timeout: <+serviceVariables.timeout>
            layers: 
              - !Sub <+serviceVariables.DTLayerImage>
              ## arn:aws:lambda:us-east-1:725887861453:layer:Dynatrace_OneAgent_1_293_1_20240517-041155_collector:1
            environment:        
              DT_TENANT: <+env.variables.activegate_id>
              # DT_CLUSTER_ID: -1164714198
              DT_CONNECTION_BASE_URL: https://ag.<+env.name>.cyu.aws.ual.com:9999/e/<+env.variables.activegate_id>
              DT_CONNECTION_AUTH_TOKEN: <+secrets.getValue("DT_PAAS_TOKEN")>  
              DT_LOG_COLLECTION_AUTH_TOKEN: <+secrets.getValue("DT_PAAS_TOKEN")>  
              DT_OPEN_TELEMETRY_ENABLE_INTEGRATION: true
              DT_LOG_COLLECTION_ENDPOINT: https://ag.<+env.name>.cyu.aws.ual.com:9999/e/<+env.variables.activegate_id>/api/v2/logs/ingest
              #######
              #nic55601- for LE
              #sfz80352 for PRD
              ########
        package:
          artifact: <+artifact.path>
        plugins:
          - serverless-deployment-bucket@latest
          - serverless-plugin-utils
        custom:
           subnets: "<+stage.variables.Subnets>"
        ``` 
