# AWS DynamoDB Infrastructure Setup for DevOps Platform

This documentation provides guidance on creating an AWS DynamoDB infrastructure using Terraform. The infrastructure includes roles, adding server side encryption, adding point in time recovery, adding resource and table policy, adding replica for each env and setting global index.

## Prerequisites
- Ensure that the Statefile and DynamoDB table to store the terraform state are already created for the respective AppCI. You can find the template [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtS3tfbackendtf/template-studio/Stage/?versionLabel=v1.0.2). For a sample, refer to [DYF_S3_Backend | DYF | Harness](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/pipelines/S3backenddyf/pipeline-studio/?storeType=INLINE).
- Make sure you have an AWS account-specific connector (via a specific HarnessCDDelegateRole) created for the respective AppCI under the Project level 'Connectors' section. You can refer to the sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/setup/resources/connectors).

   ![Connectors](media/connectors-dynamodb.png)

- Make sure you have created the environments under the 'Environments' section of the project. These should be selected while adding Overrides variables. The standard environment naming conventions are: dev, qa, stg, prd. You can refer to the sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/environments).

   ![Environments](media/environments-dynamodb.png)

- Ensure that the environment-specific parameters are updated under the overrides section Global Environment Tab. Variables like delegate, account_id, VPC_useast1, Subnets_useast1, Cert_useast1, DDAPIKey, etc., should be configured. For more information, refer to [Overrides | DYF | Harness](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/serviceOverrides?serviceOverrideType=ENV_GLOBAL_OVERRIDE).

   ![Overrides](media/overrides-dynamodb.png)

- **Note:** Only update the project-specific variables and not the org or account-specific ones.

   ![Project Specific Overrides](media/projspecoverrides-dynamodb.png)

## Creating a New Pipeline

1. Navigate to the **Projects** in specific organization in Next Gen Harness.   
2. Navigate to your organization. Select **Projects** and choose your respective project from the list below: 
   ![Selecting Project](media/choosingproject.PNG)

3. Choose the option **Pipelines** on the left. Click on **Create a Pipeline** as shown below:
   ![Creating a Pipeline](media/creatingthenewpipeline.PNG)

4. In the Name field, provide the pipeline name and click on **Continue** to select the stage template.
   ![Name the pipeline](media/namingpipelineasdynamodb.PNG)

5. Click on **Add stage** and click on **Use template** as shown below:
   ![choosing a template](media/usetemplatedynamodb.PNG)

6. Pull in the new template by typing the name **"stgt-cd-dynamodb"** in the search box.
7. Select [stgt-cd-dynamodb](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtcddynamodb/template-studio/Stage/?versionLabel=v1.0.0) to open the details panel. 
8. From the details panel under Version Label select the stable version([v1.0.0](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtcddynamodb/template-studio/Stage/?versionLabel=v1.0.0)).

   - **Note:** It is preferable to always use the stable version.
   ![Selecting the template](media/choosingdynamodbtemplate.PNG)

9. Click on **Use Template** at the bottom right corner to select and close the window.
10. Provide the Stage name "sns_topic_subscription" and click on **set up stage** as shown below:
   ![Passing Name at Stage](media/namingstagedynamodb.PNG)

11. Click on **Save** at the top right corner of the page as shown below:
   ![Saving the pipeline for backend bucket](media/savingdynamodbpipeline.PNG)

12. The Pipeline has been created successfully.

- **Note:** Refer to AWS Doc on Amazon Dynamodb to understand the terms:
   [AWS Dynamodb](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html).

## **Executing the Pipeline**

**Please follow the below steps to execute the pipeline:**

1. Click on **Run** option on the top right-side corner of the page to execute the pipeline as shown below: 
   ![Execute the backend pipeline](media/executingdynamodbpipeline.PNG)


2. **Provide the stage variable values as shown below:**
     1. **billing_mode:** The billing mode for the DynamoDB table, determines the charges will be applicable for each read and write throughput and the values can be either **PROVISIONED** or **PAY_PER_REQUEST**.
