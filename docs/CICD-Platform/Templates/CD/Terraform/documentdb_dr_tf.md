# Document DB DR 
This pipeline allows manual execution of failover and switchover for AWS DocumentDB global clusters across regions. Failover is used during regional unavailability and may result in data loss due to replication lag, while switchover is a planned region switch with no data loss when both regions are healthy. Optional Route 53 support enables DNS-based endpoint resolution using the `use_route53_for_db_endpoint` flag, and all required infrastructure details are dynamically resolved to simplify configuration. [Template](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/ptdocument_db_dr_failover_and_fallback/template-studio/Pipeline/?versionLabel=v1.0.0)

## Prerequisites

- Ensure that the S3 backend bucket is created to store the Terraform statefile for the respective AppCI. You can do that by using the S3_check step in the template [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/TerraformManagedEKS/template-studio/Pipeline?versionLabel=v1.3.0).

- Make sure you have an AWS account-specific connector (via a specific HarnessCDDelegateRole) created for the respective AppCI under the project level Connectors section. You can refer to the sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/Customer_Technology/projects/cvz/settings/connectors?searchTerm=aws-CustomerTechnology-CVZ&page=0).

<br>

![Connectors](media/connector-cvz.PNG)

<br>

- Ensure that the Infrastructure Definition is available under the Environments section, with "infra-eks" in all environments. You can check a sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/cd/orgs/Customer_Technology/projects/cvz/environments/qa/details?sectionId=INFRASTRUCTURE&page=0).

<br>

![Infrastructure Definition](media/infraeks.PNG)

<br>

- Make sure you have created the environments under the Environments section of the project. These should be selected while adding overrides variables. The standard environment naming conventions are: dev, qa, stg, prd. You can refer to the sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/environments).

<br>

![Environments](media/environments.PNG)

<br>


## Creating a New DR Pipeline

1. Navigate to the Projects in specific organization in Next Gen Harness.   
2. Select **Projects** and choose your respective project from the list. 
   ![Selecting Project](media/choosingproject.PNG)

3. On the left panel, choose **Pipelines** and click on **Create a Pipeline**.
   ![Creating a Pipeline](media/creatingthenewpipeline.PNG)

4. In the Name field, provide the pipeline name and click on **start with template**.
   ![Name the pipeline](media/newpipeline.PNG) 

5. Search for the template "pt-document_db_dr_failover_and_fallback".

6. Select **Always use the stable version** from the Version Label dropdown and click on **Use Template**.
   - **Note:** It is preferable to always use the stable version.
   ![Selecting the template](media/docdbdrstable.PNG)

7. Click on **Use Template** at the bottom right corner to select and close the window.

8. Once the template is selected, the pipeline will be created successfully.

**Note:** To avoid confusion and reduce errors, it's recommended to store the input variables as sets in the pipeline. Grouping related variables (e.g., primary and secondary cluster details) together will make it easier to manage and understand the configuration, especially when switching between different actions like failover and switchover clusters.


<br>

## Service Deployment Pipeline


* To trigger an Document DB DR template, the following input variables are required:


1. **action:**	                                 Select the action to perform (failover_primary_to_secondary,switchover_primary_to_secondary,switchover_secondary_to_primary).
2. **global_cluster_id:** 	                     ID of the global DocumentDB cluster	
3. **primary_cluster_region:** 	               AWS region of the primary DocumentDB cluster (Default to us-east-1)
4. **primary_cluster_arn:** 	                  ARN of the primary DocumentDB cluster
5. **secondary_cluster_region:** 	            AWS region of the secondary DocumentDB cluster (Defaul to us-east-2)
6. **secondary_cluster_arn:** 	               ARN of the secondary DocumentDB cluster
7. **use_aws_route53_for_db_endpoint:** 	      Use Route 53 for DNS management (true/false)
8. **aws_route53_zone_id:** 	                  Route 53 Hosted Zone ID	
9. **aws_route53_record_docdb_cname:** 	      CNAME record for DocumentDB in Route 53
10. **Specify Environment:**                    Environment to deploy (dev, qa, stg, prd)
11. **Specify Infrastructure:**                 Infrastructure to deploy (infra-eks)

![Service Input Variables](media/dr-input-variables.PNG)
![Service Input Variables1](media/dr-input-variables1.PNG)

**Note:**  The pipeline will fail if the required input variables are not provided or are incorrect.

## DocumentDB DR Actions
Once the appropriate input variables have been configured, you can run the pipeline to deploy the services based on the selected action.
<br>
• **failover_primary_to_secondary**:    Failover the primary cluster to the secondary region. Data loss might occur during failover due to replication lag or uncommitted transactions in the primary cluster when primary region is offline.
<br>
• **switchover_primary_to_secondary**:  Switchover the primary cluster to the secondary region works only when both regions are available . Ensure that both clusters are fully synchronized before initiating the switchover to avoid data loss. 
<br>
• **switchover_secondary_to_primary**:  Switchover the secondary cluster to the primary region works only when both regions are avaialble . Ensure that both clusters are fully synchronized before initiating the switchover to avoid data loss.


Once the appropriate action has been selected, the pipeline will handle the DR process automatically.

<details>
   <summary>### v2.0.0 (STABLE)</summary>

   <b>### New Features:</b>
   <br>
   • Simplified Failover & Switchover Logic: Introduced clear separation between failover and switchover operations, with both actions performed manually through the pipeline:
   <br>
       <b>Failover:</b> A manual pipeline-triggered action used during regional outages or failures. Promotes the secondary region to be the new primary in the global cluster. Intended for disaster recovery scenarios and may involve some data loss depending on replication lag at the time of failover. No cluster deletion or recreation occurs.
   <br>
       <b>Switchover:</b> A manual, planned action triggered via the pipeline to switch the primary writer between regions during maintenance or planned events. This process occurs when both clusters are healthy and avoids any data loss.
     <br>
   • Route 53 Integration: Added optional Route 53 support for DocumentDB endpoint resolution using a new `use_route53_for_db_endpoint` flag. This enables the endpoint to be dynamically resolved through DNS instead of using static cluster endpoints.
   <br>

    
   <b>### Improvements:</b>
   <br>
   • Removed Lambda Deployment Logic: No longer deploys custom Lambda functions for DocumentDB DR operations; relies entirely on native AWS DocDB global cluster capabilities.
   <br>
   • Eliminated Destructive Operations: No longer deletes the primary cluster or the global cluster during failover/switchover.
   <br>
   • Reduced Required Inputs: Cleaned up and minimized input variables, keeping only the essential ones (e.g., cluster ARNs, environment, Route 53 record).
   <br>
   • Streamlined Environment Configuration: Clearly separated environment (dev, qa, stg, prod) and infrastructure parameters.
   <br>
   • Conditional Route 53 Checks: Route 53 validation and updates are only performed when the Route 53 endpoint flag is enabled.
    
   <b>### Bug Fixes:</b>
   <br>
   • Prevented Failures Without Route 53: Avoided unnecessary script errors when Route 53 DNS management is not used.
   <br>
   • Corrected Failover Behavior: Prevented unintended resource deletions or rebuilds during failover actions.
   <br>
   • Improved Error Messages: Made error logging clearer for missing cluster resources and incorrect inputs.    
</details>
    