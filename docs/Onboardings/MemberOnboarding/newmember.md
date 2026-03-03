---
tags:
  - Onboarding
---

# DevOps Onboarding Instructions

## **Helpful Resources**

United Help Desk: +1 800-255-5801

## **New Employee Onboarding Tasks**

### Create initial password and login to MS teams

Login to [ft.ual.com](http://ft.ual.com/) with your new vID and password
as your birthday in YYYYMMDD format. Change your password as prompted.

Access your United email in outlook, or at [Outlook Website](https://outlook.office365.com/mail/inbox)

Download Microsoft Teams and login

-   Username - {Your_vID}\@global.ual.com

-   Password - New password created above (May take time to propagate
    new password).

Teams and Office can be access from your personal computer and can be setup to work with your phone if desired. These typically require installation of DUO -- Try logging in with the above credentials and follow the process to see if it provides guidance.

If any of the above steps do not work, please reach out to the United help desk.

### Azure DevOps Onboarding Process

You will need to request access for Azure through Help Hub

1.\ Visit Help Hub -- https://helphub.ual.com

2.\ Search "Azure" in the search bar

3.\ Click on "[Enterprise Development Tools Assistance/RequestForm](https://united.service-now.com/hrportal/?id=sc_cat_item&sys_id=e043b80ddb0abc10f8ea2bfa4b9619b5)"

4.\ For "Requested for": Enter your name and select it from the drop
down menu

5.\ For "Description of request: Enter "Access for Azure DevOps"

6.\ For "Services": Select "New Azure Devops (ADO) License (Basic)"

7.\ Select "Order Now"

### Request NPPID/PPID Credentials -- Setup Thycotic

You'll need a NPPID to use to login to the United AWS console 

1.\ Visit Help Hub - helphub.ual.com

2.\ Navigation: Digital IT Services -\> Request something

> Click on \"Server Login Access\"
>
> Click on \"[Server Login Access for PPID/NPPID Creation](https://united.service-now.com/hrportal?id=sc_cat_item&sys_id=ff8a3341dba313003be104c2ca961916&sysparm_category=823d321edb13d3003be104c2ca96198d&catalog=e0d08b13c3330100c8b837659bba8fb4)\"
>
> or do a  search for and select \"Server Login Access for PPID/NPPID Creation \"

3.\ In the request, Select both of the \"CREATE\" options:

> \--\"CREATE Privileged ID (NON-PRODUCTION / NPPID) ONLY\" and
>
> \--\"CREATE Privileged ID (PRODUCTION / PPID) ONLY

4.\ Person\'s Location: WHQ/WILLIS TOWER

5.\ Submit Request

After this proceed to the next step.This NPPID/PPID requests must be fulfilled before you request your AWS access since they are the IDs added to our AWS Active Directory groups.

Once fulfilled it should instruct you to download Duo (If you have not already gotten these instructions up to this point). Download Duo for 2FA for your credentials based on instructions it sends. 

### Login to your Citrix VDI (Skip if you have a United Laptop)

Follow instructions in your email for getting into your Citrix VDI. If you do not see any instructions, please check with the team member onboarding you. If you are receiving a United laptop then please proceed to the next areas instead.

Your Citrix VDI acts as a persistent desktop that is running inside the United network. All United work should be done inside of here in order to connect to the United network. Basic services like Teams and email can be used on personal devices

Login with your vID and Flying Together SSO password and go to your personal desktop:

<https://remotectx.ual.com/vpn/index.html>

It should ask you to authenticate with 2FA via Duo as well if you are not on the United network. Have it send you a push and authorize the 2FA, or use the alternative 2FA methods as they allow.

Go to personal desktop.

### Login to Enterprise Tooling Platforms to Generate your Profiles

Once on your VDI, or connected to United's VPN, you will now have access to sites that are only accessible on the network. Many of our enterprise tools will automatically generate an account for you upon logging in. We cannot grant user access to different repos/projects until you have logged in for the first time.

Github - <https://github.ual.com>

-   VPN access required.

TeamCity -- <https://teamcity.ual.com>

-   VPN access required

Once you have logged GitHub and TeamCity, reach out to someone from the team to get your access granted.

## Wiz Onboarding

### **Logging into Wiz & Access Request**

All users of Wiz will be given a Global Reader role. Global Reader allows users to view their project, any issues associated, and research resources within the AWS environment. Users can login with their UID and password at <https://wiz.ual.com> once they have access.

### **Requesting Access**

Users can request access by filling out an [Active Directory Object -- Group Management](https://united.service-now.com/hrportal?id=sc_cat_item&sys_id=e70c824f1bda2450e94696c4bd4bcb1a) form on HelpHub.

Complete the Active Directory Object Request as Following:

1\. **Type of Request?:** Add/Remove members of the object -- group

2\. **Add or Remove?:** Add

3\. **AD Object Domain:** Global

4\. **AD Object Name:** UAL-Wiz-GlobalReader-DGG

5\. **Member Type:** Regular ID

6\. **Member Name(s):** You and anyone on your team that you would like
to request access for

7\. **Business Justification:** Wiz Application Team Access

8\. Once you have access to Wiz, Go ahead to the [Wiz User Guide](https://ual-my.sharepoint.com/:w:/r/personal/u374167_global_ual_com/_layouts/15/Doc.aspxsourcedoc=%7BACE45A7A-47F7-45EA-9E56-3F2E6B2269D3%7D&file=Wiz%20User%20Guide.docx&action=default&mobileredirect=true) to familiarize yourself with the system. Review and understand the
expectations the security team has for Wiz.

Users will have access to Wiz after the request is fully approved and the user has been pushed to OAM prod (Typically the push to OAM prod occurs every night). This means if the request is fulfilled on a Tuesday morning the user will not have access to Wiz until Wednesday morning.

![](Media/image6.png)

## Request AWS Access:

Prerequisite: NPPID and PPID requests are fulfilled and closed.

Request - <https://united.service-now.com/hrportal/?id=sc_cat_item&sys_id=e70c824f1bda2450e94696c4bd4bcb1a>

Request name (If you need to look it up in helphub.ual.com): Active Directory Object Request

1.\  Request NPPID access to AWS Non-Prod:

> Type of Request - Add members to an existing object
>
> Domain: Global
>
> AD Object Name: {Your application's Dev/QA AD Group}
>
> Add Member Type: NPPID

2.\  Request PPID access to AWS Production environments:

> Type of Request? - Add members to an existing object
>
> Domain: Global
>
> AD Object Name: {Your application's Stage/Prod AD Group}
>
> Add Member Type: PPID

## Incident notifications and update your On-call contact information:

Sign up for Major Incident Notifications can be accomplished using this [SNOW form](https://united.service-now.com/hrportal?id=sc_cat_item&sys_id=5734a9fddb4e8810bff39014db961983)

It is recommended that operational resources sign up for first alerts on their applications or app areas to ensure timely response in the event of an incident.