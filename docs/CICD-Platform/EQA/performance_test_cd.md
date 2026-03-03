---
title: EQA Performance Test Suite Trigger and Validation
tags:
  - CD
  - EQA
  - Performance Test
---

# EQA Performance Test Suite Trigger and Validation

## Overview

This documentation outlines the process for triggering and validating the EQA Performance Test Suite in QA or non-production (non-prod) environments. The test suite ensures the deployed applications meet performance benchmarks before progressing to higher environments.

The EQA process is divided into two templates:

1. **Trigger Template**: Automates the triggering of the EQA test suite using a webhook and an automation script.
2. **Validation Template**: Validates the performance test suite results and determines success or failure based on predefined conditions. Successful validation is required to enable deployments to higher environments.

![eqa_cd_workflow](../images/eqa_cd_workflow.png)

### EQA Performance Test Suite Trigger Template

The EQA Performance Test Suites Trigger automates the execution of performance tests by triggering a Harness pipeline. It ensures seamless integration, monitoring, and validation of test execution for enterprise-quality assurance (EQA). This section outlines the high-level steps involved in triggering and verifying performance test pipelines.

!!! tip "EQA Performance Test Suite Trigger Template"

    Here is the documentation for EQA Performance Test Suite Trigger Template.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Step] - Click here to view the EQA Performance Test Suite Trigger `Step` Template.
    - [x] [Stage] - Click here to view the EQA Performance Test Suite Trigger `Stage` Template.

      [Step]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/steqatriggerperformancetestsuite/template-studio/Step/?branch=main&versionLabel=v1.0.0
      [Stage]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgteqatriggerperformancetestsuite/template-studio/Stage/?branch=main&versionLabel=v1.0.0

1. **Initiate Test Trigger** <br />
   • A Harness project webhook is used to trigger the performance test pipeline. <br />
   • The webhook contains query parameters such as: <br />
         • `accountIdentifier` <br />
         • `orgIdentifier` <br />
         • `projectIdentifier` <br />
         • `pipelineIdentifier` <br />
         • `triggerIdentifier` <br />
2. **Parse Webhook Parameters** <br />
   • Extract and validate parameters from the webhook. <br />
   • Prepare the environment for the pipeline trigger. <br />
3. **Trigger Pipeline** <br />
   • Send a POST request to the Harness API to initiate the pipeline. <br />
   • Use the main branch as the target branch for the performance test execution. <br />
4. **Validate Webhook Response** <br />
   • Check the API response for: <br />
   • status: Ensures the trigger was successful. <br />
   • apiUrl: Captures the API endpoint for pipeline details. <br />
   • uiUrl: Captures the pipeline monitoring URL. <br />
5. **Fetch Execution Details** <br />
   • Retrieve pipeline execution details using the Trigger Execution ID. <br />
   • Validate key identifiers: <br />
      • `Execution ID` <br />
      • `Event ID` <br />
      • `Run Sequence ID` <br />
6. **Monitor Pipeline Execution** <br />
   • Confirm the pipeline status as SUCCESS. <br />
   • Log any errors or warnings encountered during execution. <br />
7. **Export Details** <br />
   • Export critical execution data as environment variables: <br />
       • `HarnessApiUrl` <br />
       • `HarnessPipelineUrl` <br />
       • `HarnessTriggerPipelineExecutionID` <br />
       • `HarnessTriggerPipelineEventID` <br />
8. **Logs and Status** <br />
   • All actions, responses, and statuses are logged in real-time for debugging and traceability. <br />
   • Final pipeline status is logged as either SUCCESS or FAILED. <br />
9. **Error Handling** <br />
   If any step in the workflow fails, the script: <br />
      • Logs detailed error messages. <br />
      • Terminates execution with an appropriate status code. <br />

#### Features

   • Automated Triggering: Initiates performance tests with a single webhook call. <br />
   • Robust Validation: Ensures the pipeline trigger and execution status are accurate. <br />
   • Comprehensive Logging: Logs all API responses and key execution details for traceability. <br />
   • Environment Variable Export: Enables downstream processes to access execution details. <br />

