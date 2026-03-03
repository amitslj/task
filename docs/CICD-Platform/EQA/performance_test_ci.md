---
title: EQA Performance Test CI
tags:
  - CI
  - EQA
  - Performance Test
---

# EQA Performance Test CI

## Purpose

This documentation provides an overview of Performance Test - Harness CI template for performing automated performance tests. By using this template, you can seamlessly integrate Performance Center jobs into your CI pipeline to identify performance bottlenecks early in the development lifecycle.

The below command triggers performance tests using Performance Center within the Harness deployment pipeline and send the Performance test report to stake holders with SLA status (Pass or Fail) post execution. The test report provides detailed information about the test like test status, response times, execution summary, Datadog links to application dashboard and container page. Review the results and take necessary actions to improve the performance.

![Performance_test_harness_pipeline](../images/performance_test_harness_pipeline.png)

!!! question "Assistance"

    Please go through the sample harness pipelines below and if you still need assistance, please submit a github issue.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [EQA_Team] - Reach out to EQA team via email[`ashish.a.panchal@united.com`] for assistance.
    - [x] [Sample-Harness-Pipelines]- Click on the link to view the sample harness pipeline for EQA performance test CI.

    [Sample-Harness-Pipelines]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/PlatformEngineeringADJ/projects/BTN/pipelines/BTNStoredFareServicesQA/pipeline-studio/?storeType=REMOTE&connectorRef=org.PerformanceGithub&repoName=svc-eqrmperf%2FCIPT&branch=master&stageId=Run&sectionId=EXECUTION

### Variables

**Variable Name**    | **Value**                                                | **Description**
----------------------|----------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------
`URL` | http://vcld16gqadjap36.global.ual.com/LoadTest/rest/authentication-point/authenticate | Performance Center (PC) URL.
`UserName` | v-docker/buildimages/net6-sonar:6.0.5 | PC Base64 encoded username:password.
`DomainName` | LOYALTY | PC Domain name.
`ProjectName` | LoyaltyServices | PC Project name.
`TestID` | 8023 | Load test scenario TestID. Each scenario in PC will have a testID which will differentiate it from other scenario.
`TestInstanceID` | 1261 | Load test scenario TestInstanceID.
`ApplicationName` | UCB Profile Caching | Application name for which performance test is executed.
`EmailID` | `kushal.munigela@united.com,rajesh.anampally@united.com` | To email IDs. Report will be shared to these emails post execution.
`TriggeredType` | <+pipeline.triggerType>  | This is to differentiate manual trigger or scheduled trigger. It will be displayed in the report.
`TriggeredBy` | <+pipeline.triggeredBy.name> | This will display name of the person who triggered test in the report.
`DatadogIndicator` | Yes | If it is Yes then Datadog links will be provided in the report else No.
`PortfolioName` | Loyalty | Portfolio name of the application.
`ReleaseName` | Adhoc | Release name of the application for which this test is executed.
`Project_Identifier` | <+project.identifier> | Name of the Project under which the Harness pipeline is created.
`Pipeline_Identifier` | <+pipeline.identifier> | Name of the Harness Pipeline.
`Webhook_Identifier` | UCBCachingPerfTest | If a webhook is created for the pipeline the webhook name must be given here otherwise it can be blank.
`webhook_exe_interval_minutes` | 6 | This is the time interval in minutes between any two webhook triggers. If a webhook is triggered before the given timeinterval then pipeline will not execute. This is just to control the triggers and can be updated on need basis.
`Environment` | QA | Environment under test.
`OnPremOrCloud` | Cloud | Application under test is hosted on Cloud or OnPremise.
`AppCI` | BBE | Application CI of the application under test.
`BuildNumber` | 2.0.226  | Build number of the application build on which current test is executed. This is to track performance on different builds.
`DD_Servicename` | bbe-member-information  | Application CI of the application under test.
`DD_env` | qa | Environment name in Datadog for the application.
`DD_region` | us-east-1 | Name of the Region on which application is actively running during test.
`DD_ActiveRegions` | One | Number of regions on which application is actively running.
`DD_region` | us-east-1 | Name of the Region on which application is actively running during test.
`DD_query` | service%3Abbe-member-information%20env%3Aqa%20region%3Aus-east-1%20-container_name%3Abbe-log-router  | Datadog link to containers page.

### Harness Output

In Harness console log we are writing the performance test stats so that the real time metrics are visible at any point of time while execution is in progress.

![Performance_test_harness_output](../images/performance_test_harness_output.png)

### Email Report

![Performance_test_email_report](../images/performance_test_email_report.png)

