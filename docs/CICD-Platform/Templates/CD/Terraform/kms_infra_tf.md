# KMS infra creation for DevOps Platform

This documentation provides guidance on creating KMS infra with Terraform.

## KMS infra creation using the template

- AWS KMS keys (KMS keys) are the primary resource in AWS KMS. You can use a KMS key to encrypt, decrypt, and re-encrypt data. It can also generate data keys that you can use outside of AWS KMS. Typically, you'll use symmetric encryption KMS keys, but you can create and use asymmetric KMS keys for encryption or signing, and create and use HMAC KMS keys to generate and verify HMAC tags.
- An AWS KMS key is a logical representation of a cryptographic key. A KMS key contains metadata, such as the key ID, key spec, key usage, creation date, description, and key state. Most importantly, it contains a reference to the key material that is used when you perform cryptographic operations with the KMS key.

## Creating a New Pipeline

**Please follow the below steps:**

1. Navigate to the **Projects** in specific organization in Next Gen Harness.   
2. Navigate to your organization. Select **Projects** and choose your respective project from the list below: 
    ![Selecting Project](media/selectingtheproject.png)

3. Choose the option Pipelines on the left. Click on **Create a Pipeline** as shown below:
    ![Creating a Pipeline](media/creatingathenewpipeline.png)

4. In the Name field, provide the pipeline name and click on **Continue** to select the stage template. 
    ![Name the pipeline](media/namingpipelinekms.PNG)

5. Click on **Add stage** and click on **Use template** as shown below:

    ![choosing a template](media/choosingkmstemplate.PNG)
    
6. Pull in the new template by searching in the search box type with name **"stgt-cd-kms"** to pull the backend template.   
7. Select [stgt-cd-kms](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtcdkms/template-studio/Stage/?versionLabel=v1.0.0) to open the details panel. 
8. From the details panel under Version Label select the stable version([v1.0.0](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtcdkms/template-studio/Stage/?versionLabel=v1.0.0)).
    - **Note:** It is preferable to always use the stable version.
    ![Selecting the template](media/selectingthetemplateforkms.PNG)

9. Click on **Use Template** at the bottom right corner to select and close the window.
10. Provide the Stage name "kms_infra" and click on **set up stage**:
    ![Passing Name at Stage](media/providingnameforkmsstage.PNG)

11. Click on **Save** at the top right corner of the page as shown below:

    ![Saving the pipeline for kms key infra](media/savingthepipelineforkms.PNG)

12. The Pipeline has been created successfully.

## **Executing the Pipeline**

**Please follow the below steps to execute the pipeline:**

1. Click on **Run** option on the top right-side corner of the page to execute the pipeline as shown below: 

    ![Execute the kms pipeline](media/executingkmspipeline.PNG)

    - **Provide the stage variable values as shown below:**

    1. **Region:** Select the specific region (eg: us-east-1, us-east-2).
    2. **kms_policy_document:** pass the json policy that you want to attach to kms key.
    3. **deletion_window_in_days:** Pass the value anything in between 7-30.
    4. **action:** Select **KMS Infra-Apply** for creating KMS infra otherwise **KMS Infra-Destroy** for destroying KMS infra.
    5. **Specify Environment:** Select the specific environment "Dev, Qa, Stage, Prod" and click on apply selected. 
    6. **Specify Infrastructure:** Select the specific Infrastructure and click on apply selected. 

- **Refer as shown below for stage variables:**
    
    ![passing stage varibles for kms infra](media/passingstagevariablesforkms.PNG)

    ![passing stage variables for kms infra](media/passinginfraforkms.PNG)

2. After passing all the values, Click on **Run Pipeline.**

3. KMS infra will be created on successful run of the pipeline.

## References & Changelog

- KMS infra creation template link :
 [stgt-cd-kms](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtcdkms/template-studio/Stage/?versionLabel=v1.0.0)


### v1.0.0(Stable)

- This version to create KMS infra[v1.0.0](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtcdkms/template-studio/Stage/?versionLabel=v1.0.0)


