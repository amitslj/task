# SQS Queue Creation for DevOps Platform

This documentation provides guidance on creating SQS queue with Terraform.

## SQS Queue Creation Using the Template

- Amazon Simple Queue Service (Amazon SQS) is a fully managed message queuing service offered by Amazon Web Services (AWS). It enables you to decouple and scale microservices, distributed systems, and serverless applications. SQS allows you to send, store, and receive messages between software components without losing messages or requiring other services to be always available.

## Creating a New Pipeline

**Please follow the below steps:**

1. Navigate to the **Projects** in specific organization in Next Gen Harness.   
2. Navigate to your organization. Select **Projects** and choose your respective project from the list below: 
    ![Selecting Project](media/selectingprojectsqs.png)

3. Choose the option Pipelines on the left. Click on **Create a Pipeline** as shown below:
    ![Creating a Pipeline](media/creatingathenewpipelinesqs.png)

4. In the Name field, provide the pipeline name and click on **Continue** to select the stage template. 
    ![Name the pipeline](media/sqscreatingpipeline.PNG)

5. Click on **Add stage** and click on **Use template** as shown below:

    ![choosing a template](media/sqschoosingsnstemplate.png)
    
6. Pull in the new template by searching in the search box type with name **"stgt-cd-sqs"** to pull the backend template.   
7. Select [stgt-cd-sqs](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtcdsqs/template-studio/Stage/?branch=main&versionLabel=v1.0.0) to open the details panel. 
8. From the details panel under Version Label select the stable version([v1.0.0](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtcdsqs/template-studio/Stage/?branch=main&versionLabel=v1.0.0)).
    - **Note:** It is preferable to always use the stable version.
    ![Selecting the template](media/selectingthetemplateforsqs.png)

9. Click on **Use Template** at the bottom right corner to select and close the window.
10. Provide the Stage name "sqs_infra" and click on **set up stage** as shown below:
    ![Passing Name at Stage](media/providingnameforsqsstage.png)

11. Click on **Save** at the top right corner of the page as shown below:

    ![Saving the pipeline for backend bucket](media/savingthepipelineforsqs.png)

12. The Pipeline has been created successfully.

## **Executing the Pipeline**

**Please follow the below steps to execute the pipeline:**

1. Click on **Run** option on the top right-side corner of the page to execute the pipeline as shown below: 

    ![Execute the backend pipeline](media/sqsinfraexecutingsnspipeline.png)

    - **Provide the stage variable values as shown below:**

    1. **Region:** Select the specific region (eg: us-east-1, us-east-2).
    2. **queue_name:** Pass the value of SQS Queue name as per requirement.(eg:sqsqueuename).
    3. **create_fifo_queue:** Select true or false based on requirement. If you need to create a FIFO queue type then **true** otherwise **false**.
    4. **number_of_queues:** Pass the value of number of queues as per requirement.
    5. **action:** Select **SQS Infra-Apply** for creating SQS infra otherwise **SQS Infra-Destroy** for destroying SQS infra.
    6. **Specify Environment:** Select the specific environment "Dev, Qa, Stage, Prod" and click on apply selected. 
    7. **Specify Infrastructure:** Select the specific Infrastructure and click on apply selected. 

2. Refer as shown below for stage variables:

    ![passing stage variables for sqs infra](media/passingstagevariablesforsqs.PNG)

    
    ![passing stage varibles for sqs infra](media/passingstagevariablesforsqs1.PNG)
    

3. After passing all the values, Click on **Run Pipeline.**

4. SQS Infra and required resources will be created on successful run of the pipeline.

## References & Changelog

- SQS Infra creation template link :
 [stgt-cd-sqs](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtcdsqs/template-studio/Stage/?branch=main&versionLabel=v1.0.0)


### v1.0.0(Stable)

- This version to create the SQS Infra[v1.0.0](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtcdsqs/template-studio/Stage/?branch=main&versionLabel=v1.0.0)


