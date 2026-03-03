# ECR integration in ECS

This document provides guidance on the integration of Amazon Elastic Container Registry (ECR) into our CI/CD pipelines enabling seamless management of Docker container images for deployment within Amazon Elastic Container Service (ECS)<br>

ECR Implementation has two parts to it.<br>
1. CI integration with ECR stage that will push the image to ECR<br>
2. CD integration with Services Artifact Source and custom Task definition updates that allows the image pulls from ECR and deploys to ECS<br>

Stage Template used in CI: [stgt-cd-ecr](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtcdecr/template-studio/Stage?versionLabel=v1.0.4&branch=main)<br>

Stage Template used in CD: [stgt-cd-ecs-service-deploy](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtcdecsservicedeploy/template-studio/Stage/?branch=main&versionLabel=v1.0.0)<br>

**These templates leverages <ins>Terraform</ins> for service deployment and resource provisioning throughout the process.**

## Key functions of template stgt-cd-ecr - CI

1. **ECR repository creation:** Verifies the existence of the ECR repository for the service in the customer's technology production hub account. If the repository does not exist, it is created in both regions.<br>
2. **Repo naming convention:** Adheres to a naming convention where the repository is named **appci-servicename**.<br>
3. **Image naming convention:** Maintains a specific image naming convention in ECR - **env-tagvalue**.<br>
4. **Life Cycle Policy:** Enforces a life cycle policy consisting of specific 4 rules for 4 environment-specific tag prefixes. This policy governs the number of builds to be retained.<br>
*'10 builds for dev- and qa- 5 builds for stg- & prd-'*<br>
5. **ECR-image-push** step template verifies the existence of the image in the ECR repository with the appropriate tag value specific to the environment and if not found, it pulls it from Artifactory Cloud ONCE and pushes it to the ECR repository using the defined tag for the development environment.<br>
For the QA/Stage/Production environments, the ‘dev-tagname’ image is referenced and appropriate ‘env-tagname’ image is pushed to service specific ECR repository<br>
6. **ECR-repo-policy** step template establishes pull permissions for the ECR repository with the ECS task execution role ARN, based on the environment and region. The naming convention of the ARN aligns with our ECS CD template that creates the task execution role for the ECS cluster.<br>

Above steps in CI ensures that the required images exist in ECR before the CD process, for seamless deployments with ECS

## Key functions of template stgt-cd-ecs-service-deploy - CD

1. **Custom Task definition** Task definition with specific logics and conditions will be created on the fly that supports creation of Task definition ARN which will be further used for deployments of specific services.<br>
This handles the easy switch from ECR to Artifactory cloud based on the inputs; supports opensearch task role addition for CWO; Mailhog and Cognito conditions of DQN AppCIs and many other scenarios.<br>
2. **ECR-image-push** This step template is re-used in CD to verify the existence of the image in the ECR repository with the appropriate tag value specific to the environment QA/Stage/Production and if not found, the ‘dev-tagname’ image is referenced and appropriate ‘env-tagname’ image is pushed to service specific ECR repository.<br>
3. **ECR-repo-policy** This step template is re-used to establish pull permissions for the ECR repository with the ECS task execution role ARN, based on the environment and region. The naming convention of the ARN aligns with our ECS CD template that creates the task execution role for the ECS cluster.<br>
4. **ECR-Image-Promotion** This step promotes the image to the next environment to make sure the deployment works seamlessly.<br>
Example: In QA stage the image will be promoted to stage 

## Utilization of Pull Through Cache Rules

Additionally, we have utilized ECR public to private repo pull through cache rules for repositories related to Datadog and Fluent Bit. These rules enable seamless usage of the same images as side containers in the ECS task. Our integrated approach facilitates efficient and dependable deployment of containers within ECS, enhancing our overall CI/CD workflow.


## Prerequisites

1. Terraform standard templates should be used to create ECS clusters and service deployments.<br>
    1. Refer the [link](ecs_infra_tf.md) for ECS Cluster infrastructure resource creation.
    2. Refer the [link](ecs_service_deployment_tf.md) for ECS Service Deployment related Infrastructure resource creation.<br>

2. Project-level variables (two) should be created at the Harness project level:<br>
    1. **ECRFluentBitImage**: Value as 'ecr-public/enterprise-images/aws-observability/aws-for-fluent-bit:stable'<br>
**NOTE:** Projects with opensearch services should have the fluent bit image updated with the value **enterprise-images:fluentbit-opensearch**<br>
    2. **ECRDDImage**: Value as 'ecr-public/enterprise-images/datadog/agent:latest'<br>
Example : [DQM Project variables link](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/Customer_Technology/projects/DQM/settings/variables)<br>
![ecrprjctvar](media/ecr_prjct_var.png)<br>

3. ECS Service Configuration Update:<br>
    1. Update the Artifact source of the service to include ECR<br>
    ![ecrsource](media/ecr_artifact_src.png)<br>
    2. Update the Task definition to use ARN with value *<+stage.variables.TaskDefArn>* instead of pointing to git repo file.<br>
    ![tskdefarn](media/ecr_tskdefn_arn.png)<br>
**NOTE:** Both of the above Tasks can be achieved by using Automation pipeline that allows you to update n number of services.<br>
Sample pipeline [link](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/ci/orgs/Customer_Technology/projects/CWO/pipelines/Svc_Update_ECR_Clone/pipeline-studio?storeType=INLINE&stageId=ECR_changes&sectionId=EXECUTION) that can be used to Automate service artifact source and Task definition updates.

4. Harness Service Setup: <br>
    1. A Harness [service](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/Customer_Technology/projects/CWO/services/rcvrhistory?tab=configuration) needs to be created for the ECS service deployment, referencing ECS manifest files like ServiceDefinition.json, ScalingTarget.json, and ScalingPolicy.json. These files are stored in a common GitHub repository [CPE-IT.Platform.Devops.Terraform](https://github.com/United-Airlines-Org/CPE-IT.Platform.Devops.Terraform.git) in the **ecs-ng** branch under the folder struture **/ECS/service_json_files/**.
  - **For service definition :** you have two options to choose your right service definition file.
     1. **ServiceDefinition.json :** Select this one when you service is endpoint based.
     2. **EventBased_ServiceDefinition.json :** Select this when your service is of type EventBased.
<br>

![servicedefinition](media/servicedef.png)

<br>

## Service Deployment Pipeline Creation

* Clone the Service pipeline [ECR-DQM_ECS_SvcPipeline](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/ci/orgs/Customer_Technology/projects/DQM/pipelines/ECR_DQM_ECS_SvcPipeline/pipeline-studio?storeType=INLINE) to any Project via UI.<br>
Each of the Stages is referencing the Account level Stable Stage template **stgt-cd-ecs-service-deploy** with environment-specific values updated.<br>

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

**Please Note that when you are deploying your service it will create a <ins>regional A record</ins> for that service depending on the input that you have provided in the above template .**
