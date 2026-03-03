# AWS RDS Infrastructure Setup for DevOps Platform

This documentation provides guidance on creating an AWS RDS infrastructure using Terraform from an Harness Template. The infrastructure includes creation of DB Cluster[Regional/Global], associated DB Instances, DB Subnet Group, DB Parameter Group, Secrets Manager, KMS Key, Cloud Watch Log Group and associated Policy, Security Group, IAM Roles and associated policies for communicating both with Cloudwatch and RDS services.

## Prerequisites

- Ensure that the Statefile and DynamoDB table to store the Terraform state are already created for the respective AppCI. You can find the template [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtS3tfbackendtf/template-studio/Stage/?versionLabel=v1.0.2). For a sample, refer to [CVZ_MA_S3_Backend | CVZ | Harness](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/Customer_Technology/projects/cvz/pipelines/CVZ_MA_S3_Backend/pipeline-studio?storeType=INLINE).

- Make sure you have an AWS Account-specific connector (via a specific HarnessCDDelegateRole) created for the respective AppCI under the Project level 'Connectors' section. You can refer to the sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/Customer_Technology/projects/cvz/settings/connectors?page=0&searchTerm=CustomerTechnology-CVZ).

<br>

![Connectors](media/connector-cvz.PNG)

<br>


- Make sure you have created the environments under the 'Environments' section of the project. These should be selected while adding Overrides variables. The standard environment naming conventions are: dev, qa, stg, prd. You can refer to the sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/Customer_Technology/projects/cvz/settings/environments).

<br>

![Environments](media/environments-cvz.PNG)

<br>

- Ensure that the environment-specific parameters are updated under the Overrides Section Global Environment Tab. Variables like delegate, account_id, VPC_useast1/VPC_useast2[VPC ID], DB_DataTier_useast1/DB_DataTier_useast2[DataTier Subnets] should be configured. For more information, refer to [Overrides | CVZ | Harness](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/Customer_Technology/projects/cvz/settings/serviceOverrides).

<br>

![Overrides](media/rds-env-overrides.PNG)

<br>

**Note:** Only update them under Project-specific variables and not under Org or Account-specific ones (Parameters that are required for template  across the environments are stored under overrides).

<br>

![Project Specific Overrides](media/projspecoverrides-amq.png)

<br>

- Ensure that the template-specific parameters are updated under Services. Variables like: DBClusterFamily, Engine, EngineVersion, DBInstFamily, InstClass, PrimaryInstCount, SecondaryInstCount etc., should be configured. For more information, refer to [Services | RDS DB Creation | Harness](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/Customer_Technology/projects/cvz/settings/services?searchTerm=RDS%20DB%20Creation&page=0).

<br>

![Project Variables](media/rds-service-variables.PNG)

<br>

## Process To Deploy RDS Infra using Harness Pipeline

In order to create a RDS Cluster and related infrastructure, we have two templates created in Harness.

* **Template 1**: [Harness | Templates | stgt-cd-rds](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates?page=0&searchTerm=stgt-cd-rds).
  This Template is used for creating a RDS Cluster and associated DB instances in a Specific Region[us-east-1/us-east2].

* **Template 2**: [Harness | Templates | stgt-cd-rds-global](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates?page=0&searchTerm=stgt-cd-rds-global).
  This Template is used for creating a Global RDS Cluster and associated DB instances in both the Regions[us-east-1 & us-east2].

**Note: For Postgres engine, encryption in transit is enforced in accordance with Wiz remediation recommendations.**<br>

**To trigger an AWS RDS service deployment template using [stgt-cd-rds](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates?page=0&searchTerm=stgt-cd-rds)[Creates Regional Specific Cluster]**

Create a new Pipeline with multiple stages from the Harness UI from the templates. Each of the Stages is referencing the Account level Stable Stage template with environment-specific values updated.

![Service Type1](media/rds-pipeline.PNG)

Below, are a list of variables that are added as part of the Service you create for RDS:

![Variables1](media/rds-env-variables2.PNG)

1. **deletion_window_in_days**: KMS Key Deletion window must be between 7 and 30 days.
2. **master_username**: RDS DB Admin Master Username.
3. **master_password**: RDS DB Admin Master Password.
4. **DBClusterFamily**: DB Cluster Family Name.
5. **DBInstFamily**: DB Instance Family Name.
6. **Engine**: DB Engine Name and the Supported Engines for this template as of now are **"aurora-mysql and aurora-postgresql"**
7. **EngineVersion**: DB Engine Version.
8. **DDPort**: DB Port Number That Accepts Connection.
9. **RetentionPeriod**: Days to Retain DB Backup.
10. **BackupWindow**: Daily Time Range for Automated Backups.
11. **MaintenanceWindow**: Weekly Maintenance Window For DB.
12. **PrimaryInstCount**: Primary/Master Instance Count.
13. **SecondaryInstCount**: Secondary/Replica Instance Count.
14. **InstClass**: Primary/Master Instance Class Type.
15. **enabled_cloudwatch_logs_exports**: List of log types to enable for exporting to CloudWatch logs.Valid values (depending on engine). MySQL and MariaDB: audit, error, general, slowquery. PostgreSQL: postgresql, upgrade. MSSQL: agent , error. Oracle: alert, audit, listener, trace.
16. **loggroup_retention**: The number of days to retain the cloud watch log group.
17. **monitoring_interval**: Interval, in seconds, between points when Enhanced Monitoring metrics are collected for the DB instance. To disable collecting Enhanced Monitoring metrics, specify 0. The default is 0. Valid Values: 0, 1, 5, 10, 15, 30, 60.
18. **additional_sg**: Additional Security Group Id, that can be attached to DB.
19. **ApplicationContactDL**: Distribution List of Application Team.

