# Manage S3 Resources for DevOps Platform

This documentation provides guidance on creating S3 resources using Terraform. The infrastructure includes managing the S3 resources like Create S3, attaching the policy, Crossregionreplication, S3 Lifecycleconfiguration, Manage ACL ownership control, S3 folder creation,S3 event notifications (SNS/SQS/Lambda) and destroying the resources.

## Prerequisites to create s3 bucket using the template

- S3 Backend Bucket
- KMS Key for encryption

- Make sure you have created the backend S3 bucket.This S3 backend bucket typically refers Amazon S3 bucket as the storage backend for resources created using Terraform. When deploying infrastructure with Terraform, it needs a place to store state information which contains details about the resources it manages which is use to manage the backend bucket should be created to store the statefiles. Refer this documentation [S3 Statefile Bucket](/CICD-Platform/Templates/CD/Terraform/s3_backend_tf/). Use this [Template](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtS3tfbackendtf/template-studio/Stage/?versionLabel=v1.0.2) . For a sample, refer to [DYF_S3_Backend | DYF | Harness](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/pipelines/S3backenddyf/pipeline-studio/?storeType=INLINE).

- Please refer the following the [link](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html) for s3 bucket naming conventions.

- Once S3 Backend bucket is created then create KMS Key.

- For KMS Key creation: Refer this documentation [KMS Key creation](/CICD-Platform/Templates/CD/Terraform/kms_infra_tf/).

- Ensure that the environment-specific parametrized Infrastructure Definition is available under the Environments section, with "S3 Bucket" in all environments. You can check a sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/environments/dev/details?sectionId=INFRASTRUCTURE).

<br>

![Infrastructure Definition](media/infradef.PNG)

<br>

- Make sure you have created the environments under the Environments section of the project. These should be selected while adding Overrides variables. The standard environment naming conventions are: dev, qa, stg, prd. You can refer to the sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/environments).

<br>

![Environments](media/environments.PNG)

<br>

- Ensure that the environment-specific parameters are updated under the Overrides Section Global Environment Tab. Variables like delegate, account_id, VPC_useast1, Subnets_useast1, Cert_useast1, DDAPIKey, etc., should be configured. For more information, refer to [Overrides | DYF | Harness](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/serviceOverrides?serviceOverrideType=ENV_GLOBAL_OVERRIDE).

<br>

![Overrides](media/overrides.PNG)

<br>

- **Note:** Only update the Project-specific variables and not the Org or Account-specific ones.

<br>

![Project Specific Overrides](media/projspecoverrides.PNG)

<br>


## Manage S3 Resources Pipeline Creation

This is to create the pipleline to manage the S3 resources by using the Template [manage-s3-resources-tf](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/ManageS3bucket/template-studio/Pipeline?versionLabel=v1.0.2). Please find the steps below :

<br>

1. Navigate to the Project inside the specific organization in Next Gen Harness.
2. Navigate inside your organization you can select Projects and Choose your respective project from the list.
   <br>
      ![Selecting Project](media/selecting%20project.png)

3. Choose the option **Pipelines** on the left. Click on **Create a Pipeline** as shown below:
   <br>
      ![Creating a Pipeline](media/creating%20a%20new%20pipeline.png)

4. In the Name field, provide the pipeline name.
5. Select Inline Pipeline as shown below:
   <br>
      ![Inline pipeline](media/Inline%20pipeline.png)

6. Click on **use template** and search for **manage-s3-resources-tf** select and click on use template and it should look similar to the below screenshot:
   <br>
      ![using template](media/use_s3_template.png)

7. Click on **Start with Template** option to open the Pipeline Templates selection window. 
8. Pull in the new template by searching **manage-s3-resources-tf** and select it to open the details panel. 
9. From the details panel under Version Label select the latest version stable [v1.0.2](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/ManageS3bucket/template-studio/Pipeline?versionLabel=v1.0.2).
      - **Note:** Prefarable Always use the **stable version**.
10. Click **Use Template** on the bottom right corner to select and close the window as shown below:
   <br>
      ![Selecting Template](media/selecting%20template.png)

11. Once back on the Pipeline page Click **Save** to complete to create the pipeline as shown below:
   <br>
      ![pipeline view](media/pipeline%20view.png)

12. Pipeline is ready now.


13. Click on **Run** option on the top right-side corner of the page to execute the pipeline as shown below:
   <br>
      ![Executing Pipeline](media/Executing%20pipeline.png)


