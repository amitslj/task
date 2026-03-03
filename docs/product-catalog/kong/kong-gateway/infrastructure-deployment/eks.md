# 🚀 Kong Gateway CI/CD Pipeline on EKS (1-Click Deployment)

## 🧾 Overview

This document provides a step-by-step guide for deploying the **Kong Gateway** on **EKS** using a fully automated **1-click deployment pipeline**.

The pipeline is:<br>
- 🔁 **Reusable** across multiple applications<br>
- 🔧 **Extensible** for future enhancements<br>
- ⚙️ **Integrated** with GitHub Actions and Harness for seamless automation

Deployment automation is triggered by changes in the `.harness` folder, with **Harness** managing the pipeline orchestration and **Terraform** handling infrastructure provisioning.

> 🔍 This guide is **focused exclusively on EKS Gateway** setup.  
> Other patterns such as ECS Mesh or EKS deployments will be covered in separate documents.


> **Note:** All steps outlined below will be fully automated using the Developer Portal (IDP) workflow, eliminating the need for manual configuration by application teams.

---
!!! note "Before You Start Onboarding:"

    - We highly recommend reviewing and completing all steps in the [Pre-requisite Guide](../pre-requisite.md) before proceeding. 
    - This ensures a smooth onboarding experience and prevents common setup issues.

---

## 👣 Onboarding Steps for New Application Teams

### ✅ Step 1: Create Your AppCI GitHub Repository Using IDP Workflow

Use the **IDP Workflow** to create your AppCI repo. 
This guarantees the correct folder structure.

⚠️ **Do not create the repo manually!** It will break folder conventions.

!!! tip "**[Click here to create your repo using the idp workflow](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/idp/create/templates/account/Step3KongOnboardingRepositoryCreation)**"

  [single language per document]: https://www.w3.org/International/questions/qa-html-language-declarations.en#attributes
  [language selector]: #site-language-selector
  [Unicode-aware slug function]: extensions/python-markdown.md#toc-slugify
---