#### Sample Output Results

![eqa_performance_test_suite_trigger_result](../images/eqa_performance_test_suite_trigger_result.png)

### EQA Performance Test Suite Validation Template

This document outlines the EQA Performance Test Suite Validation template, which is designed to validate the performance test suite results triggered in a Harness pipeline. It ensures the test suite is executed properly, evaluates its status, and provides actionable outputs to assist in debugging and resolution.

!!! tip "EQA Performance Test Suite Validation Template"

    Here is the documentation for EQA Performance Test Suite Validation Template.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Step] - Click here to view the EQA Performance Test Suite Validation `Step` Template.
    - [x] [Stage] - Click here to view the EQA Performance Test Suite Validation`Stage` Template.

      [Step]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/steqavalidationperformancetestsuite/template-studio/Step/?versionLabel=v1.0.0
      [Stage]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgteqavalidationperformancetestsuite/template-studio/Stage/?branch=main&versionLabel=v1.0.0

1. **Fetch Environment Variables** <br />
   • Validates the presence of required environment variables. <br />
   • Terminates execution if variables are missing. <br />
2. **Pipeline Execution Status Check** <br />
   • Retrieves the status of the Harness pipeline: <br />
      • `Running`: Outputs a message to wait for completion. <br />
      • `Success`: Proceeds to fetch logs and analyze test results. <br />
      • `Failed`: Provides the pipeline URL for further debugging. <br />
3. **Log Retrieval and Processing** <br />
   • Calls the Harness Log Service API to fetch execution logs. <br />
   • Decodes and parses logs for performance test statuses. <br />
4. **Result Validation** <br />
   • Identifies whether tests passed, failed, or need additional review: <br />
      • `PASS`: Test suite executed successfully. <br />
      • `FAIL`: Issues detected; provides the pipeline link for details. <br />
      • `Decision Pending`: Requires manual intervention. <br />
5. **Output Results** <br />
    • Displays a summary of the test suite results in color-coded messages. <br />
    • Logs actionable details for further resolution. <br />

#### Features

1. **Logging with Colorized Output** <br />
   • Provides enhanced readability for logs using color-coded messages: <br />
      • `Green`: Success <br />
      • `Yellow`: Warnings <br />
      • `Red`: Errors <br />
2. **API Integration** <br />
   • Fetches pipeline logs and execution status using Harness APIs. <br />
3. **Validation Logic** <br />
   • Detects if the performance test suite is triggered or skipped based on webhook frequency limits. <br />
   • Parses test suite logs to identify the overall test status (PASS, FAIL, or Decision Pending). <br />
4. **Error Handling** <br />
   • Provides detailed error messages and actionable URLs for debugging failed executions. <br />
5. **Automated Workflow** <br />
   • Processes logs and determines the appropriate next steps based on test results. <br />

#### Sample Output Results

![eqa_performance_test_suite_validation_result](../images/eqa_performance_test_suite_validation_result.png)

## Usage

