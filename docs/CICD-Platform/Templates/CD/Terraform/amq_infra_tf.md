# AWS AMQ Primary and Replica Infrastructure Setup for DevOps Platform

This documentation provides guidance on creating an AWS AMQ Primary and Replica broker infrastructure using Terraform from existing Harness Template. The infrastructure includes roles,adding a Secret Manager,Cloud Watch Logs and Policy, and a security groups.

## Prerequisites

- Ensure that the Statefile and DynamoDB table to store the Terraform state are already created for the respective AppCI. You can find the template [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtS3tfbackendtf/template-studio/Stage/?versionLabel=v1.0.2). For a sample, refer to [DYF_S3_Backend | DYF | Harness](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/pipelines/S3backenddyf/pipeline-studio/?storeType=INLINE).

- Make sure you have an AWS Account-specific connector (via a specific HarnessCDDelegateRole) created for the respective AppCI under the Project level 'Connectors' section. You can refer to the sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/setup/resources/connectors).

<br>

![Connectors](media/connectors-amq.png)

<br>


- Make sure you have created the environments under the 'Environments' section of the project. These should be selected while adding Overrides variables. The standard environment naming conventions are: dev, qa, stg, prd. You can refer to the sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/environments).

<br>

![Environments](media/environments-amq.png)

<br>

- Ensure that the environment-specific parameters are updated under the Overrides Section Global Environment Tab. Variables like delegate, account_id, VPC_useast1, Subnets_useast1, Cert_useast1, DDAPIKey, etc., should be configured. For more information, refer to [Overrides | DYF | Harness](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/serviceOverrides?serviceOverrideType=ENV_GLOBAL_OVERRIDE).

<br>

![Overrides](media/overrides-amq.png)

<br>

**Note:** Only update the Project-specific variables and not the Org or Account-specific ones.

<br>

![Project Specific Overrides](media/projspecoverrides-amq.png)

<br>

- Ensure that the template-specific parameters are updated under the Variables section. Variables like: broker_name, existing_secret_manager_name, broker_instance_type, enable_primary_broker, enable_replica_broker, data_replication_mode etc., should be configured. For more information, refer to [Variables | stgt-cd-amq | Harness](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtcdamq/template-studio/Stage/?versionLabel=v1.0.0) (Parameters that are required for template  across the environments are stored as Variables).

<br>

![Project Variables](media/Template_Variables-amq.png)

<br>

## Service Deployment Pipeline

Create a new Pipeline with multiple stages from the Harness UI from the template [stgt-cd-amq](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtcdamq/template-studio/Stage/?versionLabel=v1.0.0). Each of the Stages is referencing the Account level Stable Stage template [stgt-cd-amq](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtcdamq/template-studio/Stage/?versionLabel=v1.0.0) with environment-specific values updated.

* To trigger an AWS AMQ service deployment template, the following input variables are required:

1. **Region:** Select the region and provide the specific region (us-east-1, us-east-2).
2. **env_name:** This is the environment to which the AWS AMQ is to be deployed.
3. **acount_id:** This variabe represent the AWS account ID.

![Service Type1](media/service_type1-amq.png)

4. **tier**: The tier of the Parameter Store (Standard, Advanced, Intelligent-Tiering).
5. **repo_name**: The name for the directory that holds the project repository.
6. **config_file_repo_branch**: The name for the repo branch that holds the project code.
7. **deployment_mode**: To be deployed in ACTIVE_STANDY_MULTI_AZ or SINGLE_AZ.
8. **broker_instance_type**: The instancy type to be given for the Broker
9. **delegate**: The env specific <+variable.qa_delegate> connection for the cloud providers, artifact servers.
10. **use_existing_secret_manage**: The secret manager to be used in the project.
11. **broker_number**: The number of brokers to be deployed.
12. **action**: The actions allowed to be taken on the broker.
13. **enable_primary_broker**: The true or false value to enable the primary broker.
14. **enable_replica_broker**: The true or false value to enable the  replica broker.
15. **data_replication_mode**: The mode to be allowed for the daya replication of broker.
16. **primary_region**: The region in which the primary broker to be setup.
17. **replica_region**: The region in which the replica broker to be setup.

![Service Input Variables](media/service-input-variables-amq.png)
![Service Input Variables1](media/service-input-variables1-amq.png)


Once the appropriate template input has been selected as shown above, run the pipeline to deploy the services.

## Stages of Template

Following are the multiple stages in the Account level Stable Stage template [stgt-cd-amq](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtcdamq/template-studio/Stage/?versionLabel=v1.0.0)

![Stages of Template](media/template-stages-amq.png)

1. **AMQ Terraform Plan Primary:** The stage configures Terraform Plan for AMQ Primary Broker.
2. **Approve_MQ_Primary_Broker_Creation:** Approval stage for AMQ Primary Broker provisioning.
3. **AMQ Terraform Apply Primary:** The stage configures Terraform Apply for AMQ Primary Broker.
4. **AMQ Primary Broker Arn:** This stage read ARN of the AMQ Prmary Broker.
5. **AMQ Terraform Plan Replica:** The stage configures Terraform Plan for AMQ Replica Broker.
6. **Approve_MQ_Replica_Broker_Creation:** Approval stage for AMQ Replica Broker provisioning.
7. **AMQ Terraform Apply Replica:** The stage configures Terraform Apply for AMQ Replica Broker.
8. **AMQ Broker Reboot Primary:** The stage reboots the AMQ Primary Broker

**Note:**  The  AMQ Replica broker should be created only when cross-Region data recovery solution is reqired to be setup  for the AMQ Primary Broker


## Steps to Destroy the Infra

First the AMQ Replica Broker needs to be deleted and then the AMQ Primary Broker

![destroy](media/destroy-broker-amq.png)

![destroy steps in template](media/amq-destroy-steps.png)


1. **AMQ Terraform Destroy Replica:** The stage configures Terraform destroy for AMQ Replica Broker.
2. **AMQ Terraform Destroy Primary:** The stage configures Terraform destroy for AMQ Primary Broker.








