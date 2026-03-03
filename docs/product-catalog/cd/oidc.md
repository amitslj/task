---
title: OIDC (Open IDConnect)
tags:
  - OIDC
---

!!! abstract "OIDC"

    **Description:** Secure and scalable identity management solution using OpenID Connect, enabling single sign-on (SSO) across multiple applications.

    **Owners:** Platform Engineering Team

    **Source Code Repo:** https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/tree/feature/oidc-leela

    **Harness Template:** Click [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/ce/settings/templates/oidcapigw/template-studio/Pipeline/?branch=main&versionLabel=v3.0.1) to view standard harness OIDC templates.

    **Document Links:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [User-Guide]: Please go through the standard harness OIDC templates guide.

    [User-Guide]: https://ual.sharepoint.com/sites/UnitedEnterpriseArchitecture/SitePages/OAM-OIDC-User-Authentication.aspx?OR=Teams-HL&CT=1727975015316&clickparams=eyJBcHBOYW1lIjoiVGVhbXMtRGVza3RvcCIsIkFwcFZlcnNpb24iOiI1MC8yNDA4MTcwMDQyMSIsIkhhc0ZlZGVyYXRlZFVzZXIiOmZhbHNlfQ%3D%3D

    **Architecture Diagram:**

    ![OIDC_Architecture_Diagram](../images/oidc_architecture_diagram.jpg)

    **Key Features:**

    OAM OIDC Auth is an authentication framework developed by Enterprise Architecture team jointly in collaboration with CDR team. It is based on OAuth2, OIDC, PKCE standards. The framework includes OIDC client and API Access pattern. Applications teams can onboard to this framework and implement application authentication requirements.

    | **OIDC Client : iOS Web View** | **OIDC Client : Angular JS** | **OIDC Client : React JS** |
    | ----------- | ------------------------------------ | ------------------------------------ |
    | Custom Authorizer | API Gateway Pattern | AppSync Pattern |
    | Datadog Dashboard | API Gateway Logs | Refresh Tokens |
    | Postman Script | Code Grant Flow | Client Credential Flow |

    **Use Cases:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Main purpose of this is to setup the oam authentication for the applications.

    **Compliance/Security:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Align authentication to Industry standards like OAuth2, OIDC, JWT.
    - [x] PKCE Code Grant Flow for highest safety on OIDC Client.
    - [x] JWKS authorizer for validation of claims and verifying token authenticity for the period of its lifetime.
    - [x] Using SHA256 to hash and protect sensitive information such as access tokens.
    - [x] Handled all kind of Wiz issues. 

    **Support/SLA:** 99.9% uptime, with support response within 4 hours during business days.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] EA Team: Khasu Kai, Devaraj Shanmugham
    - [x] OAM Team: Nadimpalli Kalyan, Yang Lue
    - [x] DevOps Team: Shiva Doddaka, Murkhandi Vinayak 

    **Intake Requests:** New enhancements and customization suggestions are discussed in the [Teams OIDC Office Hours Meeting](https://teams.microsoft.com/dl/launcher/launcher.html?url=%2F_%23%2Fl%2Fmeetup-join%2F19%3Ameeting_MTcxN2FlMTctN2UxZi00ZjM0LWEyOTgtOTY4YzhiMDJkMDFk%40thread.v2%2F0%3Fcontext%3D%257b%2522Tid%2522%3A%25221146cf6d-9b72-4828-bd04-9f1ccb305586%2522%252c%2522Oid%2522%3A%252279fd77cf-77e8-4832-bf45-ddfd0ca10a63%2522%257d%26anon%3Dtrue&type=meetup-join&deeplinkId=93ea20ac-4f9e-449f-964d-d4f8823e02fb&directDl=true&msLaunch=true&enableMobilePage=true&suppressPrompt=true).

    Go through the below links for creating intake requests in serviceNow.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Architecture Review with EA](https://united.service-now.com/hrportal?id=sc_cat_item&sys_id=31860a521beba154c38d64a7bc4bcb04)
    - [x] [OAM Onboarding](https://united.service-now.com/hrportal?id=sc_cat_item&table=sc_cat_item&sys_id=d77c006447057514c1517351e36d43f1)
    - [x] [DevOps Support](https://united.service-now.com/hrportal?id=sc_cat_item&sys_id=ee20b0c1975fc9d097fa361e6253afa4)

    **Roadmap/Further Plans:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [AppSync Design Pattern Template](https://united-dt.atlassian.net/wiki/spaces/UEA/pages/904658969/One+Pager+on+-+OIDC-AppSync+Design+Pattern+Template)

    **Metrics/Reporting:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] **Adoption Rate:** Track the percentage of users or applications using OIDC for authentication.
    - [x] **Latency:** Measure the time taken to complete OIDC authentication requests.
    - [x] **Error Rate:** Monitor failed OIDC authentication attempts.
    - [x] **Availability:** Track the uptime of your OIDC provider.
    - [x] **Security Events:** Measure the frequency of suspicious login attempts or token revocations.

    **Change Log:** We keep track of the template enhancements and scripts changes to support new features in [confluence](https://united-dt.atlassian.net/wiki/spaces/UEA/pages/896204882).

    **Feedback:** Click here to [Provide feedback via Feedback Form](https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/issues/new).

    **Training/Onboarding:** Go through the below training video for OIDC.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [OIDC](https://ual-my.sharepoint.com/:v:/r/personal/v869891_global_ual_com/Documents/Recordings/OAM%20OIDC%20Authentication%20Office%20Hours-20240415_104618-Meeting%20Recording.mp4?csf=1&web=1&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJPbmVEcml2ZUZvckJ1c2luZXNzIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXciLCJyZWZlcnJhbFZpZXciOiJNeUZpbGVzTGlua0NvcHkifX0&e=HUGzPh)
