---
title: One Agent ECS
tags:
  - Harness
  - ECS
  - Dynatrace
---

# One Agent Integration

Integrating Dynatrace OneAgent on ECS Fargate using YAML involves a series of steps to set up the necessary task definitions and environment variables. Here is a summarized guide to help you with the integration.

## Prerequisites/Assumptions

* **ECS Cluster, TaskExecutionRole and other necessary resources have been created**, if not

  please follow our standard template for creating ECS Infrastructure below with documentation:

  **Template**:
  
          https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdecsinfratest/template-studio/Stage/?versionLabel=v1.0.2

  **Reference Documentation**:

          https://platform.ual.com/documentation/templates/stage/cd/stgt-cd-ecs-infra/

* **Application sevice has been created in harness with required service variables.**

* **PAAS_TOKEN has been provided by monitoring/observability team.**

* **Remove all DataDog related references in taskdefinition and service variables.**

### Creating Dynatrace One-agent Mount point

Add below command in application DockerFile for creating dynatrace one-agent mount point.

**RUN mkdir -p /opt/dynatrace/oneagent.**

### Define Volumes

Add a volume to store the OneAgent files.

   ```yaml

   volumes:
     - name: dynatrace-volume
       mountPoints:
         - sourceVolume: dynatrace-volume
         - containerPath: /opt/dynatrace/oneagent
   ```

### Add Containers

#### OneAgent Installer Container

**This container will download and install OneAgent.**

   ```yaml

   containerDefinitions:
     - name: dynatrace-oneagent
       image: artifactorycloud.ual.com/v-docker/alpine:3 (Note# Image type and vesion can be passed throuhg variable as needed)
       repositoryCredentials:
           credentialsParameter: <+serviceVariables.CredentialsParameter>
       portMappings:
           - containerPort: 9999
             hostPort: 9999
             protocol: tcp
       essential: false
       entryPoint:
           - "sh"
           - "-c"
           - ARCHIVE=$(mktemp) && wget -O $ARCHIVE "$DT_API_URL/v1/deployment/installer/agent/unix/paas/latest?Api-Token=$DT_PAAS_TOKEN&$DT_ONEAGENT_OPTIONS" && unzip -o -d /opt/dynatrace/oneagent $ARCHIVE && rm -f $ARCHIVE


       environment:

         - name: DT_API_URL
           value: https://ag.<+serviceVariables.Environment>.cyu.aws.ual.com:9999/e/<+serviceVariables.Activegate_id>/api
           (Note# For Prd privatelink: https://ag.<+serviceVariables.Environment>.cyu.aws.ual.com:9999/e/sfz80352/api)
         - name: DT_ONEAGENT_OPTIONS
           value: flavor=<+serviceVariables.DT_FLAVOR>&include=all
         - name: DT_PAAS_TOKEN
           value: <+secrets.getValue("DT_PAAS_TOKEN")>
           (Note# Create harness secret at project level and pass the value as parameter)  
         - name: DT_LOGLEVELCON
           value: INFO  

       mountPoints:
         - sourceVolume: dynatrace-volume
           containerPath: /opt/dynatrace/oneagent

   ```

#### Application Container

**This container runs your application, using the shared volume to load the OneAgent library.**

   ```yaml
   - name: <+serviceVariables.ServiceName>
     image: <+serviceVariables.Image>
     repositoryCredentials:
         credentialsParameter: <+serviceVariables.CredentialsParameter>
     cpu: <+serviceVariables.Cpu>
     memory: <+serviceVariables.Memory>
     essential: true
     portMappings:
       - containerPort: <+serviceVariables.ContainerPort>
         hostPort: <+serviceVariables.ContainerPort>
         protocol: tcp
     environment:
       - name: DT_API_URL
         value: https://ag.<+serviceVariables.Environment>.cyu.aws.ual.com:9999/e/<+serviceVariables.Activegate_id>/api 
         #nic55601 for LE
         #sfz80352 for PRD
       - name: DT_LOGLEVELCON
         value: INFO
       - name: LD_PRELOAD
         value: /opt/dynatrace/oneagent/agent/lib64/liboneagentproc.so
       - name: DT_APPLICATION_ENVIRONMENT
         value: <+serviceVariables.Environment>
       - name: DT_APPLICATION_NAME
         value: <+serviceVariables.ServiceName>
       - name: DT_NETWORK_ZONE
         value: ual.aws.<+serviceVariables.NetworkZoneRegion>.<+serviceVariables.Environment>
       - name: DT_CUSTOM_PROP
         value: "applicationci=<+serviceVariables.AppCI> env=<+serviceVariables.Environment> servicename=<+serviceVariables.ServiceName> location=<+serviceVariables.Region> account=<+env.variables.account_id>"          
     dependsOn:
       - containerName: dynatrace-oneagent
         condition: COMPLETE
     mountPoints:
       - sourceVolume: dynatrace-volume
         containerPath: /opt/dynatrace/oneagent

   ```

### Harness Pipelines & Repositories Reference

#### Application teams who are using/adopted our standard CD templetes, they can update service with new taskdefinition files and parameter json file accordingly.

##### Standard CD Template

###### Template

          https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdecs/template-studio/Stage/?versionLabel=v1.0.0

###### Reference Documentation with sample service

          https://platform.ual.com/documentation/templates/stage/cd/stgt-cd-ecs/

#### Application teams who are using other templates can be modified the taskdefinition and services as follows

##### Sample Taskdefinition Details

###### One-agent Ingestion

          https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/blob/feature/ecs-dynatrace-oneagent/ecs-cd/TaskDefinition-DT.yaml

###### Using logrouter(Fluent-Bit-S3)

          https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/blob/feature/ecs-dynatrace-oneagent/ecs-cd/TaskDefinition-DT-S3.yaml

##### Sample Pipeline Reference

###### Log Ingestion to Dynatrace using One-agent

          https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/OperationsTechnology/projects/EII/pipelines/EIINetAPICustomECSCD_dt/executions?storeType=INLINE

