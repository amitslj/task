---
tags:
  - AWS
  - SecretManager Secrets
---

# Provision Secret Manager Secrets and IAM Access Policy

AWS Secrets Manager helps securely store and manage secrets, such as database credentials, API keys, and other sensitive information. Secrets Manager supports automated secret rotation and integrates with AWS services like RDS, Lambda, and more.

!!! info "Create New SecretManager Secret"

    To Create new SecretManager Secret enable `CreateSecret` input variable to `true`, the secretManager secret will be created with standard naming convention `${AppCI}-${ServiceName}-${UserName}-Secret`. The Secret Manager IAM policy will be added to the centralized aws resources IAM role.
    
    !!! note "Secret Manager Metadata"
        
        * Secret Manager Secret Name: `<AppCI>-<ServiceName>-<UserName>-Secret`
        * Secret Manager Iam Policy: `Harness-<AppCI>-SecretManagerAccessRolePolicy-<AWS::Region>`
        * IAM Role Name: `Harness-<AppCI>-<Env>-AwsResource-<AWS::Region>`
        * Cloudformation Stack Name: `harness-<ApplicationCI>-<ServiceName>-<Environment>-<Region>-aws-secret`

To create new Secret Manager Secret, it needs below configuration details add to the parameters.json file.

!!! tip "Sample parameters.json file"

    Please go through the below sample parameters.json file which has secret manager secret configuration.

    ??? example "Expand to view sample parameters.json with secret manager secret configuration"

        === ":fontawesome-brands-aws:{ .json } parameters.json"

            ``` json
                {
                "common": {
                  "AppCI": "cru"

                },
                "regions": {
                    "dev": {
                        "us-east-2": {
                            "Region": "us-east-2"
                          }
                    }
                },
                "environments": {
                  "dev": {
                    "JAVA_ENVIRONMENT": "dev"
                  }
                },
                "services": {
                  "helloworld": {
                    "ServiceName": "helloworld"
                  }
                },
                "secret": {
                    "Username": "<+pipeline.variables.Username>",
                    "Password": "<+pipeline.variables.Password>"
                }
            }
            ```

**Parameters and Refs**:

• `Username`: The variable specifies the username of the secret. </br>

• `Password`: The variable specifies the password of the secret. </br>

??? "Expand to view Cloudformation yaml for Secret Manager Secrets"

    === ":fontawesome-brands-github:{ .github } secret.yaml"

      ```yaml
          ---
          AWSTemplateFormatVersion: "2010-09-09"
          Parameters:
            AppCI:
              Type: String
            ServiceName:
              Type: String
            Env:
              Type: String
              AllowedValues:
                - dev
                - qa
                - stg
                - prd
            UserName:
              Description: Enter the UserId for for service.
              Type: String
              NoEcho: true
            Password:
              Description: Enter the Password for service.
              Type: String
              NoEcho: true
            CreateSecret:
              Type: String
              Default: "true"
              AllowedValues:
                - "true"
                - "false"

          Conditions:
            CreateSecret:
              Fn::Equals:
                - !Ref CreateSecret
                - true

          Resources:
            SecretManagerSecret:
              Type: 'AWS::SecretsManager::Secret'
              Condition: CreateSecret
              Properties:
                Name: !Sub '${AppCI}-${ServiceName}-${UserName}-Secret'
                Description: 'Stability Secrets'
                SecretString: !Sub >-
                  {"User_id":"${UserName}","Password":"${Password}"}
                Tags:
                  - Key: ApplicationCI
                    Value: !Ref AppCI
                  - Key: Env
                    Value: !Ref Env
                  - Key: ServiceName
                    Value: !Ref ServiceName
                  - Key: Name
                    Value: !Sub '${AppCI}-${ServiceName}-${UserName}-Secret'

          Outputs:
            SecretManagerSecretArn:
              Description: A reference to the AWS KinesisStream
              Condition: CreateSecret
              Value: !Ref SecretManagerSecret
      ```

![Secret Provision](../../../images/aws-secret-provision.png)
