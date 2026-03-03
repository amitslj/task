---
title: Enable and Disable CI Scan Gate Checks
tags:
  - Gatechecks
  - Veracode
  - Sonar
  - Wiz
  - Scans
---

## Purpose

This document explains how teams can enable and disable the gate checks on different scans that will enforce good quality code is pushed to artifactory and in turn the production servers. 

## CI template version and reference to use

!!! question "Which CI template versions to use to enable gate checks"

    Please go through the CI onbaording document below and if you still need assistance, please post your issue in Harness Channel after reviewing the document..

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Harness-Channel] - Click on the link and provide details to request clarification or support on an issue.
    - [x] [CI-Template-Onboarding]- Click on the link to go over the CI template onboarding and refer/point to the version 2.0.1 of Java CI with gate checks enabled.

    [Harness-Channel]: https://teams.microsoft.com/l/channel/19%3A5nKpIuf4_NpjsS3wPu_5WxoMwfh4_saoM80AJAFvI4Q1%40thread.tacv2/General?groupId=ee6e90e7-cf82-4b7f-901d-c95af2f2eb0a&tenantId=1146cf6d-9b72-4828-bd04-9f1ccb305586

    [CI-Template-Onboarding]: https://platform.ual.com/documentation/templates/stage/ci/stgt-ci-java/


> By default the gate check flags are set to 'true' and fails the pipeline on any critical and high violations. To proceed without failing, the gate check flag needs to be set to 'false'.

* Use Harness Java CI [v2.0.1](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcijava/template-studio/Stage/?branch=main&versionLabel=v2.0.1) or later
![java CI template](../images/scan_with_gatechecks.png)

* Use Harness Dotnet CI [v2.0.1](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcijava/template-studio/Stage/?branch=main&versionLabel=v2.0.1) *WORK IN PROGRESS*

* Save the changes and click on `Run` to provide required input variables. Refer the [JavaCI](https://platform.ual.com/documentation/templates/stage/ci/stgt-ci-java/) documentation to know more about the CI template and its variables in detail.

## Variables to enable or disable the gate checks:

**Variable Name**    | **Expected Value**                                                | **Description**
----------------------|----------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------
`GateCheck_Wiz` | `true` `false` | This variable flag enforces gate check on any wiz critical or high violation if value is true and excludes the gate check if value is false.
`GateCheck_Veracode` | `true` `false` | This variable flag enforces gate check on any veracode critical or high violation if value is true and excludes the gate check if value is false.
`GateCheck_Sonar` | `true` `false` | This variable flag enforces gate check if the value is true on any sonar violation and if code coverage is not met to the configured value and excludes the gate check if value is false.

> Security will be soon enforcing the gate checks and its highly recommended to solve all critical and high violations before that.

To enable and disable the gate checks, please use the drop down selections below and proceed with running the pipeline

![gate check list](../images/gatecheckvariables.png)

## Execution logs of the Compliance step in CI

* After providing required values, the Harness successful execution without any critical or high violations would look like:

![veracode no violation](../images/no_veracode_violations.png)

* The Harness execution with Veracode flag set to 'false' with Veracode violations would look like 

![false flag with veracode violation](../images/disable_flag_on_violation.png)

* The Harness execution with Veracode flag set to 'true' with Veracode violations would look like 

![true flag with veracode violation](../images/enable_flag_on_violation.png)

* The Harness execution with Wiz flag set to 'false' will look like

*WIP*

* The Harness execution with Sonar flag set to 'true. will look like:

*WIP*

* The Harness execution with Sonar flag set to 'false' will look like:

*WIP*

> Teams can choose to enforce all the three scans or any one or two based on their choice or requirements.


## Veracode Compliance CD Gate Check

If teams are interested to enable additional Veracode compliance gate checks in their CD flow that can also run policy scans and image promotions they can refer the below:

* Template Link stgt-veracode-compliance-check[v0.0.3](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtveracodecompliancecheck/template-studio/Stage?versionLabel=v0.0.3&branch=main)

* Documenattion Link for [stgt-veracode-compliance-check](https://platform.ual.com/documentation/templates/stage/veracode-ci/stgt-veracode-compliance-check/)

![veracode cd compliance](../images/cd_veracode_compliance.png)



 