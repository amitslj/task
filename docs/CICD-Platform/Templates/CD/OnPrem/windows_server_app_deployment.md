# CD On-prem Windows Sever App Deployment Process

This document provides guidance on the process to setup Deployment Pipeline in Harness to enable seamless deployment to Onprem servers.  

## Prerequisites

- Raise a firewall ticket for connectivity from Harness to the on-prem servers. Use this RITM number as reference: RITM1779335. Also, create a firewall ticket from Harness and the on-prem server source to non-prod F5 (both active and standby) and Prod F5 (both active and standby) as destination. Use this RITM number as reference: RITM1853696.

- Raise a service account ticket for all environments. Once the service account is created, add it to the servers in the respective environment.

- Raise an Active Directory ticket for the service account created for F5 access to be added to this Object Group Name: UAL-BIG-IQ-DEV-Operators-DGG, UAL-BIG-IQ-Operators-DGG.

- Save the service account credentials in Harness Secret Manager. You can refer to the sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/Customer_Technology/projects/EGQ/settings/secrets/shares/overview).

![Secret](media/secret.png)

- Set up environments in Harness. Create environments with the following naming convention: `dev`, `qa`, `stg_phase1`, `stg_phase2`, `prod_phase1`, and `prod_phase2`. You can refer to the sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/Customer_Technology/projects/EGQ/environments).

![Environment](media/environment.png)

- **Infrastructure Definition setup**  
  Configure the server host for each environment in Harness and reference the secret created in Harness Secret Manager. For staging and production environments, divide the number of servers into two phases (e.g., `stg_phase1`, `prod_phase1`, and `stg_phase2`, `prod_phase2`). You can refer to the sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/Customer_Technology/projects/EGQ/settings/environments/dev/details?sectionId=INFRASTRUCTURE&infrastructureId=dev_local_servers&infraDetailsTab=CONFIGURATION&infraStoreType=INLINE).

![InfrastructureDefinition](media/infrastructure_details.png)

- **Service setup**  
  Refer to the sample [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/Customer_Technology/projects/EGQ/services).

![service](media/service.png)




---

## Creating a New Pipeline

**Please follow the below steps:**

1. Navigate to the Project inside the specific organization in Next Gen Harness.  
2. Navigate inside your organization, select **Projects**, and choose your respective project from the list:  
   ![Selecting Project](media/selectingtheproject.png)  
3. Choose **Pipelines** on the left and click **Create a Pipeline**:  
   ![Creating a Pipeline](media/creatingathenewpipeline.png)  
4. Click **Add Stage** and  **Use Template**:  
   ![searching a template ](media/selectTemplate.png)  
5. To list services in the server, search for `"stgt-cd-onprem-listsvc"` to pull the template.  
6. For dev and qa, search for `"stgt-cd-onprem-nonprod-deploy"` to pull the template.  
7. For stage and production, search for `"stgt-cd-prod_phase1-onprem-deploy"` and `"stgt-cd-prod_phase2-onprem-deploy"` to pull the template. Refer to the pipeline [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/Customer_Technology/projects/EGQ/pipelines/EGQ_CDSharesApiDeployment/pipeline-studio/?storeType=INLINE).  
8. Click **Use Template** at the bottom right corner to select and close the window.  
9. Provide the Stage name using env name: `dev`, `qa`, `stg_phase_1`, `stg_phase_2`, `prod_phase_1`, `prod_phase_2`, and click **Set up stage**:  
   ![Passing Name at Stage](media/stagingName.png)  
10. Click **Save** at the top right corner of the page.  
11. The pipeline has been created successfully.  

---

## Executing the Pipeline

**Please follow the below steps to execute the pipeline:**

1. Click **Run** on the top right to execute the pipeline to get the service name. If you have the service name, skip to step 2.  
   ![ Execute List_svc_in_IIS Stage to get the actual name of service name ](media/listsvcStage.png)  
   - **Specify Environment:** Select the specific environment and click **Apply Selected**.  
   - **Specify Infrastructure:** Select the infrastructure and click **Apply Selected**.  
   - After passing all values, click **Run Pipeline**.  

2. Click **Run** again to deploy the pipeline and select the appropriate environment.  
   ![ Execute the pipeline](media/selectStageToDeploy.png)

---

## References & Changelog

Template links:

- [`stgt-cd-onprem-listsvc`](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/Customer_Technology/settings/templates/stgtcdonpremlistsvc/template-studio/Stage/?versionLabel=1.0.0) — [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/Customer_Technology/settings/templates/stgtcdonpremlistsvc/template-studio/Stage/?versionLabel=1.0.0)  
- [`stgt-cd-onprem-nonprod-deploy`](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/Customer_Technology/settings/templates/stgtcdonpremnonproddeploy/template-studio/Stage/?versionLabel=v1.0.0) — [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/Customer_Technology/settings/templates/stgtcdonpremnonproddeploy/template-studio/Stage/?versionLabel=v1.0.0)  
- [`stgt-cd-prod_phase1-onprem-deploy`](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/Customer_Technology/settings/templates/stgtcdprod_phase1onpremdeploy/template-studio/Stage/?versionLabel=v1.0.0) — [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/Customer_Technology/settings/templates/stgtcdprod_phase1onpremdeploy/template-studio/Stage/?versionLabel=v1.0.0)  
- [`stgt-cd-prod_phase2-onprem-deploy`](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/Customer_Technology/settings/templates/tgtcdprod_phase2onpremdeploy/template-studio/Stage/?versionLabel=v1.0.0) — [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/Customer_Technology/settings/templates/tgtcdprod_phase2onpremdeploy/template-studio/Stage/?versionLabel=v1.0.0)
