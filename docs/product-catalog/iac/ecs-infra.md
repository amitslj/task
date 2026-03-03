---
title: ECS Infra
tags:
  - ECS Infra
  - IAC
  - Product Catalog
---

!!! abstract "ECS Infra"

    **Description:** This product will be provisoning Elastic Container Service (ECS) infrastructure using AWS CloudFormation. The infrastructure includes IAM roles, an ECS cluster, a load balancer, a target group, security groups, HTTPS listeners, listener rules, and a Route 53 record set.

    **Owners:** Platform Engineering Team

    **Source Code Repo:** https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common

    **Harness Template:** Click [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdecsinfratest/template-studio/Stage?versionLabel=v1.0.2&branch=main) to view standard ECS Infra templates.

    **Document Links:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [ECS-Infra]: Please go through the user guide.

    [ECS-Infra]: ../../documentation/templates/stage/cd/stgt-cd-ecs-infra/README.md

    **Architecture Diagram:**

    ![Rapid_Recovery_Architecture_Diagram](../images/ecs-infra-arch-diagram.png)

    **Key Features:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] ECS Task and Execution IAM roles with default access policies.
    - [x] Create reusable SSM parameters with AWS Resource configurations.
    - [x] ECS Cluster will be created using standard naming convention and required configuration.
    - [x] AWS ALB, security groups, target groups, listerners, route53 record sets and listener rules will be provisioned to support multiple micro services for the application.

    **Use Cases:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Enabled Stack input variable to create CreateIAMStack, CreateSSMStack, CreateALBStack and CreateECSStack as an individual component based on the requirement. By default the template creates IAM roles, ALB resources and ECS cluster.
    - [x] Added ALB_Fetch_Info step with custom python script to fetch the existing Loadbalancer DNS name and canonical Zone ID. Python script is located in the infra common github repository here.
    - [x] Under ALB stack multiple input variables have been created to provision standalone resources like Loadbalancer, Loadbalancer security group, TargetGroups, Listeners, Route53 Record Set and Listener Rules.
    - [x] Target group healthcheck port and path have been enabled as input variables to pass custom values. Currently it defaults to HTTP and /.
    - [x] Target group health checks healthy threshold, unhealthy threshold, timeouts and interval seconds have been enabled as input variables to pass custom values.
    - [x] Enabled input variable for ExistingLoadbalancerARN to create standalone Route53 Record Set and Listeners using existing load balancer for multiple services.
    - [x] Enabled input variaable for ExistingListenerARN to create listener rules specific to each service for an existing listener using existing loadbalancer.
    - [x] Enabled input variable for ListenerRulePriority to support multiple listener rules creation under each listener to avoid duplicates.
    - [x] Enabled input variable for ALBStackName to make the cloudformation stack name unique if you're creating service specific target groups or listener rules.
    - [x] Added host header condition for listener rule to support mutiple service using single loadbalancer to route the traffic.
    - [x] Updated the template with TG_Fetch_Info step to fetch the existing target group arn and source it to the ALB stack step to create a new listener rule with existing target group name.
    - [x] Enabled input variables for Loadbalancer name [LoadbalancerName] and Loadbalancer security group name [LoadbalancerSGName] to create mutliple loadbalancers and loadbalancer security groups specific to each service.

    **Compliance/Security:** Follows organization’s security standards and compliance requirements (Wiz).

    **Support/SLA:** 99.9% uptime, with support response within 4 hours during business days.

    **Intake Requests:** Click here to submit content requests via the [Content Request Form](https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/issues/new/choose).

    **Roadmap/Further Plans:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Enable target groups attribute override capability.
    - [x] Security Group port range enablement

    **Metrics/Reporting:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Number of projects using templates.
    - [x] Number of pipelines using the standard template for each version.

    **Change Log:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] v1.0.2 : Integrated SSM script to fetch and re-use aws resource configurations in the infra workflow.

    **Feedback:** Click here to [Provide feedback via Feedback Form](https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/issues/new?assignees=svc-gscruap01_ual&labels=support%2CECS+Infra%2CECS+CD&projects=United-Airlines-Org%2F91&template=ECS_Template_Support.yaml&title=%5BHarness+ECS+Template+Support%5D%3A+).

    **Training/Onboarding:** Click here to view [CD template demo](../../Trainings/Harness-Trainings/ecs-demo.md).
