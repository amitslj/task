# Lambda ALB Trigger

This documentation provides guidance on how to streamline and automate the deployment process for Lambda functions triggered by an Application Load Balancer (ALB) in different environments using Terraform based Harness [stgt-lambda-alb-tf](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtlambdaalbtf/template-studio/Stage/?versionLabel=v1.0.0) template. It covers the essential resources such as permissions, security groups, target groups, and listener rules to configure and manage the Lambda function invocation through ALB.

## Key Resources:

* **Lambda Trigger via ALB**: Configures Lambda function to be triggered by an Application Load Balancer (ALB) in response to HTTP(S) requests, enabling Lambda integration with HTTP-based applications.
* **HTTPS Listener Support**: Configures an ALB listener on port 443 for secure communication with the Lambda function.
* **Custom Domain with Route 53**: Automatically creates a Route 53 alias record to link the ALB to a custom domain, providing easy access to the Lambda function.
* **Infrastructure as Code**: Uses Terraform to define and deploy the necessary ALB, security groups, permissions, and listener rules for seamless integration with Lambda.
* **Automated Security Group Creation**: Defines a security group for the ALB, ensuring secure access to the Lambda function.


## Pipeline Creation:

Add the ALB trigger [stgt-lambda-alb-tf](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtlambdaalbtf/template-studio/Stage/?versionLabel=v1.0.0) template as an additional stage in your existing Lambda deployment pipeline. This step should come **after the Lambda deploy stage** to ensure that the Lambda function is deployed before the ALB trigger is configured. This approach integrates the Lambda deployment and ALB setup into a single pipeline, streamlining the process.

Follow this [link](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/Customer_Technology/projects/CWO/pipelines/CWO_LambdaCDTF/pipeline-studio?storeType=INLINE) for a sample:

![ALB Trigger](media/lambda/alb/create_new_pipeline_1.PNG)
![ALB Trigger](media/lambda/alb/create_new_pipeline_2.PNG)
![ALB Trigger](media/lambda/alb/create_new_pipeline_3.PNG)
![ALB Trigger](media/lambda/alb/create_new_pipeline_4.PNG)

### ALB Lambda Trigger:
To trigger an AWS Lambda function deployment via an Application Load Balancer (ALB), the following input variables are required:

- **region**: Select the AWS region where your ALB and Lambda function will be deployed (e.g., `us-east-1`, `us-east-2`).

- **action**: Define the action for invoking the Lambda function through the ALB (e.g., `Create_ALB` or `Destroy_ALB`).

- **ProjectName**: Provide the name of the project associated with the Lambda function (e.g., `my-project`).

- **function_name**: Provide the name of the Lambda function to be triggered by the ALB (e.g., `AppCI-ProjectName-lambda-env`).

- **VPC**: Specify the VPC ID where the ALB and Lambda function reside. Choose from the options `east-1` or `east-2`.

- **CertificateArn**: Choose from the options `east-1` or `east-2`.

- **PathPatternConfigValue**: Specify the path pattern to route HTTP(S) requests to the Lambda function (e.g., `/*`).

- **LoadBalancerPriority**: Set the priority for the ALB listener rule. The lower the number, the higher the priority (e.g., `8`).

- **RecordName**: Provide the record name for the Route 53 alias pointing to the ALB (e.g., `ProjectName`).

- **Specify Environment**: Define the environment in which the ALB and Lambda resources will be deployed (e.g., `dev`, `qa`, `stg`, `prod`).

***Sample:***

![ALB Trigger](media/lambda/alb/variables_1.PNG)
![ALB Trigger](media/lambda/alb/variables_2.PNG)

Once the appropriate ALB trigger configurations have been selected, run the pipeline to create and deploy the ALB that triggers the Lambda function.

## References & Changelog:

- Lambda ALB template link:
 [stgt-lambda-alb-tf](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtlambdaalbtf/template-studio/Stage/?versionLabel=v1.0.0)

### v1.0.0

- This version deploys the ALB and associated resources to trigger the Lambda function. [v1.0.0](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtlambdaalbtf/template-studio/Stage/?versionLabel=v1.0.0)
