# AWS Redis Cluster Infrastructure Setup for DevOps Platform

This documentation provides guidance on creating AWS Redis Cluster infrastructure using Terraform and Harness. The setup includes roles, adding a Secrets Manager, CloudWatch Logs and Policy, and security groups. (https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/settings/templates/Redis_provision/template-studio/Pipeline?versionLabel=v1.0.0&branch=main)

## Prerequisites

- Ensure that the S3 backend bucket is created to store the terraform Statefile for the respective AppCI.It can be done by using the S3_check step in the template [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/TerraformManagedEKS/template-studio/Pipeline?versionLabel=v1.3.0).

- Ensure that an AWS account-specific connector (via HarnessCDDelegateRole) is created for the respective AppCI under the Project level 'Connectors' section. You can refer to the sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/Customer_Technology/projects/cvz/settings/connectors?searchTerm=aws-CustomerTechnology-CVZ&page=0).

<br>

![Connectors](media/connector-cvz.PNG)

<br>

- Ensure that the Infrastructure Definition is available under the Environments section, with "infra-eks" in all environments. You can check a sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/cd/orgs/Customer_Technology/projects/cvz/environments/qa/details?sectionId=INFRASTRUCTURE&page=0).

<br>

![Infrastructure Definition](media/infraeks.PNG)

<br>

- Make sure the environments are created under the 'Environments' section of the project. These should be selected while adding Overrides variables. The standard environment naming conventions are: dev, qa, stg, prd. You can refer to the sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/environments).

<br>

![Environments](media/environments.PNG)

<br>


## Creating a New Redis Cluster infra Pipeline

1. Navigate to the **Projects** in specific organization in Next Gen Harness.   

2. Select **Projects** and choose your respective project from the list. 
   ![Selecting Project](media/choosingproject.PNG)

3. On the left panel, choose **Pipelines** and click on **Create a Pipeline**.
   ![Creating a Pipeline](media/creatingthenewpipeline.PNG)

4. In the Name field, provide the pipeline name and click on "start with template".
   ![Name the pipeline](media/newpipeline.PNG) 

5. Search for the template **"Redis_Provision"**.

6. Select **Always use the stable version** from the Version Label dropdown and click on **Use Template**.
   - **Note:** It is preferable to always use the stable version.
   ![Selecting the template](media/redisclusterstable.PNG)

7. Click on **Use Template** at the bottom right corner to select and close the window.

8. After selecting the template, the pipeline will be successfully created.

**Note:** To avoid confusion and reduce errors, it's recommended to store the input variables as sets in the pipeline. 

<br>

## Service Deployment Pipeline

To trigger a Redis Cluster deployment template, the following input variables are required:

1. **primarycluster_region**: AWS region for the primary Redis Cluster.

2. **action**: The actions allowed on the infrastructure (apply or destroy).

3. **app_name**: Name of the application.

4. **data_tiering_enabled**: Enables or disables data tiering for the Redis Cluster.

5. **primary_redis_cluster_node_type**: The node type for the primary Redis Cluster.

6. **primary_redis_cluster_num_of_shards**: Number of shards in the primary Redis Cluster.

7. **primary_cluster_replicas_per_node_group**: Number of replicas per node group in the primary Redis Cluster.

8. **global_datastore_num_of_shards**: Number of shards in the global Redis datastore.

9. **global_datastore_cache_node_type**: The node type for the global Redis datastore.

10. **secondary_cluster_enabled**: True or false, indicating if a secondary Redis Cluster is required.

11. **secondary_cluster_replicas_per_node_group**: Number of replicas per node group in the secondary Redis Cluster.

12. **redis_external_access_ips**: External IPs allowed to access the Redis Cluster.

13. **Specify Environment**: Environment to deploy (dev, qa, stg, prd).

14. **Specify Infrastructure**: Infrastructure to deploy (e.g., infra-eks).


![Service Input Variables](media/redis-input-variables.PNG)
![Service Input Variables1](media/redis-input-variables1.PNG)

#### **Note:**

**Note**: Always review the Terraform plan to understand the pipeline's intended execution. Approve each step carefully to avoid unnecessary restarts and deletions.

#### **Stages of Template:**

The following stages are available in the account-level stable template:

1. **create**: Configures the Terraform plan to provision the Redis Cluster infrastructure.

2. **destroy**: Handles the approval and execution of the Terraform destroy plan for the Redis Cluster.

**Note**:  

- Select the **create** stage when the action is "apply."  

- Select the **destroy** stage when the action is "destroy."

#### **Steps to Create the Infrastructure:**

To create the Redis Cluster infrastructure, follow these steps:

1. **Create**: Configure Terraform to create the infrastructure. Ensure the **create** stage is selected, and the action is set to "apply" to provision the infrastructure.  

#### **Steps to Destroy the Infrastructure:**

To destroy the Redis Cluster infrastructure, follow these steps:

1. **Destroy**: Configure Terraform to destroy the infrastructure. Select the **destroy** stage and set the action to "destroy" to remove the infrastructure.

### **Steps to Modify the Redis Cluster:**

You can adjust the Redis infrastructure without fully destroying and recreating it by modifying the following parameters in the pipeline:

- **primary_redis_cluster_node_type**  
- **primary_redis_cluster_num_of_shards**  
- **primary_cluster_replicas_per_node_group**  
- **global_datastore_num_of_shards**  
- **global_datastore_cache_node_type**  
- **secondary_cluster_enabled**  
- **secondary_cluster_replicas_per_node_group**

## Steps to Modify Redis Cluster in a Global Datastore Setup

### 1. Review the Current Configuration:
  - The current configuration of the **primary cluster** and **global datastore** should be reviewed.
  
  - Document the values for:
     - **primary_redis_cluster_node_type**

     - **primary_redis_cluster_num_of_shards**

     - **global_datastore_cache_node_type**

     - **global_datastore_num_of_shards**

### 2. Update the Global Datastore:

     - The **global datastore** must be updated first to reflect the desired changes for the primary cluster.

     - Adjust the following parameters:

     - **global_datastore_cache_node_type**: Set the desired instance type for the primary cluster (e.g., `cache.r6gd.2xlarge`).

     - **global_datastore_num_of_shards**: Set the desired number of shards for the primary cluster (e.g., change from 1 to 2).

### 3. Apply Changes to the Global Datastore:

     - Execute the Terraform apply operation to propagate changes to the global clusters.

### 4. Verify the Changes:

     - Upon completion of the apply operation, verify that the global datastore configuration has been updated. Confirm the following:
   
     - **global_datastore_cache_node_type** reflects the new instance type.
     
     - **global_datastore_num_of_shards** reflects the new number of shards.

     - Verify that the primary cluster now reflects the updated instance type (**primary_redis_cluster_node_type**) and shard count (**primary_redis_cluster_num_of_shards**).

### 5. Update the Primary Cluster Inputs in the Pipeline:

     - Update the primary cluster configuration in the pipeline to reflect the global datastore changes, without applying the pipeline for future reference.

### 6. Monitor Performance:

     - Continuously monitor the Redis cluster to ensure the changes are working as expected and that there is no downtime or performance degradation.

