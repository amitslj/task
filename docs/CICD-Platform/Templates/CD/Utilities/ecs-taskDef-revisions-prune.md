---
title: ECS Task Definition revisions clean-up
theme: material
plugins:
 - admonition
tags:
  - CD
  - Harness
  - ECS
---

The ECS Task Definition Revisions Prune standard harness template is designed to automate the cleanup of old and unused Amazon Elastic Container Service (ECS) task definition revisions. By configuring the script to retain only a specified number of the latest, non-active revisions within a given task definition family and ECS cluster, you can optimize costs, improve management, and reduce clutter.

![ecs-taskDef-revisions-diagram](../../../images/ecs-taskDefinition-revisions-diagram.png)

!!! quote "Standard Harness **ECS Task Definition Revisions Prune** Template"

    Here are the harness template details.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Step] - Click here to view the ECS Task Definition Revisions Prune `Step` Template.
    - [x] [Stage] - Click here to view the ECS Task Definition Revisions Prune `Stage` Template.

      [Step]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stecstaskDefprune/template-studio/Step/?branch=main&versionLabel=v1.0.0
      [Stage]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtecstaskDefprune/template-studio/Stage/?branch=main&versionLabel=v1.0.0

## ECS Task Definition Revisions Prune Workflow

!!! note "Understanding the Harness Cleanup Stage Workflow"

    This automated cleanup process in Harness follows a deliberate three-step workflow for safety:

    1. **Dry Run Simulation:** The first execution of the cleanup script is a simulation (`DRY_RUN=true`). This crucial step allows you to see exactly which ECS task definition revisions are marked for deletion *without actually deleting them*. Review the logs of this step carefully.

    2. **Mandatory Approval:** Before any actual cleanup occurs, explicit approval from the designated user group is required within Harness. This ensures that the intended actions are reviewed and validated by authorized personnel.

    3. **Automated Cleanup:** Only after the necessary approvals are granted will the script execute a second time (`DRY_RUN=false`), performing the actual deregistration of the identified ECS task definition revisions.
    
    This multi-stage approach prioritizes transparency and control over your ECS environment.

* **Initialization and Logging**: The script begins by setting up a robust logging system with colored output for better visibility during execution. It defines a custom log level for successful operations.

* **Environment Variable Handling**: The script uses the `validate_env_var` function to read and validate the required environment variables, ensuring they are present and of the correct type. The script will exit with an error if any required variable is missing or invalid.

* **AWS Client Setup**: An ECS client is initialized using Boto3, connecting to the specified AWS Region. This client is used for all interactions with the ECS service.

* **Permissions Verification**: The `check_aws_permissions` function verifies that the AWS credentials have the necessary permissions to perform the required ECS actions. This includes listing task definitions, describing services, de-registering task definitions, and listing clusters.

??? warning "AWS IAM Role Permissions"

    Ensure that the IAM role or user running this script has the following AWS permissions:

        * `ecs:ListTaskDefinitions`
        * `ecs:DescribeServices`
        * `ecs:DeregisterTaskDefinition`
        * `ecs:ListClusters`

* **Retrieving Task Definition Revisions**: The `get_task_definition_arns` function fetches all ARNs for the specified task definition family, sorted in descending order by revision number. This ensures that the latest revisions are at the beginning of the list.

* **Identifying Active Task Definitions**: The `get_active_task_definitions` function retrieves a list of all active task definition ARNs that are currently in use by the ECS services running within the specified cluster. This is crucial to avoid deleting task definitions that are still live.

* **Determining Task Definitions for Deletion**: The script compares the total list of task definition revisions with the number of revisions to retain (`RETAIN_LAST_REVISIONS`) and the list of active task definitions. Any revision that is older than the retained count and is not currently active is marked for deletion.

* **Dry Run Mode**: If the `DRY_RUN` environment variable is set to `true`, the script will output a list of the task definitions that would be deleted without actually performing the deregistration. This allows for verification of the script's logic.

!!! success "Dry-Run"
    The sample out of a ecs task definition revisions clean-up executed in dry-run mode.
    ![ecs-taskDef-revisions-dry-run](../../../images/ecs-taskDef-revisions-dry-run.png)

* **De-registering Task Definitions**: If not in dry-run mode, the script iterates through the list of task definitions marked for deletion and calls the `deregister_task_definition` function for each one. This function uses the ECS client to deregister the specified task definition ARN. A retry mechanism is implemented to handle potential `ClientError` or `BotoCoreError` exceptions during the API calls.

