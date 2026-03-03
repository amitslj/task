# Solace EKS Cluster Infrastructure Setup

This documentation provides guidance on deploying an EKS cluster capable of supporting the Solace service, in any AWS region, account, and environment, seamlessly using the Harness [account-level template](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/template-studio/Pipeline/template/TerraformManagedEKS/?versionLabel=solace_v1.1).

### Prerequisites

- **Backend Bucket and Lock File**: Ensure that the S3 backend bucket and DynamoDB table are created to store the Terraform state and lock files for the respective AppCI. Create them by referencing the backend stage template [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtS3tfbackendtf/template-studio/Stage/?branch=main&versionLabel=v1.0.1).

- **Harness AWS Connector**: A project-scoped AWS connector is required to deploy to the target AWS accounts of the respective AppCI. One connector should be created per environment.  
  See a sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/Customer_Technology/projects/cvz/settings/connectors?searchTerm=aws-CustomerTechnology-CVZ&page=0).

  ![Connectors](media/connector-cvz.PNG)

- **Environments & Overrides**: To ensure multi-environment deployment, create the respective environments and configure them with the correct UAL naming conventions (e.g., DEV, QA, STG, PRD).  
  See a sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/environments).

  Also, update environment-specific parameters under the "Global Environments" section in Overrides. Variables such as `delegate`, `account_id`, and `aws_auth_role` should be added here.  
  Refer to the [Overrides | CVZ | Harness](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/cd/orgs/Customer_Technology/projects/cvz/serviceOverrides).

  <br>
  ![Environments](media/environments.PNG)
  <br>

- **Infrastructure Definition**: Create an infrastructure definition per environment within the "Environments" section, named **infra-eks**.  
  See a sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/cd/orgs/Customer_Technology/projects/cvz/environments/qa/details?sectionId=INFRASTRUCTURE&page=0).

  <br>
  ![Infrastructure Definition](media/infraeks.PNG)
  <br>

---

### Creating a New Pipeline

1. Navigate to the **Projects** section within your organization in Harness NextGen.
2. Select your project from the list:  
   ![Selecting Project](media/choosingproject.PNG)

3. Click **Pipelines** on the left. Then click **Create a Pipeline**:  
   ![Creating a Pipeline](media/creatingthenewpipeline.PNG)

4. Provide the pipeline name as **"solace-eks-pipeline"** and click **Start with Template**.
5. Search for the template **"Terraform-Managed-EKS"**.
6. Select the version label **solace_v1.1** or **solace_v1.2.0** and click **Use Template**:  
   ![Selecting the template](media/solace_eks_use_template.png)

7. The pipeline is now created successfully within your project.

---

### Creating a Solace EKS Cluster: `solace`

1. Click the **Run** option on the top right.
2. In the **Run Pipeline** dialog, select the dropdown **deploy_eks**.
3. To trigger an EKS deployment, provide the following pipeline input variables:  
   ![EKS Pipeline Inputs](media/ekspipelineinputs.PNG)

**Pipeline Variables:**<br>
  - **cluster_name**: `solace`<br>
  - **action**: `apply` or `destroy`<br>

**Stage Variables (manage_eks):**<br>
  - **cluster_version**: `1.30` or `1.31`. Solace currently supports Kubernetes versions up to `1.31`.<br>
  - **ami_version**: Select the AMI version corresponding to the cluster version selected above.<br>

> _Note: The Terraform script enforces the UAL resource naming convention. If `cluster_name` is set to `solace`, the cluster name will follow the format `{appci}-{cluster_name}-{region}-{environment}` (e.g., `cvz-solace-us-east-1-dev`)._

---

### manage_eks Stage

The following overrides are required for successful creation:

  - **account_id**: The AWS account ID.
  - **aws_auth_role**: The L3 or L4 IAM role required for console access.
  - **delegate**: The Harness delegate tag name for the corresponding environment used by the Harness CCM module and pipeline execution.
  - **aws_route53_zone**: This should match the hosted zone name in AWS Route53, required for ExternalDNS functionality.