###### Log Ingestion to Dynatrace through S3 using Fluent-Bit and Fluent-D log routers

          https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/OperationsTechnology/projects/EII/pipelines/eiijavaapiECSCDdttest/pipeline-studio?storeType=INLINE

##### Sample Service Reference

###### DotNet with Oneagent

          https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/cd/orgs/OperationsTechnology/projects/EII/services/dtecstest?tab=summaryTab

###### Java with Fluent-Bit routing

          https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/OperationsTechnology/projects/EII/pipelines/eiijavaapiECSCDdttest/pipeline-studio?storeType=INLINE

### Validation and Monitor in Dynatrace

Once the task definition is modified/created, you can run the pipeline. This setup ensures the OneAgent is installed at runtime and injected into Your application container.

After deployment, your application and infrastructure metrics should start appearing in the Dynatrace console.

#### Dynatrace URL

          https://ualpre.live.dynatrace.com

#### Sample Host Monitoring

          https://ualpre.live.dynatrace.com/ui/entity/HOST-71D031EC650F6F62?gtf=-30m&gf=all&sessionId=nElsRFG-Dwx9Foyx

!!! tip "Sample Dynatrace One-Agent Manifest Files"

    Please go through the below full Dynatrace One-Agent Manifest Files.

??? example "Expand to view sample TaskDefinition-DT.yaml and TaskDefinition-DT-S3.yaml"

    === ":fontawesome-brands-aws:{ .aws } TaskDefinition-DT.yaml"

        ``` yaml
        ---
        executionRoleArn: <+serviceVariables.ExecutionRoleArn>
        taskRoleArn: <+serviceVariables.TaskRoleArn>
        requiresCompatibilities:
          - FARGATE
        family: <+serviceVariables.AppCI>-<+serviceVariables.ServiceName>
        networkMode: awsvpc
        cpu: <+serviceVariables.Cpu>
        memory: <+serviceVariables.Memory>
        volumes: []
        requiresAttributes: []
        placementConstraints: []
        compatibilities: []
        inferenceAccelerators: []
        containerDefinitions:
         - name: dynatrace-oneagent
           image: artifactorycloud.ual.com/v-docker/alpine:3   
           repositoryCredentials:
               credentialsParameter: <+serviceVariables.CredentialsParameter>
           essential: false
           portMappings:
               - containerPort: 9999
                 hostPort: 9999
                 protocol: tcp
           entryPoint:
               - "sh"
               - "-c"
               - ARCHIVE=$(mktemp) && wget --no-check-certificate -O $ARCHIVE "$DT_API_URL/v1/deployment/installer/agent/unix/paas/latest?Api-Token=$DT_PAAS_TOKEN&$DT_ONEAGENT_OPTIONS" && unzip -o -d /opt/dynatrace/oneagent $ARCHIVE && rm -f     $ARCHIVE
           mountPoints:
               - sourceVolume: dynatrace-volume
                 containerPath: /opt/dynatrace/oneagent
           environment:
               - name: DT_API_URL
                 value: https://ag.<+serviceVariables.Environment>.cyu.aws.ual.com:9999/e/<+serviceVariables.Activegate_id>/api
               - name: DT_ONEAGENT_OPTIONS
                 value: flavor=<+serviceVariables.DT_FLAVOR>&include=all
               - name: DT_PAAS_TOKEN
                 value: <+secrets.getValue("DT_PAAS_TOKEN")>     
               - name: DT_LOGLEVELCON
                 value: INFO
               
           logConfiguration:
             logDriver: awslogs
             options:
               awslogs-group: /ecs/<+serviceVariables.AppCI>/dynatrace
               awslogs-region: <+serviceVariables.Region>
               awslogs-create-group: true
               awslogs-stream-prefix: ecs
         - name: <+serviceVariables.ServiceName>
           image: <+serviceVariables.Image>
           repositoryCredentials:
               credentialsParameter: <+serviceVariables.CredentialsParameter>
           cpu: <+serviceVariables.Cpu>
           memory: <+serviceVariables.Memory>
           essential: true
           portMappings:
             - containerPort: <+serviceVariables.ContainerPort>
               hostPort: <+serviceVariables.ContainerPort>
               protocol: tcp
           environment:
             - name: DT_API_URL
               value: https://ag.<+serviceVariables.Environment>.cyu.aws.ual.com:9999/e/<+serviceVariables.Activegate_id>/api 
               #nic55601- for LE
               #sfz80352 for PRD
             - name: DT_LOGLEVELCON
               value: INFO
             - name: LD_PRELOAD
               value: /opt/dynatrace/oneagent/agent/lib64/liboneagentproc.so
             - name: DT_APPLICATION_ENVIRONMENT
               value: <+serviceVariables.Environment>
             - name: DT_APPLICATION_NAME
               value: <+serviceVariables.ServiceName>
             - name: DT_NETWORK_ZONE
               value: ual.aws.<+serviceVariables.NetworkZoneRegion>.<+serviceVariables.Environment>
             - name: DT_CUSTOM_PROP
               value: "applicationci=<+serviceVariables.AppCI> env=<+serviceVariables.Environment> servicename=<+serviceVariables.ServiceName> location=<+serviceVariables.Region> account=<+env.variables.account_id>"
             # - DT_RELEASE_VERSION
             # - DT_RELEASE_BUILD_VERSION
             # - DT_RELEASE_PRODUCT
             # - DT_RELEASE_STAGE
             # - DT_APPLICATION_RELEASE_VERSION
             # - DT_APPLICATION_BUILD_VERSION           
           dependsOn:
             - containerName: dynatrace-oneagent
               condition: COMPLETE
           mountPoints:
             - sourceVolume: dynatrace-volume
               containerPath: /opt/dynatrace/oneagent
           logConfiguration:
             logDriver: awsfirelens
             options:
               Name: "http"
               Host: "ag.<+serviceVariables.Environment>.cyu.aws.ual.com"
               tls: "on"
               tls.verify: "off"
               Format: "json"
               Json_date_format: "iso8601"
               Json_date_key: "Dynatracetimestamp"
               Header: "Content-Type application/json; charset=utf-8"
               Port: "9999"
               URI: "/e/<+serviceVariables.Activegate_id>/api/v2/logs/ingest?api-token=<+secrets.getValue("DT_PAAS_TOKEN")>"
               Allow_Duplicated_Headers: "false"
               
         - name: <+serviceVariables.AppCI>-log-router
           image: artifactorycloud.ual.com/v-docker/amazon/aws-for-fluent-bit:latest
           repositoryCredentials:
             credentialsParameter: <+serviceVariables.CredentialsParameter>
           essential: 'false'
           firelensConfiguration:
             type: fluentbit
             options:
               enable-ecs-log-metadata: 'true'
           MemoryReservation: 50
           environment:
             - name: AWS_REGION
               value: <+serviceVariables.Region>
             - name: SERVICE
               value: <+serviceVariables.ServiceName>
             - name: AppCI
               value: <+serviceVariables.AppCI>
           logConfiguration:
             logDriver: awslogs
             options:
               awslogs-group: /ecs/<+serviceVariables.AppCI>/<+serviceVariables.ServiceName>
               awslogs-region: <+serviceVariables.Region>
               awslogs-create-group: true
               awslogs-stream-prefix: <+serviceVariables.AppCI>firelens
        volumes:
         - name: dynatrace-volume
        tags:
          - key: ApplicationCI
            value: <+serviceVariables.AppCI>
          - key: env
            value: <+serviceVariables.Environment> 
        ```


    === ":fontawesome-brands-aws:{ .aws } TaskDefinition-DT-S3.yaml"

        ``` yaml        
        ---
        executionRoleArn: <+serviceVariables.ExecutionRoleArn>
        taskRoleArn: <+serviceVariables.TaskRoleArn>
        requiresCompatibilities:
          - FARGATE
        family: <+serviceVariables.AppCI>-<+serviceVariables.ServiceName>
        networkMode: awsvpc
        cpu: <+serviceVariables.Cpu>
        memory: <+serviceVariables.Memory>
        volumes: []
        requiresAttributes: []
        placementConstraints: []
        compatibilities: []
        inferenceAccelerators: []
        containerDefinitions:
         - name: dynatrace-oneagent
           image: artifactorycloud.ual.com/v-docker/alpine:3   
           repositoryCredentials:
               credentialsParameter: "arn:aws:secretsmanager:us-east-2:022904534727:secret:dql-artifactory-credentials-lower-G1cbX9"
           essential: false
           portMappings:
               - containerPort: 9999
                 hostPort: 9999
                 protocol: tcp
           entryPoint:
               - "sh"
               - "-c"
               - ARCHIVE=$(mktemp) && wget --no-check-certificate -O $ARCHIVE "$DT_API_URL/v1/deployment/installer/agent/unix/paas/latest?Api-Token=$DT_PAAS_TOKEN&$DT_ONEAGENT_OPTIONS" && unzip -o -d /opt/dynatrace/oneagent $ARCHIVE && rm -f $ARCHIVE
           mountPoints:
               - sourceVolume: dynatrace-volume
                 containerPath: /opt/dynatrace/oneagent
           environment:
               - name: DT_API_URL
                 value: https://ag.<+serviceVariables.Environment>.cyu.aws.ual.com:9999/e/<+serviceVariables.Activegate_id>/api
               - name: DT_ONEAGENT_OPTIONS
                 value: flavor=<+serviceVariables.DT_FLAVOR>&include=all
               - name: DT_PAAS_TOKEN
                 value: <+secrets.getValue("DT_PAAS_TOKEN")>
               - name: DT_LOGLEVELCON
                 value: INFO
               
           logConfiguration:
             logDriver: awslogs
             options:
               awslogs-group: /ecs/<+serviceVariables.AppCI>/dynatrace
               awslogs-region: <+serviceVariables.Region>
               awslogs-create-group: true
               awslogs-stream-prefix: ecs
         - name: <+serviceVariables.ServiceName>
           image: <+serviceVariables.Image>
           repositoryCredentials:
               credentialsParameter: "arn:aws:secretsmanager:us-east-2:022904534727:secret:dql-artifactory-credentials-lower-G1cbX9"
           cpu: <+serviceVariables.Cpu>
           memory: <+serviceVariables.Memory>
           essential: true
           portMappings:
             - containerPort: <+serviceVariables.ContainerPort>
               hostPort: <+serviceVariables.ContainerPort>
               protocol: tcp
           environment:
             - name: DT_API_URL
               value: https://ag.<+serviceVariables.Environment>.cyu.aws.ual.com:9999/e/<+serviceVariables.Activegate_id>/api
             - name: DT_LOGLEVELCON
               value: INFO
             - name: LD_PRELOAD
               value: /opt/dynatrace/oneagent/agent/lib64/liboneagentproc.so
             - name: DT_APPLICATION_ENVIRONMENT
               value: <+serviceVariables.Environment>
             - name: DT_APPLICATION_NAME
               value: <+serviceVariables.ServiceName>
             - name: DT_NETWORK_ZONE
               value: ual.aws.<+serviceVariables.NetworkZoneRegion>.<+serviceVariables.Environment>
             - name: DT_CUSTOM_PROP
               value: value: "applicationci=<+serviceVariables.AppCI> env=<+serviceVariables.Environment> servicename=<+serviceVariables.ServiceName> location=<+serviceVariables.Region> account=<+env.variables.account_id>"
           dependsOn:
             - containerName: dynatrace-oneagent
               condition: COMPLETE
           mountPoints:
             - sourceVolume: dynatrace-volume
               containerPath: /opt/dynatrace/oneagent
           logConfiguration:
             logDriver: awsfirelens
             options:
               Name: "http"
               Host: "ag.<+serviceVariables.Environment>.cyu.aws.ual.com"
               tls: "on"
               tls.verify: "off"
               Format: "json"
               Json_date_format: "iso8601"
               Json_date_key: "oneagenttimestamp"
               Header: "Content-Type application/json; charset=utf-8"
               Port: "9999"
               Allow_Duplicated_Headers: "false"
         - name: <+serviceVariables.AppCI>-log-router
           image: <+serviceVariables.FluentImage>
           repositoryCredentials:
             credentialsParameter: <+serviceVariables.CredentialsParameter>
           essential: 'false'
           firelensConfiguration:
             type: fluentbit
             options:
               enable-ecs-log-metadata: 'true'
               config-file-type: file
               config-file-value: /custom-fluent-bit.conf
           MemoryReservation: 50
           environment:
             - name: S3_BUCKET_NAME
               value: <+serviceVariables.S3Bucket_Name>
             - name: AWS_REGION
               value: <+serviceVariables.AWS_REGION>
             - name: SERVICE
               value: <+serviceVariables.ServiceName>
             - name: AppCI
               value: <+serviceVariables.AppCI>
           logConfiguration:
             logDriver: awslogs
             options:
               awslogs-group: /ecs/<+serviceVariables.AppCI>/<+serviceVariables.ServiceName>
               awslogs-region: <+serviceVariables.Region>
               awslogs-create-group: true
               awslogs-stream-prefix: <+serviceVariables.AppCI>firelens
        
        volumes:
         - name: dynatrace-volume
        tags:
          - key: ApplicationCI
            value: <+serviceVariables.AppCI>
          - key: env
            value: <+serviceVariables.Environment>
        
        ```

