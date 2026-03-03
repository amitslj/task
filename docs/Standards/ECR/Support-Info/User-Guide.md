## User Guide for Migrating to AWS Elastic Container Registry

## Overview 

Repositories for datadog, fluent-bit and AWS ECS Network Sidecar images have been created in a Central AWS ECR for each environment.  There are three steps required to change from using Artifactory to using AWS ECR for using third-party public images:

### Steps to follow

**Check and add required permissions to the ECS-Task-Role for pulling the images from ECR private registry**

```
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "ecr:GetAuthorizationToken",
                "ecr:BatchCheckLayerAvailability",
                "ecr:GetDownloadUrlForLayer",
                "ecr:BatchGetImage"
            ],
            "Resource": [
              !Sub "arn:aws:ecr:${AWS::Region}:140023376423:repository/*"
              !Sub "arn:aws:ecr:${AWS::Region}:503561442958:repository/*"
              !Sub "arn:aws:ecr:${AWS::Region}:536697251586:repository/*"
              !Sub "arn:aws:ecr:${AWS::Region}:941377155201:repository/*"

        ]
        }
    ]
}
```
**Add Managed Policy ARN Role (for who is using own infra templates for creating ECS-Taks roles**
```
      ECSTaskRole:
        Type: AWS::IAM::Role
        Properties:
          PermissionsBoundary: !Sub arn:aws:iam::${AWS::AccountId}:policy/AppPolicy_Harness
          RoleName: !Sub Harness-${AppCI}-ECS-Task-Role-${AWS::Region}
          ManagedPolicyArns:
            - arn:aws:iam::aws:policy/service-role/AmazonECSTaskExecutionRolePolicy
```
**Note: If you are using PE Standard templates for creating roles (i.e. from ecs-infra/iam-role.yaml (https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/blob/feature/iam-role/ecs-infra/iam-role.yaml)). You can skip adding managed policy as it is alerady added.**

**Change the image location to use AWS ECR repositories in taskdefinition file/CloudFormation template.**

**US-EAST-1**

```
    containerDefinitions:
     - name: dynatrace-oneagent
       image: us-east-1.ecr.dev.evd.aws.ual.com/dev-alpine-images/alpine:latest
       repositoryCredentials:
           credentialsParameter: "arn:aws:secretsmanager:us-east-1:536697251586:secret:evd-ecr-credentials-xTPC19"

     - name: <+serviceVariables.AppCI>-log-router
       image: us-east-1.ecr.dev.evd.aws.ual.com/dev-fluentbit-images/aws-observability/aws-for-fluent-bit:stable
       repositoryCredentials:
           credentialsParameter: "arn:aws:secretsmanager:us-east-1:536697251586:secret:evd-ecr-credentials-xTPC19"
```
**US-EAST-2**
```
    containerDefinitions:
     - name: dynatrace-oneagent
       image: us-east-2.ecr.dev.evd.aws.ual.com/dev-alpine-images/alpine:latest
       repositoryCredentials:
           credentialsParameter: "arn:aws:secretsmanager:us-east-2:536697251586:secret:evd-ecr-credentials-Ibm3mj"

     - name: <+serviceVariables.AppCI>-log-router
       image: us-east-2.ecr.dev.evd.aws.ual.com/dev-fluentbit-images/aws-observability/aws-for-fluent-bit:stable
       repositoryCredentials:
           credentialsParameter: "arn:aws:secretsmanager:us-east-2:536697251586:secret:evd-ecr-credentials-Ibm3mj"
```
## You can parameterized the values as below
#### image: **<+serviceVariables.Region>.ecr.<+serviceVariables.Environment>.evd.aws.ual.com/alpine-images:latest**

#### credentialsParameter: <+serviceVariables.ECRCredentialsParameter> **(Keep with allowed values, so you can choose based on the deployment region).**

```
    containerDefinitions:
     - name: dynatrace-oneagent
       image: <+serviceVariables.Region>.ecr.<+serviceVariables.Environment>.evd.aws.ual.com/<+serviceVariables.Environment>-alpine-images/alpine:latest or 3
       repositoryCredentials:
           credentialsParameter: <+serviceVariables.ECRCredentialsParameter>

     - name: <+serviceVariables.AppCI>-log-router
       image: <+serviceVariables.Region>.ecr.<+serviceVariables.Environment>.evd.aws.ual.com/<+serviceVariables.Environment>-fluentbit-images/aws-observability/aws-for-fluent-bit:stable
       repositoryCredentials:
           credentialsParameter: <+serviceVariables.ECRCredentialsParameter>


     - name: <+serviceVariables.AppCI>-data-dog
       image: <+serviceVariables.Region>.ecr.<+serviceVariables.Environment>.evd.aws.ual.com/<+serviceVariables.Environment>-datadog-images/datadog/agent:7.59.0 or latest
       repositoryCredentials:
           credentialsParameter: <+serviceVariables.ECRCredentialsParameter>

```
#### Please note there is no change in your application/service container deployment section from taskdefinition/cloudformation files

```
    - name: <+serviceVariables.ServiceName>
      image: <+serviceVariables.Image>
      repositoryCredentials:
          credentialsParameter: <+serviceVariables.CredentialsParameter>
```

#### ECR Secrets Info
##### LOWER: EAST-1
```
   arn:aws:secretsmanager:us-east-1:536697251586:secret:evd-ecr-credentials-xTPC19
```
##### LOWER: EAST-2
```
   arn:aws:secretsmanager:us-east-2:536697251586:secret:evd-ecr-credentials-Ibm3mj      
```
##### PRD: EAST-1
```
   arn:aws:secretsmanager:us-east-1:941377155201:secret:evd-ecr-credentials-kWTOh9
```
##### PRD: EAST-2
```
   arn:aws:secretsmanager:us-east-2:941377155201:secret:evd-ecr-credentials-JqIhde      
```

#### Available Image tags (If you need other versions, please check with PE/Solution delivery teams).

DEV: https://united-dt.atlassian.net/wiki/spaces/UEA/pages/2046527960/ECR+Images+-+DEV


QA:  https://united-dt.atlassian.net/wiki/spaces/UEA/pages/2186281528/ECR+Images+-+QA
    

STG: https://united-dt.atlassian.net/wiki/spaces/UEA/pages/2185953821/ECR+Images+-+STG


PRD: https://united-dt.atlassian.net/wiki/spaces/UEA/pages/2185298105/ECR+Images+-+PRD

#### Dynatrace Dashboards
#### PRD: 
      https://sfz80352.apps.dynatrace.com/ui/apps/dynatrace.dashboards/dashboard/6beed4b2-4741-4fbb-b5cf-617ed1e49462#from=now%28%29-24h&to=now%28%29&tileIds=8&vfilter_env=prd&vfilter_application=%2520%253A%2520&vfilter_appci=evd&vfilter_region=us-east-1

