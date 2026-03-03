---
tags:
  - AWS
  - Route53
---

# Provision Route53 Record Set and IAM Access Policy

To provision Route53 AWS resource it creates the `Loadbalancer` ,`Loadbalancer Security group`, `Route53 Record Set` with standard naming convention and tags. </br>

!!! info "Create New Route53"

    To Create new Route53 enable `CreateRoute53` input variable to `true`, the route53 will be created with standard naming convention `${ServiceName}.${Env}.${AppCI}.aws.ual.com`. The route53 IAM policy will be added to the centralized aws resources IAM role.
    
    !!! note "Route53 Metadata"
        
        * Route53 Record Set Name: `<ServiceName>.<Env>.<AppCI>.aws.ual.com`
        * Route53 Iam Policy: `Harness-<AppCI>-Route53AccessRolePolicy-<AWS::Region>`
        * IAM Role Name: `Harness-<AppCI>-<Env>-AwsResource-<AWS::Region>`
        * Cloudformation Stack Name: `harness-<ApplicationCI>-<ServiceName>-<Environment>-<Region>-aws-route53`

![Route53 CFN Stack](../../../images/aws-route53-cfn-stack.png)

## LoadBalancer

Amazon Elastic Load Balancing automatically distributes incoming application traffic across multiple Amazon Elastic Compute Cloud (Amazon EC2) instances. This improves the fault tolerance of your applications. </br>

This CloudFormation template creates an internet-facing Elastic Load Balancer with a specified name, subnets, and idle timeout configuration. You can customize the properties as needed for your application. </br>

By creating an AWS Elastic Load Balancer using CloudFormation, you ensure a scalable and highly available architecture for your applications. Customizing the CloudFormation template allows you to meet your specific requirements efficiently. </br>

## LoadBalancer Security Group

Amazon EC2 Loadbalancer Security Groups act as virtual firewalls for your Amazon EC2 instances to control incoming and outgoing traffic. By defining rules, you can specify which traffic is allowed or denied. </br>

This CloudFormation template creates a security group with ingress rules that allow ports 443 and 8000 from the specified IP address ranges (10.0.0.0/8 and 100.0.0.0/8). It also has an egress rule that allows all outbound traffic. </br>

By creating an AWS EC2 Security Group with defined ingress and egress rules, you can control network traffic and enhance the security of your EC2 instances. Customizing the CloudFormation template allows you to tailor the rules to your specific requirements. </br>

## Route53 Record Set

Creating DNS records in Amazon Route 53 with AWS CloudFormation provides a structured and automated way to manage your DNS configurations. Whether you are routing traffic to an Elastic Load Balancer or other AWS resources, CloudFormation simplifies the process. </br>

To create new route53 group, it needs below configuration details add to the parameters.json file.

