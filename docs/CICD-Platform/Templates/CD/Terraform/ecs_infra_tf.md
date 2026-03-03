# ECS Infrastructure Setup for DevOps Platform

This documentation provides guidance on creating an Elastic Container Service (ECS) infrastructure using Terraform. The infrastructure includes IAM roles, an ECS cluster, a load balancer, a target group, security groups, HTTPS listeners, listener rules, and Route 53 records.

## Prerequisites

- Ensure that the Statefile and DynamoDB table to store the Terraform state are already created for the respective AppCI. You can find the template [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtS3tfbackendtf/template-studio/Stage/?versionLabel=v1.0.2). For a sample, refer to [DYF_S3_Backend | DYF | Harness](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/pipelines/S3backenddyf/pipeline-studio/?storeType=INLINE).

- Make sure you have an AWS Account-specific connector (via a specific HarnessCDDelegateRole) created for the respective AppCI under the Project level 'Connectors' section. You can refer to the sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/setup/resources/connectors).

<br>

![Connectors](media/connectors.PNG)

<br>

- Ensure that the environment-specific parametrized Infrastructure Definition is available under the Environments section, with "ecs_<env>_cluster" in all environments. You can check a sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/environments/dev/details?sectionId=INFRASTRUCTURE).

<br>

![Infrastructure Definition](media/infradef.PNG)

<br>

- Make sure you have created the environments under the 'Environments' section of the project. These should be selected while adding Overrides variables. The standard environment naming conventions are: dev, qa, stg, prd. You can refer to the sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/environments).

<br>

![Environments](media/environments.PNG)

<br>

- Ensure that the environment-specific parameters are updated under the Overrides Section Global Environment Tab. Variables like delegate, account_id, VPC_useast1, Subnets_useast1, Cert_useast1, DDAPIKey, etc., should be configured. For more information, refer to [Overrides | DYF | Harness](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/serviceOverrides?serviceOverrideType=ENV_GLOBAL_OVERRIDE).

<br>

![Overrides](media/overrides.PNG)

<br>

**Note:** Only update the Project-specific variables and not the Org or Account-specific ones.

<br>

![Project Specific Overrides](media/projspecoverrides.PNG)

<br>

- Ensure that the project-specific parameters are updated under the Variables section. Variables like: DDImage, FluentBit, DDContainerPort, DDAPMEnabled, AppContainerPort, etc., should be configured. For more information, refer to [Variables | DYF | Harness](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/setup/resources/variables) (Parameters that are common across the environments are stored as Project Variables).

<br>

![Project Variables](media/project-variable.PNG)

<br>

## Cluster Creation Pipeline

- Clone the Infrastructure pipeline [DYF_ECS_InfraPipeline](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/pipelines/dyf_ECS_InfraPipeline_Clone/pipeline-studio/?storeType=INLINE) to any Project via UI. Each of the Stages is referencing the Account-level Stable Stage template [stgt-cd-ecs-cluster](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtcdecscluster/template-studio/Stage/?versionLabel=v0.0.1&branch=main) with environment-specific values updated.

<br>

![Alt text](media/cluster_template_input.PNG)

<br>

- Update the Cluster-specific parameters accordingly as shown above and then run the pipeline.
**Note:** If <ins>alb_shared_by_services</ins> (3rd option) is set to "<ins>true</ins>" then ALB and associated resources will be created along with cluster else only cluster will be created and ALB should be created along with service deployment.


  - The same Stage Template can be used to:
    - Create Cluster & Execution IAM Role.
    - Destroy Cluster.
    - Destroy Exec IAM role.

## Release Notes


<details>
  <summary><b>v2.1.0</b></summary>

  <br>
  <b>Fixes</b><br>
  •	<b>IAM Role should not be vulnerable to the confused deputy problem:</b><br>
    The IAM Role trust policy has been updated to include a condition that allows access only from the specified Source Organization ID (SourceOrgID). To incorporate this change, latest versions of the ECS cluster and service templates have been created. Roles provisioned during service creation will be updated during the next redeployment, and DevOps team will assist in updating roles associated with the ECS cluster.<br>

 •	<b>ALB Security Changes:</b><br>
    As part of the CE team's proposed changes, we will be removing `10.0.0.0/8` from the ALB security group's inbound rules. Instead, we will be adding the following to the ALB inbound rules:
  
  - `BaselineSecurityGroup`: Allow Enterprise IT Services to reach into EC2 instances  
  - `AllUALUsersHTTPS`: Allow UAL Users access to HTTPS Endpoints  
  - `EKS CIDR range`: `100.64.0.0/16`
  
  If you require any specific CIDR ranges to be included to avoid connectivity issues, please let us know so that we can include those too.<br>
  **Note: These changes will be implemented only in lower environments and not in production at this time.**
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
 
</details>