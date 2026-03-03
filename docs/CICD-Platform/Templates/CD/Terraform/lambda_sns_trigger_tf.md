# SNS Lambda Trigger

This documentation provides guidance on how to streamline and automate the deployment process for Lambda functions triggered by SNS in different environments using the Harness [stgt-lambda-snstrigger-tf](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtlambdasnstriggertf/template-studio/Stage/?versionLabel=v1.0.0) template. The integration includes creating the necessary permissions and subscription configurations to allow an SNS topic to invoke a Lambda function.

## Key Features:
* **Seamless Lambda Invocation**: Automatically trigger Lambda functions from SNS topics, simplifying event-driven architecture.
* **Infrastructure as Code**: Use Terraform to define Lambda permissions and SNS topic subscriptions, ensuring repeatable and consistent deployments.
* **Simplified SNS Integration**: Easily subscribe your Lambda function to an SNS topic with minimal configuration.
* **Environment-Aware Configuration**: Supports deployment across different environments with flexible runtime variables.
* **Automated Permissions Management**: Automatically grants the necessary permissions to allow SNS to invoke Lambda, ensuring secure and smooth integration.

## Pipeline Creation:

Add the SNS trigger [stgt-lambda-snstrigger-tf](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtlambdasnstriggertf/template-studio/Stage/?versionLabel=v1.0.0) template as an additional stage in your existing Lambda deployment pipeline. This step should come **after the Lambda deploy stage** to ensure that the Lambda function is deployed before the SNS trigger is configured. This approach integrates the Lambda deployment and SNS setup into a single pipeline, streamlining the process.

Follow this [link](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/Customer_Technology/projects/CEA/pipelines/CEALambdaCDTF/pipeline-studio?storeType=INLINE) for a sample:

![sns Trigger](media/lambda/sns/create_new_pipeline_sns_1.PNG)

![sns Trigger](media/lambda/sns/create_new_pipeline_sns_2.PNG)

![sns Trigger](media/lambda/sns/create_new_pipeline_sns_3.PNG)

![sns Trigger](media/lambda/sns/create_new_pipeline_sns_4.PNG)

### SNS Lambda Trigger:
To trigger an AWS Lambda function deployment via an SNS topic, the following input variables are required:

- **region**: Select the AWS region where your SNS topic and Lambda function will be deployed (e.g., `us-east-1`, `us-east-2`).

- **action**: Define the action for invoking the Lambda function through the SNS topic (e.g., `Create_SNS` or `Destroy_SNS`).

- **topic_name**: Provide the name of the SNS topic that will trigger the Lambda function (e.g., `my-sns-topic`).

- **function_name**: Provide the name of the Lambda function to be triggered by the SNS topic (e.g., `AppCI-ProjectName-lambda-env`).

***Sample:***

![sns Trigger](media/lambda/sns/variables_sns_1.PNG)
![sns Trigger](media/lambda/sns/variables_sns_2.PNG)

Once the appropriate SNS trigger configurations have been selected, run the pipeline to attach the SNS topic that triggers the Lambda function.

## References & Changelog:

- Lambda SNS template link:
 [stgt-lambda-snstrigger-tf](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtlambdasnstriggertf/template-studio/Stage/?versionLabel=v1.0.0)

### v1.0.0

- This version deploys the SNS topic and associated resources to trigger the Lambda function. [v1.0.0](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtlambdasnstriggertf/template-studio/Stage/?versionLabel=v1.0.0)
