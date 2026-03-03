
# 🚀 Kong Gateway CI/CD Pipeline on ECS (1-Click Deployment)

## 🧾 Overview

This document provides a step-by-step guide for deploying the **Kong Gateway** on **AWS ECS Fargate** using a fully automated **1-click deployment pipeline**.

The pipeline is:<br>
- 🔁 **Reusable** across multiple applications<br>
- 🔧 **Extensible** for future enhancements<br>
- ⚙️ **Integrated** with GitHub Actions and Harness for seamless automation

Deployment automation is triggered by changes in the `.harness` folder, with **Harness** managing the pipeline orchestration and **Terraform** handling infrastructure provisioning.

> 🔍 This guide is **focused exclusively on ECS Gateway** setup.  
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
    

### ✅ Step 2: Update Environment Config Files (`pipeline_input.json` & `kong.auto.tfvars`)

> **📝 Note:**  
> As a best practice, please use **lowercase letters** for all input values such as domain names, app identifiers, tags, and environment keys in configuration files like `kong.auto.tfvars` and `pipeline_input.json`.  
> This helps maintain consistency and prevents issues in case-sensitive systems.


To deploy your application using the **ECS Kong Gateway** setup, you must update two key configuration files with your environment-specific values.

### 📂 Folder Structure

Your files will live under the following path in your GitHub repository:

