
# 🚀 Solace CI/CD Pipeline (1-Click Deployment)

## 🧾 Overview

This document provides a step-by-step guide for onboarding into Solace PubSub+, including **creating EKS clusters** with the **required node groups** and deploying Solace brokers. All steps are automated through a **1-click deployment pipeline**.

The pipeline is:<br>
- 🔁 **Reusable** across multiple application teams<br>
- 🔧 **Extensible** For additional EKS clusters and brokers, if scaling is required<br>
- ⚙️ **Integrated** with GitHub Actions and Harness for seamless automation<br>

---

## 👣 Onboarding Steps for New Application Teams

### ✅ Step 1: Create Your AppCI GitHub Repository

Use the **provided template repo** to create your AppCI repo. This guarantees the correct folder structure.

⚠️ **Do not create the repo manually!** It will break folder conventions.

!!! tip "**[Click here to create your repo using the template](https://github.com/new?owner=United-Airlines-Org&template_name=ual-solace-default-structure-template&template_owner=United-Airlines-Org)**"

![Create New Repository](../solace/Images/Screenshot 2025-10-16 at 11.25.38 AM.png)

  [single language per document]: https://www.w3.org/International/questions/qa-html-language-declarations.en#attributes
  [language selector]: #site-language-selector
  [Unicode-aware slug function]: extensions/python-markdown.md#toc-slugify
---

### ✅ Step 2: Follow the GitHub Repository Naming Convention
To maintain consistency across all projects and ensure smooth integration with Harness, use the following naming format:

**Naming Format**:  
```
ual.iac-aws-<AppCI>
```

📌 `<AppCI>` must match the name of your Harness project.

**Example:**
If AppCI = `abc`, then:
```
ual.iac-aws-abc
```

---

### ✅ Step 3: Update `README.md` with Your Harness Org Identifier

Edit the `HARNESS_ORG_IDENTIFIER` field in `README.md` after repo creation.

🎯 This enables:<br>
- GitHub variable setup<br>
- Harness pipeline automation

Note:
You can find instructions on how to locate your Org Identifier directly within the README.md file itself. Follow the guidance provided there to ensure accurate configuration.

⚠️ **Make sure the Org Identifier matches exactly what’s defined in your Harness account—no typos or case mismatches**.

![Org Identifier](../solace/Images/orgid.jpeg)
---

### ✅ Step 4: Update Environment Config Files (`pipeline_input.json` & `solace.auto.tfvars`)

> **📝 Note:**  
> As a best practice, please use **lowercase letters** for all input values such as domain names, app identifiers, tags, and environment keys in configuration files like `solace.auto.tfvars` and `pipeline_input.json`.  
> This helps maintain consistency and prevents issues in case-sensitive systems.

### 📂 Folder Structure

Your files will live under the following path in your GitHub repository:

```plaintext
└── iac_tf
    ├── pipeline_input.json
    └── solace
        ├── <appci>-sol01
        │   └── dev
        │       └── auto.tfvars
        ├── <appci>-sol01
        │   └── qa
        │       └── auto.tfvars
        └── <appci>-sol01
            └── stg
                └── auto.tfvars
```

> If you want to deploy to **qa**, **stg**, or **prd**, make sure to:
> - Update the `solace.auto.tfvars` file under the respective environment folder.
> - Update the `pipeline_input.json` file with the corresponding environment-specific values.
>
> Both of these files are located in your newly created GitHub repository.

!!! tip "**📁 pipeline_input.json**"

    > In pipeline_input.json, below example is for setting up Solace
    > ![Solace SetUp](../solace/Images/Screenshot 2025-10-02 at 11.21.57 AM.png)

  [single language per document]: https://www.w3.org/International/questions/qa-html-language-declarations.en#attributes
  [language selector]: #site-language-selector
  [Unicode-aware slug function]: extensions/python-markdown.md#toc-slugify

!!! tip "**📁 solace.auto.tfvars**"
    > ![Solace Auto TFVARS](../solace/Images/Screenshot 2025-10-03 at 12.48.14 PM.png)


# 🧩 Solace Deployment Config Breakdown

