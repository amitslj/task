# EKS Infrastructure Setup for DevOps Platform

This documentation provides guidance on how to streamline and automate the deployment process for EKS cluster using the Harness [account level template](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/TerraformManagedEKS/template-studio/Pipeline?versionLabel=v1.3.0).

<br>

![EKS Architecture](media/eks_architecture_diagram.png)

<br>

## Prerequisites

- Ensure that the S3 backednd bucket is created to store the Terraform Statefile for the respective AppCI. You can do that by using the S3_check step in the template [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/TerraformManagedEKS/template-studio/Pipeline?versionLabel=v1.3.0).

- Make sure you have an AWS account-specific connector (via a specific HarnessCDDelegateRole) created for the respective AppCI under the project level 'Connectors' section. You can refer to the sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/Customer_Technology/projects/cvz/settings/connectors?searchTerm=aws-CustomerTechnology-CVZ&page=0).

<br>

![Connectors](media/connector-cvz.PNG)

<br>

- Ensure that the <b>Infrastructure Definition</b> is available under the Environments section, with infra-eks in all environments. You can check a sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/cd/orgs/Customer_Technology/projects/cvz/environments/qa/details?sectionId=INFRASTRUCTURE&page=0).

<br>

![Infrastructure Definition](media/infraeks.PNG)

<br>

- Make sure you have created the environments under the **Environments** section of the project. These should be selected while adding Overrides variables. The standard environment naming conventions are: dev, qa, stg, prd. You can refer to the sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/environments).

<br>

![Environments](media/environments.PNG)

<br>

- The environment setup is required to ensure seamless multi-environment deployment using the same pipeline. The use of environment variables improves the automation and helps drive best practice in the deployment lifecycle.
- Ensure that the environment-specific parameters are updated under the Overrides Section Global Environment Tab. Variables like delegate, account_id, DDAPIKey, etc., should be configured. For more information, refer to [Overrides | CVZ | Harness](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/cd/orgs/Customer_Technology/projects/cvz/serviceOverrides).

<br>

## Creating a New Pipeline

1. Navigate to the **Projects** in specific organization in Next Gen Harness.
2. Navigate to your organization. Select **Projects** and choose your respective project from the list below:
   ![Selecting Project](media/choosingproject.PNG)

3. Choose the option **Pipelines** on the left. Click on **Create a Pipeline** as shown below:
   ![Creating a Pipeline](media/creatingthenewpipeline.PNG)

4. In the Name field, provide the pipeline name as <b>"eks-terraform piepeline"</b> and click on "start with template".<br>
   Please note that it is mandatory for the pipeline name to be <b>"eks-terraform piepeline"</b> because the auto trigger is configured to target only pipelines with that name.<br>
   Create an entirely new pipeline even though the previous pipeline already exists for all appci for the uniformity of the name.
   ![Name the pipeline](media/eksstartwithtemplate.PNG).

5. Pull in the new template by typing the name **"Terraform-Managed-EKS"** in the search box.

6. Select the "Always use the stable version" from the Version Label and click on the "Use Template" option.
   **Note:** It is preferable to always use the stable version.
   ![Selecting the template](media/eksstable.PNG)

7. Click on **Use Template** at the bottom right corner to select and close the window.

