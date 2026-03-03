# 🚀 **Kong Gateway Pre-requisites**

This slide deck outlines the onboarding process for teams integrating their applications with **Kong Gateway**. It includes a high-level overview of the required steps from development through production readiness, specifically in the AWS environment.

!!! tip "**Before You Run the Pipelines**"

    Please make sure to carefully review the following prerequisites and setup steps. These configurations are essential for ensuring successful deployment and pipeline execution.<br>

    Use the Table of Contents on the right to navigate through each section efficiently.

  [single language per document]: https://www.w3.org/International/questions/qa-html-language-declarations.en#attributes
  [language selector]: #site-language-selector
  [Unicode-aware slug function]: extensions/python-markdown.md#toc-slugify

You need all the resources mentioned in the checklist for **each environment** (**Dev**, **QA**, **Staging**, **Production**).

---

## 🗭 1.0 Determine if You Need an AWS Environment

📌 Review the high-level architecture diagram for Kong to determine if you require a new AWS account.  
The pipelines deploy **Kong Gateway and Mesh infrastructure** into your AWS accounts.

- You can deploy into **existing accounts** hosting backend services.  
- Alternatively, isolate Kong infra in **separate accounts** to reduce blast radius.

📩 If you need a new AWS account, follow the [**Cloud Environment Request**](https://coe.ual.com/Cloud/SitePages/Request%20an%20AWS%20Environment.aspx) guidelines.

> ℹ️ **Note**: You will need separate requests for each environment: **Dev**, **QA**, **Staging**, and **Prod**

---

## 👥 2.0 Request Kong Active Directory (AD) Groups through IDP workflow

To configure granular permissions in **Kong Konnect**, click on the [Kong AD Group IDP Workflow](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/idp/create/templates/account/Step1KongOnboardingUserGroupsCreation) to create the required **Active Directory (AD) groups**.

!!! info "Need Help?"
    For detailed guidance on AD group creation with screenshots.,Follow this section [AD Group creation](http://platform.ual.com/product-catalog/kong/faq-issues/#2-how-to-create-a-kong-ad-group-request-through-idp).

These groups allow teams to manage access to the **Kong Gateway or Mesh Control Plane** with appropriate roles.

### 📃 AD Group Naming Convention

| Group Type        | AD Group Name Format             |
|-------------------|----------------------------------|
| **Admin Group**   | `UAL-<AppCI>-KONG-ADMIN-DGG`     |
| **Viewer Group**  | `UAL-<AppCI>-KONG-USER-DGG`      |

> 🔁 Replace `<AppCI>` with your team’s **Application Code Identifier**.

!!! tip "🔐 **Access Summary:** "

    👑 **Admin Group** — Full admin access across **Dev**, **QA**, **Stage**, and **Prod** environments. Ideal for platform engineers and core SRE teams.  
    👀 **Viewer Group** — Admin in **Dev** only; **read-only** access in **QA**, **Stage**, and **Prod**. Suitable for app teams needing limited higher-environment visibility.

  [single language per document]: https://www.w3.org/International/questions/qa-html-language-declarations.en#attributes
  [language selector]: #site-language-selector
  [Unicode-aware slug function]: extensions/python-markdown.md#toc-slugify

---

### 📝 2.1 How to Request and Add Members

🔾 **Step 1:** Submit a ServiceNow Request  
Use the *Active Directory Object - Group Management* form on HelpHub.

🔾 **Step 2:** Add Members  
Add yourself and any additional team members to the AD group using your **Regular IDs** (not admin or elevated accounts).

💡 These groups are essential for setting up role-based access control within the Kong platform.

![Kong AD Groups](../../Images/Kong%20Active%20Directory%20(AD)%20Groups.png)

---

## 🔐 3.0 Use the IDP workflow to provision both Kong Gateway and Konnect certificates in Venafi.

Here is the IDP workflow link to create gateway and konnect certificates, click on the [Kong Certificate IDP Workflow](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/idp/create/templates/account/Step2KongOnboardingVenafiCertificateCreation) to create the required **Kong Venafi Certificates for both Kong Gateway and Konnect**.

!!! info "Need Help?"
    For detailed guidance on Kong Venafi Certificate creation with screenshots.,Follow this section [Kong Venafi Certificate creation](http://platform.ual.com/product-catalog/kong/faq-issues/#3-how-to-create-a-kong-venafi-certificate-request-through-idp).

This workflow will help you to provision both the NLB certificates for Kong Gateway and mTLS certificates for Konnect as per the below details 4.0 and 4.1 sections.
 
As sections 4.0 and 4.1 describes the details required for both the certificates are automatically created through this IDP workflow in Venafi.
---


## 🔐 4.0 Create mTLS Certificate for Kong Gateway

📅 Submit a request via [**Venafi**](https://venafi.ual.com) to provision the required mTLS certificate for control and data plane communication.

### 🌍 Certificate Details:
- **env**: `dev`, `qa`, `stg`, `prd`
- **Kong-Gateway-AppCI**:  is the value of AppCI where Kong Gateway data plane resources will be deployed

🧾 **Common Name (CN)**:
```
konnect.<env>.<Kong-Gateway-AppCI>.aws.ual.com
```

🌐 **SANs:**<br>
- `us-east-1.konnect.<env>.<Kong-Gateway-AppCI>.aws.ual.com`<br>
- `us-east-2.konnect.<env>.<Kong-Gateway-AppCI>.aws.ual.com`

> 💡 **Note – Certificate Request Guidelines**  
>  
> All certificate requests made by the application teams for **mTLS certificates** must be created under the `"KongGateway"` shared folder in **Venafi**.  
>  
> If this folder doesn’t exist in your Venafi project namespaces, you can reach out to the **CertOps team** at [l2-ms-tools-CertOps@united.com](mailto:l2-ms-tools-CertOps@united.com). 
>  
> If the team deploying Gateway has multiple Venafi project namespaces and is unsure where to store the Konnect mTLS certificate,  
> 👉 the team can request CertOps to create a **new Venafi Project namespace** specific to Kong Gateway and map your team DL to it.  
>  
> 🗂️ **Certificate Paths:**  
> - Non-prod: `<venafi_project_namespace>/Automated-NonProd/Certs/KongGateway/`  
> - Prod: `<venafi_project_namespace>/Automated-PROD/Certs/KongGateway/`  
>  
> 📸 ![mTLS Certificates](../../Images/mTLS certificates.png)

> 🔔 **Note – Service Account Permission**
>
> 🔐 Once the certificates are created, reach out to CertOps team DL l2-ms-tools-CertOps@united.com to grant permission for Service Account (svc-gdesdap01) to the project namespace. 

---

## 🌐 4.1 Create Load Balancer Certificate (NLB)

Submit a request via [Venafi](https://venafi.ual.com/aperture/tls-protect/certificates/Status:Managed/) to create the Gateway Load Balancer certificate.

🧾 **Common Name (CN)**:
```
gateway.<env>.<Kong-Gateway-AppCI>.aws.ual.com
```

🌐 **SANs**:<br>
- `us-east-1.gateway.<env>.<Kong-Gateway-AppCI>.aws.ual.com`<br>
- `us-east-2.gateway.<env>.<Kong-Gateway-AppCI>.aws.ual.com`

✅ Certificates should be provisioned in **AWS Certificate Manager (ACM)** in both the regions (us-east-1 & us-east-2) for DR setup in STG & PRD.

![AWS Certificate Manager (ACM)](../../Images/AWS Certificate Manager (ACM).png)

---
## 🛠️ 5.0 Harness Setup

---

### 🧪 5.1 Harness Project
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
## 🛡️ 6.0 Store Dynatrace API Tokens in AWS Secrets

To enable Dynatrace integration, you must securely manage API tokens for each environment (**Dev**, **QA**, **Stg**, **Prod**) using AWS Secrets Manager.

### 📝 6.1 Requesting Dynatrace API Tokens

- Submit a [ServiceNow request](https://united.service-now.com/hrportal?id=sc_cat_item&table=sc_cat_item&sys_id=b9ba460847eb0a94c1517351e36d43cd) to obtain Dynatrace API tokens for your environments.
  - Request separate tokens for **Lower Environments** (Dev, QA, Stg) and **Production (PRD)**.

### 🔒 6.2 Storing Tokens in AWS Secrets Manager using Harness Template

A Harness template is available to automate the creation of Dynatrace tokens in AWS Secrets Manager. This is the recommended approach for managing your Dynatrace API tokens.

🔗 **Template Location:**  
[Dynatrace API Token AWS Secret Management Template](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/dynatrace_api_token_aws_secret_management/template-studio/Pipeline/?versionLabel=STABLE)

📝 **How to Use the Template:**

1. Create a new pipeline in your Harness project
2. Click on "Use Template"
3. Search for identifier: `dynatrace_api_token_aws_secret_management`
4. Select the **STABLE** version
5. Configure the input variables:
   - Token Name:
     - Non-prod environments (Dev, QA, Stg): `dt-api-token-nonprod`
     - Production: `dt-api-token-prod`
   - Token Value (from ServiceNow request)
   - AWS Account ID
   - Environment
   - AppCI
   - Delegate selection (based on environment):
     - Non-prod delegates for Dev, QA
     - Stage delegate for Stage
     - Prod delegate for Production

> 💡 **Note**: Using this template is the recommended approach as it ensures consistent secret creation across environments and follows security best practices.

---

## 🗄️ 6.0 Request a Redis Instance for Kong Gateway

### Overview

When running **Kong Gateway**, a **Redis** instance is required for rate limiting, caching, and session management functionality.

### Why Redis Is Required?

Redis provides critical capabilities for Kong Gateway, including:

- **Rate Limiting** – Distributed rate limiting across multiple Gateway instances
- **Caching** – Response caching for improved API performance
- **Session Management** – Storing session data for authentication plugins

> ⚠️ **Important**: Redis is required for production deployments where rate limiting or caching plugins are enabled.

---

### 📝 6.1 Step-by-Step: Requesting a Redis Instance

#### 6.1.1 Submit a ServiceNow Request

- **Action**: Request a new Redis instance in the target AWS account.
- **Form**: [ServiceNow Redis Request Form](https://united.service-now.com/hrportal?id=sc_cat_item&table=sc_cat_item&sys_id=e8b9dc761be69dd034b1326ecc4bcb0e)

#### 6.1.2 Form Field Instructions

When filling out the ServiceNow form:

1. **Cluster Type**: Select **"Other"** from the dropdown
2. **Enter other cluster type**: Type **"redis"** in the text field

![Redis Cluster Type Selection](../Images/redis-cluster-type-selection.png)

---

### 📄 Redis Instance Specification

For detailed Elasticache cluster provisioning recommendations including node types, sizing, and configuration options, refer to:  
📖 [Kong Elasticache Cluster Provisioning Recommendations](https://united-dt.atlassian.net/wiki/spaces/KE/pages/2545975740/Kong+Elasticache+Cluster+Provisioning+Recommendations)

---

### 📋 Checklist

- ✅ Redis instance requested for **each environment**: Dev, QA, Stg, Prod
- ✅ Security group configured to allow traffic from Kong Gateway ECS tasks
- ✅ Redis endpoint noted for Gateway configuration

---

!!! info "Need Help?"
    For detailed guidance, troubleshooting steps, and best practices, please visit the  
    [FAQ Section](../../kong/faq-issues.md) or [Troubleshooting Guide](../../kong/troubleshooting-guide.md).

---