1. Create a new harness pipeline in your harness project.
![eqa_create_new_pipeline](../images/eqa_create_new_pipeline.png)
2. Provide the name of the harness pipeline.
![eqa_pipeline_name](../images/eqa_pipeline_name.png)
3. Click on `Start` to add required stages for EQA performance test suites trigger and validation execution.
![eqa_new_pipeline_start](../images/eqa_new_pipeline_start.png)
4. Click on create `stage` and then click on `use template` field to search for eqa trigger template.
![eqa_new_pipeline_start](../images/eqa_use_template_trigger.png)
5. Now select the EQA Trigger Template by searching with `eqa` keyword and select EQA Trigger template [`stgt-eqa-trigger-performance-test-suite`] and click on `Use Template`
![eqa_trigger_template_select](../images/eqa_trigger_template_select.png)
6. Click on `Setup Stage` to setup `eqaTrigger` stage.
![eqa_trigger_stage](../images/eqa_trigger_stage.png)
7. EQA Performance Test Suite Trigger Template Stage Setup.
![eqa_trigger_stage_template](../images/eqa_trigger_stage_template.png)
8. Now select `Approval` stage.
![eqa_trigger_stage_template](../images/eqa_approval_stage_select.png)
9. Now setup the `Approval` stage in the EQA pipeline.
![eqa_approval_stage_setup](../images/eqa_approval_stage_setup.png)
10. Select User Group for `Approval` by searching with `AppCI` keyword.
![eqa_select_approval_group](../images/eqa_select_approval_group.png)
11. Apply the selected Approval group.
![eqa_approval_group_apply](../images/eqa_approval_group_apply.png)
12. Click on create `stage` and then click on `use template` field to search for eqa validate template[`stgt-eqa-validation-performance-test-suite`].
![eqa_validate_template_select](../images/eqa_validate_template_select.png)
13. Click on `Setup Stage` to setup `eqaValidate` stage.
![eqa_validate_stage](../images/eqa_validate_stage_setup.png)
14. Now `Save` the EQA Performance Test Suite Trigger and Validate Pipeline.
![eqa_pipeline_save](../images/eqa_pipeline_save.png)
15. The input variables required by the EQA Validate stage will be automatically fetched from the EQA Trigger stage. The pipeline variable expression needs to be added for the environment variables.

![eqa_validate_stage_update_env_vars](../images/eqa_validate_stage_update_env_vars.png)

??? example "Expand to view Environment Variables Pipeline Expression"

    === ":fontawesome-brands-github:{ .github } Environment Variables"

        ```yaml
            - name: HarnessAccountIdentifier
              type: String
              value: <+pipeline.stages.eqaTrigger.spec.execution.steps.TriggerEQAPerformanceTestSuite.output.outputVariables.HarnessAccountIdentifier>
            - name: HarnessOrgIdentifier
              type: String
              value: <+pipeline.stages.eqaTrigger.spec.execution.steps.TriggerEQAPerformanceTestSuite.output.outputVariables.HarnessOrgIdentifier>
            - name: HarnessProjectIdentifier
              type: String
              value: <+pipeline.stages.eqaTrigger.spec.execution.steps.TriggerEQAPerformanceTestSuite.output.outputVariables.HarnessProjectIdentifier>
            - name: HarnessPipelineIdentifier
              type: String
              value: <+pipeline.stages.eqaTrigger.spec.execution.steps.TriggerEQAPerformanceTestSuite.output.outputVariables.HarnessPipelineIdentifier>
            - name: HarnessTriggerPipelineExecutionID
              type: String
              value: <+pipeline.stages.eqaTrigger.spec.execution.steps.TriggerEQAPerformanceTestSuite.output.outputVariables.HarnessTriggerPipelineExecutionID>
            - name: HarnessTriggerPipelineEventID
              type: String
              value: <+pipeline.stages.eqaTrigger.spec.execution.steps.TriggerEQAPerformanceTestSuite.output.outputVariables.HarnessTriggerPipelineEventID>
            - name: HarnessTriggerPipelineRunSequenceID
              type: String
              value: <+pipeline.stages.eqaTrigger.spec.execution.steps.TriggerEQAPerformanceTestSuite.output.outputVariables.HarnessTriggerPipelineRunSequenceID>
        ```

![eqa_validate_stage_env_vars_updated](../images/eqa_validate_stage_env_vars_updated.png)
16. Now click on `Run` pipeline to execute the EQA Performance Test Suite Trigger and Validate by passing the `Webhook` as input variable.
![eqa_validate_stage_env_vars_updated](../images/eqa_pipeline_run.png)

