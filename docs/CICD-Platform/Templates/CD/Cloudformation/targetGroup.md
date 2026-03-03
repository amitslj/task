---
tags:
  - AWS
  - TargetGroup
---

# Provision Target Group and IAM Access Policy

AWS Elastic Load Balancing (ELB) is a managed load balancing service that automatically distributes incoming application traffic across multiple targets. The Target Group is a logical container for these targets and provides routing based on criteria you specify. </br>

This CloudFormation template creates a Target Group named MyTargetGroup that listens on port 443 using the HTTPS protocol. It targets IP addresses (TargetType: ip) and is associated with a specific VPC (VpcId). </br>

!!! info "Create New Target Group"

    To Create new target group enable `CreateTargetGroup` input variable to `true`, the target group will be created with standard naming convention `${AppCI}-${ServiceName}-${Env}-tg`. The elastic loadbalancing IAM policy will be added to the centralized aws resources IAM role.
    
    !!! note "Target Group Metadata"
        
        * Target Group Name: `<AppCI>-<ServiceName>-<Env>-tg`
        * Target Group Iam Policy: `Harness-<AppCI>-ELBAccessRolePolicy-<AWS::Region>`
        * IAM Role Name: `Harness-<AppCI>-<Env>-AwsResource-<AWS::Region>`
        * Cloudformation Stack Name: `harness-<ApplicationCI>-<ServiceName>-<Environment>-<Region>-aws-tg`

![TargetGroup CFN Stack](../../../images/aws-resource-cfn-tg.png)

To create new target group, it needs below configuration details add to the parameters.json file.

!!! tip "Sample parameters.json file"

    Please go through the below sample parameters.json file which has target group configuration.

    ??? example "Expand to view sample parameters.json with target group configuration"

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
                "targetGroup": {
                    "ContainerPort": "8080",
                    "ELBStateTimeout": "300",
                    "HealthCheckProtocol": "HTTP",
                    "HealthCheckPath": "/health",
                    "HealthCheckIntervalSeconds": "60",
                    "HealthCheckTimeoutSeconds": "30",
                    "UnhealthyThresholdCount": "2",
                    "HealthyThresholdCount": "3"
                }
            }
            ```

**Parameters and Refs**:

• `ContainerPort`: This variable specifies the port to which the Target Group listens. </br>

• `HealthCheckProtocol`: This variable specifies the protocol the load balancer uses when performing health checks on targets. For Application Load Balancers, the default is HTTP. </br>

• `HealthCheckPath`: This variable specifies the destination for health checks on the targets.. </br>

• `HealthCheckIntervalSeconds`: This variable specifies the approximate amount of time, in seconds, between health checks of an individual target. The range is 5-300. </br>

• `UnhealthyThresholdCount`: This variable specifies the number of consecutive health check failures required before considering a target unhealthy. The range is 2-10. </br>

• `HealthyThresholdCount`: This variable specifies the number of consecutive health check successes required before considering a target healthy. The range is 2-10 </br>

• `HealthCheckTimeoutSeconds`: This variable specifies the amount of time, in seconds, during which no response from a target means a failed health check. The range is 2-120 seconds. </br>

• `ELBStateTimeout`: This variable specifies the The amount of time, in seconds, for Elastic Load Balancing to wait before changing the state of a deregistering target from draining to unused. The range is 0-3600 seconds. </br>

By creating an AWS Elastic Load Balancing Target Group, you can effectively route traffic to specific targets based on your application's requirements. This is a critical component for building scalable and reliable applications in AWS. </br>

??? "Expand to view Cloudformation yaml for Target Group"

    === ":fontawesome-brands-github:{ .github } targetGroup.yaml"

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
            VPC:
              Type: AWS::SSM::Parameter::Value<AWS::EC2::VPC::Id>
              Default: /ual/env-values/VpcId
            ContainerPort:
              Type: String
            ELBStateTimeout:
              Type: String
              Default: 300
            HealthCheckProtocol:
              Type: String
              Default: HTTP
            HealthCheckPath:
              Type: String
              Default: /
            HealthCheckIntervalSeconds:
              Type: String
              Default: 60
            HealthCheckTimeoutSeconds:
              Type: String
              Default: 30
            UnhealthyThresholdCount:
              Type: String
              Default: 2
            HealthyThresholdCount:
              Type: String
              Default: 3
            CreateTargetGroup:
              Type: String
              Default: "true"
              AllowedValues:
                - "true"
                - "false"

          Conditions:
            CreateTargetGroup:
              Fn::Equals:
                - !Ref CreateTargetGroup
                - true

          Resources:
            TargetGroup:
              Type: AWS::ElasticLoadBalancingV2::TargetGroup
              Condition: CreateTargetGroup
              Properties:
                Name: !Sub '${AppCI}-${ServiceName}-${Env}-tg'
                Port: !Ref ContainerPort
                Protocol: !Ref HealthCheckProtocol
                HealthCheckPath: !Ref HealthCheckPath
                HealthCheckPort: !Ref ContainerPort
                HealthCheckEnabled: true
                HealthCheckIntervalSeconds: !Ref HealthCheckIntervalSeconds
                UnhealthyThresholdCount: !Ref UnhealthyThresholdCount
                HealthyThresholdCount: !Ref HealthyThresholdCount
                HealthCheckTimeoutSeconds: !Ref HealthCheckTimeoutSeconds
                TargetGroupAttributes:
                  - Key: deregistration_delay.timeout_seconds
                    Value: !Ref 'ELBStateTimeout'
                TargetType: ip
                VpcId: !Ref VPC
                Tags:
                  - Key: ApplicationCI
                    Value: !Ref AppCI
                  - Key: Env
                    Value: !Ref Env
                  - Key: Name
                    Value: !Sub '${AppCI}-${ServiceName}-${Env}-tg'

          Outputs:
            TargetGroupArn:
              Description: A reference to the AWS TargetGroup
              Condition: CreateTargetGroup
              Value: !Ref TargetGroup
      ```

![TargetGroup Provision](../../../images/aws-tg-provision.png)