## Template Stages to Manage S3 Resources

- This template is to manage the S3 resources like Create S3,attaching the policy,Crossregionreplication,S3 Lifecycleconfiguration,Manage ACL ownership control,S3 folder creation,S3 event notifications(SNS/SQS/Lambda) and Destrying the resources.

- Stages are mentioned below :

    - Create S3
    - S3 Bucket attach Policy 
    - Cross Region Replication
    - S3 Lifecycle Configuration 
    - Manage ACL Ownership Control  
    - S3 Folder Creation 
    - S3 Event Notifications 
    - Destroy S3 Resources 
    - Destroy CRR 
    - Wiz-scan (This is for Wiz scan)
   <br>

      ![S3 Stages](media/s3%20stages.png)

- Select the appropriate stage required before running the pipeline, 


### Create S3

- This stage to  Create a new S3 bucket.
- Select **Create S3** in the Stages as shown below:

   ![Create S3 Bucket](media/create%20s3%20stage.png)

- Update the following Pipeline variables and stage variables to Create a S3 bucket.

      1. **Action**: Select "Apply" for creating a new S3 bucket and destroy to delete the bucket. 
      2. **Region**: Enter the specific "Region" where the bucket needs to be created.
      3. **Bucket name**: Enter the "Bucket name". Please follow the AWS bucket Naming rules:
      [AWS link to refer for naming ceonvention](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html)
      4. **Specific Environment**: Select the specific environment from these "Dev/Qa/Stage/Prod" and click on **Apply Selected**. 
      5. **Specify Infrastructure**: Select the specific Infrastructure. 

- Please Refer the below screenshots for the stage and pipeline variable values.
   ![pipeline with value for S3 bucket creation](media/s3bucket1.png)



   ![pipeline with vales for S3 bucket creation2](media/s3%20bucket2.png)

### S3 Bucket Attach Policy

- This stage is to apply the policy to s3 bucket.
- If already S3 bucket is created, then select **S3 Bucket attach Policy** in Stage to attach the policy to the S3 bucket and provide bucket name in the pipeline variables.
- If the bucket is not created -> You can select the both stages at one go like Create S3 & S3 Bucket attach Policy.

   ![S3 bucket attach policy](media/s3%20attach%20policy.png)

- Update the following Pipeline variables and Stage variables for attach the Policy to the bucket

      1. **Action:** Select "Apply" to attach a policy document.   
      2. **Region:** Enter the specific "Region". 
      3. **Bucket name:** Enter the "Bucket name" to apply the policy.
      4. **Full Bucket name:** This flag determines whether bucket_name is generated using the standard template format (no) or used as a full custom name (yes).Default value is no. 
      5. **Policy document:** Write the "policy document" in the Json format. 
      6. **Specify Environment:** Select the specific environment "Dev/Qa/Stage/Prod" and click on **Apply Selected**. 
      7. **Specify Infrastructure:** Select the specific Infrastructure.  

- Please refer the below screenshots for the stage and pipeline variable values:
<br>

   ![attach policy1](media/attach%20policy1.png)

<br>

   ![attach policy2](media/attach%20policy2.png)

<br>

- After passing all the values, Click on **Run Pipeline**.

- After successful run of the pipleine.Selected resources will be created (Ex : S3 Bucket & Policy will be attached to that bucket).

### Cross Region Replication

- This stage is to create the two replica S3 buckets in both regions us-east-1 & us-east-2 with the predefined policies. Please refer [this](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html) for better clarification.

- Select **"Cross Region Replication"** in Stages as shown below:
<br>

   ![Cross Region Replication](media/CRR.png)
<br>

- Update the following Pipeline and Stage variables for Cross Region Replication stage:

      1. **Action:** Select "Apply" to create cross region replication. 
      2. **Region:** Enter the specific "Region". 
      3. **Bucket name:** Enter the "Bucket name".  
      4. **Specify Environment:** Select the specific environment "Dev, Qa, Stage, Prod" and click on **Apply Selected**. 
      5. **Specify Infrastructure:** Select the specific Infrastructure. 

- Please Refer the below screenshot for the stage and pipeline variable values:

<br>

   ![Pipeline Variables CRR](media/Pipeline%20variables%20crr.png)



   ![variables crr1](media/variables%20for%20crr1.png)

<br>

