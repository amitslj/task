# AWS DocumentDB Infrastructure Setup for DevOps Platform

This documentation provides guidance on creating AWS DocumentDB infrastructure using Terraform and Harness. The setup includes roles, adding a Secrets Manager, CloudWatch Logs and Policy, and security groups. (https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/DocumentDB_Provision/template-studio/Pipeline/?versionLabel=v1.0.1)

## Prerequisites

- Ensure that the S3 backend bucket is created to store the Terraform statefile for the respective AppCI. You can do that by using the S3_check step in the template [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/TerraformManagedEKS/template-studio/Pipeline?versionLabel=v1.3.0).

- Ensure that an AWS account-specific connector (via HarnessCDDelegateRole) is created for the respective AppCI under the Project level 'Connectors' section. You can refer to the sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/Customer_Technology/projects/cvz/settings/connectors?searchTerm=aws-CustomerTechnology-CVZ&page=0).

<br>

![Connectors](media/connector-cvz.PNG)

<br>

- Ensure that the Infrastructure Definition is available under the Environments section, with "infra-eks" in all environments. You can check a sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/cd/orgs/Customer_Technology/projects/cvz/environments/qa/details?sectionId=INFRASTRUCTURE&page=0).

<br>

![Infrastructure Definition](media/infraeks.PNG)

<br>

- Make sure you have created the environments under the 'Environments' section of the project. These should be selected while adding Overrides variables. The standard environment naming conventions are: dev, qa, stg, prd. You can refer to the sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/environments).

<br>

![Environments](media/environments.PNG)

<br>


## Creating a New DocumentDB infra Pipeline

1. Navigate to the **Projects** in specific organization in Next Gen Harness.  
 
2. Select **Projects** and choose your respective project from the list. 
   ![Selecting Project](media/choosingproject.PNG)

3. On the left panel, choose **Pipelines** and click on **Create a Pipeline**.
   ![Creating a Pipeline](media/creatingthenewpipeline.PNG)

4. In the Name field, provide the pipeline name and click on "start with template".
   ![Name the pipeline](media/startwithdocdbtemplate.PNG) 

5. Search for the template **"DocumentDB_Provision"**.

6. Select **Always use the stable version** from the Version Label dropdown and click on **Use Template**.
   - **Note:** It is preferable to always use the stable version.
   ![Selecting the template](media/docdbstable.PNG)

7. Click on **Use Template** at the bottom right corner to select and close the window.

8. After selecting the template, the pipeline will be successfully created.

**Note:** To avoid confusion and reduce errors, it's recommended to store the input variables as sets in the pipeline. 

<br>

## Service Deployment Pipeline

To trigger a DocumentDB deployment template, the following input variables are required:

1. **master_username**: The master username for the DocumentDB cluster.

2. **action**: The actions allowed on the infrastructure (apply or destroy).

3. **instance_class**: The instance class for the DocumentDB cluster.

4. **app_name**: Name of the application.

5. **primarycluster_region**: AWS region for the primary DocumentDB cluster.

6. **secondary_cluster**: True or false, indicating if a secondary cluster is required.

7. **enable_performance_insights**: Enable performance insights (true or false).

8. **secondary_cluster_instance_count**: Number of instances in the secondary DocumentDB cluster.

9. **primary_cluster_instance_count**: Number of instances in the primary DocumentDB cluster.

10. **deletion_protection**: True or false, indicating if deletion protection should be enabled.

11. **documentdb_external_access_ips**: External IPs allowed to access the DocumentDB.

12. **Specify Environment**: Environment to deploy (dev, qa, stg, prd).

13. **Specify Infrastructure**: Infrastructure to deploy (e.g., infra-eks).

![Service Input Variables](media/docdb-input-variables.PNG)
![Service Input Variables1](media/docdb-input-variables1.PNG)

#### **Note:**
Always review the Terraform plan to understand what the pipeline will execute. Approve each step carefully to avoid unnecessary restarts and deletions.

#### **Stages of Template:**

The following stages are available in the account-level stable template:

1. **create**: This stage configures the Terraform plan to provision the DocumentDB infrastructure.

2. **destroy**: This stage handles the approval and execution of the Terraform destroy plan for DocumentDB.

**Note:**  

- Select the **create** stage when the action is "apply."  

- Select the **destroy** stage when the action is "destroy."

#### **Steps to Create the Infrastructure:**

To create the DocumentDB infrastructure, follow these steps:

1. **Create**: Configure Terraform to create the infrastructure. Ensure the **create** stage is selected, and the action is set to "apply" to provision the infrastructure.  

#### **Steps to Destroy the Infrastructure:**

To destroy the DocumentDB infrastructure, follow these steps:

1. **Destroy**: Configure Terraform to destroy the infrastructure. Select the **destroy** stage and set the action to "destroy" to remove the infrastructure.

#### **Steps to Modify the DocumentDB:**

You can adjust the infrastructure without fully destroying and recreating it by modifying the following parameters in the pipeline:

- **secondary_cluster_instance_count**
- **primary_cluster_instance_count**
- **instance_class**

<summary>### v1.0.1 (STABLE)</summary>

<b>#### New Features</b><br>
* AWS Automation Integration: Automatically retrieve VPC IDs, Subnet lists, and CIDR blocks directly from AWS using Terraform data sources, reducing manual configuration.<br>
* Automation Line Block: Integrated automation blocks in the pipeline to dynamically fetch network configuration parameters during runtime.<br>

<b>#### Improvements</b><br>
* Removed static input variables: Eliminated manual variables for VPC IDs, Subnet lists, and CIDR blocks, to minimize configuration errors and streamline deployments.<br>

</details>