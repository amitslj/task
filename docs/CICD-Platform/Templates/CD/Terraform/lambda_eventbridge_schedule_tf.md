# Lambda EventBridge Schedule Trigger

This documentation provides guidance on using the Harness [stgt-lambda-eventbridge-tf](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtlambdaeventbridgetf/template-studio/Stage?versionLabel=v1.0.1&branch=main) template to create AWS Lambda functions with EventBridge schedule triggers. The template allows you to configure a scheduled event that triggers the Lambda function at specified intervals.

## Key Features:
* **Create an EventBridge Schedule Trigger During Lambda Function Deployment**:
    - **Deploy Lambda and EventBridge schedule in one step**: Automatically creates a new Lambda function alongside an associated EventBridge rule that triggers the Lambda at the specified interval.
    - **Flexible scheduling**: Schedule the Lambda invocation using cron or rate expressions, such as **rate(1 hour)** or **cron(0 12 * * ? *)**.
* **Create an EventBridge Schedule Trigger for an Existing Lambda Function**:
    - **Link EventBridge to an existing Lambda function**: Attach a scheduled trigger to an already deployed Lambda function without modifying the Lambda itself.
    - **Simple runtime input**: Provide the Lambda function name at runtime, and the template will automatically create the EventBridge rule to trigger the function.

## Creating a Pipeline:

* **Option-1: Adding EventBridge Schedule Stage to Existing Lambda Deploy Pipeline**
* **Option-2: Creating a Separate Pipeline for EventBridge Schedule Triggers**

### **Option-1: Adding EventBridge Schedule Stage to Existing Lambda Deploy Pipeline**

In this option, you shall add the [stgt-lambda-eventbridge-tf](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtlambdaeventbridgetf/template-studio/Stage?versionLabel=v1.0.1&branch=main) template as an additional stage in your existing Lambda deployment pipeline. This step should come **after the Lambda deploy stage** to ensure that the Lambda function is deployed before the EventBridge schedule trigger is created. This approach integrates the Lambda deployment and the schedule setup into a single pipeline, streamlining the process.

Follow this [link](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/Customer_Technology/projects/CEA/pipelines/CEALambdaCDTF/pipeline-studio?storeType=INLINE) for a sample:

![Event Bridge Schedule](media/lambda/eventbridge/create_pipeline_1.PNG)
![Event Bridge Schedule](media/lambda/eventbridge/create_pipeline_2.PNG)
![Event Bridge Schedule](media/lambda/eventbridge/create_pipeline_3.PNG)
![Event Bridge Schedule](media/lambda/eventbridge/create_pipeline_4.PNG)

### **Option-2: Creating a Separate Pipeline for EventBridge Schedule Triggers**

In this option, you create a **separate pipeline** specifically for configuring the EventBridge schedule triggers for an already deployed Lambda function. This approach allows you to independently manage the scheduling of the Lambda function, separate from the Lambda deployment pipeline. It provides more flexibility and control over the schedule setup, especially if the Lambda function is already deployed or if you want to modify the schedule without affecting the deployment process.

Follow this [link](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/Customer_Technology/projects/CWO/pipelines/CWO_LambdaEventbridgeTF/pipeline-studio/?storeType=INLINE) for a sample:

![Event Bridge Schedule](media/lambda/eventbridge/create_new_pipeline_1.PNG)
![Event Bridge Schedule](media/lambda/eventbridge/create_new_pipeline_2.PNG)
![Event Bridge Schedule](media/lambda/eventbridge/create_new_pipeline_3.PNG)
![Event Bridge Schedule](media/lambda/eventbridge/create_new_pipeline_4.PNG)
![Event Bridge Schedule](media/lambda/eventbridge/create_new_pipeline_5.PNG)
![Event Bridge Schedule](media/lambda/eventbridge/create_new_pipeline_6.PNG)

## Runtime Variables:

Once the pipeline is created as needed, the following **runtime variables** need to be provided during the deployment of the `stgt-lambda-eventbridge-tf` template. These variables define the configuration for your Lambda function and the EventBridge schedule trigger.

### Required Runtime Variables:

- **region**  
  Value: `<+input>`  
  Description: The AWS region in which your Lambda function and EventBridge schedule will be deployed (e.g., `us-east-1`, `us-east-2`).

- **trigger_name**  
  Value: `<+input>`  
  Description: The name for the EventBridge trigger rule that will be created. This rule will be used to trigger your Lambda function.

- **action**  
  Value: `<+input>`  
  Description: Choose between the options "EventsRule_Create" and "EventsRule_Destroy" for action to create or destroy EventBridge rule. 

- **event_type**  
  Value: `event_schedule`  
  Description: Specifies the type of event trigger to use. For scheduling the Lambda function, this should be set to `event_schedule`.

- **event_expression**  
  Value: `<+input>`  
  Description: The cron or rate expression that defines the schedule for the EventBridge rule. It can either be a cron expression (e.g., `cron(0 12 * * ? *)`) or a rate expression (e.g., `rate(1 hour)`).

- **function_name**  
  Value: `<+input>`  
  Description: The name of the Lambda function to be triggered by the EventBridge rule.

- **Specify Environment**  
  Value: `<+input>`  
  Description: Specify the environment for deployment (e.g., `dev`, `qa`, `stg`, `prd`). This helps manage different configurations for various environments. Next, specify the infrastructure from the options `"AWS_Lambda"`

### Optional Runtime Variables:

- **event_payload**  
  Value: `"NA"`  
  Description: (Optional) A custom event payload to be passed to the Lambda function when triggered. The `event_payload` variable in Java-based AWS Lambda functions contains the event data passed to the function during invocation, typically in JSON format, and is used to process events from various event sources like API Gateway, S3, or DynamoDB; for non-Java-based Lambda functions, this variable is not used and is set to `"NA"` by default.

***Sample:***

![Event Bridge Schedule](media/lambda/eventbridge/runtime_variables_1.PNG)
![Event Bridge Schedule](media/lambda/eventbridge/runtime_variables_2.PNG)

Once the appropriate EventBridge rule configurations have been selected, run the pipeline to create and deploy the EventBridge rule that triggers the Lambda function.

## References & Changelog:

- Lambda Eventbridge template link:
 [stgt-lambda-eventbridge-tf](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtlambdaeventbridgetf/template-studio/Stage?versionLabel=v1.0.1&branch=main)

### v1.0.1

- This version deploys the EventBridge rule and associated resources to trigger the Lambda function, template changes were made to support Event Pattern as well. [v1.0.1](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtlambdaeventbridgetf/template-studio/Stage?versionLabel=v1.0.1&branch=main)


### v1.0.0

- This version deploys the EventBridge rule and associated resources to trigger the Lambda function. [v1.0.0](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtlambdaeventbridgetf/template-studio/Stage?versionLabel=v1.0.0&branch=main)