- After passing all the values, Click on **Run Pipeline.**

- Desired replication buckets will be created on successful run of the pipepline.

### Cross Region Replication for Existing Buckets

- This stage enables the Cross-Region Replication (CRR) feature for existing Amazon S3 buckets, with the source bucket located in the us-east-1 region and the destination bucket in the us-east-2 region. The replication setup uses predefined IAM policies and bucket policies. Please refer [this](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html) for better clarification.

- Select **"CRR for Existing S3 Buckets"** in Stages as shown below:
<br>

   ![CRR for Existing S3 Buckets](media/crr-s3-existing-stage.PNG)
<br>

- Update the following Pipeline and Stage variables for Cross Region Replication stage:

      1. **Action:** Select "CRRFOREXISTINGS3" to create cross region replication. 
      2. **Region:** Enter the specific "Region". 
      3. **Bucket name:** For Cross Region Replication stage skip this variable.
      4. **Full Bucket name:** For Cross Region Replication stage skip this variable.
      5. **Source Bucket:** Enter the source bucket.
      6. **Destination Bucket:** Enter the destination bucket.
      7. **Role name:** Enter a name for the IAM role used for S3 cross-region replication.  
      8. **Specify Environment:** Select the specific environment "Dev, Qa, Stage, Prod" and click on **Apply Selected**. 
      9. **Specify Infrastructure:** Select the specific Infrastructure. 

- Please Refer the below screenshot for the stage and pipeline variable values:

<br>

   ![Pipeline Variables CRR](media/crr-s3-existing-var1.PNG)


   ![Stage Variables for CRR](media/crr-s3-existing-var2.PNG)

   ![Stage Variables for Infra](media/crr-s3-existing-var3.PNG)

<br>

- After passing all the values, Click on **Run Pipeline.**

- Cross-Region Replication (CRR) is enabled for both the source and destination S3 buckets to ensure data is replicated across regions.

### S3 Lifecycle Configuration

- This stage is set the lifecycle configuration for s3 bucket

- It is set of rules that you define to automate the management of objects stored in your S3 bucket.

- Select **S3 Lifecycle Configuration** in the stages to Create a S3 Lifecycle Configuration as shown below screenshot:

<br>

   ![s3 lifecycle config](media/s3%20life%20cycle%20config.png)
<br>

- Update the following Pipeline and Stage variables for S3 Lifecycle Configuration

      1. **Action:** Select "Apply" for S3 Lifecycle Configuration.
      2. **Region:** Enter the specific "Region". 
      3. **Bucket name:** Enter the "Bucket name".  
      4. **Days:** You need to specify the number of days in S3 lifecycle configuration to determine when objects should be transitioned to another storage class or deleted automatically.   
      5. **Specify Environment:** Select the specific environment "Dev, Qa, Stage, Prod" and click on **Apply Selected**. 
      6. **Specify Infrastructure:** Select the specific Infrastructure.

- Please Refer the below screenshot for the pipeline and stage variable values:

<br>

![pipeline and stage variable values for life cycle config](media/s3%20life%20cycle%20config1.png)


![pipeline and stage variable values for life cycle config2](media/s3%20lif%20cycle%20config2.png)

<br>

- After passing all the values, Click on **Run Pipeline**
- Resources will be created on successful run of the pipleine.

### Manage ACL Ownership Control

- This stage to manage the ACL Ownership control on the S3 bucket.

- Select **Manage ACL Ownership Control** in the stages as shown below:

<br>

![ManageACL Stage](media/manage%20ACL%20stage.png)

<br>

- Update the following Pipeline and Stage variable values for Manage ACL Ownership Control:
      1. **Action:** Select "Apply”.  
      2. **Region:** Enter the specific "Region”. 
      3. **Bucket name:** Enter the "Bucket name”.  
      4. **Object_Ownership:** Select the permissions from below options: 
         - BucketOwnerEnforced 
         - ObjectWriter 
         - BucketOwnerPreferred 
      5. **Specify Environment:** Select the specific environment "Dev, Qa, Stage, Prod” and click on **Apply Selected**. 
      6. **Specify Infrastructure:** Select the specific Infrastructure. 
- Refer the below screenshot for the stage and pipeline variable values.

<br>

![variable values for Manage ACL](media/variable%20values%20for%20manageacl1.png)


![variable values for manage ACL1](media/variable%20values%20for%20manageacl2.png)