!!! success "clean-up"
    The sample out of a ecs task definition revisions clean-up execution output.
    ![ecs-taskDef-revisions-clean-up](../../../images/ecs-taskDef-revisions-clean-up.png)

* **Logging and Completion**: Throughout the process, the script logs informative messages about its actions. Upon completion, it logs a success message indicating that the cleanup process has finished.

!!! tip "Benefits and Advantages"

    Using this script provides several key benefits:

    * **Cost Reduction:** By automatically removing old, unused task definition revisions, you can reduce the storage costs associated with keeping a large number of versions.
    * **Improved Manageability:** A smaller number of task definition revisions makes it easier to manage and understand your ECS deployments.
    * **Reduced Clutter:** Cleaning up old revisions simplifies the view in the AWS Management Console and when using the AWS CLI.
    * **Automation:** Automating this routine maintenance task saves time and reduces the risk of manual errors.
    * **Safety:** The dry-run mode allows you to verify the script's intended actions before making any permanent changes. The script also ensures that active task definitions are never deleted.
    * **Resilience:** The built-in retry mechanism improves the script's ability to handle temporary AWS API issues.

## Input Variables

To trigger the ECS Task Definition Revisions Prune template below input variable is required.

**Variable Name**    | **Value**                                                | **Description**
----------------------|----------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------
`AWS_REGION` | <+input> | This variable specifies the AWS Region where your ECS cluster is located (e.g., `us-east-1`).
`ECS_CLUSTER_NAME` | <+input> | This variable specifies the name of your ECS cluster.
`ECS_TASK_DEF_NAME` | <+input> | This variable specifies the family name of the ECS task definition you want to manage.
`RETAIN_LAST_REVISIONS` | <+input>| This variable specifies the number of latest task definition revisions to keep (e.g., `5`). This value must be at least `1`.
`DRY_RUN` | `true` | Set to `true` to simulate the cleanup process without actually deleting any task definitions. Defaults to `false`.

??? abstract "ECS Task Definition Revisions Prune Script Flow Diagram"

    === ":fontawesome-brands-python:{ .python } Script Workflow"
        ![ecs-taskDef-revisions-clean-up-flowchart](../../../images/ecs-taskDef-revisions-clean-up-flowchart.png)

    === ":fontawesome-brands-github:{ .github } Harness Pipeline Workflow"
        ![ecs-taskDef-revisions-clean-up-flowchart](../../../images/ecs-taskDef-revisions-clean-up-pipeline-flowchart.png)

## Changelog

### v1.0.0 [STABLE]

Owners : Arun Kumar Immadi [<arunkumar.immadi@united.com>]

* **Initial Release:** This is the first stable release of the ECS Task Definition Cleanup Script. It provides the core functionality to automate the cleanup of old and unused Amazon ECS task definition revisions within a specified cluster and family. Key features include:

   * Configuration via environment variables (`AWS_REGION`, `ECS_CLUSTER_NAME`, `ECS_TASK_DEF_NAME`, `RETAIN_LAST_REVISIONS`).
   * Optional dry-run mode (`DRY_RUN`).
   * AWS permission checks for necessary ECS actions.
   * Retrieval of all task definition ARNs for a given family.
   * Identification of active task definitions in the specified cluster.
   * Determination of older, unused task definitions exceeding the retention limit.
   * Deregistration of target task definitions with retry logic for API calls.
   * Comprehensive logging of script actions.

!!! info "Sample Pipeline"

    Please go through the sample harness pipeline for ecs task definition revisions prune and if you still need assistance, please submit a github issue.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Sample-Harness-Pipeline]- Click on the link to view the sample harness pipeline execution for ecs task definition revisions prune.
    - [x] [Create-Github-Issue] - Click on the link to submit a new github issue for change request validation feature request or bugfix.

    [Sample-Harness-Pipeline]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/OperationsTechnology/projects/CRU/pipelines/ecstaskDefprune/deployments/Q4_z3pjaS6qZwu9lC3ViTg/pipeline?stage=SXH5xstWRgyaPQMwkXehgw&step=wThJ1JeQRJyHm4TLFl15pg&childStage=&stageExecId=
    [Create-Github-Issue]:https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/issues 
