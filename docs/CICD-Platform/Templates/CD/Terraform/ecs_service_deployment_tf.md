# ECS CD

This documentation provides guidance on how to streamline and automate the deployment process for multiple services in different environments in ECS using the Harness [stgt-cd-ecs-service-deploy](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtcdecsservicedeploy/template-studio/Stage/?versionLabel=v0.0.2&branch=main) template.**This template leverages <ins>Terraform</ins> for service deployment and resource provisioning throughout the process.**

## Prerequisites

* ECS Infrastructure created using the standard Harness template [stgt-cd-ecs-cluster](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtcdecscluster/template-studio/Stage/?versionLabel=v0.0.1&branch=main) ([document to create ECS infra](https://github.com/United-Airlines-Org/CPE-IT.Platform.Devops.Terraform/blob/feature/docs/ecs-ng/ecs_infra_tf.md))
* Services created under the project level with the required components in [Harness](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/services/formofpayment?tab=configuration) (task definitions, service definitions, artifacts, etc.). Detailed explanation below

## Harness Service Setup

* A Harness [service](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DQM/services) needs to be created for the ECS service deployment, referencing ECS manifest files like TaskDefinition.json, ServiceDefinition.json, ScalingTarget.json, and ScalingPolicy.json. These files are stored in a common GitHub repository [CPE-IT.Platform.Devops.Terraform](https://github.com/United-Airlines-Org/CPE-IT.Platform.Devops.Terraform.git) in the **ecs-ng** branch under the folder struture **/ECS/service_json_files/**.
* **A note on service definition and task definition**, While you are adding the service definition and task definition file for your service from the location mentioned above few things to keep in mind :
  - **for task definition :** you have two options to select task definition.
     1. **Taskdefinition.json :** Select this when your task needs additional role to access additional aws service like dynamodb, S3 , etc.
     2. **TaskDefinition_withoutrole.json:** Select this when your task does not require any additional role to access any aws services.
<br>

![taskdefinition](media/taskdef.png)

<br>

  - **for service definition :** you have two options to select your service definition file.
     1. **ServiceDefinition.json :** Select this one when you service is endpoint based.
     2. **EventBased_ServiceDefinition.json :** Select this when your service is of type EventBased.

<br>

![servicedefinition](media/servicedef.png)

<br>

* [Service-Configuration-example](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DQM/services/odmsappng?tab=configuration) (Screen shot below)

![Service1](media/service1.PNG)
![Service2](media/service2.PNG)

Service variables need to be defined as shown below.

![Service Variables](media/servicevar.PNG)

Follow this [link](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DQM/services/odmsschedulemailerng?tab=configuration) for a sample service.

## Service Deployment Pipeline

* Clone the Service pipeline [DYF_ECS_SvcPipeline](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/pipelines/DYF_ECS_SvcPipelineclone/pipeline-studio/?storeType=INLINE) to any Project via UI. Each of the Stages is referencing the Account level Stable Stage template [stgt-cd-ecs-service-deploy](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtcdecsservicedeploy/template-studio/Stage/?versionLabel=v0.0.2&branch=main) with environment-specific values updated.
* To trigger an ECS service deployment template, the following input variables are required:

1. **Region:** Select the region and provide the specific region (us-east-1, us-east-2)
2. **ecs_cluster_name:** Name of your ECS cluster
3. **service_type:** The type of service you are trying to deploy (endpoint_based_service, event_based_service)
  
![Service Type1](media/service_type1.PNG)
  
4. **is_alb_shared_by_services:** Choose whether all your services will share a single ALB (select **true**) or if each service will have its own ALB (select **false**)
5. **action:** Service Deploy/Destroy Service
6. **certificate_arn:** Certificate ARN for your service. Here we are using a Harness expression to pick up the certificate `<+env.variables.Cert_useast1>` to pick up a certificate for the us-east-1 region.
7. **CPU:** Select the CPU utilization for your service.
8. **Memory:** Select memory utilization for your service.
9. **min_capacity:** Select the minimum number of tasks that you want to run for your service.
10. **max_capacity:** Select the maximum number of tasks that you want to run for your service.
11. **load_balancing_algorithm:** Select as per your requirement (least_outstanding_request, round_robin)
12. **gslb_cname:** CNAME record for your service.

![Service Input Variables](media/service-input-variables.PNG)
![Service Input Variables1](media/service-input-variables-1.PNG)

Once the appropriate template input has been selected as shown above, run the pipeline to deploy the services.

## IP Exhaustion Issue

* To address the IP Exhaustion issue and enforce the service to use AppTier2 subents please use the 'v1.0.6' version of the template.
* To test this in prod deployment using latest changes, you just need to choose the highlighted prod stage and choose the highlighted v1.0.6 version from dropdown and proceed with the deployment as usual :
  
![Service Input Variables](media/service-ipexhaustion-v1_0_6.png)

* The expected result is that the service deployment will hapen using only the apptier2 subnets and would not use the apptier1 subnets.

**Please Note that when you are deploying your service it will create a <ins>regional A record</ins> for that service depending on the input that you have provided in the above template .**


## Release Notes


<details>
  <summary><b>v2.1.0</b></summary>

  <br>
  <b>Fixes</b><br>
  •	<b>IAM Role should not be vulnerable to the confused deputy problem:</b><br>
    The IAM Role trust policy has been updated to include a condition that allows access only from the specified Source Organization ID (SourceOrgID). To incorporate this change, latest versions of the ECS cluster and service templates have been created. Roles provisioned during service creation will be updated during the next redeployment, and DevOps team will assist in updating roles associated with the ECS cluster.<br>
  •	<b>IAM policy should not allow all actions on any service:</b><br>
    The application team is responsible for updating the service policy under the service configuration to ensure it includes the correct permissions, without using wildcard actions. As part of this update, a validation step is being added in the Terraform configuration to detect any wildcard entries in the service policy. If such entries are found, the pipeline will fail.<br>

  •	<b>CloudWatch Log Group retention period should be specified:</b><br>
    The CloudWatch Log Group retention period will be configured to 30 days. Teams must redeploy their services for the changes to take effect.<br>


  <b>Enhancements</b><br>
  •	<b>Salt Implementation:</b><br>
    As part of this release, the Salt sensor will be implemented in the lower environments for endpoint based services. The change will be applied during service deployment, with a new Salt sidecar container added to the ECS task definition. To enable this, a new environment override variable, SALT_ENABLED, has been introduced up to the stage environment. No action is required from the application teams.<br>

  
 •	<b>ALB Security Changes:</b><br>
    As part of the CE team's proposed changes, we will be removing `10.0.0.0/8` from the ALB security group's inbound rules. Instead, we will be adding the following to the ALB inbound rules:
  
  - `BaselineSecurityGroup`: Allow Enterprise IT Services to reach into EC2 instances  
  - `AllUALUsersHTTPS`: Allow UAL Users access to HTTPS Endpoints  
  - `EKS CIDR range`: `100.64.0.0/16`
  
  If you require any specific CIDR ranges to be included to avoid connectivity issues, please let us know so that we can include those too.<br>
  **Note: These changes will be implemented only in lower environments and not in production at this time.**
</details>

<details>
  <summary><b>v2.2.0</b></summary>


  <b>Fixes</b><br>
 
  <b>ECS Task Definition is updated to have read-only access to its root filesystems.</b><br>
  - Updated ECS Task Definition to set ReadonlyRootFilesystem to true for all containers. 
  This change is available in custom task definition template version 2.0.0 (st-ecs-custom-taskdef)<br>
  - Add <b>app_mount_path</b> variable under service configuration with value as /tmp to enable readonlyrootfile system wiz fix.
  - This rule checks if the ECS Task Definition Containers are limited to read-only access to root file systems.
  This rule fails if any container within the ContainerDefinitions has ReadonlyRootFilesystem set to false or if the parameter doesn't exist in the container definition.<br>
  - Setting the root file system to read-only mode helps prevent unauthorized changes to the container's file system and mitigates certain types of security attacks. 
  It is best practice to enforce read-only root file systems for containers where write permissions are not required for the application to run.<br>
 
  <br>
  <b>Enhancements</b><br>
  •	<b>Salt Implementation:</b><br>
    Updated latest Salt image under project variables for readonlyrootfile system wiz fix with below values.

    • SaltImage: artifactorycloud.ual.com/v-docker/saltsecurity/sensor-go-root:v4.4.2
    • ECRSaltImage: enterprise-images:sensor-go-root_v4.4.2

  **Note: Release version 2.2.0 includes all wiz fixes from 2.1.0.**
 
  <br>
</details>

<details>
  <summary><b>v2.3.0</b></summary>
  <b>Enhancements</b><br>
  •	<b>Enable ECS services to use EKSTier subnets across all non-PCI environments.</b><br>

  - As CE team enabled Private NAT Gateway for ECS Services in all environments to enhance security and prevent IP exhaustion   issues, we are moving all ECS services to use EKSTier Subnets in all environments.<br>
    As part of the CE team's proposed changes, we have added the following security groups to the ALB inbound rules in all environments:

  - `EKS CIDR range`: `100.64.0.0/16`
  - `BaselineSecurityGroup`: Allow Enterprise IT Services to reach into EC2 instances  
  - `AllUALUsersHTTPS`: Allow UAL Users access to HTTPS Endpoints  
 
  •	<b>Enabling ECS services in PCI accounts to maintain the use of AppTier subnets in the staging and production environments.</b><br>
  - These changes enable the use of Apptier subnets by the PCI account as well. (ELN stage and prod)
  
  **Note: Release version 2.3.0 includes all changes from 2.2.0.**
</details>
