---
title: How to update existing AWS IAM role policies and permissions specific to each application CI custom requirements.
tags:
  - Harness
  - ECS Infra
  - AWS
---

## Purpose

How to add update existing AWS IAM role policies and permissions specific to each application CI custom requirements.

## Solution

!!! question "Assistance"

    Please go through the sample harness pipeines below and if you still need assistance, please submit a github issue.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Github-Issue] - Click on the link to submit a new github issue for ECS infra template support.
    - [x] [Sample-Harness-Pipelines]- Click on the link to view the sample harness pipeline to add or remove IAM policies and permissions from the standard IAM role specific to application CI.

    [Github-Issue]: https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/issues/new/choose

    [Sample-Harness-Pipelines]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Crew/projects/EBT/pipelines/EBTInfrapoliciesSetup/executions/c2UygRR7QM6YXHcDSBm5ng/pipeline?storeType=INLINE

To update existing IAM roles with custom policies and permissions specific to application teams requirements, please follow below steps.

* Submit a github issue for updating existing IAM role. Please follow the doc [here](../How-Tos/create_github_issue_harness_ci_templates.md) on how to create github issue.
* Create a custom branch on the [EHA.Plaform.Harness-Infra-Common](https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common) github repository from `feature/iam-role`.

> Note: Github custom branch name can start with `dev/` or `feature/`

![ecs infra branch](../images/ecs_infra_repo_branch.png)

* Under `ECS-Infra` folder, create a folder specific to your appci and copy the iam-role.yaml file.

> Note: Please find the below example appci folder like `cah` and `ebt`.

```shell
.
├── README.md
├── ecs-bg
│   └── alb.yaml
├── ecs-cd
│   ├── ScalableTarget.yaml
│   ├── ScalingPolicy.yaml
│   ├── ServiceDefinition.json
│   ├── TaskDefinition.yaml
│   └── export_vars.py
├── ecs-infra
│   ├── alb.yaml
│   ├── cah
│   │   └── iam-role.yaml
│   ├── ebt
│   │   └── iam-role.yaml
│   ├── ecs-cluster.yaml
│   └── iam-role.yaml
└── ssm-env-values
    ├── create-account-ssm-params.py
    ├── env-ssm-params.yml
    ├── fetch-alb-info.py
    ├── fetch-tg-info.py
    └── requirements.txt
```

* Update the iam role policies and permissions as per your applicaiton CI custom requirements and submit a PR.
* The github PR will be reviewed, approved and merged by the platform engineering team into the target branch.
* Once the github PR is merged, please follow the below steps to update the iam role using harness pipeline via ECS Infra template.
* Use harness ECS Infra Template [v1.0.2](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtcdecsinfratest/template-studio/Stage/?versionLabel=v1.0.2)
![ecs infra v2](../images/ecs_infra_template_v2.png)
* Save the changes and now click on `Run` to provide required input variables.

* Required variables to add update existing AWS IAM role policies and permissions specific to each application CI custom requirements.

**Variable Name**    | **Expected Value**                                                | **Description**
----------------------|----------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------
`CreateIAMStack` | `true` | This variable specifies whether to Provision New IAM cloudformation Stack or update existing IAM ecs execution and task roles.
`Env` | `dev` | This variable specifies the name of the environment.
`IamManifestFilePath` | ecs-infra/iam-role.yaml | This variable specifies the path of the iam role cloudformation manifest files. If you're trying to add custom policies and permissions to your iam role the update the value with your custom file path. [ecs-infra/<+<+project.tags.ApplicationCI>.toLowerCase()>/iam-role.yaml].

![ecs infra inputset](../images/ecs_infra_iam_inputset.png)

* After providing required values, now run the harness pipelines.

![ecs infra logs](../images/ecs_infra_iamroles_log.png)

* Now you should be able to successfully update the iam role policies and permissions as per the custom application CI requirements.