This section explains each part of the `deploy_solace` configuration block, so users understand what each setting does and how to customize it.

---

## 1. Common Settings

```hcl
common = {
  env                  = "dev"
  is_micro_aws_account = true
  tech_area            = "platformengineering"
  app_ci               = "arl"
  region               = "us-east-1"
  selected_azs         = ["us-east-1a", "us-east-1b", "us-east-1c"]
}
```

- **env**: Target environment (e.g., dev, qa, stage, prod)  
- **is_micro_aws_account**: Indicates if you’re using a micro AWS account  
- **tech_area**: Technology domain/team responsible for this deployment  
- **app_ci**: Application CI identifier (used for naming and tracking)  
- **region**: AWS region for deployment  
- **selected_azs**: Availability Zones to use in the region (pick 2–3 for HA)  

## 2. Secrets & User

```hcl
solace_aws_secret_name = "arlsecrettoken"
vmr_username           = "unitedarldev-eks-us-east-1"
```

- **solace_aws_secret_name**: AWS Secrets Manager entry for Solace credentials
- **vmr_username**: Solace Virtual Message Router (VMR) username used for broker authentication

## 3. Broker Config

```hcl
broker_config = {
  create_broker     = true
  service_class_id  = "ENTERPRISE_10K_STANDALONE"
  message_vpn_name  = "dev-arl-ual"
  cluster_name      = "unitedarldev-solace"
}
```

- **create_broker**: Toggle to create a Solace broker (true/false)

- **service_class_id**: Type of Solace service (e.g., ENTERPRISE_10K_STANDALONE)

- **message_vpn_name**: VPN name where messages are routed

- **cluster_name**: Name for the Solace broker cluster

## 4. EKS Cluster Setup

```hcl
eks_config = {
  create                     = true
  cluster_version            = "1.32"
  cluster_name               = "ual-sol"
  additional_admin_role_names = [
    "DEV_MA-PCR-EnterpriseITServices_EIM-L3",
  ]
}
```

- **create**: Deploy the EKS cluster (true/false)

- **cluster_version**: Kubernetes version for the cluster

- **cluster_name**: Name of the EKS cluster

- **additional_admin_role_names**: List of IAM roles with admin access to the cluster

## EKS Node Groups

```hcl
eks_managed_node_groups = {
  system = {
    node_version   = "1.32"
    instance_types = ["m5.xlarge"]
    min_size       = 1
    desired_size   = 1
    max_size       = 3
  },
  prod10k = {
    node_version   = "1.32"
    instance_types = ["r6i.2xlarge"]
    min_size       = 1
    desired_size   = 1
    max_size       = 10
    labels = {
      nodeType     = "messaging"
      serviceClass = "prod10k"
    }
    taints = [
      { key = "nodeType", value = "messaging", effect = "NO_EXECUTE" },
      { key = "serviceClass", value = "prod10k", effect = "NO_EXECUTE" },
    ]
  },
  prod100k = { ... },
  monitoring = { ... }
}
```

- **Node groups** define worker pools for workloads.
- **system**: Default system nodes for cluster services
- **prod10k / prod100k**: Specialized Solace messaging nodes with labels & taints
- **monitoring**: Dedicated nodes for monitoring workloads (e.g., Prometheus, Grafana)

<div style="background-color: #FFF9C4; padding: 10px; border-radius: 5px;">

> ⚠️ **Note:** Solace has specific requirements for node group sizing, instance types. These must be followed as per Solace guidelines to ensure proper message broker performance and high availability.

</div>



## 6. Cluster Add-ons(Toggles)

```hcl
bootstrap_cluster = {
  enable                          = true
  create_ingress_controller       = true
  create_cluster_autoscaler       = true
  create_metrics_server           = true
  create_external_dns             = true
  create_otel_collector           = true
  create_dynatrace                = true
  create_keda                     = true
  create_aws_secret_config_plugin = false
  create_kyverno                  = true
  create_wiz                      = true
  create_harness_ccm              = true
  create_solace_mca               = true
  external_dns_route53_zone_name  = "dev-ma.eim.aws.ual.com"
}
```

This part of the `eks_config.bootstrap_cluster` module controls additional cluster features.  