```plaintext
iac_tf/
└── kong/
    └── ecs/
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
> As this setup is specifically for **ECS Gateway**, ensure you're modifying the files under the correct environment folder accordingly.

!!! tip "**📁 pipeline_input.json**"

    > In pipeline_input.json, below example is for setting up Gateway control plane and also deploying data plane
    > ![Gateway SetUp Only](../../Images/0D564611-D215-485B-8662-B744551D2218.jpeg)


    > **Note:**  
    > When you set `"multi_region": true` in your `pipeline_input.json` file for **stg** or **prd** environments, the pipeline will automatically create a Disaster Recovery (DR) configuration.  
   
  [single language per document]: https://www.w3.org/International/questions/qa-html-language-declarations.en#attributes
  [language selector]: #site-language-selector
  [Unicode-aware slug function]: extensions/python-markdown.md#toc-slugify

!!! tip "**📁 kong.auto.tfvars**"

    > ![Gateway Auto TFVARS](../../Images/B7083229-1716-49D0-8761-99C4F24BC99C.jpeg)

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
| `multi_region`             | ⛔       | Boolean | Multi-region setup (STG/PRD TRUE only)               | `false`                                      |
| `email_distribution`       | ✅       | String  | Email DL for pipeline alerts                    | `YourTeamEmail@united.com`                   |
| `create_kong_gateway_controlplane` | ⛔ | Boolean | Create Kong Gateway Control Plane?            | `true`                                       |
| `deploy_kong_gateway_to_ecs` | ⛔     | Boolean | Deploy Kong Gateway Dataplane to ECS?           | `true`                                       |
| `kong_gw_dp_cert_dn`       | ⛔       | String  | mTLS Cert DN path for Gateway *(please look into No.8 FAQ (How to get the path of the Gateway or Konnect certificate?))*                       | `\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\---\\Certs\\konnect.qa.esd.aws.ual.com`|
| `terraform_tfvars`         | ✅       | String  | Path to Terraform .auto.tfvars file             | `iac_tf/kong/ecs/dxo-kong/dev/kong.auto.tfvars` |


#### Kong Gateway Deployment Variables

Below is a reference table for key variables used in Kong Gateway deployment. These can be set in your configuration files as needed:

| Variable Path | Description | Required |
|--------------|-------------|----------|
| deploy_kong.gateway.create | Controls whether to deploy Kong Gateway. Default: true | No |
| deploy_kong.gateway.push_cert_to_acm | Controls whether to push SSL certificates to AWS Certificate Manager. Default: false | No |
| deploy_kong.gateway.name | Name identifier for the Kong Gateway deployment. Default: "kong-gw" | No |
| deploy_kong.gateway.s3_backup | Enables/disables S3 bucket creation for Kong configuration backups. Default: true | No |
| deploy_kong.gateway.acm_domain_override | Custom domain name for ACM certificate. If not set, uses gateway.<env>.<app-ci>.aws.ual.com. Default: null | No |
| deploy_kong.gateway.kms_config.kms_key_arn | Existing KMS key ARN for encryption. Default: null | No |
| deploy_kong.gateway.route53_config.create_route53_record | Controls DNS record creation. Default: true | No |
| deploy_kong.gateway.route53_config.zone_id | Route53 hosted zone ID. Default: null | No |
| deploy_kong.gateway.route53_config.zone_name | DNS zone name. Default: null | No |
| deploy_kong.gateway.route53_config.private_zone | Whether zone is private or public. Default: true | No |
| deploy_kong.gateway.ecs_lb_config.create_load_balancer | Controls creation of load balancer. Default: true | No |
| deploy_kong.gateway.ecs_lb_config.load_balancer_name | Name of the load balancer. Default: "gw" | No |
| deploy_kong.gateway.ecs_lb_config.internal | Whether the load balancer is internal. Default: true | No |
| deploy_kong.gateway.ecs_lb_config.load_balancer_type | Type of load balancer. Default: "network" | No |
| deploy_kong.gateway.ecs_lb_config.subnet_type | Subnet tier for load balancer placement. Default: "app" | No |
| deploy_kong.gateway.ecs_cluster_fargate_config.create | Controls ECS cluster creation. Default: true | No |
| deploy_kong.gateway.ecs_cluster_fargate_config.cluster_name | Name of the ECS cluster. Default: "kong-gw" | No |
| deploy_kong.gateway.ecs_cluster_fargate_config.create_cloudwatch_log_group | Creates CloudWatch log group. Default: true | No |
| deploy_kong.gateway.ecs_cluster_fargate_config.cloud_watch_log_group_retention_in_days | Log retention period in days. Default: 7 | No |
| deploy_kong.gateway.ecs_cluster_fargate_config.default_capacity_provider_use_fargate | Use Fargate as capacity provider. Default: true | No |
| deploy_kong.gateway.ecs_services.task_memory | Memory allocation (MB) for ECS tasks. Default: 8192 | No |
| deploy_kong.gateway.ecs_services.task_cpu | CPU units allocation for ECS tasks. Default: 4096 | No |
| deploy_kong.gateway.ecs_services.desired_count | Desired number of task instances. Default: 1 | No |
| deploy_kong.gateway.ecs_services.enable_execute_command | Enables ECS Exec for container access. Default: true | No |
| deploy_kong.gateway.ecs_services.launch_type | ECS launch type. Default: "FARGATE" | No |
| deploy_kong.gateway.ecs_services.assign_public_ip | Controls public IP assignment. Default: false | No |
| deploy_kong.gateway.ecs_services.network_mode | Container networking mode. Default: "awsvpc" | No |
| deploy_kong.gateway.ecs_services.enable_autoscaling | Enables service auto-scaling. Default: false | No |
| deploy_kong.gateway.ecs_services.autoscaling_min_capacity | Minimum auto-scaling capacity. Default: 1 | No |
| deploy_kong.gateway.ecs_services.autoscaling_max_capacity | Maximum auto-scaling capacity. Default: 10 | No |
| deploy_kong.gateway.kong_gw_get_control_plane.create | Controls control plane creation. Default: true | No |
| deploy_kong.gateway.kong_gw_get_control_plane.konnect_spat_access_token_secret_name | Secret name for Konnect SPAT token. Default: null | No |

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
deploy_kong_pipeline_ecs_gateway_input_set
```
6. You must enter the file path as it appears below: 
```
.input_sets/pipeline_input_set_ecs_gateway.yml
```
![File Path](../../Images/D6A0627D-E9B8-4EF8-AA91-966599595494.jpeg)
---

## 🚦 Pipeline Invocation Options

### ▶️ Option 1: Manual Execution

- Description: Manually trigger the pipeline via the Harness UI using the previously created Input Set.<br>
**Example:**

![ManualInput](../../Images/4AD09135-7EDE-442B-81F4-5C8079E55EBF.jpeg)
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

## 🚀 Next Steps: Onboarding Your API or Gateway Service

Once the above configuration is complete, proceed to onboard your API or gateway service.

For detailed instructions, see the [Kong Gateway API Onboarding Guide](../../../kong/api-onboarding/api-onboarding.md).

---

!!! info "Need Help?"
    For detailed guidance, troubleshooting steps, and best practices, please visit the  
    [FAQ Section](../../faq-issues.md) or [Troubleshooting Guide](../../troubleshooting-guide.md).
    