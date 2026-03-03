# AWS Lambda Plugin

The AWS Lambda plugin enables Kong Gateway to invoke AWS Lambda functions as part of the request/response flow. This allows for serverless integration, custom logic execution, and dynamic API responses. Use this plugin to connect your APIs to AWS Lambda for tasks such as data transformation, enrichment, or backend processing.

---

## Example Configuration

```hcl
{
  name    = "aws-lambda"
  enabled = true
  scope   = "service"
  aws_lambda_config = {
    function_name         = ["my-lambda-function"]
    aws_region            = ["us-east-1"]
    aws_assume_role_arn   = ["arn:aws:iam::123456789012:role/KongLambdaRole"]
    aws_role_session_name = ["kong-lambda-session"]
    invocation_type       = ["RequestResponse"]
    timeout               = [60000]
    awsgateway_compatible = [true]
  }
}
```

---

## Configuration Parameters

| Parameter               | Required | Default            | Description                                                        |
|-------------------------|----------|--------------------|--------------------------------------------------------------------|
| `function_name`         | Yes      | -                  | List of AWS Lambda function names to invoke                        |
| `aws_region`            | Yes      | -                  | List of AWS regions where the Lambda functions are deployed        |
| `aws_assume_role_arn`   | Yes      | -                  | List of ARNs for IAM roles that Kong should assume to invoke Lambda|
| `aws_role_session_name` | No       | -                  | List of session names for the assumed role sessions                |
| `invocation_type`       | No       | ["RequestResponse"]| List of Lambda invocation types (`RequestResponse`, `Event`, `DryRun`) |
| `timeout`               | No       | [60000]            | List of timeout values in milliseconds for Lambda invocations      |
| `awsgateway_compatible` | No       | [false]            | List of boolean values indicating API Gateway compatibility mode   |

> **Important Notes:**
> - All configuration parameters except `aws_role_session_name` are lists to support multiple Lambda functions.
> - The plugin requires proper AWS IAM permissions for Kong to assume the specified role and invoke Lambda functions.
> - When `awsgateway_compatible` is `true`, the plugin formats requests and responses to be compatible with AWS API Gateway Lambda proxy integration.
> - The `invocation_type` parameter determines how Lambda is called:
>   - `RequestResponse`: Synchronous invocation (default)
>   - `Event`: Asynchronous invocation
>   - `DryRun`: Validates parameters without invoking the function

---

[Back to Plugins Overview](kong-plugins-overview.md)
