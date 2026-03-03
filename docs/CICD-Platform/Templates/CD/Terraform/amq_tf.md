<!-- BEGIN_TF_DOCS -->
# Primary and Replica Broker Resources Template Overview
This document provides a high-level overview of the `primary broker` template, designed for creating and managing AWS Prmary broker across various environments efficiently. The template covers both provisioning and destruction phases to handle the lifecycle of AMQ broker.

## Template Configuration
- **Organization Identifier**: Customer_Technology
- **Project Identifier**: <insert_appci>

## Template Variables
  - **env_name**: This is the environment to which the AWS AMQ is to be deployed.
  - **appci**: A three-character, lowercase string derived from the project name.
  - **region**: AWS region for deployment, with a default set to us-east-1.
  - **accountId**: This variabe represent the AWS account ID. 
  - **tier**: The tier of the Parameter Store (Standard, Advanced, Intelligent-Tiering).
  - **repo_name**: The name for the directory that holds the project repository.
  - **config_file_repo_branch**: The name for the repo branch that holds the project code.
  - **deployment_mode**: To be deployed in ACTIVE_STANDY_MULTI_AZ or SINGLE_AZ.
  - **broker_instance_type**: The instancy type to be given for the Broker
  - **delegate**: The env specific connection for the cloud providers, artifact servers.
  - **use_existing_secret_manage**: The secret manager to be used in the project.
  - **broker_number**: The number of brokers to be deployed.
  - **action**: The actions allowed to be taken on the broker.
  - **enable_primary_broker**: The true or false value to enable the primary broker.
  - **enable_replica_broker**: The true or false value to enable the  replica broker.
  - **data_replication_mode**: The mode to be allowed for the daya replication of broker .
  - **primary_region**: The region in which the primary broker to be setup.
  - **replica_region**: The region in which the replica broker to be setup.

  
## Stages

Deploys the primary broker resource to the specified region.

#### Steps:

- **iac-versioning**: Clones the specified repo and checks out the latest tag.
- **Primary-Broker-Apply**:
  - **TerraformPlan**: Generates a plan for deploying the brokers.
  - **HarnessApproval**: Conditional approval step for production deployments.
  - **TerraformApply**: Applies the Terraform plan to create or update resources.

###  Primary Borker-Destroy

Destroys the primary broker resource to the specified region.

#### Steps:

- **Primary Borker-Destroy**:
  - **TerraformPlan**: Prepares a plan to destroy the brokers.
  - **HarnessApproval**: Approval step before proceeding with the destruction.
  - **TerraformDestroy**: Executes the plan to remove the amq broker.

## Rollback Strategies

Includes steps to revert changes in case of deployment failures to ensure system stability.

## Failure Strategies

Defines actions to take on deployment failures, such as stage rollback.

## Usage

1. **Configuration**: Adapt the template variables according to your project requirements.
2. **Deployment**: Execute the deploy stage to provision the amq broker resources.
3. **Destruction**: Use the destroy stage for resource cleanup when necessary.

Ensure that AWS credentials and permissions are configured properly to support Terraform operations. Adjust the approval steps according to your organizational requirements, especially for changes in production environments.
 
## Notification Rules
Sets up alerts for Pipeline execution failures, integrating with Microsoft Teams for immediate notification of critical events.

## Providers