## Dynatrace Integration Using ECS CD Standard [Template](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdecs/template-studio/Stage/?versionLabel=v1.0.1)

!!! info "AWS ECS CD Standard Template"

    Please find the Harness Standard ECS CD Account Level Templates with stable version v1.0.1.

    [stgt-cd-ecs](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdecs/template-studio/Stage/?versionLabel=v1.0.1) - Click here to view the AWS ECS CD stage template.

    [Documentation](../../documentation/templates/stage/cd/stgt-cd-ecs/README.md) - Click here to view the Harness Standard ECS CD template documentation.

### Usage

- Click [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdecs/template-studio/Stage/?versionLabel=v1.0.1) to view the account level templates.
- Create Harness pipeline and use AWS ECS CD `stgt-cd-ecs` template.
![AWS ECS CD Use Templates](../images/dynatrace-ecs-create-pipeline.png.png)
- Add the name of the stage and click `Setup Stage`.
![AWS ECS CD setup stage](../images/dynatrace-ecs-setup-stage.png)
- Click on `save` on the harness pipeline.
![AWS ECS CD Save Pipeline](../images/dynatrace-ecs-save-pipeline.png)
- Provide the required input variables and click on `Run Pipeline` to execute aws ssm parameters provisioning.
![AWS ECS CD Input Variable](../images/dynatrace-ecs-run-pipeline.png)
- Here is the harness pipeline log for a successful execution.
![AWS ECS CD Output](../images/dynatrace-ecs-pipeline-output.png)