!!! info "Need Help?"
    For detailed guidance on repo bootstrapping with screenshots. Follow this section in [Repo Bootstrapping](http://platform.ual.com/product-catalog/kong/faq-issues/#1-how-to-create-a-repo-bootstrapping-through-idp).
    

---

### ✅ Step 2: Update Environment Config Files (`pipeline_input.json` & `kong.auto.tfvars`)

> **📝 Note:**  
> As a best practice, please use **lowercase letters** for all input values such as domain names, app identifiers, tags, and environment keys in configuration files like `kong.auto.tfvars` and `pipeline_input.json`.  
> This helps maintain consistency and prevents issues in case-sensitive systems.


To deploy your application using the **EKS Kong Gateway** setup, you must update two key configuration files with your environment-specific values.

### 📂 Folder Structure

Your files will live under the following path in your GitHub repository:

```plaintext
iac_tf/
└── kong/
    └── eks/
        └── {{appci}}-kong-gateway/
            ├── dev/
            │   └── kong.auto.tfvars
            ├── prd/
            │   └── kong.auto.tfvars
            ├── qa/
            │   └── kong.auto.tfvars
            ├── stg/
            │   └── kong.auto.tfvars
            └── pipeline_input.json
```

> If you want to deploy to **qa**, **stg**, or **prd**, make sure to:
> - Update the `kong.auto.tfvars` file under the respective environment folder.
> - Update the `pipeline_input.json` file with the corresponding environment-specific values.
>
> Both of these files are located in your newly created GitHub repository.
> As this setup is specifically for **EKS Gateway**, ensure you're modifying the files under the correct environment folder accordingly.

!!! tip "**📁 pipeline_input.json**"

    > In pipeline_input.json, below example is for setting up Gateway control plane and also deploying data plane
    > ![Gateway SetUp Only](../../Images/068B00BA-3391-4E1F-9A59-C930C152D090.jpeg)

    > **Note:**  
    > When you set `"multi_region": true` in your `pipeline_input.json` file for **stg** or **prd** environments, the pipeline will automatically create a Disaster Recovery (DR) configuration. 


  [single language per document]: https://www.w3.org/International/questions/qa-html-language-declarations.en#attributes
  [language selector]: #site-language-selector
  [Unicode-aware slug function]: extensions/python-markdown.md#toc-slugify

---
!!! tip "**📁 kong.auto.tfvars**"

    > ![Gateway Auto TFVARS](../../Images/6923C942-4F49-490A-8850-A1C0BCB0AC57.png)

!!! tip "Dynatrace API Token Configuration"
    Add the `dt_api_token` variable in your tfvars file to use your AppCI-specific Dynatrace token (please look into [Pre-requisite Guide](../pre-requisite.md) for more info):

    - For dev, qa, stg environments: `dt_api_token = "dt-api-token-nonprod"`
    - For production environment: `dt_api_token = "dt-api-token-prod"`


  [single language per document]: https://www.w3.org/International/questions/qa-html-language-declarations.en#attributes
  [language selector]: #site-language-selector
  [Unicode-aware slug function]: extensions/python-markdown.md#toc-slugify
    
    For disaster recovery, ensure your `kong.auto.tfvars` file in the **stg** and **prd** folders includes the multi-region configuration as shown below.

    **For Disaster Recovery (DR) setup:**  
    Please double-check that your `kong.auto.tfvars` file for **stg** and **prd** environments includes the following configuration under the `common` section:

    ```hcl
    common  = {
      env                  = "stg"
      is_micro_aws_account = true
      tech_area            = "OperationsTechnology"
      app_ci               = "dxo"
      region               = "us-east-1"
      dt_api_token        = "dt-api-token-nonprod"    # Use this for dev, qa, stg environments
      # dt_api_token      = "dt-api-token-prod"       # Use this for production environment

      ## 🚨 Enable this if you want to deploy Kong Gateway in a replica region for disaster recovery 🚨
      enable_multi_region  = true
      replica_region       = "us-east-2"
    }
    ```

> **Note:**  
> The above configuration enables multi-region deployment for disaster recovery (DR).  
> - Ensure `enable_multi_region` is set to `true`.
> - Set `replica_region` according to your DR requirements.

---
!!! warning "No `stg` Environment? Set Up DR in `qa` Instead!"

    - If you do **not** have a `stg` (staging) environment, please configure **Disaster Recovery (DR)** in your `qa` environment instead.  
    - Update both your `pipeline_input.json` and `kong.auto.tfvars` files accordingly to reflect this setup.

---

### 🧩 Sample `pipeline_input.json` Fields

| Field                        | Required | Type    | Description                                     | Example Value                                |
|-----------------------------|----------|---------|-------------------------------------------------|----------------------------------------------|
| `domain`                    | ✅       | String  | Domain the service belongs to                   | `operationstechnology`                       |
| `appci`                     | ✅       | String  | AppCI Identifier                                | `dxo`                                        |
| `account_id`                | ✅       | String  | AWS Account ID                                  | `302263044255`                               |
| `region`                    | ✅       | String  | AWS Region                                      | `us-east-1`                                  |
| `environment`              | ✅       | String  | Deployment Environment                          | `dev`                                        |
| `multi_region`             | ⛔       | Boolean | Multi-region setup (STG/PRD only)               | `false`                                      |
| `email_distribution`       | ✅       | String  | Email DL for pipeline alerts                    | `YourTeamEmail@united.com`                   |
| `create_kong_gateway_controlplane` | ⛔ | Boolean | Create Kong Gateway Control Plane?            | `true`                                       |
| `deploy_kong_gateway_to_eks` | ⛔     | Boolean | Deploy Kong Gateway Dataplane to EKS?           | `true`                                       |
| `kong_gw_dp_cert_dn`       | ⛔       | String  | mTLS Cert DN path for Konnect *(please look into No.8 FAQ (How to get the path of the Gateway or Konnect certificate?))*                        | `\\VED\\Policy\\...\\konnect.dev...`    |
| `terraform_tfvars`         | ✅       | String  | Path to Terraform .auto.tfvars file             | `iac_tf/kong/eks/dxo-kong/dev/kong.auto.tfvars` |


#### Kong Gateway Deployment Variables (EKS)

Below is a reference table for key variables used in Kong Gateway deployment on EKS. These can be set in your configuration files as needed:

| Variable Path | Description | Required |
|--------------|-------------|----------|
| deploy_kong_gateway.gateway.create | Controls whether to deploy Kong Gateway on EKS. Default: false | No |
| deploy_kong_gateway.gateway.cluster_name | Name of the EKS cluster where Gateway will be deployed | No |
| deploy_kong_gateway.gateway.cluster_name_replica | Name of the replica EKS cluster for Gateway deployment | No |
| deploy_kong_gateway.gateway.cert_domain | Domain for the Gateway certificates | No |
| deploy_kong_gateway.gateway.min_replicas | Minimum number of Gateway replicas. Default: 1 | No |
| deploy_kong_gateway.gateway.max_replicas | Maximum number of Gateway replicas. Default: 5 | No |
| deploy_kong_gateway.gateway.cpu_utilization | Target CPU utilization for autoscaling. Default: 75 | No |
| deploy_kong_gateway.gateway.resources.requests.cpu | CPU request for Gateway pods. Default: "1" | No |
| deploy_kong_gateway.gateway.resources.requests.memory | Memory request for Gateway pods. Default: "2Gi" | No |
| deploy_kong_gateway.gateway.resources.limits.cpu | CPU limit for Gateway pods. Default: "2" | No |
| deploy_kong_gateway.gateway.resources.limits.memory | Memory limit for Gateway pods. Default: "4Gi" | No |
| deploy_kong_gateway.gateway.additional_nlb_security_group | Additional security groups for NLB. Default: [] | No |
| deploy_kong_gateway.gateway.additional_nlb_security_group_replica | Additional security groups for replica NLB. Default: [] | No |
| deploy_kong_gateway.gateway.route53_config.zone_id | Route53 zone ID. Default: null | No |
| deploy_kong_gateway.gateway.route53_config.zone_name | DNS zone name | No |
| deploy_kong_gateway.gateway.route53_config.record_name | Name for the DNS record | No |

---

### ✅ Step 3: Verify Harness Project Creation

After updating the pipeline-input.json and kong.auto.tfvars files, the automation should trigger the creation of your Harness pipeline and associate it with the correct project.
✅ Go to the Harness UI and check if your project and pipeline have been successfully created.

**Example** :
![Verify](../../Images/verifypipeline.jpeg)

>Note:
>If the project or pipeline is not visible:<br>

> - Double-check that the HARNESS_ORG_IDENTIFIER in README.md is correct<br>
> - Make sure the GitHub repository name follows the required naming convention<br>
> - Check the logs of your GitHub actions pipeline

---

### ✅ Step 4: Create Input Set in Harness

Once your Harness pipeline is created (as outlined in the earlier steps), the next step is to configure an Input Set that links your pipeline with the correct deployment inputs.

🛠️ Steps to Create an Input Set:

1. Log in to Harness UI.
2. Navigate to your pipeline under the appropriate **Harness Organization** and **Project**.
3. Go to the **Input Sets** tab.
![Inputsetname](../../Images/inputsetname.jpeg)
4. Click **➕ New Input Set → Import from Git**.
![Import Git](../../Images/importgit.jpeg)

5. #### Input Set Name:
✅ You must name the input set exactly as:
```
deploy_kong_pipeline_eks_gateway_input_set
```

6. Manually enter the file path as it appears in your GitHub repository: 
```
.input_sets/pipeline_input_set_eks_gateway.yml
```
![File Path](../../Images/69346A39-62E1-481C-9DC3-34BD28084620.jpeg)
---

## 🚦 Pipeline Invocation Options

### ▶️ Option 1: Manual Execution

- Description: Manually trigger the pipeline via the Harness UI using the previously created Input Set.<br>
**Example:**

![ManualInput](../../Images/EBE79BD2-A673-4685-B260-395770BD67C7.jpeg)
- **Click RUN pipeline**
---

### 🔁 Option 2: Git Webhook Trigger

**Description**: <br>

- Webhooks are typically used to automate deployments based on Git events (e.g., pushes, PRs, tags).<br>
- They rely on the predefined Input Set to supply values at runtime.

🛠️ Setup Steps:

**Configuration Steps**:

1. Go to your pipeline in Harness.

2. Navigate to the Triggers tab.

3. Click ➕ New Trigger.

4. Select GitHub as the trigger source.

5. Provide a Trigger Name (e.g., push_trigger).

6. Choose your GitHub Connector to link to the repository.

7. Select the event type — e.g., Push (you can modify later to support Pull Requests, Tags, etc.).

8. Choose or create a GitHub Token Secret for authentication.

   ![webhook](../../Images/webhook.jpeg)
9. Continue to Configure Changed Files Filter
   ![ManualRun](../../Images/manualrun.jpeg)
10. To start simple, target changes to the dev folder or file. Example configuration:
![ManualRun](../../Images/webhookfilter.jpeg)
11. Link the trigger to the pipeline and assign the Input Set to be used 
(Under the Input Set section, select the one you created earlier: For example, deploy_kong_mesh_pipeline_input_set)
![ManualRun](../../Images/webhookfinal.jpeg)

✅ Finalize by clicking **Create Trigger**.

---
## 🌐 Triggering Different Environments (dev, qa, stg, prd)

To deploy your service to different environments (e.g., `dev`, `qa`, `stg`, `prd`), follow the steps below:

### 🔄 Step 1: Update `pipeline_input.json`

Update the `pipeline_input.json` file with the appropriate values for your target environment.

📁 **Sample Reference:**  
[pipeline_input.json](https://github.com/United-Airlines-Org/ual-kong-default-structure-template/blob/main/iac_tf/kong/ecs/%7B%7Bappci%7D%7D-kong/pipeline_input.json)

---

### ▶️ Step 2: Manual Pipeline Trigger (via Harness UI)

When executing the pipeline **manually** from Harness:

1. Navigate to the pipeline in your Harness project.
2. Click **Run Pipeline**.
3. Choose the correct **Input Set**.
4. From the environment dropdown (or variable list), **select the environment** you want to deploy to.
5. Click **Run**.

🖼️ **Example UI Screenshot:**  

![Select Environment](../../Images/env.jpeg)

✅ **Note:**  
Each environment should have:<br>
- A matching `kong.auto.tfvars` file under the correct path (e.g., `dev/kong.auto.tfvars`, `qa/kong.auto.tfvars` etc)<br>
- Accurate values in `pipeline_input.json` for safe and successful deployment

---

## 🚀 Next Steps: Onboarding Your API or Gateway Service

Once the above configuration is complete, proceed to onboard your API or gateway service.

For detailed instructions, see the [Kong Gateway API Onboarding Guide](../../../kong/api-onboarding/api-onboarding.md).

---
!!! info "Need Help?"
    For detailed guidance, troubleshooting steps, and best practices, please visit the  
    [FAQ Section](../../faq-issues.md) or [Troubleshooting Guide](../../troubleshooting-guide.md).