8. The Pipeline has been created successfully.
   **Note:** Refer to AWS Doc on Amazon EKS to understand the terms:
   [AWS EKS](https://docs.aws.amazon.com/eks/).

<br>

## Creating an EKS cluster: ekstest

1. Click on "Run" option on the top right.
2. In the Run Pipeline dialog box that opens up, select the dropdown manage_eks.
3. To trigger an EKS deployment template, the following input variables are required for all the stages of the pipeline:
   ![EKS Pipeline Inputs](media/ekspipelineinputs.PNG).

Pipeline variables:

1. **cluster_name:** type the name of the "ekstest" in the option.
2. **action:** Select apply/destroy from the dropdown.

- The terraform script has been coded to enforce the UAL resource naming convention, so if the value for the cluster_name variable would be ekstest, intended name of the cluster would be {appci}-{cluster_name}-{region}-{environment}(cvz-ekstest-us-east-1-dev).

## Manage_EKS

The following input variables are required for the manage_eks stage of the pipeline.
![Manage EKS Stage](media/eks_manage.PNG)

1. **Service:** Select the primary_deployment from the Account section.<br>
2. **Specify Environment:** Select the environment (dev,qa,prod).<br>
3. **Specify Infrastructure:** Select the infrastructure(infra-eks which was created in the step Infrstructure definition).<br>

## EKS_Add_Ons

- The EKS add ons would install all the helm charts which are essential for he functionality of the cluster. For example: (aws load balancer controller, datadog agent, falcon sensor, wiz kubernees connector etc.)
- The following input variables are required for the EKS Addons of the pipeline.
  ![EKS Addons Inputs](media/eks_add_ons.PNG)

1. **Service:** Select the primary_deployment from the Account section.<br>
2. **Specify Environment:** Select the environment (dev,qa,prod).<br>
3. **Specify Infrastructure:** Select the infrastructure(infra-eks which was created in the step Infrstructure definition).<br>

## Harness_Gitops

The Harness gitops stage would install the 3 components necessary

- Gitops Agent in the Harness UI
- Gitops Agent in the Kubernetes Cluster
- The Harness Gitops Cluster in the Kubernetes Cluster

The following input variables are required for the gitops stage of the pipeline.
![Harness Gitops Inputs](media/eks_harness_gitops.PNG)

1. **Service:** Select the primary_deployment from the Account section.<br>
2. **Specify Environment:** Select the environment (dev,qa,prod).<br>
3. **Specify Infrastructure:** Select the infrastructure(infra-eks which was created in the step Infrastructure definition).<br>

## Harness Triggers

The EKS deployment pipeline also creates the harness triggers and harness inputsets based on the things that we give while the deployment of the cluster. This trigger will then upgrade the same cluster based on the input set when there is a new tag released to the Harness_CI. To ensure that the pipeline is triggered by an EKS Specific release, a condition has been added to omly trigger the pipeline for release tags that has an `eks` suffix

Though the pipeline execution for both us-east-1 and us-east-1 is automated, the appci owners still have control to either `accept or reject` the release into all evironments inlcuding dev.

Example Harness input set url: [harness input sets](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/Customer_Technology/projects/cvz/pipelines/eksterraformpipeline/input-sets/?storeType=INLINE).<br>
![Harness Input Set](media/harnessinputset.PNG)

Example Harness trigger url: [harness triggers](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/Customer_Technology/projects/cvz/pipelines/eksterraformpipeline/triggers/?storeType=INLINE)<br>
![Harness Trigger](media/harnesstriggers.PNG)

## Dynatrace URLs

The dynatrace has been implemented in the EKS Add ons stage for logging purposes.
[Dynatrace URL for Kubernetes Cluster](https://ualpre.live.dynatrace.com/ui/entity/list/KUBERNETES_CLUSTER?gtf=-2h&gf=all&sessionId=z983a2EAamAG9MeI)
![Dynatrace](media/dynatrace.PNG)

The Dynatrace Dashboard allows you to access real-time insights into the performance and health of the cluster for [prod](https://ual.apps.dynatrace.com/ui/apps/dynatrace.dashboards/dashboard/3da3ed03-ec73-4f33-8642-a05afe632b2f#from=now%28%29-2h&to=now%28%29&vfilter_ApplicationCI=cwa&vfilter_Env=prd&vfilter_Cluster=cwa-eks-pnrdg-us-east-1-prd&vfilter_Namespace=kube-system) and [non-prod](https://nic55601.apps.dynatrace.com/ui/apps/dynatrace.dashboards/dashboard/4bf83cec-af98-41e0-8f8d-d80978c3e22a#vfilter_ApplicationCI=ett&vfilter_Env=dev&vfilter_Cluster=ett-obp-eks-us-east-1-dev&vfilter_Namespace=ett-obp-eks-dev&from=now%28%29-2h&to=now%28%29). By selecting specific variables, you can easily access detailed metrics for each environment.

## Gitops Service Deployment

This is the [pipeline url](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/Customer_Technology/projects/CWA/pipelines/Automation_Trigger/pipeline-studio?storeType=INLINE&stageId=invoke_py&sectionId=EXECUTION) from the cwa appci and this is the [repository url](https://github.com/United-Airlines-Org/TravelDES.CWA.Harness.CICD.Scripts/tree/main/CD/java) to be able to onboard multiple repos and multiple applications in the Harness Gitops UI.

- Prepare the list of all the services and service repos you want the pipeline to be created in the csv format [example](https://github.com/United-Airlines-Org/TravelDES.CWA.Harness.CICD.Scripts/blob/main/CD/java/dev/Harness-java-cwa-cd-service-gitopsTest.csv).
- Use the [gitOpsRepoCreation.py](https://github.com/United-Airlines-Org/TravelDES.CWA.Harness.CICD.Scripts/blob/main/CD/java/gitOpsRepoCreation.py) script to create the repos in the Harness Gitops UI.
  Sample input given to the pipeline mentioned.
  ![Sample Pipeline Input](media/gitopsrepocreate.PNG)
- Use the [gitOpsAppCreateAutoSync.py](https://github.com/United-Airlines-Org/TravelDES.CWA.Harness.CICD.Scripts/blob/main/CD/java/gitOpsAppCreateAutoSync.py) or the [gitOpsAppCreateManualSync.py](https://github.com/United-Airlines-Org/TravelDES.CWA.Harness.CICD.Scripts/blob/main/CD/java/gitOpsAppCreateManualSync.py) to create the applications in the Harness Gitops UI based on the requirement of the syncing that your team decides. You can use the gitOpsAppCreateAutoSync.py or the gitOpsAppCreateManualSync.py as the input to the pipeline accordingly.
- You can use the gitOpsAppUpdateAutoSync.py to update the sync policy from manual to automatic if that's required for any app.

## Release Notes

[Harness Template Location](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/TerraformManagedEKS/template-studio/Pipeline?versionLabel=v1.5.0)

<details open>
<summary><b>Latest Release</b></summary>

<details open>
<summary><b>v1.7.0</b></summary>

<i>Release date: Tuesday, February 3, 2026, at 08:00 CST</i><br><br>

<b>Platform Enhancements</b><br>
• Update Terraform to support hyphenated EC2 instance types (e.g., m7i-flex.2xlarge).<br>
• Add Amazon EFS-CSI driver to the platform add-on catalog.<br>
• Update IAM service account policy to handle 0 or 4 %s placeholders and support bry/cpn logging role account/env overrides.<br>

<br>
<b>Security & Infra Components Version Updates</b><br>

<pre>
Kubernetes Version         1.33   → 1.34
Cluster Autoscaler Image   1.33.0 → 1.34.0
Cluster Autoscaler Chart   9.48.0 → 9.54.0
Dynatrace Operator Chart   1.6.3  → 1.7.3
EKS Optimized AMI          1.33.5-20251016 → 1.34.2-20260120
Dynatrace ActiveGate Image 1.315.71.20250714-102147 → 1.327.36.20251211-134951-fips
Dynatrace OneAgent Image   1.315.71.20250714-102147 → 1.327.64.20260122-030637-fips
</pre>

</details>
</details>

---

<details>
<summary><b>Previous Releases</b></summary>

<details>
<summary><b>v1.6.0</b></summary>

<i>Release date: Wednesday, October 22, 2025, at 08:00 CST</i><br><br>

<b>Platform Enhancements</b><br>
• Add-on lifecycle management is now fully declarative via GitOps for version traceability, auditability, and rollback capability.<br>
• Automation framework added using Harness and GitHub Actions to deploy/upgrade clusters in secondary regions → reduced manual intervention and consistent deployments.<br>
• Falcon sensor bootstrap script hardened to ensure consistent initialization across node launch cycles.<br>
• Resolved deadlock in GitOps upgrader that previously blocked in-place operator image updates.<br>
• Upgrade EKS optimized AMI 1.33.3-20250819 → 1.33.5-20251016.
• Updated the salt sensor chart to v4.9.1.
• Parameterized the storage class value to allow use of io2
• Harness CD templates refactored to support dynamic parameterization and align with recent code changes.<br>
• CPN Stage (us-east-1 / us-east-2) and Dev (us-east-1) clusters migrated from shared hub account → dedicated micro-accounts for improved isolation.<br>
• EKS codebase centralized into a single repository → standardized cluster builds, streamlined chart/image version management, and enabled cross-team collaboration with a single source of truth.<br>
• Fixed NodeGroup label injection logic — APPCI label now sourced correctly from pipeline context, with graceful handling of null states.<br>
• Dynatrace CSI driver tuned to reduce ephemeral storage pressure on worker nodes.<br>
&nbsp;&nbsp;&nbsp;– MAX_UNMOUNTED_VOLUME_AGE=1 for automatic cleanup of stale volumes.<br>
&nbsp;&nbsp;&nbsp;– Enabled read-only OneAgent injection to minimize unnecessary volume provisioning and reduce node disk usage.<br>

<br>
<b>Security Updates</b><br>
• Wiz IaC scanning integrated into pipeline for earlier detection of configuration and security issues (shift-left approach).<br>
• Upgraded cluster components:<br>

<pre>
GitOps Agent         0.89.1   --> 0.102.0
Dynatrace Operator   1.6.1    --> 1.6.3
Dynatrace OneAgent   1.315.71.20250714-102147 --> 1.323.46.20251015-192739
Dynatrace ActiveGate 1.315.15.20250516-172833 --> 1.323.30.20251007-171119
</pre>

</details>

<details>
  <summary><b>v1.5.1</b></summary>

  <i>Release date: Wednesday, September 10, 2025, at 8:00 AM CST</i><br><br>

  <b>Enhancements</b><br>
  • Updated EKS Control Plane from kubernetes <code>1.32 → 1.33</code><br>
  • EKS Managed NodeGroup AMI type updated <code> AL2_x86_64 → AL2023</code><br>
  • Upgrade EKS optimized AMI <code> 1.32.3-20250715 → 1.33.3-20250819</code><br>
  • Upgraded gitops chart to <code>v1.1.22</code><br>
  • Updated docker images for cluster addons to address Wiz vulnerabilities.<br>

<pre>
ArgoCD                   v2.13.2 --> v2.14.13
Redis                    v2.9.2  --> v2.13.3
Fluentbit                v7.2.4-alpine --> v7.4.1-alpine
metric-server            v0.6.1  --> v0.8.0
vpa-admission-controller v1.4.2
vpa-updater              v1.4.2
vpa-recommender          v1.4.2
</pre>

</details>

<details>
  <summary><b>v1.5.0</b></summary>

  <i>Release date: Thursday, August 14, 2025, at 08:00 CST</i><br><br>

  <b>Enhancements</b><br>
  • Updated EKS Control Plane from kubernetes <code>1.31 to 1.32</code><br>
  • Upgrade EKS optimized AMI <code> 1.31.7-20250514 → 1.32.3-20250715</code><br>
  • Canary release of AL2023 for Kubernetes 1.33 upgrade<br>
  • Enabled S3 access logging on LoadBalancers<br>
  • Updated cluster add-on images:<br>

<pre>
Cluster AutoScaler      v1.27.2 --> v1.33.0
LoadBalancer Controller v2.9.2  --> v2.13.3
Fluentbit               v3.2.8  --> v4.0.1
Dynatrace Operator      v1.4.0  --> v1.6.0
Dynatrace ActiveGate    v1.303.55.20250115-013412 --> v1.317.27.20250709-113832
Dynatrace OneAgent      v1.303.79.20250103-100004 --> v1.317.46.20250708-163714
</pre>

</details>

<details>
  <summary><b>v1.4.1</b></summary>

  <i>Release date: Thursday, June 5, 2025, at 08:00 CST</i><br><br>

  <b>Enhancements</b><br>
  • Added AllUALUsersHTTPS SG for cluster access.<br>
  • Updated Splunk and CrowdStrike configs to use artifactory repository.<br>
</details>

<details>
  <summary><b>v1.4.0</b></summary>

  <i>Release date: Wednesday, April 9, 2025, at 08:00 CST</i><br><br>

  <b>Fixes</b><br>
  • Resolved cleanup issues during <code>terraform destroy</code>.<br><br>

  <b>Enhancements</b><br>
  • Upgraded Kubernetes cluster version from <code>v1.29</code> to <code>v1.31</code><br>
  • Upgraded Terraform EKS module to <code>~> v20.34.0</code><br>
  • Added Secret Store CSI Driver & ASCP Plugin<br>
  • Introduced BYOP (Bring Your Own Policy) support<br>
  • Added Kyverno for resource enforcement<br>
</details>

</details>

---

<details>
<summary><b>Deprecated (Unsupported) Releases</b></summary>

<i>These versions are deprecated and currently unsupported. Release dates are not tracked below.</i><br><br>

<details>
  <summary><b>v1.3.3</b></summary>

  <i>Status: Deprecated (Unsupported). Release date: N/A</i><br><br>

  <b>Note:</b> This release focused on enabling Dynatrace monitoring capabilities.<br><br>

  <b>Enhancements</b><br>
  • Dynatrace Logging Support: Added code and template changes to enable Dynatrace deployment.<br>
</details>

<details>
  <summary><b>v1.3.2</b></summary>

  <i>Status: Deprecated (Unsupported). Release date: N/A</i><br><br>

  <b>Fixes</b><br>
  • Resource Tagging: Applied standardized tags to previously untagged resources flagged by Wiz.<br>
  • Node Group Naming Conflict: Introduced randomized node group naming to avoid duplication and allow seamless updates when <code>instance_size</code> changes.<br>
  • Cluster Security Group: Added a baseline security group to the cluster security group.<br>
  • EC2 Security Group Compliance: Removed rules violating Wiz policies from EC2 security groups.<br><br>

  <b>Enhancements</b><br>
  • AMI Configuration: Shifted AMI values from runtime inputs to <code>.tfvars</code> for improved management.<br>
  • Deployment Automation: Added triggers and input sets to redeploy templates automatically when a tag ending in <code>eks</code> is updated.<br>
  • Image Source Migration: Updated image pulls for DNS Metric Server and Wiz Controller to use JFrog Artifactory instead of Docker Hub.<br>
  • Wiz IaC Scan Stage: Introduced a pre-deployment IaC scan with Wiz to block changes with critical or high-severity vulnerabilities.<br>
</details>

<details>
  <summary><b>v1.3.1</b></summary>

  <i>Status: Deprecated (Unsupported). Release date: N/A</i><br><br>

  <b>Note:</b> Hotfix addressing a critical logging issue in Splunk 9.1.2.<br><br>

  <b>Fixes</b><br>
  • Splunk 9.1.2: Addressed a critical issue impacting Splunk version <code>9.1.2</code> to restore system stability.<br><br>

  <b>New Features</b><br>
  • Artifactory Secrets Management: Integrated AWS Parameter Store for secure handling of Artifactory credentials.<br>
</details>

<details>
  <summary><b>v1.3.0</b></summary>

  <i>Status: Deprecated (Unsupported). Release date: N/A</i><br><br>

  <b>New Features</b><br>
  • CCM Connector Automation: Enabled automated setup of the CCM connector for streamlined operations.<br>
  • Splunk Deployment: Deployed Splunk version <code>9.1.2</code> for improved logging and monitoring capabilities.<br><br>

  <b>Improvements</b><br>
  • ENI Configuration: Disabled prefix delegation for Elastic Network Interfaces (ENIs) to enhance network control.<br>
</details>

</details>


## ❓ Frequently Asked Questions (FAQs)

---

<details>
<summary><strong>1. How do I make custom Security Group (SG) rule changes for my AppCI?</strong></summary>
</details>

This document outlines the standardized process for making custom security group rule changes for any AppCI across different environments (Dev, QA, Stg, Prod) using the centralized [Application_config_details](https://github.com/United-Airlines-Org/Application_config_details) repository.

![Screenshot1](media/Screenshot1.png)

**Repository Structure**

Navigate to the [Application_config_details](https://github.com/United-Airlines-Org/Application_config_details) repository. Within it, you will find top-level folders for each AppCI (Application CI). For example:

```
Application_config_details/
├── cvz/
│   ├── dev/
│   │   ├── iam_policy.tfvars
│   │   └── sg_rules.tfvars
│   ├── qa/
│   └── prod/
├── cwa/
└── ...
```

**File Descriptions**

- **iam_policy.tfvars**: Used for managing IAM policies for the service account role.
- **sg_rules.tfvars**: Used for defining and managing custom security group inbound rules. ✅ _Make SG rule changes only in this file._

**Making a Change**

To update SG rules, follow the steps below:

1. **Create a Hotfix Branch**: always branch from main and follow the below naming pattern `hotfix/sgrulechanges_<appci>_<env>` for your branch . For example `hotfix/sgrulechanges_cvz_dev`

2. **Edit sg_rules.tfvars**: Go to the appropriate path following the structure `<appci>/<environment>/sg_rules.tfvars`. Make your changes by adding or removing the necessary CIDR blocks or modifying any relevant parameters.
   ![Screenshot2](media/Screenshot2.png)

3. **Create a Pull Request**: Once your changes are complete, push your branch and create a Pull Request (PR) against the main branch. Title your PR clearly and concisely, like `[hotfix] Added new client CIDR ranges to cvz dev SG rules`

4. **Review & Approval**: The PR will be reviewed by the appropriate team members. Once approved, it will be merged into main.

5. **SG Rule Application Pipeline is Triggered Automatically (Except for Prod)**: After the PR is approved and merged, the EKS Terraform Pipeline will automatically run the manage_alb_sg stage for the relevant AppCI of your project in Harness. No manual action is required to trigger the pipeline for non-prod environments.For Prod, the pipeline must be triggered manually after the PR is merged.

👉 [EKS Terraform Pipeline](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/Customer_Technology/projects/CWA/pipelines/eksterraformpipeline/pipeline-studio/?storeType=INLINE)

![Screenshot3](media/Screenshot3.png)

---

**Summary of the Process**

| Step | Action                                                                                                                                  |
| ---- | --------------------------------------------------------------------------------------------------------------------------------------- |
| 1️⃣   | Clone the repo and create a hotfix branch from main                                                                                     |
| 2️⃣   | Navigate to `<appci>/<env>/sg_rules.tfvars`                                                                                             |
| 3️⃣   | Edit the sg_inbound_rules block as required                                                                                             |
| 4️⃣   | Commit and raise a PR to main                                                                                                           |
| 5️⃣   | Upon PR approval and merge, the EKS Terraform Pipeline will automatically run the manage_alb_sg stage for the relevant AppCI in Harness |

**📝 Notes**

- Ensure you're only modifying the `sg_rules.tfvars` file of your AppCI and the required environment where the changes need to be made—IAM changes should go into `iam_policy.tfvars`.
- Double-check CIDR blocks for accuracy to avoid access or connectivity issues.
- This is a shared repository across multiple teams, so follow the naming conventions and patterns strictly.
- Reach out to the pipeline owners or devops team for any doubts regarding firewall or SG rule logic.

---

<details>
<summary><strong>2. How do I attach the eks-frontend security group to my ALB?</strong></summary>
</details>

To attach a custom security group (such as `eks-frontend`) to your AWS Application Load Balancer (ALB) in EKS, you must specify certain annotations in the Ingress resource of your Kubernetes service.

**Required Annotations**

Add the following annotations to your Ingress section of your values file:

```yaml
alb.ingress.kubernetes.io/security-groups: sg-frontendeks,sg-allualusershttp
alb.ingress.kubernetes.io/manage-backend-security-group-rules: "true"
```

- **alb.ingress.kubernetes.io/security-groups**: Comma-separated list of security group IDs to associate with the ALB. In this example, `sg-frontendeks` is your custom security group, and `sg-allualusershttp` is a security group managed by the Cloud Engineering team to allow UAL users access to HTTPS endpoints.

![sgs](media/sgs.png)

- **alb.ingress.kubernetes.io/manage-backend-security-group-rules**: When set to `"true"`, the AWS Load Balancer Controller automatically manages security group rules for backend instances/ENIs.

**Usage Guidelines**

Whether you need to apply these annotations to one or multiple services depends on your ALB setup:

- **Shared ALB** (one ALB for multiple services, e.g., cwa, ucd, ufd):  
  Add the annotations only once, in the Ingress resource of a single service.

- **Dedicated ALB** (one ALB per service, e.g., aml, bbp, cae, dgy, ett, eol):  
  Add the annotations in the Ingress resource of each service.

**Example Ingress Manifest**

Below is an example of how your Ingress resource should look after adding the required annotations:

![ingressannotation](media/ingressannotation.png)

**Additional Notes**

- Ensure that the security group IDs (`sg-frontendeks`, `sg-allualusershttp`) exist and are in the same VPC as your EKS cluster.
- For more details, refer to the [AWS Load Balancer Controller documentation](https://kubernetes-sigs.github.io/aws-load-balancer-controller/v2.6/guide/ingress/annotations/).