#### Pre-requisites

• CI pipeline completed and `docker image tag` is generated and published to artifactory cloud. </br>

• Harness `connectors` to authenticate into AWS account. </br>

• `ECS Infra` created using standard harness [template](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdecsinfratest/template-studio/Stage/?versionLabel=v1.0.2). </br>

• A JSON file named `parameters.json` containing configuration data. </br>

• Harness `Services` setup. </br>

• Harness `Environment` setup. </br>

#### Input Variables

To trigger a ECS CD template with dynatrace, the below input variables are required.

**Variable Name**    | **Value**                                                | **Description**
----------------------|----------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------
`Environment` | <+input> | This variable specifies the name of the environment to source the run-time environment variables from parameters.json.
`ServiceName` | <+input> | This variable specifies the name of the serviceName to source the run-time service variables from parameters.json.
`Region` | <+input> | This variable specifies the name of the region to source the run-time region variables from parameters.json.
`repoName` | <+input> | This variable specifies the name of the github repository where the parameters.json is located.
`branch` | <+input> | This variable specifies the name of the github repository where the parameters.json is located.
`image` | <+input> | This variable specifies the artifactory cloud CI image path to be deployed to ECS as apart of CD.
`Service` | <+input> | This variable specifies the harness services which refers to the ecs manifest templates and variables.
`Infra Environment` | <+input> | This variable specifies the name of the environment and the ecs infra structure integration.
`Harness Delegator` | <+input> | This variable specifies the name of the CD harness delegate specific to the team.

#### Parameters and Harness Service

Make sure the parameters.json file is available in the application teams repository with common, environment, region and service specific aws parameters. Based on the service and environment and region variables provided as an input the python script will be exporting all the aws parameters during the run-time and will source those parameters to the ecs deployment manifest files using harness CD ecs template.

Harness service variables will be using the stage variables generated during the run-time from parameters.json file based on the inputs provided for `environment`, `service` and `region`. The harness service will also have the ECS manifest file git configuration required to deploy app successfully.

> Note: When referring to sample parameters.json or harness service yaml file, make sure to files contents with respective to your `AppCI` or `Org` or `AWS Resource` ARN's to avoid any failures.

!!! tip "Dynatrace PAAS Token for multi environment"

    To deploy an application with dynatrace OneAgent integration to ecs cluster, the harness secret `DT_PAAS_NPE_TOKEN` needs to be created at project level for lower environments like [`dev`, `qa` and `stg`] and `DT_PAAS_PRD_TOKEN` needs to be created for higher environments like [`Prd` or `Pre-prd`].

    The ECS `taskDefinition-DT.yaml` manifest files looks for an environment variable `<+env.variables.DT_PAAS_TOKEN>` for dynatrace token, using overrides at project settings you can create environment override variable for DT_PAAS_TOKEN variable and use the harness secret expression accordingly for respective environment.

    NPE:
    ![DT_NPE_TOKEN](../images/dynatrace_paas_token_npe.png)

    PRD:
    ![DT_PRD_TOKEN](../images/dynatrace_paas_token_prd.png)