The following input variables are required:

![Manage EKS Stage](media/eks_manage.PNG)

  - **Service**: Select `us-east-1-deployment` or `us-east-2-deployment` based on the target region.
  - **Specify Environment**: Select the environment (DEV, QA, STG, PRD).
  - **Specify Infrastructure**: Select the infrastructure **infra-eks**.

---

### manage_addons Stage

This stage installs all the Helm charts essential for cluster functionality, including:<br>
  - AWS Load Balancer Controller<br>
  - ExternalDNS<br>
  - Dynatrace Operator and OneAgent<br>
  - Solace MCA (Mission Control Agent)<br>
  - Metrics Server<br>
  - Wiz Kubernetes Connector<br>

The following overrides are required for seamless execution:

  - **delegate**: The Harness delegate tag name.
  - **aws_route53_zone**: Matches the AWS Route53 hosted zone for ExternalDNS.
  - **vmr_username_east1**: Retrieved from the MCA values file.
  - **vmr_username_east2**: Retrieved from the MCA values file.
  - **vmr_password_east1**: Retrieved from the MCA values file.
  - **vmr_password_east2**: Retrieved from the MCA values file.
  - **solace_dd_api_key**: Retrieved from the MCA values file.

The following input variables are required:

![EKS Addons Inputs](media/eks_add_ons.PNG)

  1. **Service**: Select `us-east-1-deployment` or `us-east-2-deployment` based on the region.
  2. **Specify Environment**: Select the environment (DEV, QA, STG, PRD).
  3. **Specify Infrastructure**: Select the infrastructure **infra-eks**.

---

### Release Notes

<details>
  <summary><b>solace_eks_v1.4.3</b></summary>
<br>
<b>Enhancements</b><br>
  * Added support for the <b>io2</b> EBS storage class to enable higher and more consistent IOPS workloads.<br>
  * Updated the CrowdStrike Falcon sensor package to the latest approved version for enhanced endpoint protection.<br>
  * Updated the EKS AMI to version <b>1.33.4-20251120</b> to incorporate the latest security fixes and performance improvements.<br>
<br>
  <a href="https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/TerraformManagedEKS/template-studio/Pipeline?versionLabel=solace_v1.4.3" target="_blank">Harness Template Location</a>

</details>

<details>
  <summary><b>solace_eks_v1.4.0</b></summary>
<br>
<b>Enhancements</b><br>
  * Upgraded EKS cluster to version 1.33 and AMI to 1.33.3-20250819 to eliminate the need for ongoing EC2 security patching.<br>
  * Updated Dynatrace Operator image to v1.6.1, activegate image to 1.315.15.20250516-172833 and Oneagent image to 1.315.71.20250714-102147 for observability standardization.<br>
  * Accommodated the split broker clusters for solace operations pipeline.<br>
  * Created the dedicated Frontend SG for access solace broker's required port range.<br>
  * Added the static bridges script for solace operations pipeline. <br>
  * Parameterized default and monitoring node groups to allow custom instance types. <br>
<br>
  <a href="https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/TerraformManagedEKS/template-studio/Pipeline?versionLabel=solace_v1.4.0" target="_blank">Harness Template Location</a>

</details>

<details>
  <summary><b>solace_eks_v1.3.0</b></summary>
<br>
<b>Enhancements</b><br>
  * Upgraded EKS cluster to version 1.32 and AMI to 1.32.3-20250715 to eliminate the need for ongoing EC2 security patching.<br>
  * Solace operations pipeline has been migrated to GitHub as part of the transition towards version 2.0, enabling better CI/CD practices and version control.<br>
  * Addressed GitLeaks vulnerabilities by moving all sensitive configurations to Harness Secrets Manager, improving overall security posture.<br>
  * Added the label <code>pod-security.kubernetes.io/enforce: privileged</code> to solace-cloud namespace. <br>
