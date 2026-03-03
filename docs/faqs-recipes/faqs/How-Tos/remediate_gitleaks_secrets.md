---
title: How to remediate secret vulnerabilities detected using GitLeaks
tags:
  - GitLeaks
---

## Purpose

How to remediate secret vulnerabilities detected using GitLeaks in harness CI pipeline.

## Solution

GitLeaks is a SAST tool for detecting and preventing hardcoded secrets like passwords, api keys, and tokens in git repos. Gitleaks is an easy-to-use, all-in-one solution for detecting secrets, past or present, in your code.

Please go through the below instruction steps to remediate secret vulnerabilities detected using GitLeaks in harness CI pipeline.

!!! question "Assistance"

    Please go through the sample GitLeaks pipeline workflow for a dotnet app below and if you still need assistance, please submit a github issue.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Github-Issue] - Click on the link to submit a new github issue for GitLeaks issue.
    - [x] [Sample-Github-Repository]: Click on the link to view the sample dotnet github repository code.
    - [x] [Sample-Harness-Pipeline]: Click on the link to view the sample harness project pipeline workflow for dotnet.

    [Github-Issue]: https://github.com/United-Airlines-Org/community-hub/issues/new/choose
    [Sample-Github-Repository]: https://github.com/United-Airlines-Org/harness-helloworld-dotnet/commits/v1.0.6
    [Sample-Harness-Pipeline]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/OperationsTechnology/projects/DXO/pipelines/gitleaksdotnettest/executions/wFxC17RAQUSBs0bA4tKk5A/pipeline?stage=Ny8x6E8mSVieifjq4th0iA&step=9jGg2duuRAarjrecqE8fTQ&childStage=&stageExecId=

* Once you have the GitLeaks vulnerabilities detected in the harness pipeline using standard CI template version[`v1.0.2`].

![gitleaks_log_error](../images/gitleaks_log_error.png)

![harness_security_test_error](../images/harness_security_test_error.png)

* Go through the gitleaks secrets detected log and clean-up the secrets as per the file and line number highlighted in the github code repository.

![gitleaks_detected](../images/gitleaks_detected.png)

* Once the gitleaks secret vulnerabilities have been cleaned-up. Now follow the below steps to create a orphan branch.

```shell
git checkout --orphan dev/gitleaks-fix-secrets
```

>Note: The first commit made on this new branch will have no parents and it will be the root of a new history totally disconnected from all the other branches and commits.

* Now git add and commit the changes you have made and push them to github new branch.

```shell
git add .
git commit -m "gitleaks fix secrets"
git push origin dev/gitleaks-fix-secrets
```

>Note: `dev/gitleaks-fix-secrets` is a sample github branch, you can use any custom branch naming convention.

* Validate the git push commit code changes in github repository.

![github_push_commit](../images/github_push_commit.png)

* Create a new git tag from the new github branch as shown below.

```shell
git tag -a <GIT_TAG_VERSION> -m "gitleaks clean-up secrets fixed"
git push origin <GIT_TAG_VERSION>
```

![github_tag](../images/github_tag.png)

* Now trigger the CI pipeline with the github tag, the gitleaks secret vulnerabilities should now be resolved.

![gitleaks_log_success](../images/gitleaks_log_success.png)

![harness_security_test_success](../images/harness_security_test_success.png)

!!! tip ".gitleaksignore"

    You can ignore false positive secret vulnerabilities findings by creating a `.gitleaksignore` file at the root of your repo. In release v8.10.0 Gitleaks added a Fingerprint value to the Gitleaks report. Each leak, or finding, has a Fingerprint that uniquely identifies a secret. Add this fingerprint to the `.gitleaksignore` file to ignore that specific secret. Note: this feature is experimental and is subject to change in the future.

    Please find the sample `.gitleaksignore` below to ignore detected false positives in the harness gitleaks step log.

    > Harness gitleaks step log

    ![harness_gitleaks_ignore](../images/harness_gitleaks_ignore.png)

    > .gitleaksignore

    ```shell
    4f988041021a955a8b84b0c8d202425b56141457:United.AgentReprice.Service/appsettings.json:generic-api-key:318
    4f988041021a955a8b84b0c8d202425b56141457:United.AgentReprice.Service/appsettings.json:generic-api-key:330
    ```
