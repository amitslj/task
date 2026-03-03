---
title: How to resolve sonarqube test coverage deviation in harness ci pipeline.
tags:
  - Harness
  - CI
  - Sonarqube
---

## Purpose

How to resolve sonarqube test coverage deviation in harness ci pipeline in comparison with locally executed build test coverage.

As shown in the below screenshot, when a springboot java application was executed using jacoco test framework locally the test code coverage was shown as 80% but when the same code was executed in harness ci pipeline the test coverage is published to sonarqube as 30%.

![Local Sonar Coverage](../images/local_sonar_coverage_error.png)

![Harness CI pipeline coverage](../images/harness_sonar_coverage_error.png)

## Solution

!!! question "Assistance"

    Please go through the sample harness pipeline below and if you still need assistance, please submit a github issue.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Github-Issue] - Click on the link to submit a new github issue for ECS infra template support.
    - [x] [Sample-Harness-CI-Pipeline]- Click on the link to view the sample harness CI pipeline for sonarqube coverage deviation issue.

    [Github-Issue]: https://github.com/United-Airlines-Org/community-hub/issues/new/choose

    [Sample-Harness-Delegate initscript.sh]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Crew/projects/EBT/pipelines/javatest/executions/zxdYN-kOReqcXpYPK0oyCA/pipeline?step=hX9znXQmTteC1KW5Htqe1Q&stage=zgUr9E0FR02PkpzPszmP7w&childStage=&stageExecId=

To resolve sonarqube test coverage deviation in harness ci pipeline in comparison with locally executed build test coverage., please follow below instructions steps.

* Go through the sonarqube project dashboard for detailed coverage report. Identify which files are being scanned for test coverage in comparison with local build.

![Sonarqube project dashboard files](../images/sonar_coverage_dashboard.png)

![Sonarqube project dashboard files coverage](../images/sonar_coverage_dashboard_files.png)

* As per the local build test coverage was executed against a single file, whereas in the harness CI pipeline the sonarqube test coverage was executed against multiple files which cause the test coverage deviation.
* To resolve the test coverage deviation, use `SonarExclusions` input variable to exclude files from sonar test coverage. Here is the `sample` input variable.

**Variable Name**    | **Value**                                                | **Description**
----------------------|----------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------
`SonarExclusions` | `/src/test/java/discounts/constants/DiscountsConstants.java, /src/test/java/discounts/resource/DiscountsResourceImplTest.java, /src/main/java/com/united/isa/discounts/resource/DiscountsResource.java, src/main/java/com/united/isa/discounts/*.java, /src/main/java/com/united/isa/discounts/constants/Constants.java, **/model/*.java` | This variable specifies a list of wildcard patterns that define which files to be exclude from the analysis.

![Sonarqube project exclude variable](../images/sonar_coverage_inputset.png)

![Sonarqube project exclude variable harness](../images/sonar_coverage_harness_pipeline.png)

* Once the files are excluded, the test coverage deviation should be resolved.

![Sonarqube Coverage Fixed](../images/sonar_coverage_dashboard_fixed.png)
