# EventBridge Scheduler Infra Set Up

This documentation offers instructions for setting up EventBridge Scheduler infrastructure utilizing SQS, SNS, dead letter queues, and their subscriptions implemented using Terraform.

## EventBridge Scheduler

Amazon EventBridge Scheduler is a serverless solution for creating, running, and managing tasks centrally. It can scale to handle millions of tasks, invoking over 270 AWS services and 6,000 API operations without requiring infrastructure management. The service ensures reliable task delivery, automatically adjusting schedules based on the availability of targets. Users can create recurring schedules with cron and rate expressions or configure one-time triggers, set flexible delivery windows, define retry limits, and establish maximum retention times for failed attempts.

## SQS
Amazon Simple Queue Service (SQS) is a secure and durable hosted queue that enables integration and decoupling of distributed software systems. It includes features like dead-letter queues and cost allocation tags, and offers a generic web services API accessible through any supported AWS SDK programming language.

## SNS
Amazon Simple Notification Service (SNS) is a web service that manages the delivery of messages to subscribing clients. It consists of two types of clients: publishers (producers) and subscribers (consumers). Publishers send messages to a topic, which serves as a communication channel. Subscribers, such as web servers, email addresses, Amazon SQS queues, and AWS Lambda functions, receive messages via supported protocols (Amazon SQS, HTTP/S, email, SMS, and AWS Lambda) when subscribed to the topic.

## Creating a New Pipeline

**Please follow the below steps:**

1. Navigate to the **Projects** in specific organization in Next Gen Harness.   
2. Navigate to your organization. Select **Projects** and choose your respective project from the list below: 
    ![Selecting Project](media/selectingtheproject.png)

3. Choose the option Pipelines on the left. Click on **Create a Pipeline** as shown below:
    ![Creating a Pipeline](media/creatingathenewpipeline.png)

4. In the Name field, provide the pipeline name and select  **Start with Template** to select the pipeline template. 
    ![Name the pipeline](media/eb-createpipeline.png)
 
5. Pull in the new template by searching in the search box type with name **"pt-eventbridge-scheduler-v2"** to pull the backend template.   

6. Select [pt-eventbridge-scheduler-v2](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/pteventbridgeschedulerv2/template-studio/Pipeline/?branch=main&versionLabel=v0.0.2) to open the details panel. 

7. From the details panel under Version Label select the version([v0.0.2](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/pteventbridgeschedulerv2/template-studio/Pipeline/?branch=main&versionLabel=v0.0.2)).

8. Click on **Use Template** at the bottom right corner to select and close the window.

    ![Selecting the template](media/eb-pipelinetemplate.png)



9. Click on **Save** at the top right corner of the page as shown below:

    ![Saving the pipeline](media/eb-savepipeline.png)

10. The Pipeline has been created successfully.

## **Executing the Pipeline**

**Please follow the below steps to execute the pipeline:**

1. Click on **Run** option on the top right-side corner of the page to execute the pipeline as shown below: 

    ![Execute the pipeline](media/eb-runpipeline.png)

2. Create Infrastructure: Choose **Infrastructure** from the stages and then click on **Create Infrastructure** under the actions variables. 

    ![create infra](media/eb-createinfra.png)

    **Below are the variables along with their descriptions:**

    1. **notificationEmail:** Please provide the email address where notifications should be sent.

    2. **servicename:** Please provide the name of the service for which the infrastructure is being created.

    3. **message_retention_period_primary:** Configure the Amazon SQS message retention period for the primary region queue to range from 1 minute to 14 days, with the default set at 4 days. Messages are automatically deleted once the retention period is reached.

    4. **visibility_timeout:** Set a visibility timeout on the message, a period of time during which SQS prevents other consumers from receiving and processing the message. The default visibility timeout for a message is 30 seconds.

    5. **receive_count:** Set the receive count, refers to the number of times a message has been received from a queue. 

    6. **message_retention_period_secondary:** Configure the Amazon SQS message retention period for the secondary region queue to range from 1 minute to 14 days, with the default set at 4 days. Messages are automatically deleted once the retention period is reached.

    7. **Action:** Select the specific action to perform. Use this to create or destroy infrastructure or subscription.

    8. **Specify Environment and Infrastructure:** Select the specific Infrastructure. 

3. After passing all the values, Click on **Run Pipeline.**

4. EventBridge Scheduler infra will be created on successful run of the pipeline.

5. Below resources will be created in primary and secondary region after executing Create Infrastructure stage:

    - SQS queue policies
    - SNS topics
    - Message Queues and Dead Letter queues

6. Choose **Subscription** from stages and then click on **Create Subscription** under actions variables. This step will create SNS and SQS subscriptions in both primary and secondary region. Refer variable description given above.

    ![create infra](media/eb-createsubscription.png)

7. Choose **Infrastructure** from the stages and then click on **Create Infrastructure** under the actions variables. This step will destroy the infrastructure created using pipeline. Refer variable description given above.

    ![create infra](media/eb-destroyinfra.png)


8. Choose **Subscription** from stages and then click on **Destroy Subscription** under actions variables. his step will destroy the subscriptions created using pipeline. Refer variable description given above.

    ![create infra](media/eb-destroysubscription.png)

## References & Changelog

- Event Bridge Scheduler infra creation template link :
 [pt-eventbridge-scheduler-v2](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/pteventbridgeschedulerv2/template-studio/Pipeline/?branch=main&versionLabel=v0.0.2)


### v0.0.2

- use this version to create Event Bridge Scheduler infra [v0.0.2](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/pteventbridgeschedulerv2/template-studio/Pipeline/?branch=main&versionLabel=v0.0.2)


