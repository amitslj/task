---
title: How to resolve "ECS Task Definition should have read-only access to its root file systems" wiz vulnerability
tags:
  - Harness
  - Wiz
  - AWS
  - ECS
---

## Purpose

How to resolve "ECS Task Definition should have read-only access to its root file systems" wiz vulnerability.

The Wiz vulnerability is detected if an Amazon Elastic Container Service (ECS) task definition doesn't have read-only access to its root file systems. By default it is set to `false`.

!!! warning "ECS CD WIZ Vulnerability"

    ECS Task Definition should have read-only access to its root filesystems.

    This rule checks if the ECS Task Definition Containers are limited to read-only access to root file systems. This rule fails if any container within the ContainerDefinitions has ReadonlyRootFilesystem not set to true. Setting the root file system to read-only mode helps prevent unauthorized changes to the container's file system and mitigates certain types of security attacks. It is best practice to enforce read-only root file systems for containers where write permissions are not required for the application to run.

![Wiz Error](../images/ecs_taskDefinition_rootonlyaccess_filesystem.png)

## Solution

To fix the vulnerability of an ECS task having write access to its root filesystem, the standard ECS [TaskDefinition](https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/blob/main/ecs-cd/TaskDefinition-DT-ReadOnly.yaml) file has been updated to set the root filesystem as read-only.

This has been done by adding the `"readonlyRootFilesystem": true` parameter under the container definition in the task definition file. By enabling this option, the container will only have read access to its root filesystem, preventing any unauthorized writes or changes to critical system files during runtime.

This change enhances security by limiting the container's ability to modify its root filesystem, reducing the risk of unauthorized file modifications or escalated attacks within the container.

!!! question "Assistance"

    Please go through the sample harness pipelines below and if you still need assistance, please submit a github issue.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Github-Issue] - Click on the link to submit a new github issue for ECS infra template support.
    - [x] [Sample-Harness-Pipelines]- Click on the link to view the sample harness pipeline which fixed the wiz vulnerability.

    [Github-Issue]: https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/issues/new/choose

    [Sample-Harness-Pipelines]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/OperationsTechnology/projects/CRU/pipelines/ecscdreadOnlyRootFileSystem/executions/WZ1khG4zSr674MVmEb1TPQ/pipeline

* Use harness ECS CD Template [v1.0.1](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdecs/template-studio/Stage/?branch=main&versionLabel=v1.0.1) to fix the "ECS Task Definition should have read-only access to its root file systems" wiz vulnerability.

![ecs cd v1](../images/ecs_cd_template_v1.0.1.png)

### Understanding Volume Configuration for Read-Only Filesystem

The TaskDefinition-DT-ReadOnly.yaml uses four different volumes to handle read-only filesystem requirements:

#### **Application Volume** (`<AppCI>-app-volume`)

   * Purpose: Provides write access to your application's specific directory <br/>
   * Host Path: `<ApplicationVolumeMountPath>` (e.g., `/app`, `/tmp`) <br/>
   * Container Mount**: Same as ApplicationVolumeMountPath <br/>
   * **Usage**: For application logs, temporary files, or runtime data <br/>

#### **Dynatrace Agent Volume** (`dynatrace-volume`)

   * Purpose: Stores Dynatrace OneAgent binaries <br/>
   * Host Path: `/opt` <br/>
   * Container Mount: `/opt` (dynatrace-oneagent), `/opt/dynatrace/oneagent` (app container) <br/>
   * Usage: Shared between Dynatrace installer and application container <br/>

#### **Dynatrace Temp Volume** (`dynatrace-temp-volume`)

   * Purpose: Provides writable `/tmp` for Dynatrace OneAgent installation <br/>
   * Host Path: `/tmp/dynatrace` <br/>
   * Container Mount: `/tmp` (dynatrace-oneagent container only) <br/>
   * Usage: Temporary files during agent download/installation <br/>

#### **Fluent Bit Volume** (`fluentbit-volume`)

   * Purpose: Provides writable `/tmp` for log router <br/>
   * Host Path: `/tmp` <br/>
   * Container Mount: `/tmp` (fluent-bit container only) <br/>
   * Usage: Log processing temporary files <br/>

!!! warning "Volume Isolation"
    Notice that dynatrace-temp-volume and fluentbit-volume use different host paths (`/tmp/dynatrace` vs `/tmp`) to avoid conflicts while both mount to `/tmp` in their respective containers.

### Parameters and Harness Service

The `parameters.json` and the `harness service` needs to be updated with required parameters to fix the vulnerability. Go through the below sample parameters.json and harness service YAML and updated your manifest files to resolve the issue.

> Note: Make sure to add the `ApplicationVolumeMountPath` parameter value to a specific filesystem path for which the app container needs write access.

