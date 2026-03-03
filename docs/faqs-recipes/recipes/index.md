---
title: Recipes
tags:
  - Recipes
  - ECS
  - ECS CD
  - ECS Infra
  - Java
  - NodeJS
  - Angular
  - Dotnet
  - CI
  - CD
---

This includes reusable examples of various flavours like java, nodejs, java, ecs, docker, etc.

## CI

![](../recipes/images/java.svg){: style="height:122px;width:155px"}

* Template: [Harness CI Java Template-v1.0.1](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtcijava/template-studio/Stage/?versionLabel=v1.0.1) </br>
* Documentation: [Java CI](../../documentation/templates/stage/ci/stgt-ci-java/README.md) </br>
* Sample Project Code Repo: [Java Helloworld Project Code](https://github.com/United-Airlines-Org/EBT-Discounts-MS/tree/1.1.6) </br>
* Sample Project Pipeline: [Harness CI Java Sample Pipeline](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Crew/projects/EBT/pipelines/javatest/deployments/3FyfF_2UQVSuSpva9dQobw/pipeline?storeType=INLINE) </br>

![](../recipes/images/nodejs.svg){: style="height:122px;width:155px"}

* Template: [Harness CI NodeJS Template-v1.0.1](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtcinodejs/template-studio/Stage/?versionLabel=v1.0.1) </br>
* Documentation: [NodeJS CI](../../documentation/templates/stage/ci/stgt-ci-nodejs/README.md) </br>
* Sample Project Code Repo: [NodeJS Sample Project Code](https://github.com/United-Airlines-Org/United.Techops.u-docs-support-data/tree/ui-0.3.0) </br>
* Sample Project Pipeline: [Harness CI NodeJS Sample Pipeline](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/TechOps/projects/EFK/pipelines/EFK_CI_UI/executions/HJAxCJYnTdqUeETlM1EDQQ/pipeline?storeType=INLINE&step=3NASRGYlSref0dgeOiF1yg&stage=XbkKflo6QP2zrmbMDxl-dA&childStage=&stageExecId=) </br>

![](../recipes/images/angular.svg){: style="height:122px;width:155px"}

> Note: Angular CI build can be executed using Harness NodeJS CI Template v1.0.1

* Template: [Harness CI NodeJS Template-v1.0.1](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtcinodejs/template-studio/Stage/?versionLabel=v1.0.1) </br>
* Documentation: [NodeJS CI](../../documentation/templates/stage/ci/stgt-ci-nodejs/README.md) </br>
* Sample Project Code Repo: [Angular Sample Project Code](https://github.ual.com/Cargo/cud-compliance-ui/tree/Release_v2.00.01) </br>
* Sample Project Pipeline: [Harness Angular CI Sample Pipeline](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/N4C/projects/CUD/pipelines/CUDUICI/executions/fGWf_sB3SJmEUPA9alvi7w/pipeline?storeType=INLINE&step=UgAAQ57WRNykoeYdpvNFZw&stage=IxpNyLqeS2OCnsIw_gQjUg&childStage=&stageExecId=) </br>

![](../recipes/images/dotnet.svg){: style="height:122px;width:155px"}

* Template: [Harness CI Dotnet Template-v1.0.1](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtcidotnet/template-studio/Stage/?versionLabel=v1.0.1) </br>
* Documentation: [Dotnet CI](../../documentation/templates/stage/ci/stgt-ci-dotnet/README.md) </br>
* Sample Project Code Repo: [Dotnet Sample Project Code](https://github.com/United-Airlines-Org/PSS.EBQ.IndRaw-Broker/tree/1.8.6) </br>
* Sample Project Pipeline: [Harness CI Dotnet Sample Pipeline](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/EBQ/pipelines/indrawbrokerdockerbuild/executions/7mtVs_rETpKH5tjB1HO-0Q/pipeline?stage=7DVllE-CTzi2__VXC0vYPw&step=ht-3E_7JR_KuK_hiNqWMEA&childStage=&stageExecId=)

![](../recipes/images/ecs.svg){: style="height:122px;width:175px"}

## CD

* Template: [Harness ECS CD Template-v1.0.3](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtcdecs/template-studio/Stage/?versionLabel=v1.0.3) </br>
* Documentation: [ECS CD](../../documentation/templates/stage/cd/stgt-cd-ecs/README.md) </br>
* Sample Project Code Repo: [EHA.Plaform.Harness-Infra-Common](https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common) </br>
* Sample Project Pipeline: [Harness ECS CD Sample Pipeline](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/OperationsTechnology/projects/CRU/pipelines/ecscd/executions/g5ZFPThCRdaXHVl2RmWvSw/pipeline?storeType=INLINE) </br>

## Infra

* Template: [Harness ECS Infra Template-v1.0.0](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtcdecsinfratest/template-studio/Stage/?versionLabel=v1.0.0) </br>
* Documentation: [ECS Infra](../../documentation/templates/stage/cd/stgt-cd-ecs-infra/README.md) </br>
* Sample Project Code Repo: [EHA.Plaform.Harness-Infra-Common](https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common) </br>
* Sample Project Pipeline: [Harness ECS Infra Sample Pipeline](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/OperationsTechnology/projects/DSD/pipelines/dsdinfraqa/pipeline-studio/?storeType=INLINE) </br>