**Note:**  We can create a Single Serive or we can create service for Each environment such as rds_service_(dev/qa/stg/prd) which allows you to update the variables per environment.

Below, are a list of Run Time Input variables that are part of the template:

![Variables2](media/rds-env-variables1.PNG)

1. **region:** AWS Regions (us-east-1, us-east-2).
2. **vpc_id**:  VPC ID for a Region in AWS Account.
3. **subnet_ids**: Subnet ID's for DataTier in AWS Account.
4. **db_name_identifier**: Unique Identifier Name for Database.
5. **rds_infra_type**: RDS Cluster Deployment Type [Select RDS Regional Cluster]
6. **action**: Action to Apply TF Infrastructure [Select RDS Infra-Apply]

Once the appropriate template runtime inputs have been selected as shown above, run the pipeline to deploy the RDS Regional Cluster and associated infrastructure.

**To trigger an AWS RDS service deployment template using [stgt-cd-rds-global](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates?page=0&searchTerm=stgt-cd-rds-global)[Creates a Global Cluster]**

Create a new Pipeline with multiple stages from the Harness UI from the templates. Each of the Stages is referencing the Account level Stable Stage template with environment-specific values updated.

![Service Type1](media/rds-pipeline.PNG)

Below, are a list of variables that are added as part of the Service you create for RDS:

![Variables1](media/rds-env-variables3.PNG)

1. **deletion_window_in_days**: KMS Key Deletion window must be between 7 and 30 days.
2. **master_username**: RDS DB Admin Master Username.
3. **master_password**: RDS DB Admin Master Password.
4. **DBClusterFamily**: DB Cluster Family Name.
5. **DBInstFamily**: DB Instance Family Name.
6. **Engine**: DB Engine Name and the Supported Engines for this template as of now are **"aurora-mysql and aurora-postgresql"**
7. **EngineVersion**: DB Engine Version.
8. **DDPort**: DB Port Number That Accepts Connection.
9. **RetentionPeriod**: Days to Retain DB Backup.
10. **BackupWindow**: Daily Time Range for Automated Backups.
11. **MaintenanceWindow**: Weekly Maintenance Window For DB.
12. **PrimaryInstCount**: Primary/Master Instance Count.
13. **SecondaryInstCount**: Secondary/Replica Instance Count.
14. **InstClass**: Primary/Master Instance Class Type.
15. **enabled_cloudwatch_logs_exports**: List of log types to enable for exporting to CloudWatch logs.Valid values (depending on engine). MySQL and MariaDB: audit, error, general, slowquery. PostgreSQL: postgresql, upgrade. MSSQL: agent , error. Oracle: alert, audit, listener, trace.
16. **loggroup_retention**: The number of days to retain the cloud watch log group.
17. **monitoring_interval**: Interval, in seconds, between points when Enhanced Monitoring metrics are collected for the DB instance. To disable collecting Enhanced Monitoring metrics, specify 0. The default is 0. Valid Values: 0, 1, 5, 10, 15, 30, 60.
18. **primary_additional_sg**: Additional Security Group Id, that can be attached to Primary DB.
19. **secondary_additional_sg**: Additional Security Group Id, that can be attached to Secondary DB.
20. **ApplicationContactDL**: Distribution List of Application Team.

**Note:**  We can create a Single Serive or we can create service for Each environment such as rds_service_(dev/qa/stg/prd) which allows you to update the variables per environment.

Below, are a list of Run Time Input variables that are part of the template:

![Variables2](media/rds-env-variables4.PNG)

1. **Primary_Region**: Primary Region for RDS Global Cluster (us-east-1, us-east-2).
2. **Secondary_Region**: Secondary Region for RDS Global Cluster (us-east-1, us-east-2).
3. **Primary_vpc_id**: Primary Region VPC ID for RDS Global Cluster.
4. **Secondary_vpc_id**: Secondary Region VPC ID for RDS Global Cluster.
5. **Primary_subnet_ids**: Primary Region DataTier Subnet ID's for RDS Global Cluster.
6. **Secondary_subnet_ids**: Secondary Region DataTier Subnet ID's for RDS Global Cluster.
7. **db_name_identifier**: Unique Identifier Name for Database.
8. **rds_infra_type**: RDS Cluster Deployment Type [Select RDS Global Cluster]
9. **action**: Action to Apply TF Infrastructure [Select RDS Infra-Apply]

Once the appropriate template runtime inputs have been selected as shown above, run the pipeline to deploy the RDS Global Cluster and associated infrastructure.
 
## Steps to Destroy the Infra

In order, to destroy RDS Infra and associated infrastructure [Both Regional or Global template], all we have to do is as below:
1. Select **Action** as "**RDS Infra-Destroy**" in Input Set Variables and it will take care of destroying the Infrastructure for you.

![Destroy](media/rds-destroy.PNG)

2. We, do have **Approval** step in place for **Production** Environment, and Approval will be sent out to Respective Admin User Groups of a Project in Harness.