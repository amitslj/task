# SNS Topic and SNS Subscription creation for DevOps Platform

This documentation provides guidance on creating SNS topic and SNS subscription with Terraform.

## SNS Topic and SNS Subscription Creation Using the Template

- Amazon Simple Notification Service (Amazon SNS) is a managed service that provides message delivery from publishers to subscribers (also known as producers and consumers). Publishers communicate asynchronously with subscribers by sending messages to a topic, which is a logical access point and communication channel. Clients can subscribe to the SNS topic and receive published messages using a supported endpoint type, such as Amazon Data Firehose, Amazon SQS, AWS Lambda, HTTP, email, mobile push notifications, and mobile text messages (SMS).

## Creating a New Pipeline

**Please follow the below steps:**

1. Navigate to the **Projects** in specific organization in Next Gen Harness.   
2. Navigate to your organization. Select **Projects** and choose your respective project from the list below: 
    ![Selecting Project](media/selectingtheproject.png)

3. Choose the option Pipelines on the left. Click on **Create a Pipeline** as shown below:
    ![Creating a Pipeline](media/creatingathenewpipeline.png)

4. In the Name field, provide the pipeline name and click on **Continue** to select the stage template. 
    ![Name the pipeline](media/namingpipelinesns.PNG)

5. Click on **Add stage** and click on **Use template** as shown below:

    ![choosing a template](media/choosingsnstemplate.PNG)
    
6. Pull in the new template by searching in the search box type with name **"stgt-cd-sns"** to pull the backend template.   
7. Select [stgt-cd-sns](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdsns/template-studio/Stage/?versionLabel=v1.0.0) to open the details panel. 
8. From the details panel under Version Label select the stable version([v1.0.0](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdsns/template-studio/Stage/?versionLabel=v1.0.0)).
    - **Note:** It is preferable to always use the stable version.
    ![Selecting the template](media/selectingthetemplateforsns.PNG)

9. Click on **Use Template** at the bottom right corner to select and close the window.
10. Provide the Stage name "sns_topic_subscription" and click on **set up stage** as shown below:
    ![Passing Name at Stage](media/providingnameforsnsstage.PNG)

11. Click on **Save** at the top right corner of the page as shown below:

    ![Saving the pipeline for backend bucket](media/savingthepipelineforsns.PNG)

12. The Pipeline has been created successfully.

## **Executing the Pipeline**

**Please follow the below steps to execute the pipeline:**

1. Click on **Run** option on the top right-side corner of the page to execute the pipeline as shown below: 

    ![Execute the backend pipeline](media/executingsnspipeline.PNG)

    - **Provide the stage variable values as shown below:**

    1. **Region:** Select the specific region (eg: us-east-1, us-east-2).
    2. **create_sns_topic:** Select true or false based on requirement. (eg:True for creating SNS Topic).
    3. **snstopic_name:** Pass the value of SNS Topic name as per requirement.(eg:servicenameTopic)
    4. **create_fifo_topic:** Select true or false based on requirement. If you need to create a FIFO Topic type then **true** otherwise **false**.
    5. **enable_sns_subscription:** Select true or false based on requirement. If you need to have subscriptions then **true** otherwise **false**.
    6. **enable_sns_queue_subscription:** Select true or false based on requirement. If you need to have queue subscriptions for SNS Topic then **true** otherwise **false**.
    7. **enable_sns_lambda_subscription:** Select true or false based on requirement. If you need to have lambda subscriptions for SNS Topic then **true** otherwise **false**.
    8. **enable_sns_email_subscription:**- Select true or false based on requirement. If you need to have email subscriptions for SNS Topic then **true** otherwise **false**.
    9. **protocol:** Select one of the values from the list(sqs/lambda/email) based on requirement.
    10. **queue_name:** Pass the queue name if you have selected **true** for **enable_sns_queue_subscription** and protocol as **sqs** otherwise **false.**
    11. **lambda_functionname:** Pass the lambdafunction name if you have selected **true** for **enable_sns_lambda_subscription** and protocol as **lambda** otherwise **false.**
    12. **email_id:** Pass the email id if you have selected **true** for **enable_sns_email_subscription** and protocol as **email** otherwise **false.**
    13. **action:** Select **SNS Infra-Apply** for creating SNS infra otherwise **SNS Infra-Destroy** for destroying SNS infra.
    14. **Specify Environment:** Select the specific environment "Dev, Qa, Stage, Prod" and click on apply selected. 
    15. **Specify Infrastructure:** Select the specific Infrastructure and click on apply selected. 

- **Refer as shown below for stage variables:**

    ![passing stage variables for sns infra](media/passingstagevariablesforsns.PNG)

    
    ![passing stage varibles for sns infra](media/passingstagevariablesforsns1.PNG)
    
    ![passing stage variables for sns infra](media/passingstagevariablesforsns2.PNG)

    ![passing stage variables for sns infra](media/passinfrsforsns.PNG)

2. After passing all the values, Click on **Run Pipeline.**

3. SNS Topic and required resources will be created on successful run of the pipeline.

## References & Changelog

- SNS creation template link :
 [stgt-cd-sns](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdsns/template-studio/Stage/?versionLabel=v1.0.0)


### v1.0.0(Stable)

- This version to create the SNS Topic and subscription[v1.0.0](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdsns/template-studio/Stage/?versionLabel=v1.0.0)


