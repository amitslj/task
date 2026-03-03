---
title: How to run harness CI pipeline
tags:
  - Harness
---

## Purpose

How to run a CI pipeline in harness

## Solution

* Please go through the harness login doc [here](../Access-Issues/sso_login_harness.md)

* Click on `account resources` and navigate to `organizations`. </br>
![org search](../images/harness_org.png)

* Search for your `Orginizaiton` and select. </br>
![Org](../images/harness_org_select.png)

* Now click on view projects to view all the projects in the org. </br>
![view_projects](../images/harness_view_projects.png)

* Now click on `pipelines` to get started with creating harness pipelines. </br>
![pipelines](../images/harness_view_pipelines.png)

* Click on `Create a pipelines` button. </br>
![pipelines](../images/harness_create_pipeline.png)

* Provide the name of the pipeline and click on start. </br>
![new pipelines](../images/harness_create_new_pipeline.png)

* Click on `use template` option. </br>
![new pipelines](../images/harness_use_template.png)

* Select the CI template as per your requirement. Ex: Dotnet </br>
![dotnet](../images/harness_select_dotnet.png)

* Select the version of the template and click on `use template` option.
![dotnet template](../images/harness_dotnet_template.png)

* Click on `save` option. </br>
![save pipeline](../images/harness_save_pipeline.png)

* Click on `run` pipeline option. </br>
![run pipeline](../images/harness_run_pipeline.png)

* Provide the required details like `git tag` and `variables` and then click on `Run Pipeline`. </br>
![run full pipeline](../images/harness_run_full_pipeline.png)

* Now you can view the pipeline execution. </br>
![pipeline execution](../images/harness_pipeline_execution.png)