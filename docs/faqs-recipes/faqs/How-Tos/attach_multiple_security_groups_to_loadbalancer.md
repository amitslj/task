---
title: How to attach multiple security groups to AWS loadbalancer.
tags:
  - Harness
  - ECS Infra
  - AWS
---

## Purpose

How to attach multiple security groups to AWS loadbalancer.

## Solution

!!! question "Assistance"

    Please go through the sample harness pipeines below and if you still need assistance, please submit a github issue.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Github-Issue] - Click on the link to submit a new github issue for ECS infra template support.
    - [x] [Sample-Harness-Pipelines]- Click on the link to view the sample harness pipeline to attach multiple security groups to loadbalancer.

    [Github-Issue]: https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/issues/new/choose

    [Sample-Harness-Pipelines]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/OperationsTechnology/projects/CRU/pipelines/ecsalbmultiplesgs/executions/9aNMZELKTReG0RFl_QCakw/pipeline?storeType=INLINE

To attach multiple security groups to new AWS loadbalancer, please follow below instructions steps.

* Use harness ECS Infra Template [v1.0.2](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtcdecsinfratest/template-studio/Stage/?versionLabel=v1.0.2)
![ecs infra v2](../images/ecs_infra_template_v2.png)

* Save the changes and now click on `Run` to provide required input variables.

* Required variables to attach multiple security groups IDs to new loadbalancer.

**Variable Name**    | **Expected Value**                                                | **Description**
----------------------|----------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------
`CreateALBStack` | `true` | This variable specifies whether to Provision New Application Load Balancer cloufromation stack to create application loadbalancer, loadbalancer security group, target group, listener, listnerRule, Route53 Record Set related resources for ECS.
`ALBStackName` | `harness-<+stage.variables.Env>-<+<+project.tags.ApplicationCI>.toLowerCase()>-alb` | This variable specifies the name of the ECS ALB stack used to create targetGroup, listeners and DNS Record Set.
`CreateLoadBalancer` | `true` | This variable specifies whether to Provision New Loadbalancer Resource.
`CreateLoadBalancerSG` | `true` | This variable specifies whether to Provision New LoadBalancer Security Group Resource.
`LoadbalancerName` | <+<+project.tags.ApplicationCI>.toLowerCase()>-LoadBalancer | This variable specifies the name of the load balancer. This name must be unique per region per account, can have a maximum of 32 characters, must contain only alphanumeric characters or hyphens, must not begin or end with a hyphen, and must not begin with "internal-".
`ALBMultipleSecurityGroupIds` | `empty` | This variable specifies the comma IDs of the security groups for the load balancer.[sg-0b6cc31fe95bf8fc5,sg-088407225ee7f99d3].

![ecs infra inputset](../images/ecs_infra_alb_sg_inputset.png)

* After providing required values, now run the harness pipelines.

![ecs infra logs](../images/ecs_infra_alb_sg_logs.png)

* Now you should be able to successfully add, multiple securitry groups to new AWS loadbalancer.

![ecs infra aws](../images/ecs_infra_alb_sg_aws.png)

> Note: If the `ALBMultipleSecurityGroupIds` input variable is empty then the dedicated `LoadBalancerSecurityGroup` will be associated with Loadbalancer. If the `ALBMultipleSecurityGroupIds` has the custom security ids then the `LoadBalancerSecurityGroup` will not be associated only the custom security group will be associated.