All the functions like ingress controller, cluster autoscaler, metrics server, external DNS, Dynatrace, KEDA, Kyverno, Wiz, Harness CCM, Solace MCA, and others will be **enabled automatically** based on the user’s needs if the corresponding value is set to `true`.

---

### 🧩 Sample `pipeline_input.json` Fields for Solace

| Field                        | Required | Type    | Description                                     | Example Value                                |
|------------------------------|----------|---------|-------------------------------------------------|----------------------------------------------|
| `domain`                     | ✅       | String  | Domain the application/service belongs to       | `platformengineering`                        |
| `appci`                      | ✅       | String  | AppCI Identifier                                | `eim`                                        |
| `account_id`                 | ✅       | String  | AWS Account ID                                  | `455037549951`                               |
| `region`                     | ✅       | String  | AWS Region                                      | `us-east-1`                                  |
| `email_distribution`         | ✅       | String  | Email DL for pipeline notifications             | `jawad.yousoufi@united.com`                |
| `terraform_refresh`           | ⛔       | Boolean | Force Terraform state refresh before deployment | `false`                                      |
| `terraform_module_version`    | ✅       | Map     | Solace Terraform module to use (key: `solace`) | `{ "solace": "solace-mca" }`                 |
| `terraform_version`           | ✅       | String  | Terraform version to run with pipeline          | `1.12.0`                                     |

---

### 📘 Example JSON

```json
{
  "environments": {
    "dev": {
      "domain": "platformengineering",
      "appci": "eim",
      "account_id": "455037549951",
      "region": "us-east-1",
      "email_distribution": "jawad.yousoufi@united.com",
      "terraform_refresh": false,
      "terraform_module_version": {
        "solace": "solace-mca"
      },
      "terraform_version": "1.12.0"
    }
  }
}
```

---

### ✅ Step 5: Verify Harness Project Creation

After updating the pipeline-input.json and solace.auto.tfvars files, the automation should trigger the creation of your Harness pipeline and associate it with the correct project.
✅ Go to the Harness UI and check if your project and pipeline have been successfully created.

**Example** :
![Verify](../solace/Images/Screenshot 2025-10-02 at 1.10.31 PM.png)

>Note:
>If the project or pipeline is not visible:<br>

> - Double-check that the HARNESS_ORG_IDENTIFIER in README.md is correct<br>
> - Make sure the GitHub repository name follows the required naming convention<br>
> - Check the logs of your GitHub actions pipeline

---

### ▶️ Step 6: Pipeline Trigger (via Harness UI)

When executing the pipeline from Harness:

1. Navigate to the pipeline in your Harness project.
2. Click **Run Pipeline**.
3. From the environment dropdown (or variable list), **select the environment** you want to deploy to.
4. Copy and paste the **auto.tfvars** path from your repo, and make sure you select the **correct environment** for creation.
5. Click **Run Pipeline**.

🖼️ **Example UI Screenshot:**  

![Select Environment](../solace/Images/Screenshot 2025-10-16 at 11.35.34 AM.png)

✅ **Note:**  
Each environment should have:<br>
- A matching `solace.auto.tfvars` file under the correct path (e.g., `dev/auto.tfvars`, `qa/auto.tfvars` etc)<br>
- Accurate values in `pipeline_input.json` for safe and successful deployment

---
## Creating a Second EKS Cluster and Solace Broker from the same repo

**⚠️ Attention:** Adding another EKS cluster using the same repo is **not generally recommended**, but it may be required in some scenarios. 

### Steps

1. Under `iac_tf/solace`, create a new folder for the new AppCI.  
2. Inside the new AppCI folder, create a separate folder for each environment.  
3. Each environment folder must have its own `auto.tfvars`.  
4. Update your `auto.tfvars` accordingly based on the AppCI.  

### Example

![Example Repository Structure](../solace/Images/Screenshot 2025-10-16 at 11.48.59 AM.png)


!!! info "Need Help?"
    For detailed guidance, troubleshooting steps, and best practices, please visit the  
    [FAQ Section](../../faq-issues.md) or [Troubleshooting Guide](../../troubleshooting-guide.md).
    