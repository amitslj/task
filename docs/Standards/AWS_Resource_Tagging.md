# Untagged Assets User Guide

### Table of Contents:
* Introduction
* Untagged Assets - Security Findins Report
    * Report Source
    * Resources In Scope of the Security Report
        * Identifying the Untagged Assets from the Report
    * Resources Not In Scope of the security report
* Remediation Methods
    * Automated (Recommended in the longrun)
    * Manual (May not solve the problem in perpetuity)
* Enforcement
* AWS Resources Tagging Outliers
    * EKS Managed Node Groups
    * EKS Cluster Plugins

## Introduction:
United's cloud environments have a required tagging strategy that is expected for all AWS resources to follow for identification of ownership for security, cost and monitoring action items.

Details about the cloud tagging requirements can be found here:
https://coe.ual.com/Cloud/_layouts/15/start.aspx#/Cloud%20Wiki/AWS%20Cloud%20Tagging%20Policy.aspx

Reports of resources missing tags are generated on a regular basis. Without these tags, critical tooling to keep our cloud environment secure, reliable and efficient cannot deliver accurate findings.

Note: It is the responsibility of application owners and their partner teams to track and address these findings in a timely manner.


# Untagged Assets - Security Findings Report:
Untagged resources pose a risk to our cloud security posture - security tools such as Wiz are unable to effectively deliver relevant security findings for your AppCI's resources which are not tagged.

Gaps in tagging for these resources hinder developer's ability to identify relevant security findings for their applications in Wiz, and inhibit security's ability to effectively drive action since they cannot identify the owner.


**Note: Cloud resources without appropriate tagging may be subject to deletion in order to secure our cloud environments.**