!!! tip "Sample parameters.json file"

    Please go through the below sample parameters.json file which has route53 configuration.

    ??? example "Expand to view sample parameters.json with route53 configuration"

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
                "route53": {
                   "RouteWeight": "255",
                   "ContainerPort": "8080",
                   "LoadBalancerTimeout": "120"
                },
            }
            ```

**Parameters and Refs**:

• `ContainerPort`: This variable specifies the Application container port. </br>

• `RouteWeight`: This variable specifies the Route53 DNS RecordSet weight. </br>

• `LoadBalancerTimeout`: This variable specifies the time, in seconds, that the connection is allowed to be idle (no data has been sent over the connection) before it is closed by the load balancer. </br>

??? "Expand to view Cloudformation yaml for Route53 Record Set"

    === ":fontawesome-brands-github:{ .github } route53.yaml"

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
          SubnetA:
            Type: AWS::SSM::Parameter::Value<AWS::EC2::Subnet::Id>
            Default: /ual/env-values/AppSubnetA
          SubnetB:
            Type: AWS::SSM::Parameter::Value<AWS::EC2::Subnet::Id>
            Default: /ual/env-values/AppSubnetB
          SubnetC:
            Type: AWS::SSM::Parameter::Value<AWS::EC2::Subnet::Id>
            Default: /ual/env-values/AppSubnetC
          VPC:
            Type: AWS::SSM::Parameter::Value<AWS::EC2::VPC::Id>
            Default: /ual/env-values/VpcId
          RouteWeight:
            Type: String
            Default: 255
          ContainerPort:
            Type: String
          LoadBalancerTimeout:
            Type: String
            Default: 120
          CreateLoadBalancer:
            Type: String
            Default: "true"
            AllowedValues:
              - "true"
              - "false"
          CreateRoute53RecordSet:
            Type: String
            Default: "true"
            AllowedValues:
              - "true"
              - "false"

        Conditions:
          CreateLoadBalancer:
            Fn::Equals:
              - !Ref CreateLoadBalancer
              - true
          CreateRoute53RecordSet:
            Fn::Equals:
              - !Ref CreateRoute53RecordSet
              - true

        Resources:
          LoadBalancerSecurityGroup:
            Type: AWS::EC2::SecurityGroup
            Condition: CreateLoadBalancer
            Properties:
              GroupDescription: Dedicated Security Group for Load Balancer
              GroupName: !Sub '${AppCI}-${ServiceName}-${Env}-alb-sg'
              Tags:
                - Key: Name
                  Value: !Sub '${AppCI}-${ServiceName}-${Env}-alb-sg'
                - Key: ApplicationCI
                  Value: !Ref AppCI
                - Key: ServiceName
                  Value: !Ref ServiceName
                - Key: Env
                  Value: !Ref Env
              VpcId: !Ref VPC
              SecurityGroupIngress:
                - IpProtocol: tcp
                  FromPort: !Ref ContainerPort
                  ToPort: !Ref ContainerPort
                  CidrIp: 10.0.0.0/8
                - IpProtocol: tcp
                  FromPort: 443
                  ToPort: 443
                  CidrIp: 10.0.0.0/8
                - IpProtocol: tcp
                  FromPort: 443
                  ToPort: 443
                  CidrIp: 100.0.0.0/8
                - IpProtocol: tcp
                  FromPort: !Ref ContainerPort
                  ToPort: !Ref ContainerPort
                  CidrIp: 100.0.0.0/8
              SecurityGroupEgress:
                - IpProtocol: tcp
                  FromPort: 443
                  ToPort: 443
                  CidrIp: 0.0.0.0/0
                - IpProtocol: tcp
                  FromPort: !Ref ContainerPort
                  ToPort: !Ref ContainerPort
                  CidrIp: 0.0.0.0/0

          LoadBalancer:
            Type: AWS::ElasticLoadBalancingV2::LoadBalancer
            Condition: CreateLoadBalancer
            DependsOn: LoadBalancerSecurityGroup
            Properties:
              LoadBalancerAttributes:
                - Key: idle_timeout.timeout_seconds
                  Value: !Ref 'LoadBalancerTimeout'
                - Key: deletion_protection.enabled
                  Value: 'true'
                - Key: routing.http.drop_invalid_header_fields.enabled
                  Value: 'true'
              Name: !Sub '${AppCI}-${ServiceName}-${Env}-alb'
              Tags:
                - Key: Name
                  Value: !Sub '${AppCI}-${ServiceName}-${Env}-alb'
                - Key: ApplicationCI
                  Value: !Ref AppCI
                - Key: Env
                  Value: !Ref Env
                - Key: ServiceName
                  Value: !Ref ServiceName
              Scheme: internal
              SecurityGroups:
                - !Ref LoadBalancerSecurityGroup
              Subnets:
                - !Ref 'SubnetA'
                - !Ref 'SubnetB'
                - !Ref 'SubnetC'
              
          DNSRecord:
            Type: AWS::Route53::RecordSet
            DependsOn: LoadBalancer
            Condition: CreateRoute53RecordSet
            Properties:
              Name: !Sub '${ServiceName}.${Env}.${AppCI}.aws.ual.com'
              Type: A
              AliasTarget:
                DNSName: !GetAtt LoadBalancer.DNSName
                HostedZoneId: !GetAtt LoadBalancer.CanonicalHostedZoneID
              Weight: !Ref RouteWeight
              HostedZoneName: !Sub ${Env}.${AppCI}.aws.ual.com.
              SetIdentifier: !Ref AWS::Region
      ```

![Route53 AWS resources](../../../images/aws-route53-resource.png)
