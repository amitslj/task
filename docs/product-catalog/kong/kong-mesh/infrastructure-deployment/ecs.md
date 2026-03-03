# 🚀 Kong Mesh CI/CD Pipeline on ECS (1-Click Deployment)

## 🧾 Overview

This document provides a step-by-step guide for deploying the **Kong Mesh** on **AWS ECS Fargate** using a fully automated **1-click deployment pipeline**.

The pipeline is:<br>
- 🔁 **Reusable** across multiple applications<br>
- 🔧 **Extensible** for future enhancements<br>
- ⚙️ **Integrated** with GitHub Actions and Harness for seamless automation

Deployment automation is triggered by changes in the `.harness` folder, with **Harness** managing the pipeline orchestration and **Terraform** handling infrastructure provisioning.

> 🔍 This guide is **focused exclusively on ECS Mesh** setup.  
> Other patterns such as ECS Mesh or EKS deployments will be covered in separate documents.


> **Note:** All steps outlined below will be fully automated using the Developer Portal (IDP) workflow, eliminating the need for manual configuration by application teams.

---
!!! note "Before You Start Onboarding:"

    - We highly recommend reviewing and completing all steps in the [Pre-requisite Guide](../pre-requisite.md) before proceeding. 
    - This ensures a smooth onboarding experience and prevents common setup issues.

---

## 👣 Onboarding Steps for New Application Teams

### ✅ Step 1: Create Your AppCI GitHub Repository

Use the **provided template repo** to create your AppCI repo. This guarantees the correct folder structure.

⚠️ **Do not create the repo manually!** It will break folder conventions.

👉 [Click here to create your repo using the template](https://github.com/new?owner=United-Airlines-Org&template_name=ual-kong-default-structure-template&template_owner=United-Airlines-Org)

---

### ✅ Step 2: Update Environment Config Files (`pipeline_input.json` & `kong.auto.tfvars`)

> **📝 Note:**  
> As a best practice, please use **lowercase letters** for all input values such as domain names, app identifiers, tags, and environment keys in configuration files like `kong.auto.tfvars` and `pipeline_input.json`.  
> This helps maintain consistency and prevents issues in case-sensitive systems.

!!! info "📚 Need Infra Examples?"
    For comprehensive `kong.auto.tfvars` configuration examples covering different deployment scenarios, see:
    
    **[ECS Auto.tfvars Infra Examples →](../examples/ecs-autotfvars-examples.md)**
    
    This page includes examples for:
    
    - Single Zone deployments
    - Delegated Gateway configurations
    - Multi-Zone setups (single and multiple regions)
    - Pre-existing cluster deployments

To deploy your application using the **ECS Kong Mesh** setup, you must update two key configuration files with your environment-specific values.

### 📂 Folder Structure

Your files will live under the following path in your GitHub repository:

```plaintext
iac_tf/
└── kong/
    └── ecs/
        └── {{appci}}-kong-mesh/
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
> As this setup is specifically for **ECS Gateway**, ensure you're modifying the files under the correct environment folder accordingly.

!!! tip "**📁 pipeline_input.json**"

    > In pipeline_input.json, below example is for setting up Gateway control plane and also deploying data plane
    > ![Gateway SetUp Only](../../Images/476E84AC-EF4E-4EBD-8CCE-0EF071F76F1D.jpeg)


  [single language per document]: https://www.w3.org/International/questions/qa-html-language-declarations.en#attributes
  [language selector]: #site-language-selector
  [Unicode-aware slug function]: extensions/python-markdown.md#toc-slugify

!!! tip "**📁 kong.auto.tfvars**"

    > ![Gateway Auto TFVARS](../../Images/8C0483B2-75B0-4093-9911-911160C142AF.jpeg)


  [single language per document]: https://www.w3.org/International/questions/qa-html-language-declarations.en#attributes
  [language selector]: #site-language-selector
  [Unicode-aware slug function]: extensions/python-markdown.md#toc-slugify

---
!!! tip "Dynatrace API Token Configuration"
    Add the `dt_api_token` variable in your tfvars file to use your AppCI-specific Dynatrace token (please look into [Pre-requisite Guide](../pre-requisite.md) for more info):

    - For dev, qa, stg environments: `dt_api_token = "dt-api-token-nonprod"`
    - For production environment: `dt_api_token = "dt-api-token-prod"` add the following configuration:

    ```hcl
    common = {
      env                  = "stg"
      is_micro_aws_account = true
      tech_area           = "OperationsTechnology"
      app_ci              = "dxo"
      region              = "us-east-1"
      dt_api_token        = "dt-api-token-nonprod"    # Use this for dev, qa, stg environments
      # dt_api_token      = "dt-api-token-prod"       # Use this for production environment
    }
    ```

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
| `create_kong_mesh_controlplane` | ⛔ | Boolean | Create Kong Mesh Control Plane?                | `true`                                       |
| `create_kong_mesh_policy`  | ⛔       | Boolean | Create Kong Mesh policies?                      | `true`                                       |
| `deploy_kong_mesh_to_ecs`  | ⛔       | Boolean | Deploy Kong Mesh Dataplane to ECS?              | `true`                                       |
| `kong_mesh_dp_cert_dn`     | ⛔       | String  | Cert DN path for konnect Cert*(please look into No.8 FAQ (How to get the path of the Gateway or Konnect certificate?))*             | `\VED\Policy\...\konnect.dev...`         |
| `kong_mesh_policy_folder`  | ⛔       | String  | Folder for Kong Mesh policies                   | `dev/mesh_policy`                            |
| `terraform_tfvars`         | ✅       | String  | Path to Terraform .auto.tfvars file             | `iac_tf/kong/ecs/dxo-kong/dev/kong.auto.tfvars` |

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
deploy_kong_pipeline_ecs_mesh_input_set
```

6. You must enter the file path as it appears below: 
```
.input_sets/pipeline_input_set_ecs_mesh.yml
```
![File Path](../../Images/810E26C3-DDBC-410F-81B2-E2B32A915FE9.jpeg)
---

## 🚦 Pipeline Invocation Options

### ▶️ Option 1: Manual Execution

- Description: Manually trigger the pipeline via the Harness UI using the previously created Input Set.<br>
**Example:**

![ManualInput](../../Images/1A88C552-900A-42BB-B60A-E388ACAFF792.jpeg)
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