!!! info "Sample Test Case Execution"

    Please find the Harness Standard EQA Performance Test Suites Trigger and Validation Account Level Templates Sample Pipeline Execution and pipeline yaml file.

    [emoji search]: ../reference/icons-emojis.md#search

    ??? example "Expand to view sample pipeline yaml file"

        === ":fontawesome-brands-github:{ .github } Harness Pipeline Yaml"

            ``` yaml
              pipeline:
              name: EQA Performance Test Suite - Trigger and Validation
              identifier: ValidationEQA
              projectIdentifier: CRU
              orgIdentifier: OperationsTechnology
              tags: {}
              stages:
                - stage:
                    name: eqaTrigger
                    identifier: eqaTrigger
                    tags: {}
                    template:
                      templateRef: account.stgteqatriggerperformancetestsuite
                      versionLabel: v1.0.0
                      gitBranch: main
                      templateInputs:
                        type: Custom
                        spec:
                          execution:
                            steps:
                              - step:
                                  identifier: TriggerEQAPerformanceTestSuite
                                  template:
                                    templateInputs:
                                      type: ShellScript
                                      spec:
                                        environmentVariables:
                                          - name: HarnessPipelineWebhook
                                            type: String
                                            value: <+input>
                - stage:
                    name: approval
                    identifier: approval
                    description: ""
                    type: Approval
                    spec:
                      execution:
                        steps:
                          - step:
                              name: Approval
                              identifier: Approval
                              type: HarnessApproval
                              timeout: 1d
                              spec:
                                approvalMessage: |-
                                  Please review the following information
                                  and approve the pipeline progression
                                includePipelineExecutionHistory: true
                                approvers:
                                  minimumCount: 1
                                  disallowPipelineExecutor: false
                                  userGroups:
                                    - org._organization_all_users
                                isAutoRejectEnabled: false
                                approverInputs: []
                    tags: {}
                - stage:
                    name: eqaValidate
                    identifier: eqaValidate
                    tags: {}
                    template:
                      templateRef: account.stgteqavalidationperformancetestsuite
                      versionLabel: v1.0.0
                      gitBranch: main
                      templateInputs:
                        type: Custom
                        spec:
                          execution:
                            steps:
                              - step:
                                  identifier: Validation_EQA_Performance_Tests
                                  template:
                                    templateInputs:
                                      type: ShellScript
                                      spec:
                                        environmentVariables:
                                          - name: HarnessAccountIdentifier
                                            type: String
                                            value: <+pipeline.stages.eqaTrigger.spec.execution.steps.TriggerEQAPerformanceTestSuite.output.outputVariables.HarnessAccountIdentifier>
                                          - name: HarnessOrgIdentifier
                                            type: String
                                            value: <+pipeline.stages.eqaTrigger.spec.execution.steps.TriggerEQAPerformanceTestSuite.output.outputVariables.HarnessOrgIdentifier>
                                          - name: HarnessProjectIdentifier
                                            type: String
                                            value: <+pipeline.stages.eqaTrigger.spec.execution.steps.TriggerEQAPerformanceTestSuite.output.outputVariables.HarnessProjectIdentifier>
                                          - name: HarnessPipelineIdentifier
                                            type: String
                                            value: <+pipeline.stages.eqaTrigger.spec.execution.steps.TriggerEQAPerformanceTestSuite.output.outputVariables.HarnessPipelineIdentifier>
                                          - name: HarnessTriggerPipelineExecutionID
                                            type: String
                                            value: <+pipeline.stages.eqaTrigger.spec.execution.steps.TriggerEQAPerformanceTestSuite.output.outputVariables.HarnessTriggerPipelineExecutionID>
                                          - name: HarnessTriggerPipelineEventID
                                            type: String
                                            value: <+pipeline.stages.eqaTrigger.spec.execution.steps.TriggerEQAPerformanceTestSuite.output.outputVariables.HarnessTriggerPipelineEventID>
                                          - name: HarnessTriggerPipelineRunSequenceID
                                            type: String
                                            value: <+pipeline.stages.eqaTrigger.spec.execution.steps.TriggerEQAPerformanceTestSuite.output.outputVariables.HarnessTriggerPipelineRunSequenceID>
            ```

    - [x] [Sample Pipeline Execution] - Click here to view the sample harness pipeline execution using EQA Performance Test Suites Trigger and Validation templates. 

      [Sample Pipeline Execution]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/OperationsTechnology/projects/CRU/pipelines/ValidationEQA/deployments/yIEVzRn1R0KP_f2JcUCOOg/pipeline?storeType=INLINE