??? example "Expand to view sample parameters.json and harness service"

    === ":fontawesome-brands-aws:{ .aws } Harness Service"

        ``` yaml
        service:
        name: ecs-cd-readOnlyRootFileSystem
        identifier: ecscdreadOnlyRootFileSystem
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
                          - ./ecs-cd/TaskDefinition-DT-ReadOnly.yaml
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
              - name: ApplicationVolumeMountPath
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.ApplicationVolumeMountPath>
              - name: CredentialsParameter
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.CredentialsParameter>
              - name: DDAPMIgnoreResources
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.DDAPMIgnoreResources>
              - name: DDApiKey
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.DDApiKey>
              - name: DDApmEnabled
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.DDApmEnabled>
              - name: DDAPMReplaceTags
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.DDAPMReplaceTags>
              - name: DDContainerPort
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.DDContainerPort>
              - name: DDImage
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.DDImage>
              - name: DDSource
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.DDSource>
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
              - name: DDVersion
                type: String
                description: ""
                required: false
                value: "<+stage.spec.execution.steps.export.output.outputVariables.DDVersion>  "
          type: ECS
        ```


    === ":fontawesome-brands-github:{ .github } parameters.json"

        ``` json
        {
          "common": {
            "AppCI": "cru",
            "Cpu": "4096",
            "Memory": "10240",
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
            "HealthCheckGracePeriodSeconds": "600",
            "ServiceDeploymentMinPercentage": "200",
            "ServiceDeploymentMaxPercentage": "100",
            "HealthCheckIntervalSeconds": "60",
            "UnhealthyThresholdCount": "2",
            "HealthyThresholdCount": "3",
            "HealthCheckTimeoutSeconds": "360",
            "TargetGroupProtocol": "HTTP",
            "ELBStateTimeOutSeconds": "60",
            "ListenerRoutingRulePath": "/*"
        },
          "regions": {
              "dev": {
                "us-east-2": {
                      "Region": "us-east-2",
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
              "JAVA_ENVIRONMENT": "dev"
            }
        },
          "services": {
            "helloworld-rootfilesystem": {
              "ServiceName": "helloworld-rootfilesystem",
              "ApplicationVolumeMountPath": "/app",
              "HealthCheckPath": "/health",
              "TargetGroupArn": "arn:aws:elasticloadbalancing:us-east-2:250399887424:targetgroup/cru-blue-tg/fccd8447c82d5b97",
              "TargetGroupName": "cru-blue-tg",
              "ListenerArn": "arn:aws:elasticloadbalancing:us-east-2:250399887424:listener/app/cru-bg-LoadBalancer/dfdf004a0148ed00/389791f0baabb2cc",
              "TargetGroupPort": "8080"
            },
            "helloworld-ecs-app": {
                "ServiceName": "helloworld-ecs-app",
                "ApplicationVolumeMountPath": "/app",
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

!!! tip "ECS CD Template Documentation"

    Please go through the ECS CD Template documentation for details related to required variables and pipeline workflow.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [ECS-CD-Template-Documentation] - Click on the link to submit a new github issue for ECS infra template support.

    [ECS-CD-Template-Documentation]: ../../../documentation/templates/stage/cd/stgt-cd-ecs/README.md

### Configuring Write Access to a Specific Directory in ECS Application Container

Here are the steps on how to update a Dockerfile and configure an ECS container to limit write access to a specific directory by mounting it as a volume in the ECS task definition. This addresses the "read-only root filesystem" vulnerability while allowing the application to write logs or runtime data to a designated directory.

#### Steps to Configure Writable Directory

1. **Update a Dockerfile**: In the Dockerfile, ensure the container has a specific directory for writing logs (e.g., `/app/logs` or `/tmp/`) by creating `VOLUME`.
2. **ApplicationVolumeMountPath**: Update the parameters.json file `ApplicationVolumeMountPath` value with directory path to Mount the writable directory using a volume in the ECS task definition, limiting write access to only that directory.

#### Dockerfile Example

##### Spring Boot Application

```Dockerfile

FROM artifactorycloud.ual.com/eha-base-images/java/jdk:17-alpine

WORKDIR /app

COPY target/spring-boot-app.jar /app/spring-boot-app.jar
# Create a directory for application logs
RUN mkdir -p /app/logs
# Set proper ownership and permissions for the logs directory
RUN chown -R nobody:nogroup /app/logs
# Set the logs directory as a writable volume
VOLUME /app/logs

EXPOSE 8080

CMD ["java", "-jar", "spring-boot-app.jar"]
```

##### .NET Application

```Dockerfile

FROM artifactorycloud.ual.com/eha-base-images/dotnet/aspnet:8
RUN mkdir -p /opt/dynatrace/oneagent
WORKDIR /harness
COPY . /app/VoucherApi
WORKDIR /app/VoucherApi/bin/Release/net8.0/linux-x64/publish/

# Set proper ownership and permissions for the directory for Wtite Access
RUN chown -R nobody:nogroup /app
# Set the directory as a writable volume
VOLUME /app