??? example "Expand to view sample parameters.json and harness service"

    === ":fontawesome-brands-aws:{ .aws } Harness Service"

        ``` yaml
        service:
        name: cru-ecs-dynatrace
        identifier: cruecsdynatrace
        orgIdentifier: OperationsTechnology
        projectIdentifier: CRU
        serviceDefinition:
          spec:
            manifests:
              - manifest:
                  identifier: Task_Definition_Community_Hub
                  type: EcsTaskDefinition
                  spec:
                    store:
                      type: Github
                      spec:
                        connectorRef: account.CTP_GithubCloud
                        gitFetchType: Branch
                        paths:
                          - ./ecs-cd/TaskDefinition-DT.yaml
                        repoName: EHA.Plaform.Harness-Infra-Common
                        branch: main
              - manifest:
                  identifier: Service_Definition_Community_Hub
                  type: EcsServiceDefinition
                  spec:
                    store:
                      type: Github
                      spec:
                        connectorRef: account.CTP_GithubCloud
                        gitFetchType: Branch
                        paths:
                          - ./ecs-cd/ServiceDefinition-DT.json
                        repoName: EHA.Plaform.Harness-Infra-Common
                        branch: main
              - manifest:
                  identifier: ScalingPolicy
                  type: EcsScalingPolicyDefinition
                  spec:
                    store:
                      type: Github
                      spec:
                        connectorRef: account.CTP_GithubCloud
                        gitFetchType: Branch
                        paths:
                          - ./ecs-cd/ScalingPolicy.yaml
                        repoName: EHA.Plaform.Harness-Infra-Common
                        branch: main
              - manifest:
                  identifier: ScalableTarget
                  type: EcsScalableTargetDefinition
                  spec:
                    store:
                      type: Github
                      spec:
                        connectorRef: account.CTP_GithubCloud
                        gitFetchType: Branch
                        paths:
                          - ./ecs-cd/ScalableTarget.yaml
                        repoName: EHA.Plaform.Harness-Infra-Common
                        branch: main
            variables:
              - name: Image
                type: String
                description: ""
                required: false
                value: <+input>
              - name: AppCI
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.AppCI>
              - name: ContainerPort
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.ContainerPort>
              - name: Cpu
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.Cpu>
              - name: CredentialsParameter
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.CredentialsParameter>
              - name: DesiredCount
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.DesiredCount>
              - name: ExecutionRoleArn
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.ExecutionRoleArn>
              - name: FluentImage
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.FluentImage>
              - name: HealthCheckPath
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.HealthCheckPath>
              - name: HealthCheckPort
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.HealthCheckPort>
              - name: HealthCheckProtocol
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.HealthCheckProtocol>
              - name: HealthCheckGracePeriodSeconds
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.HealthCheckGracePeriodSeconds>
              - name: ServiceDeploymentMinPercentage
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.ServiceDeploymentMinPercentage>
              - name: ServiceDeploymentMaxPercentage
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.ServiceDeploymentMaxPercentage>
              - name: HealthCheckIntervalSeconds
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.HealthCheckIntervalSeconds>
              - name: UnhealthyThresholdCount
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.UnhealthyThresholdCount>
              - name: HealthyThresholdCount
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.HealthyThresholdCount>
              - name: HealthCheckTimeoutSeconds
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.HealthCheckTimeoutSeconds>
              - name: TargetGroupProtocol
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.TargetGroupProtocol>
              - name: ELBStateTimeOutSeconds
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.ELBStateTimeOutSeconds>
              - name: ListenerRoutingRulePath
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.ListenerRoutingRulePath>
              - name: TargetGroupPort
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.TargetGroupPort>
              - name: ListenerArn
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.ListenerArn>
              - name: MaxCapacity
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.MaxCapacity>
              - name: Memory
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.Memory>
              - name: MinCapacity
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.MinCapacity>
              - name: PolicyName
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.PolicyName>
              - name: Region
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.Region>
              - name: AWSAccountID
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.AWSAccountID>
              - name: ActiveGateID
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.ActiveGateID>
              - name: NetworkZoneRegion
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.NetworkZoneRegion>
              - name: DT_FLAVOR
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.DT_FLAVOR>
              - name: DT_PAAS_TOKEN
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.DT_PAAS_TOKEN>
              - name: ScaleInCooldown
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.ScaleInCooldown>
              - name: ScaleOutCooldown
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.ScaleOutCooldown>
              - name: SchedulingStrategy
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.SchedulingStrategy>
              - name: SecurityGroups
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.SecurityGroups>
              - name: ServiceName
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.ServiceName>
              - name: Subnet1
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.Subnet1>
              - name: Subnet2
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.Subnet2>
              - name: Subnet3
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.Subnet3>
              - name: TargetGroupArn
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.TargetGroupArn>
              - name: TargetGroupName
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.TargetGroupName>
              - name: TargetValue
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.TargetValue>
              - name: TaskRoleArn
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.TaskRoleArn>
              - name: VpcId
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.VpcId>
              - name: Environment
                type: String
                description: ""
                required: false
                value: "<+stage.spec.execution.steps.export.output.outputVariables.Environment> "
              - name: ApplicationVolumeMountPath
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.ApplicationVolumeMountPath>
          type: ECS
        ```


    === ":fontawesome-brands-github:{ .github } parameters.json"

        ``` json
            {
              "common": {
                "AppCI": "cru",
                "Cpu": "4096",
                "Memory": "8192",
                "ContainerPort": 8080,
                "CredentialsParameter": "arn:aws:secretsmanager:us-east-2:022904534727:secret:dql-artifactory-credentials-lower-G1cbX9",
                "MinCapacity": "1",
                "MaxCapacity": "2",
                "PolicyName": "cru-autoscaling",
                "TargetValue": "80",
                "ScaleOutCooldown": "180",
                "ScaleInCooldown": "180",
                "SchedulingStrategy": "REPLICA",
                "HealthCheckPort": "8080",
                "HealthCheckProtocol": "HTTP",
                "DesiredCount": "1",
                "HealthCheckGracePeriodSeconds": "500",
                "ServiceDeploymentMinPercentage": "200",
                "ServiceDeploymentMaxPercentage": "100",
                "HealthCheckIntervalSeconds": "15",
                "UnhealthyThresholdCount": "2",
                "HealthyThresholdCount": "3",
                "HealthCheckTimeoutSeconds": "60",
                "TargetGroupProtocol": "HTTP",
                "ELBStateTimeOutSeconds": "30",
                "ListenerRoutingRulePath": "/*",
                "DT_FLAVOR": "musl"

              },
              "regions": {
                  "dev": {
                    "us-east-2": {
                          "Region": "us-east-2",
                          "AWSAccountID": "250399887424",
                          "VpcId": "vpc-0d936233d9ef9b741",
                          "Subnet1": "subnet-05a25850a8c6353e0",
                          "Subnet2": "subnet-0739dbecf730e37ed",
                          "Subnet3": "subnet-07a1d3f9a4d4b10bc",
                          "SecurityGroups": "sg-0b6cc31fe95bf8fc5",
                          "ExecutionRoleArn": "arn:aws:iam::250399887424:role/Harness-cru-ECS-Execution-Role-us-east-2",
                          "TaskRoleArn": "arn:aws:iam::250399887424:role/Harness-cru-ECS-Task-Role-us-east-2"
                        }
                  }
              },
              "environments": {
                "dev": {
                  "ASP_DOTNET_CORE_ENVIRONMENT": "dev"
                }
              },
              "services": {
                "dynatrace": {
                  "ServiceName": "helloworld-dynatrace",
                  "ApplicationVolumeMountPath": "/tmp",
                  "HealthCheckPath": "/health",
                  "TargetGroupArn": "arn:aws:elasticloadbalancing:us-east-2:250399887424:targetgroup/cru-blue-tg/fccd8447c82d5b97",
                  "TargetGroupName": "cru-blue-tg",
                  "ListenerArn": "arn:aws:elasticloadbalancing:us-east-2:250399887424:listener/app/cru-bg-LoadBalancer/dfdf004a0148ed00/389791f0baabb2cc",
                  "TargetGroupPort": "8080"
                }
              }
            }
        ```

  [custom icon]: ../setup/changing-the-logo-and-icons.md#additional-icons
  [supported types]: #supported-types
  [icon search]: icons-emojis.md#search

