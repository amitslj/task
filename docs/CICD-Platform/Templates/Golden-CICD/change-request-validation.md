---
title: Change Request Validation
tags:
  - Change-Request-Validation
  - Golden-CICD
  - CD
---

The change request validation process ensures that a ServiceNow change request meets all necessary conditions before proceeding with a production deployment. It involves a series of checks to confirm the readiness and validity of the change request. These checks include:

1. **State Validation**: Ensures that the change request is in the "Implement" state, indicating it is ready for deployment.

2. **Approvals Validation**: Verifies that all required approvals associated with the change request are in the "approved" state. Missing or pending approvals result in a failure.

3. **Change Tasks Validation**: Confirms that all associated change tasks are in the "Closed Complete" state. If no tasks are found, a warning is logged, but it does not block deployment.

4. **Deployment Window Validation**: Checks whether the current time falls within the planned deployment window defined by the start_date and end_date of the change request. If the current time is outside this window, deployment is not allowed.

The validation process logs detailed information at each step, highlighting successes, warnings, and errors. It ensures that only fully validated change requests proceed to production, reducing the risk of deployment issues.

## Change Request Validation Process

!!! tip "Standard Harness **Change Request Validation** Template"

    Here are the change request validation template details.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Step] - Click here to view the change request validation `Step` Template.
    - [x] [Stage] - Click here to view the change request validation`Stage` Template.

      [Step]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stchangerequestvalidation/template-studio/Step/?branch=main&versionLabel=v1.0.0
      [Stage]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdchangeRequestValidation/template-studio/Stage/?versionLabel=v1.0.0

### Change Request Retrieval

- Fetches details of the specified change request from ServiceNow.
- Logs an error and exits if the change request is not found or an API error occurs.

!!! quote "Environment Variables"
    Ensure to provide the `ChangeRequestID` input variable with the service now change request ticket number to fetch all the required information to execute the change request validation checks.
    ![change_request_details](../../images/change-request-details.png)

### Condition Checks

The script performs the following checks in order:

#### 1. Change Request State Check

- **Condition:** The `state` of the change request must be "Implement".
- **Action:**
  - Logs success if the state is "Implement".
  - Logs an error and exits if the state is not "Implement".

!!! success "State Validation"
    The change request state must be "Implement" to proceed with deployment.
    ![change_request_state](../../images/change-request-state.png)
    ![change_request_implement](../../images/change-request-implement.png)

#### 2. Change Request Approvals Check

- **Condition:** All required approvals must be in the "approved" state.
- **Action:**
  - Logs details of each approver, their phase, state, name, and email.
  - Logs success if all approvals are "approved".
  - Logs an error and exits if any approval is not "approved".

!!! warning "Approved Check"
    The validation checks for change requests approvers approval. If no approval records are found, the script logs an error and exits. Approvals are mandatory for deployment.
    ![change_request_approvers](../../images/change-request-approvers.png)

#### 3. Change Tasks Status Check

- **Condition:** All change tasks must be in the "Closed Complete" state.
- **Action:**
  - Logs details of each change task (ticket number, description, state, assignment group).
  - Logs success if all tasks are "Closed Complete".
  - Logs an error and exits if any task is not "Closed Complete".

!!! info "Change Tasks Complete"
    If all the change task are in `Closed Complete` state, the validation check for change task will be successful.
    ![change_request_tasks](../../images/change-request-tasks.png)

#### 4. Planned Deployment Window Check

- **Condition:** The current time (in ServiceNow's time zone) must be within the planned deployment window defined by the `start_date` and `end_date` of the change request.
- **Action:**
  - Checks if both `start_date` and `end_date` are available. If not, an error is logged, and the script exits.
  - Parses the `start_date` and `end_date` into datetime objects, considering the ServiceNow time zone (America/Chicago).
  - Compares the current time with the start and end times of the deployment window:
    - **Within the window:** Logs a success message.
    - **Before the window:** Logs a warning message and exits.
    - **After the window:** Logs a warning message and exits.

> note: The script uses the ServiceNow time zone (America/Chicago) for deployment window validation.

!!! example "Within Planned Deployment Change Window"

    If the current time is within the planned deployment change window: <br />

    ![change_request_deployment](../../images/change-request-deployment-window.png)

### Final Validation

- If all checks pass, the script logs a success message indicating the change request is valid for deployment.
- If any check fails, the script logs an error and exits with a non-zero exit code.

!!! abstract "Validation Complete"
    A zero exit code indicates all checks passed successfully.

### Input Variables

To trigger the Change Request Validation below input variable is required.

**Variable Name**    | **Value**                                                | **Description**
----------------------|----------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------
`ChangeRequestID` | <+input> | This variable specifies the service now change request ticket number[`ex:CHG0317150`].

### Changelog

### v1.0.0 [STABLE]

Owners : Arun Kumar Immadi [<arunkumar.immadi@united.com>]

This version is actively used by Golden CICD Pipeline Templates.

- **Change Request Retrieval:** Fetches details for a specified change request from ServiceNow.
- **Data Processing:** Retrieves display values for linked fields.
- **Change Request State Validation:** Checks if the change request `state` is "Implement".
- **Change Request Approval Validation:** Verifies all approvals are "approved".
- **Change Task Status Validation:** Ensures all change tasks are "Closed Complete".
- **Planned Deployment Window Validation:** Confirms the current time is within the specified window.
- **Colorized Logging:** Provides colored output for different message types.
- **Environment Variable Configuration:** Uses environment variables for configuration.
- **Exit Code Handling:** Returns non-zero exit code on validation failure.

!!! danger "Sample Pipeline"

    Please go through the sample harness pipeline for change request validation and if you still need assistance, please submit a github issue.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Sample-Harness-Pipeline]- Click on the link to view the sample harness pipeline execution for change request ticket validation.
    - [x] [Create-Github-Issue] - Click on the link to submit a new github issue for change request validation feature request or bugfix.

    [Sample-Harness-Pipeline]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/OperationsTechnology/projects/CRU/pipelines/changerequesttemplatevalidation/deployments/iR6nHj-fRjG-9NkUaXfO1g/pipeline?storeType=INLINE
    [Create-Github-Issue]:https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/issues 
