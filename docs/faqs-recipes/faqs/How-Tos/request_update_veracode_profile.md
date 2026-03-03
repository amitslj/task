---
title: How to request or update veracode profile
tags:
  - Veracode
  - scan
  - profile
---

Request New or Update veracode profile to integrate with harness pipelines for veracode scans and upload reports to sandbox.

## Solution

To request a new or update existing veracode profile, please follow the below instruction steps.

### Submit Request

- Click [here](https://united-dt.atlassian.net/servicedesk/customer/portal/2041/group/2041/create/2088) to request a new Veracode profile from the Jira Service Portal.
  - Create a new profile by selecting Tool Specific Request > Veracode > Create Profile
  - Other options include `Update Profile` and `Retire Profile`
- Enter project details
  - *App CI* [ex: `DUN`]
  - *Application Name* [ex: `community-hub`]
  - *Managing Director*
  - *Veracode Scan Profile Name*
    - This can be equivalent to *Application Name* or comma separated for mapping 1 application to many profiles. [ex: `community-hub,community-hub-api,community-hub-statemachine`]
  - *Service Name* [ex: `community-hub`]
  - *URL to Github Repository* [ex: `https://github.com/United-Airlines-Org/community-hub`]
