---
title: AWS CloudFormation Stack Deletion Utility
theme: material
plugins:
 - admonition
icon: material/information
tags:
 - CD
 - Harness
 - CloudFormation
 - AWS Automation
---

This Python-based automation utility is designed to safely delete CloudFormation stacks in AWS, especially useful in CI/CD workflows (e.g., Harness pipelines). It supports dry-run mode, resource safety checks, and detailed logging, helping teams avoid accidental deletion of critical resources.

![cfn-delete-tool-cover](../../../images/aws-cfn-stack-delete-workflow.png)

!!! quote "Standard Harness **AWS Cloudformation Stack Delete** Template"

    Here are the harness template details.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Step] - Click here to view the AWS Cloudformation Stack Delete `Step` Template.
    - [x] [Stage] - Click here to view the AWS Cloudformation Stack Delete `Stage` Template.

      [Step]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/settings/templates/stawscfnstackdelete/template-studio/Step/?branch=main&versionLabel=v1.0.0
      [Stage]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/settings/templates/stgtawscfnstackdelete/template-studio/Stage/?branch=main&versionLabel=v1.0.0

## Key Features
<div class="result" markdown>

!!! question "AWS Cloudformation Stack Deletion Utility Tool"

    - [x] Dry-run support to preview what would be deleted.
    - [x] Color-coded logging for better visibility of events and statuses.
    - [x] Risky resource type detection (e.g., EC2, RDS, IAM roles).
    - [x] Stack status validation before deletion.
    - [x] Event-based diagnostics for failed deletions.
    - [x] Environment-based configuration for seamless pipeline integration.

</div>

  [custom icons]: https://github.com/squidfunk/mkdocs-material/tree/master/material/templates/.icons
  [additional style sheet]: ../customization.md#additional-css

## Tool Capabilities

The utility is built for robust and safe deletion of AWS CloudFormation stacks within CD workflows. Below are the core capabilities explained in detail:

### 1. **Deletes One or Multiple CloudFormation Stacks**

The tool supports deleting multiple stacks in one run.

- Accepts comma-separated stack names via the `STACK_NAME` environment variable.

- Deletes stacks sequentially in the specified AWS region.

!!! example "Example"

    `STACK_NAME=dev-vpc-stack,prod-vpc-stack`

### 2. **Region-Specific Deletion**

Deletion is tightly scoped to a single AWS region to avoid cross-region risks.

- Controlled via the `REGION` environment variable.

- Prevents accidental multi-region deletions.

!!! warning "One Region Only"

    This tool only supports **one AWS region per invocation** for safety reasons.

### 3. **Dry-Run Support**

The tool supports a non-destructive simulation mode.

- Controlled via `DRY_RUN=true`.

- Lists all resources that would be deleted **without executing the delete operation**.

!!! tip "Safe Preview"

    Dry-run is essential in CD workflows to validate deletion logic **before production execution**.

### 4. **Colorized Logging with Custom Log Levels**

Logs are color-coded for better clarity and faster debugging.

- Custom log levels: `INFO`, `WARNING`, `ERROR`, `SUCCESS`, and `DEBUG`.

- Improves readability and visibility during pipeline execution.

!!! success "Developer-Friendly Output"

    Output is tailored for both console and CI logs, making it easier to trace actions and failures.

    ![aws-clouformation-stack-deletion-success](../../../images/aws-clouformation-stack-deletion-success.png)

### 5. **Resource Inspection Before Deletion**

Before deletion, the tool:

- Lists all stack resources.

- Flags:

  - Deletion-protected resources

  - Misconfigured or stuck resources

!!! note "Critical Checkpoint"

    Resource listing occurs before any deletion, helping avoid accidental removal of protected assets.

### 6. **Event Polling and Deletion Monitoring**

During deletion, the script:

- Polls stack events every 15 seconds

- Logs resource-by-resource deletion status in real time

??? info "Polling Visualization"

    === ":material-eye:{.green} Real-time Feedback"

        Logs show exactly which resources are being deleted and if any failures arise.

### 7. **Diagnostic Detection of Stuck Deletions**

Detects stack deletions taking longer than **5 minutes** and provides root cause diagnostics.

- Stack has termination protection

- Resource stuck in `DELETE_FAILED`

- AWS API rate limiting or throttling

!!! warning "Potential Risks Detected"

    The tool detects delays in stack deletion and helps diagnose the root cause with `describe_stack_events`.

    ![aws-clouformation-stack-deletion-failure](../../../images/aws-clouformation-stack-deletion-failure.png)

### 8. **Force Delete Strategy**

If deletion hangs:

- Tries disabling termination protection.

- Retries deletion using fallback logic.