!!! warning "Dynatrace S3"

    The using Log Ingestion to Dynatrace through S3 using Fluent-Bit and Fluent-D log routers. Below changes are required to the above paramters.json and harness service yaml files

    * Use `TaskDefinition-DT-S3.yaml` file in the harness service manifest github configuration.
    * Make sure to add `S3BucketName` to the parameters.json file in your github repository.
    ```yaml
    "S3BucketName": "<Your-S3-Bucket-Name>"
    ``` 
    * Add the below keyvalue pair to the harness service yaml under variables section.
    ```yaml
    S3BucketName: <+stage.spec.execution.steps.export.output.outputVariables.S3BucketName>
    ```

Here is the Standard ECS `TaskDefinitionDT.yaml` and `TaskDefinitionDT-S3.yaml` containerDefinitions snipped with the volume to mount the writable directories.

??? example "Expand to view ECS CD   TaskDefinition-DT.yaml and TaskDefinitionDT-S3.yaml"

    === ":fontawesome-brands-aws:{ .aws } TaskDefinition-DT.yaml"

        ``` yaml
         ---
          executionRoleArn: <+serviceVariables.ExecutionRoleArn>
          taskRoleArn: <+serviceVariables.TaskRoleArn>
          requiresCompatibilities:
            - FARGATE
          family: <+serviceVariables.AppCI>-<+serviceVariables.ServiceName>
          networkMode: awsvpc
          cpu: <+serviceVariables.Cpu>
          memory: <+serviceVariables.Memory>
          volumes: []
          requiresAttributes: []
          placementConstraints: []
          compatibilities: []
          inferenceAccelerators: []
          containerDefinitions:
          - name: dynatrace-oneagent
            image: artifactorycloud.ual.com/v-docker/alpine:3
            repositoryCredentials:
              credentialsParameter: <+serviceVariables.CredentialsParameter>
            essential: false
            portMappings:
              - containerPort: 9999
                hostPort: 9999
                protocol: tcp
            entryPoint:
              - "sh"
              - "-c"
              - ARCHIVE=$(mktemp) && wget --no-check-certificate -O $ARCHIVE "$DT_API_URL/v1/deployment/installer/agent/unix/paas/version/1.299.34.20240906-143258.zip?Api-Token=$DT_PAAS_TOKEN&$DT_ONEAGENT_OPTIONS" && unzip -o -d /opt/dynatrace/oneagent $ARCHIVE && rm -f $ARCHIVE
            mountPoints:
              - containerPath: /opt/dynatrace/oneagent
                sourceVolume: dynatrace-volume
            environment:
              - name: DT_API_URL
                value: https://ag.<+serviceVariables.Environment>.cyu.aws.ual.com:9999/e/<+serviceVariables.ActiveGateID>/api
              - name: DT_ONEAGENT_OPTIONS
                value: flavor=<+serviceVariables.DT_FLAVOR>&include=all
              - name: DT_PAAS_TOKEN
                value: <+env.variables.DT_PAAS_TOKEN>
              - name: DT_LOGLEVELCON
                value: INFO
              - name: DT_NETWORK_ZONE
                value: ual.aws.<+serviceVariables.NetworkZoneRegion>.<+serviceVariables.Environment>
            logConfiguration:
              logDriver: awslogs
              options:
                awslogs-group: /ecs/<+serviceVariables.AppCI>/<+serviceVariables.ServiceName>/oneagent
                awslogs-region: <+serviceVariables.Region>
                awslogs-create-group: true
                awslogs-stream-prefix: <+serviceVariables.AppCI>oneagent

          - name: <+serviceVariables.ServiceName>
            image: <+serviceVariables.Image>
            repositoryCredentials:
              credentialsParameter: <+serviceVariables.CredentialsParameter>
            cpu: <+serviceVariables.Cpu>
            memory: <+serviceVariables.Memory>
            essential: true
            portMappings:
              - containerPort: <+serviceVariables.ContainerPort>
                hostPort: <+serviceVariables.ContainerPort>
                protocol: tcp
            environment:
            - name: DT_API_URL
              value: https://ag.<+serviceVariables.Environment>.cyu.aws.ual.com:9999/e/<+serviceVariables.ActiveGateID>/api
            - name: DT_LOGLEVELCON
              value: INFO
            - name: LD_PRELOAD
              value: /opt/dynatrace/oneagent/agent/lib64/liboneagentproc.so
            - name: DT_APPLICATION_ENVIRONMENT
              value: <+serviceVariables.Environment>
            - name: DT_APPLICATION_NAME
              value: <+serviceVariables.ServiceName>
            - name: DT_RELEASE_STAGE
              value: <+serviceVariables.Environment>
            - name: DT_NGINX_FORCE_RUNTIME_INSTRUMENTATION
              value: "on"
            - name: DT_SERVICE
              value: <+serviceVariables.AppCI>-<+serviceVariables.ServiceName>
            - name: DT_CUSTOM_PROP
              value: "applicationci=<+serviceVariables.AppCI> env=<+serviceVariables.Environment> servicename=<+serviceVariables.ServiceName> location=<+serviceVariables.Region> account=<+serviceVariables.AWSAccountID>"
          <+stage.variables.ENVIRONMENT_VARS>
            dependsOn:
              - containerName: dynatrace-oneagent
                condition: COMPLETE
            mountPoints:
              - sourceVolume: dynatrace-volume
                containerPath: /opt/dynatrace/oneagent

            logConfiguration:
              logDriver: awsfirelens
              options:
                Name: "http"
                Host: "ag.<+serviceVariables.Environment>.cyu.aws.ual.com"
                tls: "on"
                tls.verify: "off"
                Format: "json"
                Json_date_format: "iso8601"
                Json_date_key: "oneagenttimestamp"
                Header: "Content-Type application/json; charset=utf-8"
                Port: "9999"
                URI: "/e/<+serviceVariables.ActiveGateID>/api/v2/logs/ingest?api-token=<+env.variables.DT_PAAS_TOKEN>"
                Allow_Duplicated_Headers: "false"

          - name: <+serviceVariables.AppCI>-log-router
            image: <+serviceVariables.FluentImage>
            repositoryCredentials:
              credentialsParameter: <+serviceVariables.CredentialsParameter>
            essential: 'false'
            firelensConfiguration:
              type: fluentbit
              options:
                enable-ecs-log-metadata: 'true'
            MemoryReservation: 50
            environment:
              - name: AWS_REGION
                value: <+serviceVariables.Region>
              - name: SERVICE
                value: <+serviceVariables.ServiceName>
              - name: AppCI
                value: <+serviceVariables.AppCI>
            logConfiguration:
              logDriver: awslogs
              options:
                awslogs-group: /ecs/<+serviceVariables.AppCI>/<+serviceVariables.ServiceName>
                awslogs-region: <+serviceVariables.Region>
                awslogs-create-group: true
                awslogs-stream-prefix: <+serviceVariables.AppCI>firelens
          volumes:
            - name: dynatrace-volume
          tags:
            - key: ApplicationCI
              value: <+serviceVariables.AppCI>
            - key: Env
              value: <+serviceVariables.Environment>
        ```
    === ":fontawesome-brands-aws:{ .aws } TaskDefinitionDT-S3.yaml"

        ```yaml
        ---
        executionRoleArn: <+serviceVariables.ExecutionRoleArn>
        taskRoleArn: <+serviceVariables.TaskRoleArn>
        requiresCompatibilities:
          - FARGATE
        family: <+serviceVariables.AppCI>-<+serviceVariables.ServiceName>
        networkMode: awsvpc
        cpu: <+serviceVariables.Cpu>
        memory: <+serviceVariables.Memory>
        volumes:
          - name: <+serviceVariables.AppCI>-app-volume
            hostPath:
              path: <+serviceVariables.ApplicationVolumeMountPath>
          - name: dynatrace-volume
            hostPath:
              path: /opt
          - name: fluent-bit-volume
            hostPath:
              path: /tmp
        requiresAttributes: []
        placementConstraints: []
        compatibilities: []
        inferenceAccelerators: []
        containerDefinitions:
        - name: dynatrace-oneagent
          image: artifactorycloud.ual.com/eha-base-images/dynatrace:latest
          repositoryCredentials:
              credentialsParameter: <+serviceVariables.CredentialsParameter>
          readonlyRootFilesystem: "true"
          essential: false
          portMappings:
            - containerPort: 9999
              hostPort: 9999
              protocol: tcp
          entryPoint:
            - "sh"
            - "-c"
            - ARCHIVE=$(mktemp) && wget --no-check-certificate -O $ARCHIVE "$DT_API_URL/v1/deployment/installer/agent/unix/paas/latest?Api-Token=$DT_PAAS_TOKEN&$DT_ONEAGENT_OPTIONS" && unzip -o -d /opt/dynatrace/oneagent $ARCHIVE && rm -f $ARCHIVE
          mountPoints:
            - containerPath: /opt
              sourceVolume: dynatrace-volume
              readOnly: "false"
          environment:
            - name: DT_API_URL
              value: https://ag.<+serviceVariables.Environment>.cyu.aws.ual.com:9999/e/<+serviceVariables.ActiveGateID>/api
            - name: DT_ONEAGENT_OPTIONS
              value: flavor=<+serviceVariables.DT_FLAVOR>&include=all
            - name: DT_PAAS_TOKEN
              value: <+secrets.getValue("DT_PAAS_TOKEN")>
            - name: DT_LOGLEVELCON
              value: INFO
            - name: DT_NETWORK_ZONE
              value: ual.aws.<+serviceVariables.NetworkZoneRegion>.<+serviceVariables.Environment>

        - name: <+serviceVariables.ServiceName>
          image: <+serviceVariables.Image>
          repositoryCredentials:
              credentialsParameter: <+serviceVariables.CredentialsParameter>
          cpu: <+serviceVariables.Cpu>
          memory: <+serviceVariables.Memory>
          essential: true
          readonlyRootFilesystem: "true"
          portMappings:
            - containerPort: <+serviceVariables.ContainerPort>
              hostPort: <+serviceVariables.ContainerPort>
              protocol: tcp
          environment:
          - name: DT_API_URL
            value: https://ag.<+serviceVariables.Environment>.cyu.aws.ual.com:9999/e/<+serviceVariables.ActiveGateID>/api
          - name: DT_LOGLEVELCON
            value: INFO
          - name: LD_PRELOAD
            value: /opt/dynatrace/oneagent/agent/lib64/liboneagentproc.so
          - name: DT_APPLICATION_ENVIRONMENT
            value: <+serviceVariables.Environment>
          - name: DT_APPLICATION_NAME
            value: <+serviceVariables.ServiceName>
          - name: DT_CUSTOM_PROP
            value: "applicationci=<+serviceVariables.AppCI> env=<+serviceVariables.Environment> servicename=<+serviceVariables.ServiceName> location=<+serviceVariables.Region> account=<+serviceVariables.AWSAccountID>"
        <+stage.variables.ENVIRONMENT_VARS>
          dependsOn:
            - containerName: dynatrace-oneagent
              condition: COMPLETE
          mountPoints:
            - containerPath: <+serviceVariables.ApplicationVolumeMountPath>
              sourceVolume: <+serviceVariables.AppCI>-app-volume
              readOnly: "false"
            - containerPath: /opt
              sourceVolume: dynatrace-volume
              readOnly: "false"
          logConfiguration:
            logDriver: awsfirelens
            options:
              Name: "http"
              Host: "ag.<+serviceVariables.Environment>.cyu.aws.ual.com"
              tls: "on"
              tls.verify: "off"
              Format: "json"
              Json_date_format: "iso8601"
              Json_date_key: "oneagenttimestamp"
              Header: "Content-Type application/json; charset=utf-8"
              Port: "9999"
              Allow_Duplicated_Headers: "false"

        - name: <+serviceVariables.AppCI>-log-router
          image: <+serviceVariables.FluentImage>
          repositoryCredentials:
            credentialsParameter: <+serviceVariables.CredentialsParameter>
          readonlyRootFilesystem: "true"
          mountPoints:
             - containerPath: /tmp
               sourceVolume: fluent-bit-volume
               readOnly: "false"
          essential: 'false'
          firelensConfiguration:
            type: fluentbit
            options:
              enable-ecs-log-metadata: 'true'
              config-file-type: file
              config-file-value: /custom-fluent-bit.conf
          MemoryReservation: 50
          environment:
            - name: S3_BUCKET_NAME
              value: <+serviceVariables.S3BucketName>
            - name: AWS_REGION
              value: <+serviceVariables.Region>
            - name: SERVICE
              value: <+serviceVariables.ServiceName>
            - name: AppCI
              value: <+serviceVariables.AppCI>
          logConfiguration:
            logDriver: awslogs
            options:
              awslogs-group: /ecs/<+serviceVariables.AppCI>/<+serviceVariables.ServiceName>
              awslogs-region: <+serviceVariables.Region>
              awslogs-create-group: true
              awslogs-stream-prefix: <+serviceVariables.AppCI>firelens

        tags:
          - key: ApplicationCI
            value: <+serviceVariables.AppCI>
          - key: Env
            value: <+serviceVariables.Environment>
          - key: TemplateName
            value: stgt-cd-ecs
          - key: TemplateVersion
            value: v1.0.1
          - key: PipelineName
            value: <+pipeline.name>
          - key: PipelineSequenceID
            value: <+pipeline.sequenceId>
          - key: TagSchemaVersion
            value: AcePECloudNext
          - key: PlatformOwner
            value: ACE Platform Engineering
        ```

    [custom icon]: ../setup/changing-the-logo-and-icons.md#additional-icons
    [supported types]: #supported-types
    [icon search]: icons-emojis.md#search

