# 🚀 Deploy Gateway Service (API OnBoarding 1-Click Deployment)

## 🧾 Overview

This document provides a step-by-step guide for deploying the **Gateway Services**, **Routes** & **Plugins** etc  using a fully automated **1-click deployment pipeline**.

The pipeline is:<br>

- 🔁 **Reusable** across multiple applications<br>
- 🔧 **Extensible** for future enhancements<br>
- ⚙️ **Integrated** with GitHub Actions and Harness for seamless automation

Deployment automation is triggered by changes in the `.harness` folder, with **Harness** managing the pipeline orchestration and **Terraform** handling infrastructure provisioning.

> 🔍 This guide is **focused exclusively OnBoarding Gateway Services** setup.  

> **Note:** All steps outlined below will be fully automated using the Developer Portal (IDP) workflow, eliminating the need for manual configuration by application teams.

---

!!! note "Pipeline Already Configured"

    For teams whose pipeline is already configured and the repository (`ual.iac-aws-<AppCI>`) exists for gateway infrastructure setup (using either the ECS or EKS gateway design pattern).

    Continue using your existing repository by following the required folder structure and updating the `pipeline_input.json` and `auto.tfvars` files as needed for each gateway service  
    This allows you to leverage your current Gateway Control Plane & Data Plane onboarding and reuse the existing pipeline—simply create a new input set for every gateway service.

### ✅ Step 1: Update Environment Config Files (`pipeline_input.json` & `auto.tfvars`)

> **📝 Note:**  
> As a best practice, please use **lowercase letters** for all input values such as domain names, app identifiers, tags, and environment keys in configuration files like `auto.tfvars` and `pipeline_input.json`.  
> This helps maintain consistency and prevents issues in case-sensitive systems.

To deploy your application using the **Gateway Service** setup, you must update two key configuration files with your environment-specific values.

### 📂 Folder Structure

Your files will live under the following path in your GitHub repository:

```plaintext
iac_tf/
└── kong/
    └── gateway-service/
        └── sample-services/
            ├── dev/
            │   └── auto.tfvars
            ├── prd/
            │   └── auto.tfvars
            ├── qa/
            │   └── auto.tfvars
            ├── stg/
            │   └── auto.tfvars
            └── pipeline_input.json
```

> If you want to deploy to **qa**, **stg**, or **prd**, make sure to:
>
> - Update the `auto.tfvars` file under the respective environment folder.
> - Update the `pipeline_input.json` file with the corresponding environment-specific values.
>
> Both of these files are located in your newly created GitHub repository.
> As this setup is specifically for **Gateway Services OnBoarding**, ensure you're modifying the files under the correct environment folder accordingly.

!!! tip "**📁 pipeline_input.json**"

    > In pipeline_input.json, below example is for setting up Gateway control plane and also deploying data plane
    > ![Gateway SetUp Only](../../Images/9C97F485-632F-4D22-9260-A7664646A04D.jpeg)

