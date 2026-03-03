---
date: 2023-11-08
authors: [Arun]
categories:
   - ECS Infra
title: ECS Infra Standard Template
---

## V1.0.1

!!! info "ECS Infra Template"

      - [X] [Template]  - Click on the link to view the harness stage ECS Infra template v1.0.1 version.
      - [x] [Documentation] - Click on the link to view the updated documentation for v1.0.1 template.

    [Template]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtcdecsinfratest/template-studio/Stage/?versionLabel=v1.0.1
    [Documentation]: ../../documentation/templates/stage/cd/stgt-cd-ecs-infra/README.md

The Harness ECS Standard Infra Template has just raised the bar for ECS infrastructure automation. This latest update empowers DevOps and application teams by enabling the creation of standalone target groups, listeners, listener rules, and Route 53 record sets for multiple services using a single load balancer. This means that application teams can now effortlessly manage and scale multiple service deployments while ensuring efficient traffic routing. With this enhancement, the template simplifies the process of orchestrating complex ECS environments, offering a streamlined and effective solution for modern application infrastructure. It's a significant step towards achieving seamless and efficient continuous deployment on AWS ECS.

- The template version[v1.0.1] is used by the AppCIs of CAH, BZX and DQS team. </br>
- Enabled Stack input variable to create `CreateIAMStack`, `CreateSSMStack`, `CreateALBStack` and `CreateECSStack` as an individual component based on the requirement. By default the template creates IAM roles, ALB resources and ECS cluster.
- Added `ALB_Fetch_Info` step with custom python script to fetch the existing Loadbalancer DNS name and canonical Zone ID. Python script is located in the infra common github repository [here](https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/blob/feature/iam-role/ssm-env-values/fetch-alb-info.py).
- Under ALB stack multiple input variables have been created to provision standalone resources like `Loadbalancer`, `Loadbalancer security group`, `TargetGroups`, `Listeners`, `Route53 Record Set` and `Listener Rules`.
- Target group healthcheck `port` and `path` have been enabled as input variables to pass custom values. Currently it defaults to `HTTP` and `/`.
- Target group health checks `healthy threshold`, `unhealthy threshold`, `timeouts` and `interval` seconds have been enabled as input variables to pass custom values.
- Enabled input variable for `ExistingLoadbalancerARN` to create standalone `Route53 Record Set` and `Listeners` using existing load balancer for multiple services.
- Enabled input variaable for `ExistingListenerARN` to create listener rules specific to each service for an existing listener using existing loadbalancer.
- Enabled input variable for `ListenerRulePriority` to support multiple listener rules creation under each listener to avoid duplicates.
- Enabled input variable for `ALBStackName` to make the cloudformation stack name unique if you're creating service specific target groups or listener rules.
- Added host header condition for listener rule to support mutiple service using single loadbalancer to route the traffic.
- Updated the template with `TG_Fetch_Info` step to fetch the existing target group arn and source it to the ALB stack step to create a new listener rule with existing target group name.
- Enabled input variables for Loadbalancer name [`LoadbalancerName`] and Loadbalancer security group name [`LoadbalancerSGName`] to create mutliple loadbalancers and loadbalancer security groups specific to each service.

## v1.0.0

!!! info "ECS Infra Template"

      - [X] [Template]  - Click on the link to view the harness stage ECS Infra template v1.0.0 version.
      - [x] [Documentation] - Click on the link to view the updated documentation for v1.0.0 template.

      [Template]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtcdecsinfratest/template-studio/Stage/?versionLabel=v1.0.0
      [Documentation]: ../../documentation/templates/stage/cd/stgt-cd-ecs-infra/README.md

- Gitclone step is added to clone `EHA.Plaform.Harness-Infra-Common` repostory to fetch ecs infra manifest files to create IAM roles, ECS cluster and ALB resources. </br>
- Cloudformation create stack to create IAM roles, ECS cluster and ALB resources individually by enabling or disabling flags. </br>
- IAM role stack will create ECS task roel and execution role.
- ALB Stack will create new loadbalancer, loadbalancer security group, target groups, DNS record set, listener and listener rules.
- ECS Stack will create new ECS cluster and ECS security group with standard tags.
- SSM parameters job to fetch the VPC ID nad subnetes in the accounts and create SSM parameters in AWS dynamically.
