---
tags:
  - Harness
  - Onboarding
---

# Harness Onboarding

Applications looking to onboard into Harness need to know:

* *Tech Area* - The AWS account area which the app will live.
* *Application Service* - 3 letter ApplicationCI, the unique CMDB record for this application.

## Submit Harness Onboarding Request Form

* Please refer the harness onboarding form [here](#harness-onboarding-form)

* If your application has already been onboarded in Harness, you can proceed to [Step 2 for Requesting Access to the AD Groups](#grant-harness-access-via-ad-groups)

* Reference this [Sharepoint guide for a walkthrough of the form](https://ual.sharepoint.com/sites/HarnessUnited/SitePages/New-Application-Onboarding.aspx), and the AODevSecOps slide deck about the SNow catalog process.

* Once submitted, please allow several days for fulfillment by the AO DevSecOps team.

* Upon request completion, two active directory groups will be created for your application. Whoever is the Application Service Owner in CMDB will be assigned as the owner of the AD groups for permitting Harness execute/create access. The AD groups will be empty at first - proceed to [Update AD Groups](#grant-harness-access-via-ad-groups) for group details and update instructions.

## Grant Harness Access via AD Groups

The AD groups which are available once onboarding is completed:

| Active Directory Group Name                    | Permissions       | Typical Members                            | Description                                                                                                 |
| ---------------------------------------------- | ----------------- | ------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| UAL-Harness-\<TechArea\>-\<AppCI\>-Admin-DGG   | Read/Write/Delete | Managers, lead engineers, devops engineers | Grants full admin priveleges over the project to create/delete/modify resources under this project's AppCI. |
| UAL-Harness-\<TechArea\>-\<AppCI\>-Execute-DGG | Read/Run          | Project Developers                         | Grants execution priveleges for read/run of pipelines and objects under the project's AppCI.                |
| UAL-Harness-DGG                                | Global Read       | Anyone                                     | Common Read Only group for general project viewing. Useful for reviewing execution findings.            |

An example valid group name:

```bash
UAL-Harness-AirportOps-AAP-Admin-DGG
```

Valid \<TechArea\> values for the AD groups:

* *CustomerTechnology* </br>
* *OperationsTechnology* </br>
* *AirportOps* </br>
* *Baggage* </br>
* *Crew* </br>
* *CustomerMobile-Inflight* </br>
* *DataAnalytics* </br>
* *Ecommerce-Merchandising* </br>
* *HR-Corp* </br>
* *Loyalty* </br>
* *Marketing-Sales-Distribution* </br>
* *Network-RevenueMgmt* </br>
* *N4C* </br>
* *TechOps* </br>
* PlatformEngineering

Once you know your AD groups, submit an AD group request for your team members' uID's to be onboarded for that ApplicationCI.

Use the ["Active Directory Object - Group Management" HelpHub Form](https://united.service-now.com/hrportal?id=sc_cat_item&sys_id=e70c824f1bda2450e94696c4bd4bcb1a) to be added to an active directory group with your regular userID.

# Login to Harness with Single Sign On

[FAQ page for how to login to Harness](../faqs-recipes/faqs/Access-Issues/sso_login_harness.md)

## Onboard Delegates

**TODO** - Link out to external documentation on sharepoint that is currently available.

Overview:

* Quickly describe the automation, and how the delegates relate to CI, plus account CD
* Check if delegate for your account already exists.
* If not, reach out to devops team, or refer to the [Onboarding NextGen CD Delegates Guide](#onboarding-nextgen-cd-delegates-guide)
* Link to delegate technical reference for which to use.

## New App Onboarding Technical Details
At a high level, these are the technical steps that occur when a Harness project is onboarded:
* Create AD Groups
* Sync Groups to Azure AD
* AppCI.yml created in ApplicationOnboarding repo
* Org/Project Gets Created

## Onboarding NextGen CD Delegates Guide

* [Current Process Guide for NextGen delegates on Sharepoint](https://ual.sharepoint.com/sites/HarnessUnited/SitePages/Next-Gen-Harness-Delegate-Setup.aspx)
* Update with more advanced delegate onboarding details.

## Airport Operations Migrations

Automated solutions exist with the AODevOps teams to help you migrate your code and pipelines to Harness and GitHub Cloud. Please reference the documentation below.

* [Harness Access Groups Confluence Documentation](https://united-dt.atlassian.net/wiki/spaces/AODDOC/pages/162856961/Harness+Access+Groups)
* [GitHub Access Groups Confluence Documentation](https://united-dt.atlassian.net/wiki/spaces/AODDOC/pages/161710086/GitHub+Access+Groups)
* [Harness Migration Quickstart Guide](https://united-dt.atlassian.net/wiki/spaces/AODDOC/pages/248709130/Harness+Migration+Quick+Start+Guide)