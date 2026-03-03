# Lambda CD

This documentation provides guidance on how to streamline and automate the deployment process for Lambda functions in different environments using the Harness [stgt-lambda-tfm-cd](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtlambdatfmcd/template-studio/Stage/?branch=main&versionLabel=v1.0.0) template. This template utilizes <ins>Terraform</ins> for the deployment and resource provisioning of AWS Lambda functions and their associated resources throughout the process.

## Key Features:
* **Environment-Specific Lambda Deployment**: Automates deployment of Lambda functions across different environments (e.g., dev, qa, stage, prod).
* **Infrastructure as Code**: Leverages Terraform to define the Lambda function, IAM roles, and associated resources, ensuring repeatable and consistent deployments.
* **Automated Provisioning**: Automatically provisions AWS resources such as IAM roles, policies, environment variables, and more.
* **Lambda Monitoring**: Integrates Dynatrace with AWS Lambda functions to enable performance monitoring, error tracking, and detailed insights.
* **Flexible Lambda Triggers**: Supports a variety of event sources to trigger Lambda functions, including:
    1. **EventBridge**: For event-driven architectures, where Lambda functions can respond to events from AWS services, custom events, or partner sources. 
    [stgt-lambda-eventbridge-tf](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtlambdaeventbridgetf/template-studio/Stage/?branch=main&versionLabel=v1.0.0)
    2. **SNS (Simple Notification Service)**: For triggering Lambda functions in response to notifications or messages published to an SNS topic. 
    [stgt-lambda-snstrigger-tf](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtlambdasnstriggertf/template-studio/Stage/?versionLabel=v1.0.0)
    3. **ALB (Application Load Balancer)**: For integrating Lambda with HTTP-based applications by triggering Lambda functions in response to HTTP(S) requests via an ALB. 
    [stgt-lambda-alb-tf](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtlambdaalbtf/template-studio/Stage/?versionLabel=v1.0.0)

## Prerequisites
Before proceeding with the deployment, ensure the following:

  - **Service Configuration** 
  - **Infrastructure Definition**
  - **Dynatrace Integration with Lambda**

### Service Configuration:
The following **service variables** need to be added in Harness service configuration as runtime inputs:

**Required Service Variables in Harness:**

- **runtime**  
  Value: `<+input>`  
  Description: The runtime environment for your Lambda function (e.g., `nodejs14.x`, `python3.8`, etc.).

- **memorySize**  
  Value: `<+input>`  
  Description: The memory allocated to your Lambda function, specified in MB (e.g., `128`, `256`, `512`, etc.).

- **timeout**  
  Value: `<+input>`  
  Description: The timeout for your Lambda function in seconds (e.g., `15`, `30`, `60`).

- **handlerName**  
  Value: `<+input>`  
  Description: The name of the Lambda handler function (e.g., `index.handler`).

- **envVariables**  
  Value: `<+input>`  
  Description: A JSON string for the environment variables to be passed into your Lambda function (e.g., `{VAR_NAME: "value"}`).

Ensure that these service variables are configured as runtime inputs in Harness, so they can be supplied dynamically during the deployment process.

Follow this [link](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/Customer_Technology/projects/CEA/settings/services/uttemedlabsuploadhistory?tab=configuration) for a sample service:

![Service Variables](media/lambda/service_variables.PNG)

### Infrastructure Definition:
To deploy the Lambda function in **Harness**, you need to configure **Infrastructure Definitions** under the **Environments** section in the **Harness Project Settings**.

- When creating an infrastructure definition for each environment (e.g., `dev`, `qa`,`stage`, `prod`), ensure that the **Deployment Type** is set to **"AWS Lambda"**.
- This configuration ensures that the deployment pipeline will be properly associated with the necessary AWS infrastructure for Lambda functions.

Once the infrastructure definition is created with the **AWS Lambda** deployment type, it can be linked to the appropriate environment for the Lambda function deployment in the pipeline.

Follow this [link](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/Customer_Technology/projects/CEA/settings/environments/dev/details?sectionId=INFRASTRUCTURE&infrastructureId=AWS_Lambda&infraDetailsTab=CONFIGURATION&infraStoreType=INLINE) for a sample:

![Infrastructure Definition](media/lambda/infrastructure_definition.PNG)
![Infrastructure Definition](media/lambda/infrastructure_definition1.PNG)

### Dynatrace Integration with Lambda:

To integrate Dynatrace monitoring with your Lambda functions, the following two variables need to be added as **overrides** in each environment's configuration.

1. **DT_ACTIVEGATE_ID**
    - **Override Value - Non-Prod**: `nic55601` (e.g., dev, qa, stg)
    - **Override Value - Prod**: `sfz80352` (prd)

