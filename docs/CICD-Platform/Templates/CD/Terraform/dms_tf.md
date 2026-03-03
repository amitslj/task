## AWS Database Migration Service Terraform Pipeline Documentation
 
## Introduction
 
This document provides a comprehensive guide to setting up and managing AWS Database Migration Service (DMS) using Terraform and Harness CI/CD pipeline. It covers configurations, pipeline variables, execution scenarios, and infrastructure setup.

This pipeline supports migrations between MySQL and DocumentDB databases in AWS. For other engines or assistance, contact the Platform DevOps team.

## Prerequisites

- Ensure that the S3 backend bucket is created to store the terraform Statefile for the respective AppCI. You can do that by using the S3_check step in the template [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/TerraformManagedEKS/template-studio/Pipeline?versionLabel=v1.3.0).

- Make sure you have an AWS Account-specific connector (via a specific HarnessCDDelegateRole) created for the respective AppCI under the Project level 'Connectors' section. You can refer to the sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/Customer_Technology/projects/cvz/settings/connectors?searchTerm=aws-CustomerTechnology-CVZ&page=0).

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

**Secrets Manager Setup:** Ensure AWS Secrets Manager contains credentials for both source and target DBs.

**Pipeline Input Sets:** Always use or create an Input Set for entering values. Avoid modifying runtime variables directly.


## Database preparation for DMS

Ensure that the source and target databases are prepared and accessible from the DMS instance. Look for the documentation below to configure the source and target databases:

**DMS Source Database Setup:** [AWS DMS Source Database Setup Guide](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.html)

**DMS Target Database Setup:** [AWS DMS Target Database Setup Guide](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.html)



## This pipeline supports the following scenarios based on the runtime variables provided:

### Scenario 1: Migrate All Tables in Schema

migrate_all_tables=true
<br>
source_db_schema="Test"

### Scenario 2: Exclude specific tables from migration

migrate_all_tables=true
<br>
source_db_schema="Test"
<br>
table_exclusion_patterns=["DMS%"] # Excludes tables that start with "DMS"

### Scenario 3: Migrate Specific Tables

source_db_schema="NewCust"
<br>
source_tables=["Customer"]
<br>
### Scenario 4: Rename Schema

rename_schema=true
<br>
source_db_schema="Schema_Test"
<br>
target_db_schema="Schema_New"

### Scenario 5: Rename Tables

source_db_schema="Test"
<br>
source_tables=["Test_a","Test_b"]
<br>
target_tables=["Test_new_q","Test_new_b"]

The sequence of the target tables need to be in the same order as the source_tables. In the above example 'Test_a' will be replaced as 'Test_new_a' and 'Test_b' will be replaced as 'Test_new_b'

## Creating a New Database Migration Service infra Pipeline

1. Navigate to the **Projects** in specific organization in Next Gen Harness.  
 
2. Select **Projects** and choose your respective project from the list. 
   ![Selecting Project](media/choosingproject.PNG)

3. On the left panel, choose **Pipelines** and click on **Create a Pipeline**.
   ![Creating a Pipeline](media/creatingthenewpipeline.PNG)

4. In the Name field, provide the pipeline name and click on "start with template".
   ![Name the pipeline](media/newpipeline.PNG) 

5. Search for the template **"pt-dms-cd"**.

6. Select **Always use the stable version** from the Version Label dropdown and click on **Use Template**.
   - **Note:** It is preferable to always use the stable version.
   ![Selecting the template](media/dms-template.PNG)

7. Click on **Use Template** at the bottom right corner to select and close the window.

8. After selecting the template, the pipeline will be successfully created.

**Note:** To avoid confusion and reduce errors, it's recommended to store the input variables as sets in the pipeline. 

<br>

## Service Deployment Pipeline

Below are the variables used in the Harness pipeline for DMS migration:
 
1. **dms_infra_deployment_mode**: Specifies the deployment mode for the DMS infrastructure(Create or Destroy all the resources that are part of DMS).

2. **app_name**: Application name associated with DMS migration(used for naming resources), only can contain alphanumeric characters and hyphens.