## Report Source
Security Untagged Assets findings utilize Wiz as a source of truth. Wiz reports are run on scheduled basis to aggregate findings, and new data can be found in this common folder:
* [EVM Operations Missing Tags Reports](https://ual.sharepoint.com/:f:/s/EVMOperations/Ev6GlQm_BFNCuBx6VU5b15UBL9ojDTl4kjzx49P37xvu3w?e=5y1tY6)

There is also a PowerBI report that gets automatically updated daily. It can be found here:
http://vndcdfgpapjsq02.global.ual.com/Reports_PBI/powerbi/Team%20Reports/CDR/Project%20Clean-Up/Cloud%20Untagged%20Assets%20Report

By right clicking on a bar in one of the charts, selecting "Show data point as table", and then in the next view selecting the three dots in the upper right and choosing "Export Data" one can download a copy of the raw information behind the visual. Multiple filters can be selected by CTRL (or CMD for Mac) clicking.
## Resources In Scope of the Security Report
Tag keys:
* ApplicationCI - Each of the AWS resource should have the ApplicationCI as one of the Tags, which indicates that the AWS service is in posession of your application. 

AWS Resources in scope:
* **ALL** AWS resources are expected to be in scope.
* This report includes resources such as security groups and Autoscaling groups (Which were not included in the CFOE report, since CFOE focused only on assets that generated cost).
* If there are problems with tagging a particular resources, then an exception must be requested.

Upcoming AWS Resources in Scope:
* IAM Roles


### Identifying the Untagged Assets from the report
 
**TODO** - add details to the steps for clarity on which columns are more relevant.

How to find untagged assets attributed to your application:
1. Go to the [EVM Operations Missing Tags Reports](https://ual.sharepoint.com/:f:/s/EVMOperations/Ev6GlQm_BFNCuBx6VU5b15UBL9ojDTl4kjzx49P37xvu3w?e=5y1tY6) site. A sample EVM Report is added to this folder for additional references.
2. Find the folder for the latest date of the security finding.
3. Download the latest excel report from the folder for subdivided (Ex: 2023-03-28_RESOURCES_MISSING_TAGS_SUBDIVIDED). This excel report has four tabs and the additional details on each column/tab is as given below in the explanation.
4. Filter down each respective tab as outlined below.


**Important Columns and Information on Tabs in the Excel Report**:
**Columns**
* **AppCI (H)** - This column has populated values based on automation that does a best guess based on the resources ARN/Name. This is not always possible, please refer the Tabs 2 and 4 for the resources with no guess.
* **CMDB Ownership (I-O)** - populated when guesses from (H) are present.
* Account Name (V) - Where these resources are found. Best for narrowing scope to just your accounts when AppCI is not found, or gauranteeing full coverage.
* **AWS Metadata (C,F,E,P)** - Details to locate the resource.
* **Vulnerabilities (Q,R)** - Critical and High level findings from the WIZ for this untagged resource finding. **Any resources with more than 0 findings should be considered highest priority and should be worked by filtering them first.**

**Tab 3** - Has No Key, Approximated AppCI

* This tab displays resources which have no ApplicationCI tag, but a best guess of the ApplicationCI for the resources has been derived based on the resource ARN or name. 
* This process may be innacurate, so any incorrect findings should be raised to EVM Operations Missing Tags, and filtering with column V should still be considered.
* Check columns H - N to filter down to the best guess for AppCI, or application owner.
* Columns Q/R should be used for priotization.

**Tab 4** - Has No Key, No Approximation

* This tab displays resources which have no ApplicationCI tag, and no best guess was able to be automatically determined. 
* Columns H-N no longer provide CMDB data since the owner is currently unknown.
* Account Name (Column V) should serve as the best way to filter down to data which many be in scope for your applications.
* Columns Q/R should be used for priotization.

**Tab 1** - Mispelled Key, Valid Value

* This tab dispays resources which have no ApplicationCI mispelled, but a valid value in the CMDB for the app.
* Check columns H - N to filter down to the best guess for AppCI, or application owner.
* Corrections should be made to the Key value to get into compliance.

**Tab 2** - Has Key, Invalid Value
* This tab dispays resources which have ApplicationCI, but an invalid Application Key value when looked up in the CMDB.
* Columns H-N no longer provide CMDB data since the owner is currently unknown.
* If a resource is in your account from this tab, check the resource name to understand if it may be relevant.

## Resources Not in scope of the security report:
AWS Resources:
* KMS
* MSK Connector
* Kinesis consumer
* DynamoDBconsumer
* AWS Xray
* Airflow scheduler
* Airflow task
* MWAA Scheduler
* MWAA Task
* User
* Region
* Role
* TGW - Transit Gateway


Tags:
* Environment
* SystemRole
* Location

# Remediation Methods:
Since applications utilize different methods of ownership and process for provisioning resources, remediation steps for these resources should be considered on an app to app basis for best results.


High level options for teams to solve most findings can be manual. 

**Automated (Recommended in the longrun)**:
1. Update your automation for CI/CD and IAC to assign these tags - this will ensure all new resources which are dynamically provisioned, or recreated, will always have the correct tags.
2. Identify any resources that are provisioning resources outside of IAC, and correct them - i.e. ALB Ingress controller, dynamic volumes, service resources, etc.


**Manual (May not solve the problem in perpetuity)**:
1. (Dev) - Login to the console, or CLI, with your L3 role and delete the resources/stacks.
2. (QA, Stage)- Submit a [Cloud Environment Access Policy Request](https://united.service-now.com/hrportal?id=sc_cat_item&sys_id=bb1973141bd41150996eeb1cad4bcb5b) HelpHub form to have your L4 role get temporary permissions to tag resources the same as step 1. Select "Tag AWS Resources Policy" as the Policy to Attach.
3. (Prod) - **An approve change window is always required prior to any production work. No changes should be made without a valid RFC.** Manual tagging in production should be used as a last resort.


The best, most reliable, solution to untagged resources is to address them in an automated way. Manual tagging does not fix the root of the problem for IAC misconfigurations.

# Enforcement
Tagging enforcement has been rolled out initially through stack tagging requirements - further enforcement mechanism via AWS controls, or through CI/CD tooling, will continue to be rolled out and tightened to ensure compliance.


# AWS Resources Tagging Outliers
## EKS Managed Node Groups
In Cloudformation, [managed node groups are taggable through cloudformation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-eks-nodegroup.html#cfn-eks-nodegroup-tags), and the EC2 instances/volumes created from the launch template are taggable.


The AWS::EKS::NodeGroup resource does not appear to support automated tagging of the respective Autoscaling Group which is generated by the managed node group:
>"The metadata applied to the node group to assist with categorization and organization. Each tag consists of a key and an optional value. You define both. Node group tags do not propagate to any other resources associated with the node group, such as the Amazon EC2 instances or subnets."

## EKS Cluster Plugins
ALB Ingress controller will create an ALB for the EKS cluster. Unless the out of the box deployment from AWS is modified to have the required tags it will result in an untagged Application Load Balancer being provisioned.

**TODO** - expand this section with other known plugins which provision resources.
