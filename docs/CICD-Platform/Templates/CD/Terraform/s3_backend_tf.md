# S3 Statefile Bucket for DevOps Platform

This documentation provides guidance on creating a Backend S3 bucket for the Terrafrom statefiles.To run the terraform statefile bucket should be mandatory.


## S3 Backed Bucket Creation Using the Template


- S3 backend bucket typically refers to using an Amazon S3 bucket as the storage backend for services like Terraform When deploying infrastructure with Terraform. It needs a place to store state information which contains details about the resources it manages.
- By using S3 backend bucket multiple team members or automated processes can collaborate on managing infrastructure using Terraform without risking conflicts or inconsistencies that might arise from local state files. Additionally it provides a centralized location for managing and versioning Terraform state which is essential for maintaining infrastructure reliability and consistency.

## Prerequisites

- Make sure you have created the environments under the 'Environments' section of the project. These should be selected while adding Overrides variables. The standard environment naming conventions are: dev, qa, stg, prd. You can refer to the sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/environments).

- Please refer the following the [link](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html) for s3 bucket naming conventions.

- Ensure that the environment-specific parameters are updated under the Overrides Section Global Environment Tab. Variables like **delegate**, **account_id** should be configured. For more information, refer to [Overrides | DQN | Harness](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/cd/orgs/Customer_Technology/projects/DQN/serviceOverrides). 
    ![Override Project](media/overridessection.PNG)

    ![Override values](media/overridevalues.png)

- Please refer [(Delegates | Harness)](https://platform.ual.com/CICD-Platform/Delegates/configuration_profile_onboarding/) for more information on the delegates

- Ensure that the environment-specific parametrized Infrastructure Definition is available under the Environments section, You can check a sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/cd/orgs/Customer_Technology/projects/DQN/environments/dev/details?sectionId=INFRASTRUCTURE).If it is not available please create the Infrastructure definition
![InfrastructureDefination](media/Infrastructuredefination.PNG)
    
    **Please follow the below steps to create Infrastructure definition:**

    1. Navigate to the Infrastructure definition under the Environments section .
    2. Click on **Infrastructure definition** it will open up a window
        ![InfrastructureDefination](media/newinfrastructure.PNG)
    3. Provide the values to create Infrastructure definition
        - **Name** It can be any name specific to the use case (Ex : Infra-s3)
        - **Deployment Type** Select the deployment type
        - **Select Infrastructure Type**  Select the Select Infrastructure Type refer the icon for more details
        - **Connector** Select the connecter under cluster details section
        - **Namespace** Enter the namespace
        ![InfrastructureDefination](media/newinfrastructure2.PNG)
    4. Save the details it will be added.

## Creating a New Pipeline

**Please follow the below steps:**

1. Navigate to the Project inside the specific organization in Next Gen Harness.   
2. Navigate inside your organization you can select **Projects** and Choose your respective project from the list as shown below:
    ![Selecting Project](media/selectingtheproject.png)

3. Choose the option Pipelines on the left. Click on **Create a Pipeline** as shown below:
    ![Creating a Pipeline](media/creatingathenewpipeline.png)

4. In the Name field, provide the pipeline name and click on **Continue** to select the stage template. 
    ![Name the pipeline](media/providingnameforthepipeline.png)

5. Click on **Add stage** and click on **Use template** as shown below:
    ![searching a template for backend](media/choosingthetemplate.png)

6. Pull in the new template by searching in the search box type with name **"stgt-S3-backend-tf"** to pull the backend template.   
7. Select [stgt-S3-backend-tf](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtS3tfbackendtf/template-studio/Stage/?versionLabel=v1.0.2) to open the details panel. 
8. From the details panel under Version Label select the stable version([v1.0.2](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtS3tfbackendtf/template-studio/Stage/?versionLabel=v1.0.2)).
    - **Note:** Preferable Always use the **stable version**
    ![Selecting the template](media/selectingtemplateforbackendimage.png)

9. Click on **Use Template** at the bottom right corner to select and close the window.
10. Provide the Stage name “creates3backend” and click on **set up stage** as shown below:
    ![Passing Name at Stage](media/naming%20at%20a%20stage.png)

11. Click on **Save** at the top right corner of the page as shown below:

    ![Saving the pipeline for backend bucket](media/savingthepipelinebackendbucket.png)

12. The Pipeline has been created successfully.

## **Executing the Pipeline**

**Please follow the below steps to execute the pipeline:**

1. Click on **Run** option on the top right-side corner of the page to execute the pipeline as shown below: 

    ![ Execute the backend pipeline](media/executebackendpipeline.png)

    - **Provide the stage variable values as shown below:**

    1. **Region:** select the specific region (eg: us-east-1, us-east-2).
        ![Stage variable values](media/stagevariablesforbackends3.png)

    2. **Specify Environment:** Select the specific environment "dev, qa, stg, prd and click on apply selected. 
    - **Refer as shown below:**
        ![env name ](media/envnamesinharness.png)
    3. **Specify Infrastructure:** Select the specific Infrastructure and click on apply selected. 
    - **Refer as shown below:**
        ![env and infra for backend](media/envandinfraforbackends3.png)
2. After passing all the values, Click on **Run Pipeline.**

3. Backend S3 bucket will be created on successful run of the pipeline.

## Notes

- Appci value is picked up from the project name and the sample s3 bucket name that will be generated following format : {appci}-statefile-{region}-{env}-{account_id}


## References & Changelog

- S3 Backend bucket creation template link :
 [stgt-S3-backend-tf](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtS3tfbackendtf/template-studio/Stage/?versionLabel=v1.0.2)


### v1.0.2(Stable)

- This version to create the s3 backend bucket
 [v1.0.2](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtS3tfbackendtf/template-studio/Stage/?versionLabel=v1.0.2)