!!! tip "**📁 auto.tfvars**"

    > Use this guide to fully configure your Kong Gateway service, including:<br>
    > - Common settings<br>
    > - Service and upstream definitions<br>
    > - Routes<br>
    > - Consumers and consumer groups<br>
    > - Plugins<br>
    > - Advanced features like certificates and SNIs<br>

    > <small><strong>👉 [Kong Gateway Service Onboarding Configuration Guide](../../kong/api-onboarding//gateway-service-config.md)</strong></small>

!!! tip "**📁 kong.auto.tfvars**"

    > ![Gateway Auto TFVARS](../../Images/0FFD6B40-1E13-40C9-80C5-147E9D63134D.jpeg)

### 🧩 Sample `pipeline_input.json` Fields

| Field                        | Required | Type    | Description                                     | Example Value                                |
|-----------------------------|----------|---------|-------------------------------------------------|----------------------------------------------|
| `domain`                    | ✅       | String  | Domain the service belongs to                   | `operationstechnology`                       |
| `appci`                     | ✅       | String  | AppCI Identifier                                | `dxo`                                        |
| `account_id`                | ✅       | String  | AWS Account ID                                  | `302263044255`                               |
| `region`                    | ✅       | String  | AWS Region                                      | `us-east-1`                                  |
| `environment`              | ✅       | String  | Deployment Environment                          | `dev`                                        |
| `deploy_gateway_services` | ⛔ | Boolean | Deploy Gateway Services            | `true`                                       |
| `terraform_tfvars` | ⛔     | Boolean | Enter the Path of your tfvars file           | `iac_tf/kong/gateway-service/sample-services/dev/auto.tfvars`                                       |
| `terraform_module`         | ✅       | String  | Module name (It will be constant)             | `gateway-service` |
| `email_distribution`       | ✅       | String  | Email DL for pipeline alerts                    | `YourTeamEmail@united.com`                   |

---

### 🏗️ Managing Multiple Gateway Services & Input Sets

If your application requires onboarding **multiple gateway services** (for example, `abc-services` and `xyz-services`), you can organize and automate deployments for each service by following a structured folder and input set approach.

### 📁 Recommended Folder Structure

Organize each gateway service under its own folder within `gateway-service`. Each service folder should contain environment-specific configuration files and its own `pipeline_input.json`:

```plaintext
iac_tf/
└── kong/
  └── gateway-service/
    ├── abc-services/
    │   ├── dev/
    │   │   └── auto.tfvars
    │   ├── qa/
    │   │   └── auto.tfvars
    │   ├── stg/
    │   │   └── auto.tfvars
    │   ├── prd/
    │   │   └── auto.tfvars
    │   └── pipeline_input.json
    ├── xyz-services/
    │   ├── dev/
    │   │   └── auto.tfvars
    │   ├── qa/
    │   │   └── auto.tfvars
    │   ├── stg/
    │   │   └── auto.tfvars
    │   ├── prd/
    │   │   └── auto.tfvars
    │   └── pipeline_input.json
    └── sample-services/
        ├── dev/
        │   └── auto.tfvars
        ├── qa/
        │   └── auto.tfvars
        ├── stg/
        │   └── auto.tfvars
        ├── prd/
        │   └── auto.tfvars
        └── pipeline_input.json
```

### 🧩 Creating & Maintaining Multiple Input Sets in Harness

For each gateway service, you should create a **dedicated Input Set** in Harness. This allows you to deploy each service independently, using its own configuration.

#### Steps

**Add the Input Set YAML file in your repository:**

- In your GitHub repo, navigate to the `.input_sets` folder.
- Create a new YAML file for your gateway service, for example:  
    `pipeline_input_set_gateway_abc_service.yml`
- If you want to create another input set for a different service, copy the file and update `abc` to `xyz` (or your service name) in the filename and content.

**Update the YAML content as shown below:**

- Change the `name`, `identifier`, and `description` fields to match your service.
- Update the `pipeline_input` variable to point to the correct path for your service’s `pipeline_input.json` file (e.g., `iac_tf/kong/gateway-service/abc-services/pipeline_input.json`).

#### Example Input Set YAML for `abc-services`

  ```yaml
  inputSet:
    name: deploy_kong_pipeline_gateway_abc_service_input_set
    identifier: deploy_kong_pipeline_gateway_abc_service_input_set
    orgIdentifier: OperationsTechnology
    projectIdentifier: ESD
    description: abc-service
    pipeline:
      identifier: operationsTechnology_esd_deploy_kong
      properties:
        ci:
          codebase:
            depth: 0
            build:
              type: branch
              spec:
                branch: <+trigger.branch>
      template:
        templateInputs:
          variables:
            - name: environment
              type: String
              value: <+input>.default(dev).allowedValues(dev,qa,stg,prd)
            - name: repo_name
              type: String
              value: ual.iac-kong-esd
            - name: service_name
              type: String
              value: none
            - name: pipeline_input
              type: String
              value: iac_tf/kong/gateway-service/abc-services/pipeline_input.json
            - name: terraform_tfvars
              type: String
              value: none
  ```

#### Example Input Set YAML for `xyz-services`

  ```yaml
  inputSet:
    name: deploy_kong_pipeline_gateway_xyz_service_input_set
    identifier: deploy_kong_pipeline_gateway_xyz_service_input_set
    orgIdentifier: OperationsTechnology
    projectIdentifier: ESD
    description: xyz-service
    pipeline:
      identifier: operationsTechnology_esd_deploy_kong
      properties:
        ci:
          codebase:
            depth: 0
            build:
              type: branch
              spec:
                branch: <+trigger.branch>
      template:
        templateInputs:
          variables:
            - name: environment
              type: String
              value: <+input>.default(dev).allowedValues(dev,qa,stg,prd)
            - name: repo_name
              type: String
              value: ual.iac-kong-esd
            - name: service_name
              type: String
              value: none
            - name: pipeline_input
              type: String
              value: iac_tf/kong/gateway-service/xyz-services/pipeline_input.json
            - name: terraform_tfvars
              type: String
              value: none
  ```

  > **Tip:**  
  > For each new gateway service, repeat these steps—create a new YAML file, update the names and paths, and ensure the `pipeline_input` variable points to the correct `pipeline_input.json` for that service.

#### Deploying Multiple Services

- When triggering a deployment (manually or via webhook), **select the Input Set** corresponding to the gateway service you want to deploy.
- This ensures the pipeline uses the correct configuration for each service and environment.

> **Tip:**  
> Keeping each service’s configuration isolated makes it easier to manage updates, rollbacks, and troubleshooting.

---

### ✅ Step 2: Create Input Set in Harness

Once your Harness pipeline is created (as outlined in the earlier steps), the next step is to configure an Input Set that links your pipeline with the correct deployment inputs.

🛠️ Steps to Create an Input Set:

1. Log in to Harness UI.
2. Navigate to your pipeline under the appropriate **Harness Organization** and **Project**.
3. Go to the **Input Sets** tab.
![Inputsetname](../../Images/inputsetname.jpeg)
4. Click **➕ New Input Set → Import from Git**.
![Import Git](../../Images/importgit.jpeg)

5. #### Input Set Name

✅ Make sure the input set name matches the `identifier` field in your corresponding input set YAML.

For example:

**For `abc-services`, use:**

  ```
  deploy_kong_pipeline_gateway_abc_service_input_set
  ```

**For `xyz-services`, use:**

  ```
  deploy_kong_pipeline_gateway_xyz_service_input_set
  ```

✅  You must enter the inputsetfile path, based on the service you are onboarding:

**For `abc-services`:**

  ```
  .input_sets/pipeline_input_set_gateway_abc_service.yml
  ```

**For `xyz-services`:**

  ```
  .input_sets/pipeline_input_set_gateway_xyz_service.yml
  ```

Make sure to use the correct file path for the input set YAML corresponding to your gateway service.

![File Path](../../Images/53B8E1F1-CE23-4F0F-9D39-739B9CE1E2FC.jpeg)

---

## 🚦 Pipeline Invocation Options

### ▶️ Option 1: Manual Execution

- Description: Manually trigger the pipeline via the Harness UI using the previously created Input Set.<br>
**Example:**

![ManualInput](../../Images/64229EE4-30A9-45DB-8474-27F7909BE436.jpeg)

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
(Under the Input Set section, select the one you created earlier: For example, deploy_kong_pipeline_ecs_gateway_input_set)
![ManualRun](../../Images/webhookfinal.jpeg)

✅ Finalize by clicking **Create Trigger**.

---

## 🌐 Triggering Different Environments (dev, qa, stg, prd)

To deploy your service to different environments (e.g., `dev`, `qa`, `stg`, `prd`), follow the steps below:

### 🔄 Step 1: Update `pipeline_input.json`

Update the `pipeline_input.json` file with the appropriate values for your target environment.

📁 **Sample Reference:**  
[pipeline_input.json](https://github.com/United-Airlines-Org/ual-kong-default-structure-template/blob/main/iac_tf/kong/ecs/%7B%7Bappci%7D%7D-kong-gateway/pipeline_input.json)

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
!!! info "Need Help?"
    For detailed guidance, troubleshooting steps, and best practices, please visit the  
    [FAQ Section](../../kong/faq-issues.md) or [Troubleshooting Guide](../../kong/troubleshooting-guide.md).