#### Harness Environment Setup

Once the ECS infra has been created, an environment needs to be setup using connectors to authenticate into the ECS cluster from the CD deployment pipeline.

Please find the below snapshot for a sample application deploying to `dev` ecs cluster.

![Dynatrace ECS CD Environment](../images/dynatrace-ecs-environment.png)

### Harness Services Setup

A harness service needs to be created for the ECS CD deployment referencing ecs manifest files like `TaskDefinitionDT.yaml`, `ServiceDefinition.json`, `ScalingTarget.yaml` and `ScalingPolicy.yaml`. These files are stored in a common github repository `EHA.Plaform.Harness-Infra-Common` in `main` in main branch.

Refer the sample harness service configuration yaml file above and use it to create the harness service with required variable and manifest files.

![Dynatrace ECS Service Manifest](../images/dynatrace-ecs-service-manifest.png)

![Dynatrace ECS Service Variables](../images/dynatrace-ecs-service-variable.png)

> Not: Harness service is a one-time setup and the same service can be updated for multiple apps or microservices.

!!! tip "ECS CD Template Support"

    Please go through the sample harness pipelines and code below and if you still need assistance, please submit a github issue.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [stgt-cd-ecs]- Click on the link to view the Standardized Harness ECS CD v1.0.1 template.
    - [x] [Sample-Harness-Pipelines]- Click on the link to view the sample harness pipeline deploying to ecs with dynatrace configuration.
    - [x] [Sample-Parameters-File] - Click on the link to view the sample parameters.json file.
    - [x] [Create-Github-Issue] - Click on the link to submit a new github issue for harness ECS CD template.

    [stgt-cd-ecs]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdecs/template-studio/Stage/?versionLabel=v1.0.1
    [Create-Github-Issue]: https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/issues/new/choose
    [Sample-Harness-Pipelines]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/OperationsTechnology/projects/CRU/pipelines/dynatracestandarizeecs/executions/G8kpHWdpTO-LnL3z2ov7uA/pipeline?storeType=INLINE&stage=CRpFut1lQoyP1xP5BLbc6A
    [Sample-Parameters-File]: https://github.com/United-Airlines-Org/harness-helloworld-java/blob/feature/ecs-dynatrace/parameters.json
