---
title: How to contribute to the UAL Standard Community Templates
tags:
  - UAL Standard
  - Templates
  - Community
---

## Purpose

How to contribute to the UAL Standard Community Templates

## Solution

## Instruction to make template changes in harness on custom github branch

* Create a github [issue](https://github.com/United-Airlines-Org/Harness.Contributors.DRY-Templates-Depot/issues/new/choose) and select appropriate template as shown below.
![new github issue](../../CICD-Platform/images/github_issue.png)
* Select `Bug` or `Feature Request` or `Support` github issue type and provide required details.
* Navigate to the harness account level template by clicking [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates).
![account template](../../CICD-Platform/images/account_templates.png)
* Choose the template which needs to be changed/enhanced. [For example below snapshot shows the ecs-schedule-task template]
![select template](../../CICD-Platform/images/select_template.png)
* Make the necessary code changes and click on `save`.
![save template](../../CICD-Platform/images/save_template.png)
* Now click on `commit to new branch` and provide a branch name.
![commit new branch](../../CICD-Platform/images/commit_new_branch.png)
* Click on `start pull request to merge` option and select the branch name as main
![create new pr](../../CICD-Platform/images/create_new_pr.png)
* Click on save to create new git branch and pull request in `Harness.Contributors.DRY-Templates-Depot` github repository
![new branch push](../../CICD-Platform/images/new_branch_git_push.png)
* The new pull request will be created under `Harness.Contributors.DRY-Templates-Depot` github repository.
![new pr](../../CICD-Platform/images/new_pr.png)

## Instruction to test/validate the template changes against harness pipeline

* Create a new harness pipeline and select the template which you have recently updated as per the above steps.
![use template](../../CICD-Platform/images/use_template.png)
* By default the github branch on the selected template will show as `main`
![template default branch](../../CICD-Platform/images/template_default_branch.png)
* Click on the `YAML` switch to change the template branch name as shown in the below snapshot and then click on save.
![switch template branch](../../CICD-Platform/images/switch_template_branch.png)
* Recently updated template should now be linked to the custom branch for testing purpose.
![updated template branch](../../CICD-Platform/images/updated_template_branch.png)
* Now you should be able to test/validate the harness template changes on the custom branch.
* Provide the harness pipeline URL as a test cases in the github pull request to review and validate the template changes and eventually merge them into main.