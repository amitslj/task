---
title: How to schedule a ECS Task Definition Cron Job.
tags:
  - Harness
  - ECS
  - AWS
---

## Purpose

How to schedule a ECS Task Definition Cron Job.

## Solution

!!! question "Assistance"

    Please go through the sample harness pipelines below and if you still need assistance, please submit a github issue.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Github-Issue] - Click on the link to submit a new github issue for ECS infra template support.
    - [x] [Sample-Harness-Pipelines]- Click on the link to view the sample harness pipeline to schedule a ECS Task Definition Cron Job.

    [Github-Issue]: https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/issues/new/choose

    [Sample-Harness-Pipelines]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/OperationsTechnology/projects/CRU/pipelines/ecstaskdefinition/deployments/Z5YbVRt0QK6190JeXqJCXQ/pipeline?storeType=INLINE

To schedule a ECS Task Definition Cron Job, please follow below instructions steps.

* Use harness ECS Schedule Task Template [v1.0.0](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtecsscheduletask/template-studio/Stage/?versionLabel=v1.0.0)

![ecs schedule task](../images/ecs_schedule_task_template.png)

### Parameters and Harness Service

parameters.json file needs to be available in the application teams repository with common, environment, region and service specific aws parameters. Based on the service and environment and region variables provided as an input the python script will be exporting all the aws parameters during the run-time and will source those parameters to the ecs schedule task definition manifest files using harness CD ecs schedule task template.

??? example "Expand to view sample parameters.json and harness service"

    === ":fontawesome-brands-aws:{ .aws } Harness Service"

        ``` yaml
        service:
        name: ecs-schedule-task
        identifier: ecsscheduletask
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
                          - ./ecs-cd/schedule_task/schedule_task.yaml
                        repoName: EHA.Plaform.Harness-Infra-Common
                        branch: main
            variables:
              - name: Image
                type: String
                description: ""
                required: false
                value: <+stage.spec.execution.steps.export.output.outputVariables.Image>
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
              - name: Memory
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.Memory>
              - name: ServiceName
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.ServiceName>
              - name: TaskRoleArn
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.TaskRoleArn>
              - name: SecurityGroups
                type: String
                description: ""
                required: true
                value: <+stage.spec.execution.steps.export.output.outputVariables.SecurityGroups>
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
            "AppCI": "dsd",
            "Cpu": "4096",
            "Memory": "8192",
            "ContainerPort": 8000,
            "DDApiKey": "7981d96fc70cf12714d30488d5e59f3d",
            "FluentImage": "artifactorycloud.ual.com/v-docker/amazon/aws-for-fluent-bit:2.30.0",
            "DDImage": "artifactorycloud.ual.com/v-docker/datadog/agent:7.40.0",
            "CredentialsParameter": "arn:aws:secretsmanager:us-east-2:022904534727:secret:dql-artifactory-credentials-lower-G1cbX9",
            "DDApmEnabled": "True",
            "DDContainerPort": "8196",
            "DDVersion": "7.32.3",
            "DDAPMIgnoreResources": "True"
        },
        "regions": {
            "dev": {
                "us-east-2": {
                    "Subnet1": "subnet-05a25850a8c6353e0",
                    "Subnet2": "subnet-0739dbecf730e37ed",
                    "Subnet3": "subnet-07a1d3f9a4d4b10bc",
                    "SecurityGroups": "sg-0db65a65ead73cc34",
                    "ExecutionRoleArn": "arn:aws:iam::250399887424:role/Harness-dsd-ECS-Execution-Role-us-east-2",
                    "TaskRoleArn": "arn:aws:iam::250399887424:role/Harness-dsd-ECS-Task-Role-us-east-2"
                    }
            }
        },
        "environments": {
            "dev": {
            "PYTHON_ENVIRONMENT": "dev"
            }
        },
        "services": {
            "communal-hub": {
            "ServiceName": "communal-hub",
            "Image": "artifactorycloud.ual.com/l-docker/dxo/node-service:v7.0.9"
            }
        }
        }
        ```

    [custom icon]: ../setup/changing-the-logo-and-icons.md#additional-icons
    [supported types]: #supported-types
    [icon search]: icons-emojis.md#search

* Save the changes and now click on `Run` to provide required input variables.

* Required variables to schedule a ECS Task Definition Cron Job.

**Variable Name**    | **Expected Value**                                                | **Description**
----------------------|----------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------
`Env` | `<+input>.allowedValues(dev,qa,stg,prd)` | This variable specifies the ECS Deploy environment name mentioned in your parameters.json file. Allowed values are [dev,qa,stg,prd].
`ServiceName` | `<+input>` | This variable specifies the ECS Service name mentioned in your parameters.json file which you want to setup a schedule job.
`Region` | `<+input>` | This variable specifies the Region of the ECS cluster where it is located to be able to schedule the job.
`repoName` | `<+input>` | This variable specifies the github repo name where the parameters.json file is located.
`branch` | `<+input>` | This variable specifies the github repo branch name where the parameters.json file is located.
`EcsClusterArn` | `<+input>` | This variable specifies the ECS Cluster ARN where the schedule task needs to be triggered. [Ex: `arn:aws:ecs:<aws_region>:<aws_account_id>:cluster/<ecs_cluster_name>`]
`ScheduleCronExpression` | `<+input>` | This variable specifies the scheduling expression. [Ex: `cron(0 20 * * ? *)`]"

![ecs task schedule inputset](../images/ecs_schedule_task_inputset.png)

* After providing required values, now run the harness pipelines.

![ecs task schedule logs](../images/ecs_schedule_task_logs.png)

* Now you should be able to successfully schedule a ECS Task Definition Cron Job.

![ecs task schedule aws](../images/ecs_schedule_task_aws.png)