| Name | Version |
|------|---------|
| <a name="provider_aws"></a> [aws](#provider\_aws) | n/a |
| <a name="provider_github"></a> [github](#provider\_github) | n/a |
| <a name="provider_random"></a> [random](#provider\_random) | n/a |

## Modules

No modules.

## Resources

| Name | Type |
|------|------|
| [aws_cloudwatch_log_resource_policy.mq_cloudwatch_policy](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/cloudwatch_log_resource_policy) | resource |
| [aws_mq_broker.mq](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/mq_broker) | resource |
| [aws_mq_configuration.mq](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/mq_configuration) | resource |
| [aws_secretsmanager_secret.mq_credentials](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/secretsmanager_secret) | resource |
| [aws_secretsmanager_secret.mq_credentials_new](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/secretsmanager_secret) | resource |
| [aws_secretsmanager_secret_policy.policy](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/secretsmanager_secret_policy) | resource |
| [aws_secretsmanager_secret_policy.policy_new](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/secretsmanager_secret_policy) | resource |
| [aws_secretsmanager_secret_version.mq_users_credentials](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/secretsmanager_secret_version) | resource |
| [aws_secretsmanager_secret_version.mq_users_credentials_new](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/secretsmanager_secret_version) | resource |
| [aws_security_group.mq](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/security_group) | resource |
| [random_password.password](https://registry.terraform.io/providers/hashicorp/random/latest/docs/resources/password) | resource |
| [aws_caller_identity.current](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/data-sources/caller_identity) | data source |
| [aws_iam_policy_document.mq_secret_policy_doc](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/data-sources/iam_policy_document) | data source |
| [aws_secretsmanager_secret.existing_mq_credentials](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/data-sources/secretsmanager_secret) | data source |
| [aws_secretsmanager_secret_version.mq_users_credentials](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/data-sources/secretsmanager_secret_version) | data source |
| [aws_security_group.BaselineSecurityGroupName_primary](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/data-sources/security_group) | data source |
| [aws_subnet.subnets_info_primary](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/data-sources/subnet) | data source |
| [aws_subnets.subnets_primary](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/data-sources/subnets) | data source |
| [aws_vpc.vpc_primary](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/data-sources/vpc) | data source |
| [github_repository_file.ConfigfileContent](https://registry.terraform.io/providers/hashicorp/github/latest/docs/data-sources/repository_file) | data source |
| [github_repository_file.userdetails](https://registry.terraform.io/providers/hashicorp/github/latest/docs/data-sources/repository_file) | data source |

## Inputs

| Name | Description | Type | Default | Required |
|------|-------------|------|---------|:--------:|
| <a name="input_ApplicationCI"></a> [ApplicationCI](#input\_ApplicationCI) | Application CI tag | `string` | n/a | yes |
| <a name="input_ApplicationContactDL"></a> [ApplicationContactDL](#input\_ApplicationContactDL) | the value for ApplicationContactDL. | `string` | `null` | no |
| <a name="input_RegulatoryControls"></a> [RegulatoryControls](#input\_RegulatoryControls) | the value for RegulatoryControls. | `string` | `null` | no |
| <a name="input_RiskDataClass"></a> [RiskDataClass](#input\_RiskDataClass) | the value for RiskDataClass. | `string` | `null` | no |
| <a name="input_SLALevel"></a> [SLALevel](#input\_SLALevel) | name of an aws secret manager | `string` | `null` | no |
| <a name="input_UALUserGroup"></a> [UALUserGroup](#input\_UALUserGroup) | the value for UALUserGroup. | `string` | `null` | no |
| <a name="input_app_name"></a> [app\_name](#input\_app\_name) | Defines appname | `string` | `""` | no |
| <a name="input_apply_immediately"></a> [apply\_immediately](#input\_apply\_immediately) | Specifies whether any cluster modifications are applied immediately, or during the next maintenance window | `bool` | `true` | no |
| <a name="input_assume_role"></a> [assume\_role](#input\_assume\_role) | Role ARN to assume | `string` | n/a | yes |
| <a name="input_audit_log"></a> [audit\_log](#input\_audit\_log) | Specifies whether audit logs are enabled or not | `bool` | `true` | no |
| <a name="input_auto_minor_version_upgrade"></a> [auto\_minor\_version\_upgrade](#input\_auto\_minor\_version\_upgrade) | Enables automatic upgrades to new minor versions for brokers, as Apache releases the versions | `bool` | `false` | no |
| <a name="input_aws_region_primary"></a> [aws\_region\_primary](#input\_aws\_region\_primary) | Defines the AWS Region | `string` | n/a | yes |
| <a name="input_aws_region_replica"></a> [aws\_region\_replica](#input\_aws\_region\_replica) | Defines the AWS Region | `string` | n/a | yes |
| <a name="input_cloudwatch_logs_enabled"></a> [cloudwatch\_logs\_enabled](#input\_cloudwatch\_logs\_enabled) | Specifies whether audit logs are enabled or not | `bool` | `false` | no |
| <a name="input_config_file_repo"></a> [config\_file\_repo](#input\_config\_file\_repo) | Repository to fetch config file from | `string` | n/a | yes |
| <a name="input_config_file_repo_branch"></a> [config\_file\_repo\_branch](#input\_config\_file\_repo\_branch) | Repository to fetch config file from | `string` | n/a | yes |
| <a name="input_console_accesses"></a> [console\_accesses](#input\_console\_accesses) | List of console access booleans | `list(bool)` | <pre>[<br>  false<br>]</pre> | no |
| <a name="input_deployment_mode"></a> [deployment\_mode](#input\_deployment\_mode) | The deployment mode of the broker | `string` | `"ACTIVE_STANDBY_MULTI_AZ"` | no |
| <a name="input_egress_rule_details"></a> [egress\_rule\_details](#input\_egress\_rule\_details) | Details of security group egress rules | `list` | <pre>[<br>  {<br>    "cidr_blocks": [<br>      "0.0.0.0/0"<br>    ],<br>    "from_port": 0,<br>    "protocol": "tcp",<br>    "to_port": 65535<br>  },<br>  {<br>    "cidr_blocks": [<br>      "10.233.0.0/16"<br>    ],<br>    "from_port": 61617,<br>    "protocol": "tcp",<br>    "to_port": 61617<br>  },<br>  {<br>    "cidr_blocks": [<br>      "10.233.0.0/16"<br>    ],<br>    "from_port": 8162,<br>    "protocol": "tcp",<br>    "to_port": 8162<br>  }<br>]</pre> | no |
| <a name="input_enable_primary_broker"></a> [enable\_primary\_broker](#input\_enable\_primary\_broker) | To Create a Primary Broker | `bool` | n/a | yes |
| <a name="input_engine_type"></a> [engine\_type](#input\_engine\_type) | Type of broker engine, ActiveMQ or RabbitMQ | `string` | `"ActiveMQ"` | no |
| <a name="input_engine_version"></a> [engine\_version](#input\_engine\_version) | The version of the broker engine | `string` | `"5.17.6"` | no |
| <a name="input_environment"></a> [environment](#input\_environment) | environment tag | `string` | n/a | yes |
| <a name="input_existing_secret_manager_name"></a> [existing\_secret\_manager\_name](#input\_existing\_secret\_manager\_name) | The name of the existing secret in AWS Secrets Manager, if using an existing one | `string` | `""` | no |
| <a name="input_file_name"></a> [file\_name](#input\_file\_name) | Configuration file name | `string` | `null` | no |
| <a name="input_general_log"></a> [general\_log](#input\_general\_log) | Specifies whether general logs are enabled or not | `bool` | `true` | no |
| <a name="input_gh_token"></a> [gh\_token](#input\_gh\_token) | Github token | `string` | n/a | yes |
| <a name="input_host_instance_type"></a> [host\_instance\_type](#input\_host\_instance\_type) | The broker's instance type. e.g. mq.t2.micro or mq.m4.large | `string` | n/a | yes |
| <a name="input_publicly_accessible"></a> [publicly\_accessible](#input\_publicly\_accessible) | Whether to enable connections from applications outside of the VPC that hosts the broker's subnets. | `bool` | `false` | no |
| <a name="input_storage_type"></a> [storage\_type](#input\_storage\_type) | Specifies the storage\_type for the broker | `string` | `"efs"` | no |
| <a name="input_use_existing_secret_manager"></a> [use\_existing\_secret\_manager](#input\_use\_existing\_secret\_manager) | A flag to determine whether to use an existing secret or create a new one | `bool` | `false` | no |
| <a name="input_user_details"></a> [user\_details](#input\_user\_details) | User details | `string` | `""` | no |
| <a name="input_user_groups"></a> [user\_groups](#input\_user\_groups) | List of user group lists | `list(list(string))` | <pre>[<br>  [<br>    ""<br>  ]<br>]</pre> | no |
| <a name="input_usernames"></a> [usernames](#input\_usernames) | List of usernames | `list(string)` | <pre>[<br>  ""<br>]</pre> | no |

## Outputs

| Name | Description |
|------|-------------|
| <a name="output_broker_arn"></a> [broker\_arn](#output\_broker\_arn) | AmazonMQ broker ARN |
| <a name="output_broker_id"></a> [broker\_id](#output\_broker\_id) | AmazonMQ broker ID |
| <a name="output_debug_all_existing_user_details"></a> [debug\_all\_existing\_user\_details](#output\_debug\_all\_existing\_user\_details) | n/a |
| <a name="output_debug_all_user_details"></a> [debug\_all\_user\_details](#output\_debug\_all\_user\_details) | n/a |
| <a name="output_selected_broker_subnets"></a> [selected\_broker\_subnets](#output\_selected\_broker\_subnets) | n/a |



### Replica Broker

This document provides a high-level overview of the `replic broker` template, designed for creating and managing AWS Replica broker across various environments efficiently. The template covers both provisioning and destruction phases to handle the lifecycle of AMQ broker.


## Template Configuration
- **Organization Identifier**: Customer_Technology
- **Project Identifier**: <insert_appci>

## Template Variables
  - **env_name**: This is the environment to which the cluster is deployed.
  - **appci**: A three-character, lowercase string derived from the project name.
  - **region**: AWS region for deployment, with a default set to us-east-1.
  - **accountId**: This variabe represent the AWS account ID. 
  - **tier**: The tier of the Parameter Store (Standard, Advanced, Intelligent-Tiering).
  - **repo_name**: The name for the directory that holds the project repository.
  - **config_file_repo_branch**: The name for the repo branch that holds the project code.
  - **deployment_mode**: To be deployed in ACTIVE_STANDY_MULTI_AZ or SINGLE_AZ.
  - **broker_instance_type**: The instancy type to be given for the Broker
  - **delegate**: The env specific connection for the cloud providers, artifact servers.
  - **use_existing_secret_manage**: The secret manager to be used in the project.
  - **broker_number**: The number of brokers to be deployed.
  - **action**: The actions allowed to be taken on the broker.
  - **enable_primary_broker**: The true or false value to enable the primary broker.
  - **enable_replica_broker**: The true or false value to enable the  replica broker.
  - **data_replication_mode**: The mode to be allowed for the daya replication of broker .
  - **primary_region**: The region in which the primary broker to be setup.
  - **replica_region**: The region in which the replica broker to be setup.

  
## Stages

Deploys the replica broker resource to the specified region.

#### Steps:

- **iac-versioning**: Clones the specified repo and checks out the latest tag.
- **Primary-Broker-Apply**:
  - **TerraformPlan**: Generates a plan for deploying the brokers.
  - **HarnessApproval**: Conditional approval step for production deployments.
  - **TerraformApply**: Applies the Terraform plan to create or update resources.

### Replica Broker-Destroy

Destroys the replic  broker resource to the specified region.

#### Steps:

- **Replica Broker-Destroy**:
  - **TerraformPlan**: Prepares a plan to destroy the brokers.
  - **HarnessApproval**: Approval step before proceeding with the destruction.
  - **TerraformDestroy**: Executes the plan to remove the amq broker.

## Rollback Strategies

Includes steps to revert changes in case of deployment failures to ensure system stability.

## Failure Strategies

Defines actions to take on deployment failures, such as stage rollback.

## Usage

1. **Configuration**: Adapt the template variables according to your project requirements.
2. **Deployment**: Execute the deploy stage to provision the amq broker resources.
3. **Destruction**: Use the destroy stage for resource cleanup when necessary.

Ensure that AWS credentials and permissions are configured properly to support Terraform operations. Adjust the approval steps according to your organizational requirements, especially for changes in production environments.
 
## Notification Rules
Sets up alerts for Pipeline execution failures, integrating with Microsoft Teams for immediate notification of critical events.

## Providers

| Name | Version |
|------|---------|
| <a name="provider_aws"></a> [aws](#provider\_aws) | n/a |
| <a name="provider_github"></a> [github](#provider\_github) | n/a |
| <a name="provider_random"></a> [random](#provider\_random) | n/a |

## Modules

No modules.

## Resources

| Name | Type |
|------|------|
| [aws_cloudwatch_log_resource_policy.mq_cloudwatch_policy](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/cloudwatch_log_resource_policy) | resource |
| [aws_mq_broker.mq](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/mq_broker) | resource |
| [aws_mq_configuration.mq](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/mq_configuration) | resource |
| [aws_security_group.mq](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/security_group) | resource |
| [random_password.password](https://registry.terraform.io/providers/hashicorp/random/latest/docs/resources/password) | resource |
| [aws_caller_identity.current](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/data-sources/caller_identity) | data source |
| [aws_secretsmanager_secret.existing_mq_credentials](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/data-sources/secretsmanager_secret) | data source |
| [aws_secretsmanager_secret.mq_credentials](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/data-sources/secretsmanager_secret) | data source |
| [aws_secretsmanager_secret_version.existing_mq_users_credentials](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/data-sources/secretsmanager_secret_version) | data source |
| [aws_secretsmanager_secret_version.mq_users_credentials](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/data-sources/secretsmanager_secret_version) | data source |
| [aws_security_group.BaselineSecurityGroupName_replica](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/data-sources/security_group) | data source |
| [aws_subnet.subnets_info_replica](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/data-sources/subnet) | data source |
| [aws_subnets.subnets_replica](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/data-sources/subnets) | data source |
| [aws_vpc.vpc_replica](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/data-sources/vpc) | data source |
| [github_repository_file.ConfigfileContent](https://registry.terraform.io/providers/hashicorp/github/latest/docs/data-sources/repository_file) | data source |
| [github_repository_file.userdetails](https://registry.terraform.io/providers/hashicorp/github/latest/docs/data-sources/repository_file) | data source |

## Inputs

| Name | Description | Type | Default | Required |
|------|-------------|------|---------|:--------:|
| <a name="input_ApplicationCI"></a> [ApplicationCI](#input\_ApplicationCI) | Application CI tag | `string` | n/a | yes |
| <a name="input_ApplicationContactDL"></a> [ApplicationContactDL](#input\_ApplicationContactDL) | the value for ApplicationContactDL. | `string` | `null` | no |
| <a name="input_RegulatoryControls"></a> [RegulatoryControls](#input\_RegulatoryControls) | the value for RegulatoryControls. | `string` | `null` | no |
| <a name="input_RiskDataClass"></a> [RiskDataClass](#input\_RiskDataClass) | the value for RiskDataClass. | `string` | `null` | no |
| <a name="input_SLALevel"></a> [SLALevel](#input\_SLALevel) | name of an aws secret manager | `string` | `null` | no |
| <a name="input_UALUserGroup"></a> [UALUserGroup](#input\_UALUserGroup) | the value for UALUserGroup. | `string` | `null` | no |
| <a name="input_app_name"></a> [app\_name](#input\_app\_name) | Defines appname | `string` | `""` | no |
| <a name="input_apply_immediately"></a> [apply\_immediately](#input\_apply\_immediately) | Specifies whether any cluster modifications are applied immediately, or during the next maintenance window | `bool` | `true` | no |
| <a name="input_assume_role"></a> [assume\_role](#input\_assume\_role) | Role ARN to assume | `string` | n/a | yes |
| <a name="input_audit_log"></a> [audit\_log](#input\_audit\_log) | Specifies whether audit logs are enabled or not | `bool` | `true` | no |
| <a name="input_auto_minor_version_upgrade"></a> [auto\_minor\_version\_upgrade](#input\_auto\_minor\_version\_upgrade) | Enables automatic upgrades to new minor versions for brokers, as Apache releases the versions | `bool` | `false` | no |
| <a name="input_aws_region_replica"></a> [aws\_region\_replica](#input\_aws\_region\_replica) | Defines the AWS Region | `string` | n/a | yes |
| <a name="input_cloudwatch_logs_enabled"></a> [cloudwatch\_logs\_enabled](#input\_cloudwatch\_logs\_enabled) | Specifies whether audit logs are enabled or not | `bool` | `false` | no |
| <a name="input_config_file_repo"></a> [config\_file\_repo](#input\_config\_file\_repo) | Repository to fetch config file from | `string` | n/a | yes |
| <a name="input_config_file_repo_branch"></a> [config\_file\_repo\_branch](#input\_config\_file\_repo\_branch) | Repository to fetch config file from | `string` | n/a | yes |
| <a name="input_console_accesses"></a> [console\_accesses](#input\_console\_accesses) | List of console access booleans | `list(bool)` | <pre>[<br>  false<br>]</pre> | no |
| <a name="input_deployment_mode"></a> [deployment\_mode](#input\_deployment\_mode) | The deployment mode of the broker | `string` | `"ACTIVE_STANDBY_MULTI_AZ"` | no |
| <a name="input_egress_rule_details"></a> [egress\_rule\_details](#input\_egress\_rule\_details) | Details of security group egress rules | `list` | <pre>[<br>  {<br>    "cidr_blocks": [<br>      "0.0.0.0/0"<br>    ],<br>    "from_port": 0,<br>    "protocol": "tcp",<br>    "to_port": 65535<br>  },<br>  {<br>    "cidr_blocks": [<br>      "10.233.0.0/16"<br>    ],<br>    "from_port": 61617,<br>    "protocol": "tcp",<br>    "to_port": 61617<br>  },<br>  {<br>    "cidr_blocks": [<br>      "10.233.0.0/16"<br>    ],<br>    "from_port": 8162,<br>    "protocol": "tcp",<br>    "to_port": 8162<br>  }<br>]</pre> | no |
| <a name="input_enable_replica_broker"></a> [enable\_replica\_broker](#input\_enable\_replica\_broker) | To Create a replica Broker | `bool` | n/a | yes |
| <a name="input_engine_type"></a> [engine\_type](#input\_engine\_type) | Type of broker engine, ActiveMQ or RabbitMQ | `string` | `"ActiveMQ"` | no |
| <a name="input_engine_version"></a> [engine\_version](#input\_engine\_version) | The version of the broker engine | `string` | `"5.17.6"` | no |
| <a name="input_environment"></a> [environment](#input\_environment) | environment tag | `string` | n/a | yes |
| <a name="input_existing_secret_manager_name"></a> [existing\_secret\_manager\_name](#input\_existing\_secret\_manager\_name) | The name of the existing secret in AWS Secrets Manager, if using an existing one | `string` | `""` | no |
| <a name="input_file_name"></a> [file\_name](#input\_file\_name) | Configuration file name | `string` | `null` | no |
| <a name="input_general_log"></a> [general\_log](#input\_general\_log) | Specifies whether general logs are enabled or not | `bool` | `true` | no |
| <a name="input_gh_token"></a> [gh\_token](#input\_gh\_token) | Github token | `string` | n/a | yes |
| <a name="input_host_instance_type"></a> [host\_instance\_type](#input\_host\_instance\_type) | The broker's instance type. e.g. mq.t2.micro or mq.m4.large | `string` | n/a | yes |
| <a name="input_primary_broker_arn"></a> [primary\_broker\_arn](#input\_primary\_broker\_arn) | Primary MQ Broker | `string` | n/a | yes |
| <a name="input_publicly_accessible"></a> [publicly\_accessible](#input\_publicly\_accessible) | Whether to enable connections from applications outside of the VPC that hosts the broker's subnets. | `bool` | `false` | no |
| <a name="input_storage_type"></a> [storage\_type](#input\_storage\_type) | Specifies the storage\_type for the broker | `string` | `"efs"` | no |
| <a name="input_use_existing_secret_manager"></a> [use\_existing\_secret\_manager](#input\_use\_existing\_secret\_manager) | A flag to determine whether to use an existing secret or create a new one | `bool` | `false` | no |
| <a name="input_user_details"></a> [user\_details](#input\_user\_details) | User details | `string` | `""` | no |
| <a name="input_user_groups"></a> [user\_groups](#input\_user\_groups) | List of user group lists | `list(list(string))` | <pre>[<br>  [<br>    ""<br>  ]<br>]</pre> | no |
| <a name="input_usernames"></a> [usernames](#input\_usernames) | List of usernames | `list(string)` | <pre>[<br>  ""<br>]</pre> | no |

## Outputs

| Name | Description |
|------|-------------|
| <a name="output_debug_all_existing_user_details"></a> [debug\_all\_existing\_user\_details](#output\_debug\_all\_existing\_user\_details) | n/a |
| <a name="output_debug_all_user_details"></a> [debug\_all\_user\_details](#output\_debug\_all\_user\_details) | n/a |
| <a name="output_selected_broker_subnets"></a> [selected\_broker\_subnets](#output\_selected\_broker\_subnets) | n/a |
<!-- END_TF_DOCS -->