#### Source Database Configuration

3. **source_aws_region**: The AWS region of the source DB.

4. **source_engine**: Defines the source database engine (e.g., MySQL, DocumentDB).

5. **source_cluster_endpoint**: The endpoint URL for the source database cluster.

6. **source_db_sg_id**: Security group ID for the source database (required for allowing traffic from DMS).

7. **source_secret_arn**: AWS Secrets Manager ARN which has source database credentials.

#### Target Database Configuration

8. **target_aws_region**: The AWS region of the target DB.

9. **target_engine**: Defines the target database engine.

10. **target_cluster_endpoint**: The endpoint URL for the target database cluster.

11. **target_secret_arn**: AWS Secrets Manager ARN which has target database credentials.

12. **target_db_sg_id**: Security group ID of the target database (required for allowing traffic from DMS).

13. **target_vpc_cidr**: CIDR block of the target database VPC (used for security group and network settings).

#### DMS Replication Task Settings

14. **replication_instance_class**: DMS instance type (e.g., dms.t3.medium, dms.r6i.large). Choose based on data size and replication performance.

15. **dms_replication_task_action**: Action to perform on the replication task (start, stop, resume, reload).

16. **migrate_all_tables**: Boolean (true or false) to decide if all tables should be migrated. Set false if using exclusions or specific tables.

17. **source_db_schema**: Name of the schema from which data will be migrated (must match source database schema name).

18. **table_exclusion_patterns**: List of table name patterns to exclude from migration (e.g., logs_*, temp_data). Used if migrate_all_tables = false.

19. **rename_schema**: Boolean (true or false) to rename the schema during migration. If true, provide target_db_schema.

20. **target_db_schema**: Name of the target schema (only needed if rename_schema = true).

21. **source_tables**: List of specific tables to migrate (if not migrating all tables). Format: ["table1", "table2"].

22. **target_tables**: List of new table names if renaming during migration (must match source_tables list order).
 
#### Stage: Source_DB

23. **Specify Environment:** Environment in which source db exists (dev, qa, stg, prd)

24. **Specify Infrastructure:** Infrastructure to deploy (infra-eks)

#### Stage: Target_DB 

25. **Specify Environment:** Environment in which target db exists (dev, qa, stg, prd)

26. **Specify Infrastructure:** Infrastructure to deploy (infra-eks)


#### **Note:**
Always review the Terraform plan to understand what the pipeline will execute. Approve each step carefully to avoid unnecessary restarts and deletions.

## **Stages of Template:**

The following stages are available in the account-level stable template:

1. **Source_DB**: This stage retrieves the source details and configures the inbound CIDR on the source database.

2. **Target_DB**: This stage handles the creation of the replication instance, inbound rules on the target database, and replication tasks.

3. **task_actions**: This stage manages the DMS replication task actions, such as start, stop, resume, and reload.



## Infrastructure Setup
The Terraform template provisions the following AWS services:

- **DMS Replication Instance**: A dedicated instance for running DMS migration tasks.
- **DMS Endpoints**: Source and target database endpoints.
- **AWS IAM Roles**: Required permissions for DMS to access the source and target.
- **CloudWatch Logs**: Tracks DMS task status and errors.
- **Security Groups**: Add inbound rules to allow DMS access to the source and target databases.


## Steps to Create or Delete the Infrastructure:

1. **Configuration**: Adapt the template variables according to your project requirements.
2. **Deployment**: Ensure the `dms_infra_deployment_mode` is set to "Create" to provision the infrastructure.
3. **Destruction**: Ensure the `dms_infra_deployment_mode` is set to "destroy" for resource cleanup when necessary.



## Best Practices
 
1. Monitor CloudWatch logs for DMS errors and task status.

2. Use appropriate instance types (e.g., r6i.large for high-performance migrations).

3. Validate schema and indexes post-migration to avoid inconsistencies. 

4. Always review the Terraform Plan before approving. 

5. Clean up unused replication tasks and instances after migration to avoid unnecessary costs. 