```
Cluster AutoScaler         v1.27.2 --> v1.33.0  
LoadBalancer Controller    v2.9.2  --> v2.13.3 
Dynatrace Operator         1.4.0   --> 1.6.0
Dynatrace Activegate       1.303.55.20250115-013412 --> 1.317.27.20250709-113832  
Dynatrace Oneagent         1.303.79.20250103-100004 --> 1.317.46.20250708-163714
```
<br>
  <a href="https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/TerraformManagedEKS/template-studio/Pipeline?versionLabel=solace_v1.3.0" target="_blank">Harness Template Location</a>

</details>

<details>
  <summary><b>solace_eks_v1.2.1</b></summary>
<br>
<b>Enhancements</b><br>
  * Added the logic for new AllUALHttps sg for all environments.<br>
  * Updated the userdata for Splunk and CrowdStrike falcon sensor to reference artifactory repository maintained by the respective security teams.<br>
  * Updated the Cluster AutoScaler Module to v1.3.2.<br>
<br>
  <a href="https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/TerraformManagedEKS/template-studio/Pipeline?versionLabel=solace_v1.2.1" target="_blank">Harness Template Location</a>

</details>

<details>
  <summary><b>solace_eks_v1.2.0</b></summary>
<br>
<b>Fixes</b><br>
  * Resolved cleanup issues during <code>terraform destroy</code> operations to ensure a clean teardown.<br>
  * Updated Wiz credentials to fix authentication failures in Wiz Kubernetes connector pods.<br>
  * Remediated EC2 security group Wiz vulnerability: "EC2 security group should not allow all protocols."<br>
<br>
<b>Enhancements</b><br>
  * Added cluster upgrade support for Kubernetes versions <code>1.30</code> and <code>1.31</code>.<br>
  * Updated Splunk and Crowdstrike versions in userdata scripts.<br>
  * Upgraded the Terraform EKS module to <code>~> v20.34.0</code>, introducing AWS EKS Access Entries for improved authentication.<br>
  * Implemented support for larger instance types for CWA and UCD production environments.<br>
  * Removed SSH access on port 22.<br>
  * Modularized various cluster add-on components for better maintainability.<br>
  * Updated the Solace MCA chart to version <code>v1.23.1</code>.<br>
  * Dynamically referenced the <code>cluster_name</code> variable for DNS naming.<br>
  * Enabled core dumps for Solace broker debugging.<br>
  * Enabled template support for Dynatrace observability.<br>
  * Disabled template support for Datadog.<br>
  * Implemented remote <code>tfvars</code> support for cluster add-on image management.<br>
  * Created a dedicated service account for the Harness CCM module.<br>
<br>
  <a href="https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/TerraformManagedEKS/template-studio/Pipeline?versionLabel=solace_v1.2.0" target="_blank">Harness Template Location</a>

</details>

<details>
  <summary><b>solace_eks_v1.1</b></summary>
<br>
<b>Enhancements</b><br>
  * Set TTL to 60 seconds on Route53 records created by ExternalDNS for Solace broker service.<br>
  * Added new variables for Solace API keys.<br>
  * Set Datadog CPU/Memory limit thresholds to resolve Kubernetes Pod alerts.<br>
  * Updated Splunk version to address Wiz vulnerabilities.<br>
  * Added throughput and IOPS parameters for GP3 storage class.<br>
  * Cleaned up Terraform codebase and removed unrelated folders.<br>
  * Added CCM resources for Harness Cloud Cost Monitoring.<br>
  * Added required tags for security groups to meet Wiz compliance.<br>
  * Migrated storage class definitions from <code>kubectl</code> manifests to Terraform Kubernetes provider resources.<br>
<br>
  <a href="https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/TerraformManagedEKS/template-studio/Pipeline?versionLabel=solace_v1.1" target="_blank">Harness Template Location</a>
</details>