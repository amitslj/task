# 🚀 Kong Mesh Pre-requisites

This slide deck outlines the onboarding process for teams integrating their applications with **Kong Gateway**. It includes a high-level overview of the required steps from development through production readiness, specifically in the AWS environment.

> ⚠️ **Before You Run the Pipelines**
>
> Please make sure to carefully review the following prerequisites and setup steps. These configurations are essential for ensuring successful deployment and pipeline execution.
>
> Use the Table of Contents on the right to navigate through each section efficiently.

You need all the resources mentioned in the checklist for **each environment** (Dev, QA, Staging, Production).

---

## 🧭 1.0 Determine if you need an AWS environment

📌 Review the high-level architecture diagram for Kong to determine if you require a new AWS account.  
The pipelines deploy **Kong Gateway and Mesh infrastructure** into your AWS accounts.

- You can deploy into **existing accounts** hosting backend services.  
- Alternatively, isolate Kong infra in **separate accounts** to reduce blast radius.

📩 If you need a new AWS account, follow the [**Cloud Environment Request**](https://coe.ual.com/Cloud/SitePages/Request%20an%20AWS%20Environment.aspx) guidelines.

> ℹ️ **Note**: You will need separate requests for each environment: Dev, QA, Staging, and Prod

---

### 👥 2.0 Request Kong Active Directory (AD) Groups

To configure granular permissions in **Kong Konnect**, submit a [ServiceNow](https://united.service-now.com/hrportal?id=sc_cat_item&sys_id=e70c824f1bda2450e94696c4bd4bcb1a) request to create the required **Active Directory (AD) groups**.

These groups allow teams to manage access to the **Kong Gateway or Mesh Control Plane** with appropriate roles.

| Group Type        | AD Group Name Format              |
|-------------------|----------------------------------|
| **Admin Group**   | `UAL-<AppCI>-KONG-ADMIN-DGG`     |
| **Viewer Group**  | `UAL-<AppCI>-KONG-USER-DGG`      |

Replace `<AppCI>` with your team’s **Application Code Identifier**.

### 📝 2.1 How to Request and Add Members

🟦 Step 1: Submit a ServiceNow Request
Use the Active Directory Object - Group Management form on HelpHub.

🟦 Step 2: Add Members
Add yourself and any additional team members to the AD group using your Regular IDs (not admin or elevated accounts).

💡 These groups are essential for setting up role-based access control within the Kong platform.

![Kong AD Groups](../../Images/Kong%20Active%20Directory%20(AD)%20Groups.png)

---

## 🔐 3.0 Create mTLS Certificate for Kong Gateway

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
> 🔐 > 🔐 Once the certificates are created, reach out to CertOps team DL l2-ms-tools-CertOps@united.com to grant permission for Service Account (svc-gdesdap01) to the project namespace. 

---
## 🏷️ 3.1 ACMPCA Configuration

Before deploying Kong Mesh, you must ensure that the **AWS Certificate Manager Private CA (ACMPCA)** is shared with the target AWS account for each environment.

### 📝 How to Request (Current Process)

- **Action**: Contact the **CertOps team** at [l2-ms-tools-CertOps@united.com](mailto:l2-ms-tools-CertOps@united.com) and request them to share the required ACMPCA from the shared services account to your target AWS account(s).

> ⚠️ **Important:**  
> If ACMPCA is not shared, mesh services will fail to register with the control plane.

---

### 📋 Checklist

- ✅ ACMPCA is shared **before mesh deployment**.
- ✅ Repeat for **all environments**: dev, qa, stg, prod.
- ✅ **Push mesh configuration to both regions**: `us-east-1` and `us-east-2` for every environment.

---

---


## 4.0 Pre-requisite: How to Request a PostgreSQL Instance for Kong Mesh

### Overview

When running **Kong Mesh on Universal mode**, a **PostgreSQL** database is required to store its configuration and runtime state.

### Store Type Comparison

| Store Type | Pros | Cons | Production Use at UAL |
|------------|------|------|------------------------|
| **postgres** | Durable, HA, supported by managed services | Slight extra cost & dependency | ✅ Yes – *required* |
| **memory** | Zero-setup, great for local dev | Ephemeral (data lost on restart), no HA, single-instance only | ❌ No – *forbidden* |

---

### Why PostgreSQL Is Required?

The persistent store holds critical Kong Mesh data, including:

- Mesh policies  
- Service-mesh metadata  
- Data-plane proxy registration and health status  

> Because this data must persist across restarts and support high availability, the **in-memory store is being phased out** and will soon be unsupported in UAL environments.  
>  
> PostgreSQL provides the durability, replication, and fail-over guarantees that Universal deployments require.

---

### 📝 5.0 Step-by-Step: Requesting a PostgreSQL Instance

#### 5.1 Submit a Cloud DBA Intake Form

- **Action**: Request a new PostgreSQL instance in the target AWS account.  
- **Form**: [AWS RDS Cloud DBA Intake Form](https://ual.sharepoint.com/:w:/s/AWS_RDS/ETCB7c2MboBKqhRh2lXMr9ABHXWyCCx6hA7ctsSm6ERRWQ?wdOrigin=TEAMS-MAGLEV.p2p_ns.rwc&wdExp=TEAMS-TREATMENT&wdhostclicktime=1747882354703&web=1)<br>
**Sample**: Refer to → [📄 RDS DB Requirement Information - Kong Mesh - Sample.docx](./RDS_DB_Requirement_Information_KongMesh_Sample.docx)


#### 5.2 Submit a ServiceNow Request

- **Action**: Once the intake form is complete, raise a ServiceNow request.
- **Attach**: Include the filled intake form in the ticket → [ServiceNow RDS Request Form](https://united.service-now.com/hrportal?id=sc_cat_item&sys_id=17a0bc1987af45943a838448cebb353a)
- **Business Justification** (in ServiceNow):
  - Application owner email address  
  - **Purpose**: Provision a PostgreSQL instance for Kong Mesh so the control plane (`kuma-cp`) can persist mesh policies, metadata, and data-plane status.

---

### 📄 Database Specification

| Item | Required Value |
|------|----------------|
| **Engine / version** | Engine Version 16.4 *(or latest LTS)* |
| **Mesh DB name** | `<appci>_<env>_<short_region>_kong_mesh` (e.g., `dxo_dev_use1_kong_mesh`) |
| **Mesh user** | `kongmesh_admin` |
| **Privileges** | `CREATE` on the mesh database and on schema `public` |
| **Instance class** | `db.t3.small` *(minimum – adjust as per team sizing standards)* |

---

### 🔐 Network & Security

In the **Business Justification** section or as **Additional Details**, include:

- **Whitelist AppTier CIDR** → Add `<AppTier-CIDR>` to the new RDS security group.

---

### 🔒 Secrets & TLS

Include the following in **Business Justification** or **Additional Details**:

- Request the DBA team to create an AWS Secrets Manager secret with these specifications:
  - Secret type: "Credential for Amazon RDS Database"
  - Secret name format: `<appci>-<env>-mesh-postgres-creds` (e.g., `dxo-dev-mesh-postgres-creds`)
  - Secret contents: `kongmesh_admin` credentials and RDS instance details
  - After creation, request the DBA team to provide the complete secret name in the ServiceNow ticket (see Required DBA deliverables section)

---

### 📥 Required DBA Team Deliverables

| Deliverable | Purpose | Format |
|-------------|---------|---------|
| **Credential Secret Name** | Secure access | `<appci>-<env>-mesh-postgres-creds` |
| **Schema Permissions** | Database operations | Confirmation of `CREATE` on `public` |

> **⚠️ Important:**  
> After receiving these deliverables, update your `*.tfvars` file with:
>
> ```hcl
> kuma_store_config = {
>   type                           = "postgres"
>   password_from_aws_sec_manager = "ual-operationstechnology-dxo-dev-mesh-postgres-creds"
> }
> ```


---

## 🌐 5.5 Transparent Proxy and Route53 Private Hosted Zone

### Overview

When deploying Kong Mesh on ECS, each mesh zone control plane requires a **Route53 Private Hosted Zone** for transparent proxy DNS records. This enables DNS-based service discovery, allowing services to communicate using their service names without hardcoded addresses.

### Why It's Required?

Transparent proxy provides:

- **Native ECS Service Discovery**: Automatically resolves service names to their correct endpoints
- **Zero Code Changes**: Services can communicate using their original service names
- **Operational Efficiency**: Eliminates manual service address management
- **Production Ready**: Makes mesh adoption on ECS viable for production workloads

### 📝 How to Request

**Request via ServiceNow Form:** [Create Private Hosted Zone for KONG MESH](https://united.service-now.com/hrportal?id=sc_cat_item&table=sc_cat_item&sys_id=799a86a747038e90c1517351e36d4341)

#### Form Fields

Fill out the ServiceNow form with the following information:

- **Request Type:** Select "Create Private Hosted Zone for KONG MESH"
- **Application Service:** Select your AppCI from the dropdown
- **AWS Account Number:** Enter your AWS Account number
- **Hosted Zone Name for KONG MESH:** Enter the full Zone Control Plane name (see below)
- **Business justification:** Provide your business justification

#### How to Determine the Hosted Zone Name

The Hosted Zone Name follows this format:
```
<domain>-<appci>-<env>-mesh-phz.svc.mesh.local
```

**Example:**
```
operationstechnology-dxo-dev-mesh-phz.svc.mesh.local
```

| Component | Value | Source |
|-----------|-------|--------|
| Domain | `operationstechnology` | `kong.auto.tfvars` |
| AppCI | `dxo` | `kong.auto.tfvars` |
| Environment | `dev` | `kong.auto.tfvars` |

**You can find these values in your `kong.auto.tfvars` configuration file.**

> **📖 For detailed instructions and configuration examples, see:**  
> [Transparent Proxy Support on ECS](./transparent-proxy-multi-zone-ecs.md)

> **⚠️ Important:**  
> Each zone control plane needs its own private hosted zone. If you have multiple zones, submit separate requests for each zone.

**In Route 53 Console:**
- Find your private hosted zone
- Verify DNS records exist for your services

![Route 53 Example](../../Images/image copy.png)

---

## 🛠️ 6.0 Harness Setup

---

### 🧪 6.1 Harness Project

Ensure a project exists in Harness for your AppCI.

🛎️ If not, submit a [**ServiceNow request**](https://united.service-now.com/hrportal?id=sc_cat_item&sys_id=dec2c9fc1b1c959034b1326ecc4bcbc8).

- Upon request completion, two active directory groups will be created for your application. The Application Service Owner in CMDB will be assigned as the owner of the AD groups for configuring Harness execute/create permissions.

📌 Provide team members with access to the following AD groups as needed:<br>

- 👩‍💻 Developers: `UAL-Harness-<Technology-Area>-<AppCI>-Execute-DGG`<br>    
- 🔧 Admin: `UAL-Harness-<Technology-Area>-<AppCI>-Admin-DGG`

🧾 Use [**"Active Directory Object - Group Management"**](https://united.service-now.com/hrportal?id=sc_cat_item&sys_id=e70c824f1bda2450e94696c4bd4bcb1a) HelpHub form to add team members using their Regular ID.

---
## 🛡️ 7.0 Store Dynatrace API Tokens in AWS Secrets

To enable Dynatrace integration, you must securely manage API tokens for each environment (**Dev**, **QA**, **Stg**, **Prod**) using AWS Secrets Manager.

### 📝 7.1 Requesting Dynatrace API Tokens

- Submit a [ServiceNow request](https://united.service-now.com/hrportal?id=sc_cat_item&table=sc_cat_item&sys_id=b9ba460847eb0a94c1517351e36d43cd) to obtain Dynatrace API tokens for your environments.
  - Request separate tokens for **Lower Environments** (Dev, QA, Stg) and **Production (PRD)**.

### 🔒 7.2 Storing Tokens in AWS Secrets Manager using Harness Template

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
---

!!! info "Need Help?"
    For detailed guidance, troubleshooting steps, and best practices, please visit the  
    [FAQ Section](./kong/faq-issues.md) or [Troubleshooting Guide](./kong/troubleshooting.md).