2. **DT_PAAS_TOKEN**
    - **Override Value - Non-Prod**: `<+secrets.getValue("DT_PAAS_TOKEN")>`
    - **Override Value - Prod**: `<+secrets.getValue("DT_PAAS_TOKEN_PROD")>` 
    - This value retrieves the token from project level secrets. Ensure the secret is created accordingly.

![Dynatrace](media/lambda/dt_overrides_NP.PNG)

![Dynatrace](media/lambda/dt_overrides_Prod.PNG)

These variables enable the connection between your Lambda function and Dynatrace’s monitoring platform. Ensure that the override values are configured properly for each environment where the Lambda function will be deployed.

## Lambda Deployment Pipeline:

* Clone the deployment pipeline [CEA-Lambda-CD-TF](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/Customer_Technology/projects/CEA/pipelines/CEALambdaCDTF/pipeline-studio?storeType=INLINE) to any Project via UI. Each of the Stages is referencing the Account level Stable Stage template [stgt-lambda-tfm-cd](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtlambdatfmcd/template-studio/Stage/?branch=main&versionLabel=v1.0.0) with environment-specific values updated.

* To trigger an AWS Lambda function deployment, the following input variables are required:

    1. **region:** Select the region where your Lambda function will be deployed 
    (e.g., `us-east-1`, `us-east-2`).

    2. **PolicyDocument:** (Optional) Provide the policy document in JSON format to define the permissions for the Lambda function.
  
        **Important:** Ensure that the JSON format policy document includes escape sequences (`\`).

        ***Sample:***

        ```yaml
        "{ \"Version\": \"2012-10-17\", \"Statement\": [ { \"Effect\": \"Allow\", \"Action\": [\"sqs:*\"], \"Resource\": \"*\" }, { \"Effect\": \"Allow\", \"Action\": [\"sqs:ReceiveMessage\", \"sqs:DeleteMessage\", \"sqs:GetQueueAttributes\"], \"Resource\": [\"arn:aws:sqs:*:*:cea*\"] } ] }"
        ```

    3. **BaselineSGID:** Specify the Security Group ID if the Lambda function requires specific network access.

    4.  **ProjectName:** Specify the project name associated with the Lambda function.

    5. **action:** Choose the action you want to perform (e.g., `Lambda Deploy` or `Lambda Destroy`).

    6. **runtime:** Select the runtime environment for the Lambda function (e.g., `nodejs14.x`, `python3.8`).

    7. **memorySize:** Select the memory allocated for your Lambda function (e.g. in MB, `128`, `256`, `512`).

    8. **timeout:** Select the timeout duration in seconds for your Lambda function (e.g., `15`, `30`, `60`).

    9. **handlerName:** Specify the Lambda handler name (e.g., `index.handler`).

    10. **envVariables:** (Optional) Provide environment variables in JSON format to be used by your Lambda function (e.g., `{VAR_NAME: "value"}`).

![Lambda Input Variables](media/lambda/input_variables.PNG)
![Lambda Input Variables (Service Level)](media/lambda/input_variables1.PNG)

Once the appropriate template input has been selected as shown above, run the pipeline to deploy the Lambda function.

## References & Changelog:

- Lambda CD template link:
 [stgt-lambda-tfm-cd](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtlambdatfmcd/template-studio/Stage/?branch=main&versionLabel=v1.0.0)

### v1.0.0(Stable)

- This version deploys the Lambda function and required resources [v1.0.0](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtlambdatfmcd/template-studio/Stage/?branch=main&versionLabel=v1.0.0)

### Release Notes 
<details open>
<summary><b>v2.1.1</b></summary>

• Added cloudwatch log group as part of infra creation with retention period of 14 days.<br>

</details>

<details open>
<summary><b>v2.1.0</b></summary>

• Lambda Dynatrace layer ARNs upgraded.<br>
- Java 1.293.115 → 1.325.39
- Dotnet 1.295.2 → 1.325.4
- Python 1.293.2 → 1.325.4

</details>

<details open>
<summary><b>v2.0.0</b></summary>

• No IAM wildcard checks → Wildcard detection and blocking for IAM policy actions in dev/qa/stg environments.<br> 
• No cross-account S3/KMS → Cross-account Lambda access via Org ID, KMS, and S3 bucket controls.<br> 
• No Lambda concurrency options → Provisioned and reserved Lambda concurrency support added.<br> 
• glue:* (broad permissions) → Fine-grained AWS Glue permissions.<br> 
• No Lambda aliasing → Lambda aliasing introduced for provisioned concurrency.<br>

</details>

<details open>
<summary><b>v1.0.0</b></summary>

• Deploys AWS Lambda with IAM roles, basic policies, VPC config, Dynatrace monitoring integration, and standard environment variable injections.<br>

</details>