<br>

- After passing all the values, Click on **Run Pipeline**.

- Resources will be created on the successful run of the pipeline.


### S3 Folder Creation

- This stage to create the folder inside the S3 bucket.

- Select **S3 Folder Creation** stage in the stages as shown below:

<br>

   ![S3 Folder Creation](media/s3%20folder%20creation.png)

<br>

- Update the following Pipeline and Stage variable values for S3 Folder Creation
      1. **Action:** Select "Apply”.
      2. **Region:** Enter the specific "Region”. 
      3. **Bucket name:** Enter the "Bucket name”.
      4. **Folder:** Mention the folder name which needs to be created. 
      5. **Filepath:** Path of the file name.  
      6. **Specify Environment:** Select the specific environment "Dev, Qa, Stage, Prod” and click on **Apply Selected**. 
      7. **Specify Infrastructure:** Select the specific Infrastructure. 
- Please refer the below screenshots for the stage and pipeline variable example values:

<br>

   ![variable values for folder creation](media/folder%20creation%20values1.png)

   ![variable values for folder creation1](media/folder%20creation%20values2.png)

   ![variable values for folder creation](media/folde%20creation%20values3.png)

<br>

- After passing the values, Click on **Run Pipeline**.

- Folders will be created on successful run on the pipeline.

### S3 Event Notifications

- This stage to enable the notification for the event like SNS,SQS,LAMBDA.

- Select **S3 event notifications** in the stages as shown below:

<br>

   ![S3 Event Notifications](media/s3%20event%20notifications.png)

<br>

- Update the following Pipeline and Stage variable values for S3 event notifications.
      1. **Action:** Select "Apply”.  
      2. **Region:** Enter the specific "Region”. 
      3. **Bucket name:** Enter the "Bucket name”.  
      4. **event_type:** Select the event type as required from below options: 
         - SNS 
         - SQS 
         - Lambda  
      5. **event_arn:** Provide the arn of the event type that has been choosen for event type. Eg: lambda, sns, sqs. 
      6. Specify Environment: Select the specific environment "Dev, Qa, Stage, Prod” and click on **Apply Selected**. 
      7. **Specify Infrastructure:** Select the specific Infrastructure. 

- Please refer the below screenshot for the stage and pipeline variable example values:

<br>

   ![Event Type variable values1](media/eventvalues1.png)


   ![Event Type variable values2](media/event%20values2.png)


   ![Event Type variable values3](media/event%20values3.png)

<br>

- After passing all the values, Click on **Run Pipeline**.

- Event notifications will be created on successful run of the pipleline.


### Destroy S3 Resources
- This stage is to destroy the s3 resources which created the by above stepes like create s3,s3 attach policy,Manage acl,s3 folder creation,event notifications.
- To destroy the  S3 resource select **Destroy S3 Resources** from the stages as shown below:
<br>

   ![Destroy S3 Resources](media/Destroy%20s3%20resources.png)

<br>

- Update the following Pipeline and Stage variable values to destroy a bucket or any s3 resources.
      1. **Action:** Select "Destroy”.  
      2. **Region:** Enter the specific "Region”. 
      3. **Bucket name:** Enter the "Bucket name”.
         ![variable values for delete resources](media/delete%20resource%20variable%20values.png)
      4. **Resources:** Select the right resource to be deleted from the below list and refer below screenshot:
         - Createbucket 
         - S3attachpolicy 
         - Lifecycleconfiguration 
         - Manageaclownership 
         - S3foldercreation 
         - S3eventnotification 
      ![delete resource](media/delete%20resource.png)
      5. **event_type:** select event type which you want to destroy from the below list and refer screeshot below:
         - SNS 
         - SQS 
         - LAMBDA 

      ![destroy event type](media/destroy%20event%20type.png)
         
      6. **Specify Environment:** Select the specific environment "Dev, Qa, Stage, Prod” and click on **Apply Selected**. 
      7. **Specify Infrastructure:** Select the specific Infrastructure. 
         ![Event Type variable values3](media/event%20values3.png)

- After passing all the values, Click on **Run Pipeline**.

- Resources will be destoyed on successful run of the pipeline.

### Destroy CRR

- This stage is the Destroys the Cross regions replication resources.Select the **Destroy CRR** stage in the stages as shown below:
<br>

   ![Destroy CRR](media/Destro%20crr.png)

<br>

