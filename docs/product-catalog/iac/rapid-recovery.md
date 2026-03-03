---
title: Rapid Recovery
tags:
  - Rapid Recovery
  - IAC
  - Product Catalog
---

!!! abstract "Rapid Recovery"

    **Description:** A disaster recovery solution designed to quickly restore critical services in the event of outages or failures.

    **Owners:** Platform Engineering Team

    **Source Code Repo:** https://github.com/United-Airlines-Org/EA.EII.RapidRecoveryHub

    **Harness Template:** Click [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/RapidRecovery/template-studio/Pipeline?versionLabel=v1.0.0) to view standard rapid recovery templates.

    **Document Links:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [User-Guide]: Please go through the user guide.
    - [x] [Deployment-Guide]: Please go through the deployment guide.

    [User-Guide]: https://ual.sharepoint.com/sites/UnitedEnterpriseArchitecture/Shared%20Documents/Forms/AllItems.aspx?id=%2Fsites%2FUnitedEnterpriseArchitecture%2FShared%20Documents%2FProducts%2FRapid%20Recovery%2FRapid%20Recovery%20User%20Guide%20v1%2E0%2Epdf&parent=%2Fsites%2FUnitedEnterpriseArchitecture%2FShared%20Documents%2FProducts%2FRapid%20Recovery

    [Deployment-Guide]: https://ual.sharepoint.com/sites/UnitedEnterpriseArchitecture/Shared%20Documents/Forms/AllItems.aspx?id=%2Fsites%2FUnitedEnterpriseArchitecture%2FShared%20Documents%2FProducts%2FRapid%20Recovery%2FRapid%5FRecovery%5FHub%5FDeployment%5FInstructions%5Fv1%2E0%2E0%2Epdf&parent=%2Fsites%2FUnitedEnterpriseArchitecture%2FShared%20Documents%2FProducts%2FRapid%20Recovery

    **Architecture Diagram:**

    ![Rapid_Recovery_Architecture_Diagram](../images/rapid-recovery-arch-diagram.png)

    **Key Features:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    | **One-Click Trigger** | **Scheduled Trigger** | **Alarm Auto Trigger** |
    | ----------- | ------------------------------------ | ------------------------------------ |
    | Aurora MySQL DB | Aurora PostgreSQL DB | AppSync Pattern |
    | Active-Active | Active-Passive | Route 53 ARC Control |
    | Email Notifications | Datadog Workflow | Monitoring Dashboard |

    **Use Cases:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Eliminated/reduced human touch to perform the failover actions.
    - [x] Speed up the failover process and support concurrent application failovers.
    - [x] Shorten recovery time from regularly 30+ minutes to 6-8 minutes

    **Compliance/Security:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Only the Authorized members can initiate the failover to avoid trouble.
    - [x] Followed the standard practices to avoid any kind of Wiz or security issues.

    **Support/SLA:** 99.9% uptime, with support response within 4 hours during business days.

    **Intake Requests:** Click here to submit content requests via the [Content Request Form](https://united.service-now.com/hrportal?id=sc_cat_item&sys_id=ee20b0c1975fc9d097fa361e6253afa4).

    **Roadmap/Further Plans:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Dynatrace Implementation.
    - [x] Support for Document DB failover.
    - [x] Support Redis

    **Metrics/Reporting:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Number of projects using templates.
    - [x] Number of pipelines using the standard template for each version.

    **Change Log:** Click [here](https://united-dt.atlassian.net/wiki/spaces/UEA/pages/1144881248/Rapid+Recovery+Open+Questions) to go through the change log.

    **Feedback:** Click here to [Join Rapid Recovery Office Hours](https://teams.microsoft.com/dl/launcher/launcher.html?url=/_%23/l/meetup-join/19:meeting_ODg4N2I0YWMtNTU2MC00ZDczLWI3YjEtZDRkMDYyMGE2MjM3%40thread.v2/0?context%3D%257b%2522Tid%2522%253a%25221146cf6d-9b72-4828-bd04-9f1ccb305586%2522%252c%2522Oid%2522%253a%25228ecbf1b6-8b46-432d-9234-96b63657ccf3%2522%257d%26anon%3Dtrue&type=meetup-join&deeplinkId=035ab312-39c6-42f0-994b-f653467d7630&directDl=true&msLaunch=true&enableMobilePage=true&suppressPrompt=true).

    **Training/Onboarding:** Please go through the below training videos.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Rapid Recovery Setup Demo](https://ual-my.sharepoint.com/personal/v131063_global_ual_com/_layouts/15/stream.aspx?id=%2Fpersonal%2Fv131063%5Fglobal%5Fual%5Fcom%2FDocuments%2FRecordings%2FMeeting%2D20240125%5F160418%2DMeeting%20Recording%2Emp4&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXcifX0&ga=1&referrer=StreamWebApp%2EWeb&referrerScenario=AddressBarCopied%2Eview%2E6bb6ef5a%2Db991%2D4e20%2Da82d%2D8e5da28ff908)
    - [x] [Production DR Failover](https://ual-my.sharepoint.com/personal/v131063_global_ual_com/_layouts/15/stream.aspx?id=%2Fpersonal%2Fv131063%5Fglobal%5Fual%5Fcom%2FDocuments%2FRecordings%2FProduction%20DR%20Failover%20Test%20for%20EEK%2D20240612%5F140553%2DMeeting%20Recording%2Emp4&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXcifX0&ga=1&referrer=StreamWebApp%2EWeb&referrerScenario=AddressBarCopied%2Eview%2E859b7105%2D2d92%2D4ab9%2Da852%2D97831e033967)