ENV ASPNETCORE_URLS=http://+:9000
EXPOSE 9000
EXPOSE 443
EXPOSE 80
ENTRYPOINT ["dotnet", "United.UCE.API.VoucherApi.dll"]
```

Here is the Standard ECS `TaskDefinition-DT-ReadOnly.yaml` containerDefinitions snipped with the volume to mount the writable directory (`/app/logs` or `/tmp/`).

??? example "Expand to view ECS CD TaskDefinition-DT-ReadOnly.yaml"

    === ":fontawesome-brands-aws:{ .aws } TaskDefinition-DT-ReadOnly.yaml"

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
        volumes:
          - name: <+serviceVariables.AppCI>-app-volume
            hostPath:
              path: <+serviceVariables.ApplicationVolumeMountPath>
          - name: dynatrace-volume
            hostPath:
              path: /opt
          - name: fluentbit-volume
            hostPath:
              path: /tmp
          - name: dynatrace-temp-volume
            hostPath:
              path: /tmp/dynatrace
        requiresAttributes: []
        placementConstraints: []
        compatibilities: []
        inferenceAccelerators: []
        containerDefinitions:
        - name: dynatrace-oneagent
          image: artifactorycloud.ual.com/v-docker/alpine:3
          readonlyRootFilesystem: "true"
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
            - ARCHIVE=$(mktemp) && wget --no-check-certificate -O $ARCHIVE "$DT_API_URL/v1/deployment/installer/agent/unix/paas/latest?Api-Token=$DT_PAAS_TOKEN&$DT_ONEAGENT_OPTIONS" && mkdir -p /opt/dynatrace/oneagent && unzip -o -d /opt/dynatrace/oneagent $ARCHIVE && rm -f $ARCHIVE
          mountPoints:
            - containerPath: /opt
              sourceVolume: dynatrace-volume
              readOnly: "false"
            - containerPath: /tmp
              sourceVolume: dynatrace-temp-volume
              readOnly: "false"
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
          essential: true
          readonlyRootFilesystem: "true"
          mountPoints:
            - containerPath: <+serviceVariables.ApplicationVolumeMountPath>
              sourceVolume: <+serviceVariables.AppCI>-app-volume
            - containerPath: /opt/dynatrace/oneagent
              sourceVolume: dynatrace-volume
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
          image: artifactorycloud.ual.com/eha-base-images/fluent-bit:latest
          repositoryCredentials:
            credentialsParameter: <+serviceVariables.CredentialsParameter>
          essential: 'false'
          readonlyRootFilesystem: "true"
          mountPoints:
            - containerPath: /tmp
              sourceVolume: fluentbit-volume
          firelensConfiguration:
            type: fluentbit
            options:
              config-file-type: file
              config-file-value: /extra.conf
              enable-ecs-log-metadata: true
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
        tags:
          - key: ApplicationCI
            value: <+serviceVariables.AppCI>
          - key: env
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

!!! Note "ECS CD Dynatrace"

    Please go through the ECS CD Dynatrace Integration [documentation](../../../Standards/Dynatrace/OneAgent-ECS.md#dynatrace-integration-using-ecs-cd-standard-template) to fix the read-only root filesystem wiz vulnerability.

    - [x] In the Dockerfile, ensure the app container has a specific directory for writing logs (e.g., `/app/` or `/tmp/`) by creating `VOLUME`.
    - [x] Make sure to provide `ApplicationVolumeMountPath` value on parameters.json to provide explicit write permission to the app container directory based on the VOLUME mentioned in the dockerfile.
    - [x] Use `main` branch to refer the ECS Dynatrace integrated TaskDefinition [file](https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/blob/main/ecs-cd/TaskDefinition-DT-ReadOnly.yaml) in the harness service.
    - [x] Here is the sample [pipeline](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/N4C/projects/DCC/pipelines/CD_DCC_All_Services/executions/ix0-uY6TRNSymkEACsG01w/pipeline?stage=8J9VnuX-Qhy8uOZGlMoEGQ&step=91nsJBj_Sa2g4vhxQwFJ4Q&childStage=&stageExecId=) for ECS CD with Dynatrace to fix the wiz vulnerability for read-only root filesystem.
    - [x] Refer sample [parameters.json](https://github.com/United-Airlines-Org/Infra-DCC/blob/main/parameters.json) and [harness service yaml file](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/N4C/projects/DCC/settings/services/ECSVoucherAPI?tab=configuration&searchTerm=&myDeployments=false&timeRange%5BtimeRangeFilterType%5D=LAST_30_DAYS&applicationName=&serviceIdentifiers%5B0%5D=ECSVoucherAPI) to provide required parameters for successful ECS CD Dynatrace integration.

* After updating the `parameters.json file`, `harness service` and application `Dockerfile`, now execute the harness cd pipeline to fix the vulnerability.
* Here is the sample harness pipeline log with updated changes.
![ecs cd log](../images/ecs_cd_template_v1.0.1_log.png)
* Here is the AWS ECS Container console with volume mount to fix the read-only access to its root file systems vulnerability on the application container.
![ecs console-1](../images/ecs_console_volume-1.png)
![ecs console-2](../images/ecs_console_volume-2.png)
