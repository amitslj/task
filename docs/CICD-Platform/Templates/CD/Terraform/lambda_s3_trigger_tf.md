# Lambda S3 Trigger

This documentation provides guidance on how to streamline and automate the deployment process for Lambda functions triggered by S3 events in different environments using Terraform based Harness template [stgt-lambda-s3-tf](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtlambdas3tf/template-studio/Stage/?versionLabel=v1.0.0). The integration includes creating the necessary permissions and notification configurations to allow an S3 bucket to invoke a Lambda function.

## Prerequisites:

- An existing AWS Lambda function deployed and accessible by Terraform.
- An existing S3 bucket to be used as the event source.
- The Lambda function’s execution role should have the necessary permissions to execute the function and access any other AWS resources it requires.

## Key Features:

This Terraform based configuration enables an existing AWS Lambda function to be triggered by events on an existing S3 bucket, including:

- Granting S3 permission to invoke the Lambda function.
- Configuring S3 bucket notifications to trigger the Lambda on specified events.
- Optional prefix/suffix filters on the S3 objects to fine-tune event triggers.

## Pipeline Creation:

To enable an S3 trigger for your Lambda function, include the S3 trigger [stgt-lambda-s3-tf](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtlambdas3tf/template-studio/Stage/?versionLabel=v1.0.0) template as an additional stage in your existing Lambda deployment pipeline. This step **must be added after the Lambda deploy stage** to ensure that the Lambda function exists before the S3 trigger is configured. This setup integrates both the Lambda deployment and S3 Event configuration into a single pipeline, providing a streamlined and automated deployment process.

Follow this [link](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/Customer_Technology/projects/CWO/pipelines/CWO_LambdaCDTF/pipeline-studio/?storeType=INLINE) for a sample:

![S3 Trigger](media/lambda/s3/add_stage_1.PNG)
![S3 Trigger](media/lambda/s3/add_stage_2.PNG)
![S3 Trigger](media/lambda/s3/add_stage_3.PNG)
![S3 Trigger](media/lambda/s3/add_stage_4.PNG)
![S3 Trigger](media/lambda/s3/add_stage_5.PNG)

### Lambda S3 Trigger:
To configure the Lambda function to be triggered by an S3 bucket event, the following input variables are required:

- **region**: AWS region where resources will be deployed. (Example: `us-east-1` or `us-east-2`)

- **trigger_name**: A unique identifier for the S3 event trigger.

- **action**: Specifies the type of S3 event action. Choose between `S3_Events_Create` and `S3_Events_Destroy`.

- **event_expression**: A list of S3 event types that will trigger the Lambda function (e.g., `["s3:ObjectCreated:*"]`, `["s3:ObjectCreated:*", "s3:ObjectRemoved:*"]`).

- **function_name**: The name of the existing Lambda function that will be triggered by the S3 events.

- **s3_bucket_name**: The name of the existing S3 bucket that will trigger the Lambda function.

- **enable_filter**: Boolean flag to enable filtering of events by object key prefix and/or suffix (`true` or `false`). Defaults to `false`.

- **filter_prefix**: Optional prefix filter for S3 object keys to trigger Lambda (e.g., `"uploads/"`). Used only if `enable_filter` is `true`.

- **filter_suffix**: Optional suffix filter for S3 object keys to trigger Lambda (e.g., `".csv"`). Used only if `enable_filter` is `true`.

- **Specify Environment**: Define the environment in which the S3 and Lambda resources will be configured (e.g., `dev`, `qa`, `stg`, `prd`).

***Sample:***

![S3 Trigger](media/lambda/s3/sample_variables_s3_1.PNG)
![S3 Trigger](media/lambda/s3/sample_variables_s3_2.PNG)

Once the appropriate S3 trigger configurations have been selected, run the pipeline to attach the S3 event that triggers the Lambda function.

## References & Changelog:

- Lambda S3 template link:
 [stgt-lambda-s3-tf](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtlambdas3tf/template-studio/Stage/?versionLabel=v1.0.0)

### v1.0.0

- This version deploys the necessary Lambda permission and S3 bucket notification configuration to enable triggering a Lambda function from S3 events. Supports optional object key prefix/suffix filters. [v1.0.0](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtlambdas3tf/template-studio/Stage/?versionLabel=v1.0.0)
