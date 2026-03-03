# ❓ Frequently Asked Questions (FAQs)

## 📋 Table of Contents

1. [How to create a Repo Bootstrapping through idp?](#repo-bootstrapping)
2. [How to create a Kong AD Group request through idp?](#kong-ad-group)
3. [How to create a Kong Venafi Certificate request through idp?](#kong-certificate)
4. [How do I create a Control Plane and deploy a Data Plane using the ECS design pattern?](#ecs-design-pattern)
5. [How do I create a Control Plane and deploy a Data Plane using the EKS design pattern?](#eks-design-pattern)
6. [How can I configure Kong Mesh Control Plane, Zones & Mesh on ECS?](#kong-mesh-ecs)
7. [How can I configure Kong Mesh Control Plane, Zones & Mesh on EKS?](#kong-mesh-eks)
8. [How can I configure Kong Gateway Services, Routes & Plugins etc?](#kong-gateway-services)
9. [How to request mTLS Certificate for Konnect?](#mtls-certificate)
10. [How to request a Load Balancer certificate?](#load-balancer-certificate)
11. [How to get the path of the Gateway or Konnect certificate?](#certificate-path)
12. [How can I hardcode a certain version of the Kong Modules for Gateway/Mesh and Gateway Services?](#pin-version)
13. [How do I deploy multiple gateways concurrently to the same account?](#multiple-gateways)

---

## <a id="repo-bootstrapping"></a>1. How to create a Repo Bootstrapping through idp?

1. Use this idp workflow 👉 "**[Kong Repo Bootstrapping IDP workflow](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/idp/create/templates/account/Step3KongOnboardingRepositoryCreation)**"

2. We need to provide the appci and techarea
![Kong TechArea](../Images/kong-repo1.png)

3. The repository requires these Vid or Uid for administrator access.
![Kong Repo Admin Rights](../Images/kong-repo2.png)

4. Select either ECS or EKS for the infrastructure and choose the necessary components, Gateway or Mesh or both, for each specific environment (dev, qa, stg, prd).
![Kong component](../Images/kong-components1.png)

5. In this case, we have decided to use both a Gateway and Mesh service across all environments.
![Kong component](../Images/kong-components2.png)

6. Once selected based on your requirement, go ahead and click on "Review" button
![Kong component](../Images/kong-components3.png)

7. Review all the information displayed here and click on "Create" button to trigger the actual pipeline.
![Kong component](../Images/kong-components4.png)

8. You can able to access the pipeline url once you able to click on the "Show Logs" button here.
![Kong component](../Images/kong-components5.png)

9. Once the pipeline got successful, click on the "Repository URL" and also go through all the fields available here.
![Kong component](../Images/kong-components6.png)

10. Here is the reference repo displayed.
![Kong component](../Images/kong-components7.png)

11. To confirm your Vid or Uid is set to Admin, navigate to the Settings tab in your GitHub repository here.
![Kong component](../Images/kong-components8.png)

---

## <a id="kong-ad-group"></a>2. How to create a Kong AD Group request through idp?


1. Use this idp workflow 👉 "**[Kong AD Group IDP workflow](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/idp/create/templates/account/Step1KongOnboardingUserGroupsCreation)**"

2. We need to provide the appci and techarea.
![Kong TechArea](../Images/kong-adgroup1.png)

3. On the "List of Kong AD Groups" field, if we don't see any option to select, it means that the AD group is not created yet. Once the AD group is created, we will be able to see the options here.
![Kong AD Group](../Images/kong-adgroup2.png)

4. The same way keep the cursor on "List of Harness AD Groups" field, it will show the available Harness AD groups here. For example, here we can see two AD groups are available. 
If you are able to see the required Harness AD group here, it means that the Harness AD group is already created. Go ahead with adding members to the Kong AD group in the next step.
![Kong AD Group](../Images/kong-adgroup3.png)

5. Click on the "Kong" button and then select the appropriate AD group based on your requirement either Admin or User.For Admin group, it will have full admin access across Dev, QA, Stage, and Prod environments. Ideal for platform engineers and core SRE teams.For User group, it will have Admin in Dev only; read-only access in QA, Stage, and Prod. Suitable for app teams needing limited higher-environment visibility.Kindly refer to the below screenshot with Vids and Uids for each group and click on the "Next" button to proceed further.
![Kong AD Group](../Images/kong-adgroup4.png)

6. On this screen, Select the checkbox for "Harness" only when the previous Harness AD group is not available in the "List of Harness AD Groups" field in the previous step. If the Harness AD group is already available, then no need to select this checkbox. 
Click on the "Review" button to proceed further.
![Kong AD Group](../Images/kong-adgroup5.png)

7. Review all the information displayed here and click on "Create" button to trigger the actual pipeline.
![Kong AD Group](../Images/kong-adgroup6.png)

8. You can able to access the pipeline url once you able to click on the "Show Logs" button.

9. When the pipeline succeeds, copy the request ID shown in the reference screenshot.
![Kong AD Group](../Images/kong-adgroup7.png)

10. Use this request ID to track the status of your AD group creation request in ServiceNow. For your reference, here's how it will appear in ServiceNow.
![Kong AD Group](../Images/kong-adgroup8.png)

Here is the reference ad group to access and view 👉"**[Request AD Group](https://united.service-now.com/now/nav/ui/classic/params/target/sc_request.do%3Fsys_id%3D0e9af24f47c8ba18e6c6a97c736d4354%26sysparm_stack%3D%26sysparm_view%3D)**"

---

## <a id="kong-certificate"></a>3. How to create a Kong Venafi Certificate request through idp?
1. Use this idp workflow 👉 "**[Kong Venafi Certificate IDP workflow](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/idp/create/templates/account/Step2KongOnboardingVenafiCertificateCreation)**"

2. Check this box to proceed. Please ensure the Kong AD groups have been created before submitting this request. If they don’t exist yet, use the Kong AD group IDP flow 👉 "**[Kong AD Group IDP workflow](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/idp/create/templates/account/Step1KongOnboardingUserGroupsCreation)**" and return here only once the groups are successfully set up and click on the "Next" button to proceed further.
ℹ️ **Note**: The Kong AD groups are essential for managing access through Venafi portal to view read and write to the Kong Gateway and Konnect certificates.
![Kong Certificate](../Images/kong-certificate1.png)

3. Please provide the correct AppCI name. This ensures your certificates are generated using the standard naming convention gateway.{env}.{appci}.aws.ual.com and konnect.{env}.{appci}.aws.ual.com and click on the "Next" button.
![Kong Certificate](../Images/kong-certificate2.png)

4. Both Gateway and Konnect certificates are selected by default, as this is the standard configuration and also the SAN entries (us-east-1 and us-east-2) are automatically created for both certificates.
![Kong Certificate](../Images/kong-certificate3.png)

5. Select the Environment, enter the AWS Account Number, and choose the Target Regions to deploy your Kong Gateway certificates.
**Note on Regional Defaults:**
**Dev & QA:** Both us-east-1 and us-east-2 are selected by default, but can be modified based on your requirements, pushed to AWS ACM in the selected regions automatically.
![Kong Certificate](../Images/kong-certificate4.png)
**Stage & Prod:** Certificates will be pushed to AWS ACM for both us-east-1 and us-east-2 by default to ensure high availability.
Production certificates require review and manual approval from Kong AD group members in Venafi portal before they can be deployed to both AWS regions.
Review your selections and click "Next" to proceed.
![Kong Certificate](../Images/kong-certificate5.png)

6. On this screen, Please provide a single Primary Certificate Owner contacts details using a Distribution List, VID, or UID and the rest of the owners are able to add through Additional Owners section clicking on the "+" icon based on your requirement. Once done, click on the "Review" button to proceed further.
ℹ️ **Note**: The Primary Certificate Owner and additional owners will receive all critical notifications regarding certificate issuance and renewals.
![Kong Certificate](../Images/kong-certificate6.png)

7. Review all the information displayed here and click on "Create" button to trigger the actual pipeline.
![Kong Certificate](../Images/kong-certificate7.png)

8. You can able to access the pipeline url once you able to click on the "View Details" button here.
![Kong Certificate](../Images/kong-certificate8.png)

9. Here is the pipeline execution screen displayed.
![Kong Certificate](../Images/kong-certificate9.png)
Based on the selected environment, the certificate creation process goes through all the steps. Here is the reference screenshot for your understanding for all the environments (dev, qa, stg, prd).
![Kong Certificate](../Images/kong-certificate10.png)

10. Once the pipeline got successful, go through the output section of the IDP workflow here and copy the paths for each environment's of Konnect certificate used for repo bootstrapping.
![Kong Certificate](../Images/kong-certificate11.png)

11. Now, we will navigate to Venafi portal to track the status of our certificate request. Here is the reference link to access the Venafi portal 👉 "**[Venafi Certificate Portal](https://venafi.ual.com/)**"

12. Once you logged in to the Venafi portal with your Uid or Vid, navigate to the "Policy Tree" section here  and expand the sections under the **"KongSoultionDelivery"** namespace to view your certificate request. Only the Kong AD group members will have access to view the certificates under this namespace.
Here is the path to navigate for CYA AppCI for all the environments (dev, qa, stg, prd) for both Gateway and Konnect certificates and also the contact details of Primary and Additional owners added during the IDP workflow.
ℹ️ **Note**: The **AutoRenew-AutoPush** folder indicates that the certificate is configured for automatic renewal and deployment to AWS ACM in the selected regions for **dev qa stg** environments. For **AutoRenew-ManualPush** folder indicates that the certificate requires manual approval for renewal and deployment to AWS ACM in the selected regions for **prod** environment.
![Kong Certificate](../Images/kong-certificate12.png)

13. Here both kong AD Admin and User groups are part of the Approvers list for manually approving the production certificate to push to AWS ACM in Venafi portal.
![Kong Certificate](../Images/kong-certificate13.png)

14. Navigate to the certificate section to view the details of the production certificate here.
![Kong Certificate](../Images/kong-certificate14.png)

15. Here is the quick view to see the approval details for the production certificate request, both kong AD groups are part of the approvers list.
![Kong Certificate](../Images/kong-certificate15.png)

16. Go to the "Installations" tab and click "Approve" the certificate request to push to AWS ACM in the selected regions.
![Kong Certificate](../Images/kong-certificate16.png)

17. Once any of the kong AD group member approves the certificate request, it will be pushed to AWS ACM in the selected regions automatically.
![Kong Certificate](../Images/kong-certificate17.png)

18. Login to AWS console and navigate to ACM service in the selected region to view your Gateway certificates there.
![Kong Certificate](../Images/kong-certificate18.png)

---

## <a id="ecs-design-pattern"></a>4. How do I create a Control Plane and deploy a Data Plane using the ECS design pattern?

<details>
<summary><strong>Click to expand</strong></summary>
</details>
<small><strong>👉 [View ECS Gateway Deployment Guide](./kong-gateway/infrastructure-deployment/ecs.md)</strong></small>

---

## <a id="eks-design-pattern"></a>5. How do I create a Control Plane and deploy a Data Plane using the EKS design pattern?

<details>
<summary><strong>Click to expand</strong></summary>
</details>
<small><strong>👉 [View EKS Gateway Deployment Guide](./kong-gateway/infrastructure-deployment/eks.md)</strong></small>

---

## <a id="kong-mesh-ecs"></a>6. How can I configure Kong Mesh Control Plane, Zones & Mesh on ECS?

<details>
<summary><strong>Click to expand</strong></summary>
</details>
<small><strong>👉 [View ECS Mesh Deployment Guide](./kong-mesh/infrastructure-deployment/ecs.md)</strong></small>

---

## <a id="kong-mesh-eks"></a>7. How can I configure Kong Mesh Control Plane, Zones & Mesh on EKS?

<details>
<summary><strong>Click to expand</strong></summary>
</details>
<small><strong>👉 [View EKS Mesh Deployment Guide](./kong-mesh/infrastructure-deployment/eks.md)</strong></small>

---

## <a id="kong-gateway-services"></a>8. How can I configure Kong Gateway Services, Routes & Plugins etc?

<details>
<summary><strong>Click to expand</strong></summary>
</details>
<small><strong>👉 [View Kong Gateway Service Onboarding Guide](./api-onboarding/api-onboarding.md)</strong></small>

---

## <a id="mtls-certificate"></a>9. How to request mTLS Certificate for Konnect?

<details>
<summary><strong>Click to expand</strong></summary>
</details>
<small><strong>👉 [Request Konnect mTLS Certificate](./kong-gateway/pre-requisite.md#30-create-mtls-certificate-for-kong-gateway)</strong></small>

---

## <a id="load-balancer-certificate"></a>10. How to request a Load Balancer certificate?

<details>
<summary><strong>Click to expand</strong></summary>
</details>
<small><strong>👉 [Request Load Balancer Certificate](./kong-gateway/pre-requisite.md/#31-create-load-balancer-certificate-nlb)</strong></small>

---

## <a id="certificate-path"></a>11. How to get the path of the Gateway or Konnect certificate?

<details>
<summary><strong>Click to expand</strong></summary>
</details>
1. Login to 👉 [Venafi Certificate Portal](https://venafi.ual.com/)  
2. Click on **"My Certificates"**  
   ![Step 2](../Images/F36517D2-F6F0-4FF6-AE5D-05204251DEFF.jpeg)

3. Search for your Gateway or Konnect certificate  
4. Apply filters and select the certificate  
   ![Step 4](../Images/3358713A-3345-493E-851F-B45275DC3523.jpeg)

5. Expand **"Properties"**  
   ![Step 5](../Images/C3AE0FF4-E845-4595-BE37-900A53F7C023.jpeg)

6. Scroll down to find the **"Folder"** path  
   ![Step 6](../Images/E26C93E8-9B24-4069-95C0-DFC4EFDBED05.jpeg)

---

## <a id="pin-version"></a>12. How can I hardcode a certain version of the Kong Modules for Gateway/Mesh and Gateway Services?

<details>
<summary><strong>Click to expand</strong></summary>
</details>

You can control which version of the Kong Terraform module is used in your deployment pipeline using the `pipeline_input.json` configuration file.

The version of the module to deploy is termined with the ``terraform_module_version` within the environment configuration as seen in the example below. 
This value can contain either a full feature branch name (Example if you are an early adopter for testing a new feature we have not yet released) or you can use it to pin a specific version of our modules. 

Whenever we merge changes back to main within our module repo, an automated workflow creates a new version tag. Those version tags are visible within our GitHub repo here: [Kong Terraform Modules](https://github.com/United-Airlines-Org/ual.tf-module-aws-kong).
If you prefer to control the module version used (rather than always using latest) then add the most recent tag verison on our repo to ``terraform_module_version` using a v.major.minor.patch format. This is strongly encouraged for production environments where it is critical to test module changes by first incorporating them into lower level environments. Therefore the structure below allows a different version tag to be specified per environment. 

## Configuration Example
Here is an example snippet from ``pipeline_input.json`:

```hcl
{
  "environments": {
    "dev": {
      "domain": "operationstechnology",
      "appci": "dxo",
      "account_id": "302263044255",
      "region": "us-east-1",
      "environment": "dev",
      "deploy_gateway_services": true,
      "terraform_tfvars": "eac_if_for/kong/gateway-service/regression-testing-service-a/dev/auto.tfv",
      "terraform_module": "gateway-service",
      "email_distribution": "nick.dinel@united.com",
      "terraform_module_version": "v1.0.2"
    }
  }
}
```

---

## <a id="multiple-gateways"></a>13. How do I deploy multiple gateways concurrently to the same account?

<details>
<summary><strong>Click to expand</strong></summary>
</details>

Our module supports deploying any number of gateways to the same account without resource conflicts. However you must customize the default `"gateway"` DNS records used in Route53 via the `gateway_record_override` variable in your auto.tfvars to ensure all Route 53 records are unique. 

### What This Toggle Does

By default, DNS entries are created as:

```
<region>.gateway.<zone>
gateway.<zone>
gateway-green.<zone>
```

If you provide `gateway_record_override`, `"gateway"` is replaced everywhere:

```
<region>.<gateway_record_override>.<zone>
<gateway_record_override>.<zone>
<gateway_record_override>-green.<zone>
```

This affects:

* Primary and replica A records
* Standard CNAME records
* Green CNAME records
* Weighted identifiers (`set_identifier`)


### Example auto.tfvars Usage

```hcl
gateway = {
  create  = true
  name    = "konggw2"

  route53_config = {
    zone_name                  = "dev-ma.dxo.aws.ual.com"
    create_route53_green_record = true    #This can also be toggled to false if the green records are not required. 
    gateway_record_override    = "gateway2"
  }
}
```

### How It Works

The module derives the base names:

```hcl
gateway_base       = coalesce(var.deploy_kong.gateway.route53_config.gateway_record_override, "gateway")
gateway_green_base = format("%s-green", gateway_base)
```

These are used to populate `name`, `records`, and `set_identifier` for all DNS records automatically.

### Resulting Example Records

With `gateway_record_override = "gateway2"`:

```
us-east-1.gateway2.dev-ma.dxo.aws.ual.com
gateway2.dev-ma.dxo.aws.ual.com
gateway2-green.dev-ma.dxo.aws.ual.com
```

Weighted identifiers:

```
us-east-1-gateway2
us-east-1-gateway2-green
```

### When to Use

Use `gateway_record_override` when you need:

* Multiple parallel gateway stacks (e.g., gateway, gateway2)
* Clean isolation between the unique gateway stacks

If unset, the module defaults to `"gateway"`. Do not use this feature when all you need is an additional CNAME for your single gateway. In this case you can add the CNAME as follows:

```
    route53_config  = {
      zone_name = "dev-ma.dxo.aws.ual.com"
      create_route53_green_record = false
      records = [{
        name    = "kong-gateway-unique-name"
        type    = "CNAME"
        ttl     = 300
        records = ["us-east-1.gateway.dev-ma.dxo.aws.ual.com"]
      }]
    }
```

### Certificate Implications

Whichever approach you choose, please ensure your gateway certificate contains the required records. When creating an additional CNAME, ensure that record is added to the SAN field of your cert. When using the `gateway_record_override` ensure your certificate includes all of the custom records:

- `<custom_gateway_name>.<env>.<Kong-Gateway-AppCI>.aws.ual.com`
- `<custom_gateway_name>-green.<env>.<Kong-Gateway-AppCI>.aws.ual.com`
- `us-east-1.<custom_gateway_name>.<env>.<Kong-Gateway-AppCI>.aws.ual.com`
- `us-east-2.g<custom_gateway_name>.<env>.<Kong-Gateway-AppCI>.aws.ual.com`

---