<div class="result" markdown`

!!! warning "🚨 `FORCE_DELETE=true` — Force cleanup mode"

    - [x] 🪣 Empties and deletes non-empty S3 buckets
    - [x] 🐳 Removes ECS clusters, services, and running tasks
    - [x] 🌐 Deletes ALBs, listeners, listener rules, and target groups
    - [x] 📡 Clears Route53 records
    - [x] 🔐 Deletes security groups, IAM roles, and policies
    - [x] 📘 Cleans up DocumentDB subnet and parameter groups

    This mode is designed for automation scenarios where environment cleanup must succeed without manual intervention.  
    
    Ideal for repeatable pipeline workflows, especially in sandbox or dev accounts.

</div>

  [custom icons]: https://github.com/squidfunk/mkdocs-material/tree/master/material/templates/.icons
  [additional style sheet]: ../customization.md#additional-css

### 9. **Error Handling and Retry Logic**

Built-in resilience against transient AWS issues:

- Retries common errors (e.g., `ThrottlingException`, `RequestLimitExceeded`)

- Logs each retry attempt clearly

!!! tip "Smart Retry"

    Error handling uses exponential backoff and retries for non-critical API errors.

### 10. **Environment Variable Validation**

Performs validation at runtime to ensure reliable behavior.

- Required environment variables:

  - `STACK_NAME`

  - `REGION`

- Optional: `DRY_RUN`

!!! failure "Validation Failure"

    If any required variable is missing or invalid, the script terminates with a clear error message.

### 11. **CD Compatibility**

Fully compatible with Harness CD pipelines to use the stage template to delete cloudformation stacks automatically.

- Clean exit codes enable health checks.

- Structured logs allow pipeline visualization and alerting.

!!! abstract "Plug-and-Play in Pipelines"

    The stage template is CD ready and can be reused across multiple projects and environments.

## Input Variables

**Variable Name**        | **Value**             | **Description**
-------------------------|-----------------------|--------------------------------------------
`CloudformationStackName`| `<+input>`            | Comma-separated AWS CloudFormation stack names[ex: Harness-nosql-dxo-jntestdocdb-dev-sg,Harness-nosql-dxo-jntestdocdb-dev-iam,Harness-nosql-dxo-documentdb-dev-alb].
`REGION`                 | `<+input>`            | AWS region where stacks are located. [ex: us-east-1 or us-east-2]
`HarnessDelegateRoleArn` | `<+input>`            | Harness CD Delegate Role Arn. [ex: `arn:aws:iam::<AWS_ACCOUNT_ID>:role/HarnessCDDelegateRole`]

??? abstract "AWS Cloudformation Stack Delete Script Flow Diagram"

    === ":fontawesome-brands-python:{ .python } Script Workflow"
        ![aws-clouformation-stack-delete-script-flowchart](../../../images/aws-clouformation-stack-delete-script-flowchart.png)

## Changelog

### v1.0.0 [STABLE]

Owner: Arun Kumar Immadi [<arunkumar.immadi@united.com>]

- [x] Support for `FORCE_DELETE=true` to enable forced cleanup of AWS resources blocking stack deletion
- [x] Standalone `force_delete_resources()` logic handling known failure scenarios
- [x]  `check_usage_of_physical_resource()` function to detect:
  
    :material-check: Resource usage by other services <br>
    :material-check: Dependency relationships <br>
    :material-check: Protection settings such as deletion protection <br>

- [x] Safe deletion logic for:
  
    :material-check: ECS clusters, services, and tasks <br>
    :material-check: Load balancers, listeners, listener rules, and target groups <br>
    :material-check: Route53 record sets <br>
    :material-check: Lambda functions and event source mappings <br>
    :material-check: IAM roles and attached policies <br>
    :material-check: Security groups and ingress/egress rules <br>
    :material-check: DocumentDB subnet and parameter groups <br>
    :material-check: Non-empty S3 buckets (emptied prior to deletion) <br>

- [x] More robust retry logic on throttling and transient errors
- [x] Clearer logging for force-delete operations and dependency checks
- [x] Explicit exit with `sys.exit(1)` on any failure during stack deletion
- [x] Automation in CD pipelines
- [x] Teardown of test or non-production environments
- [x] Cleanup of stubborn resources that fail stack deletion via standard methods

!!! info "Sample Pipeline"

    Explore a live Harness pipeline sample that uses this tool. Submit issues or feature requests via GitHub.
    
    - [x] [Sample-Harness-Pipeline] — Click here to view the pipeline execution.
    - [x] [Create-Github-Issue] — Raise issues for bugs or enhancements.

     [Sample-Harness-Pipeline]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/OperationsTechnology/projects/DXO/pipelines/awscfndeletestack/deployments/g9ISj8d5QTOmm7ifa_wuOA/pipeline?storeType=INLINE
     [Create-Github-Issue]: https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/issues