- As mentioned Cross region replication is the independent stage,So this need to destroyed in this separate stage.

- Update the following Pipeline and Stage variable values to destroy CRR.
      1. **Action:** Select "CrossRegion”.  
      2. **Region:** Enter the specific "Region”. 
      3. **Bucket name:** Enter the "Bucket name”. 
      4. **Specify Environment:** Select the specific environment "Dev, Qa, Stage, Prod” and click on **Apply Selected**. 
      5. **Specify Infrastructure:** Select the specific Infrastructure. 

- Please Refer below two screenshots for the stage and pipeline variable example values.
<br>

   ![destroy crr variable values1](media/destroy%20crr%20values1.png)

<br>

   ![destroy crr variable values2](media/destroy%20crr%20values2.png)
      

- After passing all the values, Click on **Run Pipeline**.

- CRR resources will be destoyed on successful run of the pipeline.

<br>

### Destroy CRR for Existing Buckets

- This stage is the Destroys the Cross regions replication resources.Select the **Destroy CRR for Existing Buckets** stage in the stages as shown below:
<br>

   ![Destroy CRR](media/destroy-crr-s3-existing.PNG)

<br>

- As mentioned Cross region replication is the independent stage,So this need to destroyed in this separate stage.

- Update the following Pipeline and Stage variable values to destroy CRR.

   1. **Action:** Select "CRRFOREXISTINGS3" to create cross region replication. 
   2. **Region:** Enter the specific "Region". 
   3. **Bucket name:** For Cross Region Replication for existing stage skip this variable.
   4. **Full Bucket name:** For Cross Region Replication for existing stage skip this variable.
   5. **Role name:** Enter a name for the IAM role used for S3 cross-region replication. 
   6. **Specify Environment:** Select the specific environment "Dev, Qa, Stage, Prod” and click on **Apply Selected**. 
   7. **Specify Infrastructure:** Select the specific Infrastructure. 

- Please Refer below two screenshots for the stage and pipeline variable example values.
<br>

   ![destroy crr variable values1](media/destroy-crr-var1.PNG)

<br>

   ![destroy crr variable values2](media/destroy-crr-var2.PNG)
      

- After passing all the values, Click on **Run Pipeline**.

- CRR resources will be destoyed on successful run of the pipeline.

<br>

## Notes & Changelog

**Important Notes:**

1. Cross Region Replication Stage should not be combied with any other stage in template.
2. Create s3, S3 bucket policy,S3 Lifecycle Configuration ,Manage ACL Ownership Control,S3 Folder Creation,S3 Event Notifications Stages can be combined in on go.
3. Do not select **All Stages** option.
4. Added the new varible **full_bucket_name** This flag determines whether the provided bucket_name should be treated as a fully defined bucket name or if it should be auto-generated using the standard naming convention.

**Manage S3 Template:**

- Manage S3 Resource template link is here :
 [Manage-S3-bucket-TF](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/ManageS3bucket/template-studio/Pipeline/?versionLabel=v1.0.2)

### v1.0
- This is the beta version of the S3 resources with single stage like creating the S3 bucket
  [v1.0](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/ManageS3bucket/template-studio/Pipeline?versionLabel=v1.0)

### v1.0.2(Stable)

- This version consists of manage all the S3 resources like Create S3,Bucket attach Policy,Cross Region Replication,S3 Lifecycle Configuration Manage ACL Ownership Control,S3 Folder Creation,S3 Event Notifications(SNS/SQS,Lambda) and Destrying the resources.
 [v1.0.2](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/ManageS3bucket/template-studio/Pipeline?versionLabel=v1.0.2)

### v1.1.0

- **Cross Region Replication for existing buckets:** Introduced a new stage called crr for existing S3 buckets to enable cross-region replication
- **Destroy CRR for Existing Buckets:** Implemented functionality to destroy CRR configurations for existing buckets when no longer required.
- **S3 Policy Validation Enhancement:** Added validation logic to detect and handle wildcard entries (*) in S3 bucket policies to improve security posture.
- **Policy Handling for Legacy Buckets:** Included support for applying S3 policies to older buckets not created via the current infrastructure templates, especially those following a different naming convention.
- **Wiz Fixes:** Applied various fixes and improvements to address issues identified in Wiz security scans.
   [v1.1.0](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/ManageS3bucket/template-studio/Pipeline/?versionLabel=v1.1.0)