# 🚀 **Solace Broker Pre-requisites**

This slide deck outlines the onboarding process for teams integrating their applications with **Solace Brokers**. It includes a high-level overview of the required steps from development through production readiness, specifically in the AWS environment.

!!! tip "**Before You Run the Pipelines**"

    Please carefully review the following prerequisites and setup steps. These configurations are essential for ensuring successful deployment and pipeline execution.<br>

    Use the Table of Contents on the right to navigate through each section efficiently.

You need all the resources mentioned in the checklist for **each environment** (**Dev**, **QA**, **Staging**, **Production**).

---

## 🗭 1.0 Determine if You Need an AWS Environment

📌 Review the high-level Solace architecture diagram to determine if you require a new AWS account.  
The pipelines deploy **Solace Broker and EKS infrastructure** into your AWS accounts.

- You can deploy into **existing accounts** hosting backend services.  
- Alternatively, isolate Solace infrastructure in **separate accounts** to reduce blast radius.

📩 If you need a new AWS account, follow the [**Cloud Environment Request**](https://united.service-now.com/hrportal?id=sc_cat_item&sys_id=b041046cdb599b80051eff971d961989) guidelines.

> ℹ️ **Note**: You will need separate requests for each environment: **Dev**, **QA**, **Staging**, and **Prod**

---

## 👥 2.0 Request Solace Active Directory (AD) Groups

To configure granular permissions for Solace, submit a [ServiceNow](https://united.service-now.com/hrportal?id=sc_cat_item&sys_id=e70c824f1bda2450e94696c4bd4bcb1a) request to create the required **Active Directory (AD) groups**.

These groups allow teams to manage access to **Solace Brokers** with appropriate roles.

### 📃 AD Group Naming Convention

| Group Type        | AD Group Name Format              |
|-------------------|----------------------------------|
| **Admin AD Group**    | `UAL-SOLACE-<AppCI>-<ENV>-ADMIN-DGG` |
| **Read Only AD Group**  | `UAL-SOLACE-<AppCI>-<ENV>-RO-DGG`   |
| **Read & Write AD Group** | `UAL-SOLACE-<AppCI>-<ENV>-RW-DGG`

> 🔁 Replace `<AppCI>` with your team’s **Application Code Identifier**.

!!! tip "🔐 **Access Summary:** "

    👑 **Admin Group** — Full admin access across **Dev**, **QA**, **Stage**, and **Prod** environments. Ideal for platform engineers, MW team and core SRE teams.  
    

---

### 📝 2.1 How to Request and Add Members

🔾 **Step 1:** Submit a ServiceNow Request  
Use the *Active Directory Object - Group Management* form on HelpHub.

🔾 **Step 2:** Add Members  
Add yourself and any additional team members to the AD group using your **Regular IDs** (not admin or elevated accounts).

💡 These groups are essential for setting up role-based access control within the Solace platform.

![Solace AD Groups](../solace/Images/Screenshot 2025-10-07 at 1.24.17 PM.png)

---

## 🛠️ 3.0 Harness Setup

Ensure a project exists in Harness for your AppCI.

🕎 If not, submit a [**ServiceNow request**](https://united.service-now.com/hrportal?id=sc_cat_item&sys_id=dec2c9fc1b1c959034b1326ecc4bcbc8).

Upon request completion:
- Two Active Directory groups will be created for your application.
- The Application Service Owner in CMDB will be assigned as the owner of the AD groups.

📌 Provide team members with access to the following AD groups:

- 👩‍💼 Developers: `UAL-Harness-<Technology-Area>-<AppCI>-Execute-DGG`  
- 🔧 Admins: `UAL-Harness-<Technology-Area>-<AppCI>-Admin-DGG`

📃 Use [**"Active Directory Object - Group Management"**](https://united.service-now.com/hrportal?id=sc_cat_item&sys_id=e70c824f1bda2450e94696c4bd4bcb1a) HelpHub form to add team members using their **Regular ID**.

---