3. **Note:** When you select billing mode as **PROVISIONED** then you need to pass  read_capacity and write_capacity atleast 1 unit each based on your requirement in the main tables data where your table configuration is present in the GitHub. Otherwise the pipeline will fail. Below table data is an example of billing mode as **PAY_PER_REQUEST** and it does not have read_capacity and write_capacity mentioned in main table but mentioned in GSI.
   ![Table data example](media/table_configuration.PNG)
     2. **config_file_repo:** The GitHub repository name where configuration files are stored. Naming convention for a file: "dynamodb/${var.ApplicationCI}/config_${var.env}.json". It should look similar to the one shown below:
       ![Naming convention](media/configfilenamingconvention.PNG)
     3. **config_file_repo_branch:** The specific branch in the GitHub repository to fetch configuration files. Naming convention for a file: "dynamodb/${var.ApplicationCI}/config_${var.env}.json".It should look similar to the one shown below:
       ![Naming convention](media/configfilenamingconvention.PNG)
     4. **create_with_gsi:** Boolean Value. Defaults to false Determines if a Global Secondary Index (GSI) should be included in the DynamoDB table creation.
     5. **create_policy_for_new_table:** Boolean Value. Defaults to false. Determines if a new policy to be created for the new table or not. 
     6. **create_policy_for_existing_table:** Boolean Value. Defaults to false. Determines if a new policy to be created for the exiting table or not. 
     7. **DBtable_name:** To be used as part of key/workspaces for the S3 backend storage
     8. **deletion_protection_enabled:** This Enables or disables deletion protection for the DynamoDB tables to prevent accidental deletions.
     9. **dynamodb_policy:** This Sets resourced-based policy only if "create_policy_for_new_table" is set to true. String JSON policy needs to be passed.
     10. **enable_PITR:** This Enables or disables Point-In-Time Recovery for DynamoDB, which provides automatic backup and restore capabilities.
     11. **existing_dynamodb_table_arns:** It gives the List of ARNs for existing DynamoDB tables to which policies will be applied. Required if "create_policy_for_existing_table" is set to true.
     12. **replica_enabled:** Enables or disables the replication feature for DynamoDB tables to support data redundancy and availability. Automatically enabled for stage and prod.
     13. **region:** Select the specific region (eg: us-east-1, us-east-2).
     14. **Table_Action:** Choose any one of the value(**Dynamodb-deploy** or **Dynamodb-destroy**) based on requirement. 
     15. **ttl_attribute_name:** Defines the name of the attribute that controls the TTL setting for items in the DynamoDB table.
     16. **ttl_enabled:** It Determines whether the Time-To-Live (TTL) feature is enabled for DynamoDB table to automatically expire items.This is Boolean value. 
     17. **Specify Environment:** Select the specific environment "Dev, Qa, Stage, Prod" and click on apply selected.
     18. **Specify Infrastructure:** Select the specific Infrastructure and click on apply selected.  

4. **Refer as shown below for stage variables:**

   ![passing stage variables for dynamodb_table](media/dynamodbstagevariables.PNG)

   ![passing stage varibles for dynamodb_table](media/dynamodbstagevariables1.PNG)
    
   ![passing stage variables for dynamodb_table](media/dynamodbstagevariables2.PNG)

   ![passing stage variables for dynamodb_table](media/dynamodbstagevariables3.PNG)
5. After passing all the required stage variable values, Click on  **Run Pipeline.**


- Dynamodb table and required resources will be created on successful run of the pipeline.   

## References & Changelog

- Dynamodb table creation template link :
 [stgt-cd-dynamodb](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtcddynamodb/template-studio/Stage/?versionLabel=v1.0.0)

### v1.0.0(Stable)

- This version to create the Dynamodb table and required resources[v1.0.0](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtcddynamodb/template-studio/Stage/?versionLabel=v1.0.0)


