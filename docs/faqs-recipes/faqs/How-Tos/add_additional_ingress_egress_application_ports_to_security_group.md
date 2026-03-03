---
title: How to add additional ingress and egress application ports to the security group
tags:
  - Harness
  - ECS Infra
  - AWS
---

## Purpose

How to add additional ingress and egress application ports to the security group

## Solution

!!! question "Assistance"

    Please go through the sample harness pipeines below and if you still need assistance, please submit a github issue.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Github-Issue] - Click on the link to submit a new github issue for ECS infra template support.
    - [x] [Sample-Harness-Pipelines]- Click on the link to view the sample harness pipeline to add additional ingress and egress ports to the security groups.

    [Github-Issue]: https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/issues/new/choose

    [Sample-Harness-Pipelines]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/OperationsTechnology/projects/CRU/pipelines/ecsinfradualsecurityports/executions/1ttb-1LfRl2iK3UNF1YbDQ/pipeline?storeType=INLINE

To add additional ingress and egress application ports to the security group, please follow below instructions steps.

> Note: By default `443` and single container ports are enabled on Loadbalancer and ECS security groups, for adding additonal application ports please follow below steps.

* Use harness ECS Infra Template [v1.0.2](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtcdecsinfratest/template-studio/Stage/?versionLabel=v1.0.2)
![ecs infra v2](../images/ecs_infra_template_v2.png)

* Save the changes and now click on `Run` to provide required input variables.

* Required variables to add additional ingress and egress application ports to the loadbalancer and ecs security group.

**Variable Name**    | **Expected Value**                                                | **Description**
----------------------|----------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------
`CreateALBStack` | `true` | This variable specifies whether to Provision New Application Load Balancer cloufromation stack to create application loadbalancer, loadbalancer security group, target group, listener, listnerRule, Route53 Record Set related resources for ECS.
`CreateECSStack` | `true` | This variable specifies whether to Provision New ECS Cluster cloudformation stack to create ECS cluster and Security group.
`CreateLoadBalancerSGRules` | `true` | This variable specifies whether to Provision additonal ECS security group ingress and egress security rules for application port This variable specifies whether to Provision additonal ECS security group ingress and egress security rules for application ports.
`CreateEcsSGRules` | `true` | This variable specifies whether to Provision additonal ECS security group ingress and egress security rules for application ports.
`ALBStackName` | `harness-<EnvironmentName>-<AppCI>-alb` | This variable specifies the name of the ECS ALB stack used to create targetGroup, listeners and DNS Record Set.
`ECSStackName` | `harness-<EnvironmentName>-<AppCI>-ecs` | This variable specifies the name of the ECS Cluster stack used to create ECS cluster, security groups and security rules.
`UseExistingLoadBalancer` | `true` |This variable specifies to use existing loadbalancer resource to create listeners and listeners rules.
`LoadbalancerSGName` | `<AppCI>-load-balancer-security-group` | This variable specifies the name of the loadbalancer security group. It should only constraints Up to 255 characters in length. Cannot start with sg- prefix.
`ECSServiceSecuritySGName` | `<AppCI>-ecs-service-security-group` | This variable specifies the name of the ECS Cluster security group. It should only constraints Up to 255 characters in length. Cannot start with sg- prefix.
`ContainerPort` | `<Application_Container_Port>`| This variable specifies the Application container port.

??? example "Expand to view the cloudformation code for adding additional ingress and egress ports to security groups"

    === ":fontawesome-brands-github:{ .github } Loadbalancer Security Group Rules"

        ``` yaml
          LoadBalancerSGIngressRules:
          Type: AWS::EC2::SecurityGroupIngress
          Condition: CreateLoadBalancerSGRules
          Properties:
            Description: Ingress Security Group Rules
            GroupId: !Ref ExistingALBSecurityGroupID
            IpProtocol: tcp
            FromPort: !Ref ContainerPort
            ToPort: !Ref ContainerPort
            CidrIp: 100.0.0.0/8

        LoadBalancerSGEgressRules:
          Type: AWS::EC2::SecurityGroupEgress
          Condition: CreateLoadBalancerSGRules
          Properties:
            Description: Egress Security Group Rules
            GroupId: !Ref ExistingALBSecurityGroupID
            IpProtocol: tcp
            FromPort: !Ref ContainerPort
            ToPort: !Ref ContainerPort
            CidrIp: 0.0.0.0/0
        ```
    
    === ":fontawesome-brands-github:{ .github } ECS Security Group Rules"

        ``` yaml
          EcsSGIngressRules:
          Type: AWS::EC2::SecurityGroupIngress
          Condition: CreateEcsSGRules
          Properties:
            Description: Ingress ECS Security Group Rules
            GroupId: !Ref ExistingEcsSecurityGroupID
            IpProtocol: tcp
            FromPort: !Ref ContainerPort
            ToPort: !Ref ContainerPort
            SourceSecurityGroupId: !Ref ExistingALBSecurityGroupID

          EcsSGEgressRules:
          Type: AWS::EC2::SecurityGroupEgress
          Condition: CreateEcsSGRules
          Properties:
            Description: Egress ECS Security Group Rules
            GroupId: !Ref ExistingEcsSecurityGroupID
            IpProtocol: tcp
            FromPort: !Ref ContainerPort
            ToPort: !Ref ContainerPort
            CidrIp: 0.0.0.0/0
        ```

![ecs infra inputset](../images/ecs_infra_alb_port_inputset.png)

* The `ExistingALBSecurityGroupID` and `ExistingEcsSecurityGroupID` are fetched using a python automation script when input variables `LoadbalancerSGName` and `ECSServiceSecuritySGName` are provided.

![ecs infra security ID](../images/ecs_infra_alb_security_id.png)

* After providing required values, now run the harness pipelines.

![ecs infra logs](../images/ecs_infra_ecs_sg_logs.png)

* Now you should be able to successfully add additional ingress and egress ports to securitry groups.

![ecs infra ecs ports](../images/ecs_infra_sg_ports.png)

> Note: To add multiple application contianer ports to the ALB or ECS security groups. Make sure to update the `ALBStackName` or `ECSStackName` stack names with new contianer ports and re-run the pipeline.
 