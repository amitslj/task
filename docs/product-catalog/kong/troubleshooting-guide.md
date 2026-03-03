## 🛠️ Troubleshooting: Pipeline Failures

### 1. Re-running a Failed Pipeline

If your pipeline has failed, you have two ways to re-run it:

1. **Re-run from the last failed stage**  
   - Use this if the failure was caused by a temporary issue (e.g., external service outage).  
   - Saves time by avoiding re-execution of successful stages.

2. **Re-run from a specific stage**  
   - Ideal when you want to restart from a particular step in the pipeline.  
   - Helps isolate and test a single section without redoing everything.

---

### 2. Re-running the Full Pipeline After Config Changes

If you've modified **any of the following files** after a failure:

- `kong.auto.tfvars`
- `pipeline_input.json`

Then:

- ❗ You **must re-run the entire pipeline from the beginning**.

> ⚠️ Skipping this step may lead to **inconsistent states** or **partial configurations** being deployed.

---

### 3. Updating Configurations: Use GitHub, Not Harness UI

All configuration updates **must be made directly in your GitHub repository**.  

- Do **not** attempt to update configurations from the Harness UI.
- Ensure that any changes match the required identifiers.

> ⚠️ Making changes outside of GitHub can lead to errors shown in the image.
![Errors](../kong/Images/8BB3E62E-EFD2-43F9-BCD5-C2CF0B8F6208.jpeg)

---

### 4. Troubleshooting API Onboarding Errors

If your API onboarding has been completed and you encounter error codes during testing:

1. **Check OpenID-Connect Plugin Configuration:**
   - Ensure the plugin configuration matches your Tenant ID(s).

2. **Verify Consumer Creation:**
   - Confirm that the consumer has been created in Kong Konnect.
   - If not, follow the consumer creation steps in the [API Onboarding Prerequisites](./api-onboarding/pre-requisite.md#creating-a-consumer-in-kong-konnect-manual-steps).

3. **Check ACL ID Assignment:**
   - Make sure the correct ACL ID(s) have been added to the consumer for the relevant routes.

> For detailed consumer creation and ACL setup, refer to the [API Onboarding Prerequisites](./api-onboarding/pre-requisite.md#creating-a-consumer-in-kong-konnect-manual-steps).

---

### 5. Network Load Balancer (NLB) Creation Error - Duplicate Subnets

If you are seeing the following error during Network Load Balancer (NLB) creation for any AppCI, please note that this is caused by duplicate subnets (AppTier-subnet and AppTier2-subnet) existing within the same Availability Zone (us-east-1).

**Error Message:**
```
creating ELBv2 network Load Balancer (ual-asx-shared-use1-prd-gw-nlb): 
operation error Elastic Load Balancing v2: CreateLoadBalancer, 
https response error StatusCode: 400, RequestID: 8c19577d-d4f0-4bb3-8fc6-d6074b308725, InvalidConfigurationRequest: A load balancer cannot be attached to multiple subnets in the same Availability Zone
```

**Root Cause:**

- AWS does not allow attaching a Network Load Balancer to more than one subnet within the same Availability Zone.
- In our case, both AppTier-subnet and AppTier2-subnet exist under the same AZ (us-east-1a), which triggers this validation failure when Terraform attempts to create the NLB.

**Solution:**

To fix this issue, please add the following configuration to your environment's `.auto.tfvars` file to ensure only one subnet per AZ is used:

```hcl
subnet_name_filter        = "AppTier-*"
subnet_name_filter_replica = "AppTier-*"
```

---

### 6. Gateway Endpoint Timeout Issues

If you are unable to hit the gateway endpoint and experiencing timeouts, this is typically caused by Load Balancer subnet configuration issues.

**Symptoms:**
- Gateway endpoint is not responding
- Connection timeouts when trying to access the gateway
- API requests fail to reach the Kong gateway

**Root Cause:**

The Load Balancer may not be configured with all required AppTier subnets, or there's a mismatch between the `selected_azs` values in your configuration and the actual AppTier subnets in your AWS account.

**Solution:**

1. **Check Load Balancer Subnets:**
   - Go to **AWS Console** → **EC2** → **Load Balancers**
   - Find your Kong gateway Load Balancer
   - Verify that it's attached to **all 3 AppTier subnets**

2. **Verify AppTier Subnets in AWS:**
   - Go to **AWS Console** → **VPC** → **Subnets**
   - Filter by subnet name: Search for `AppTier` subnets
   - Note the **Availability Zones** for each AppTier subnet (e.g., `us-east-1a`, `us-east-1b`, `us-east-1d`)

3. **Check Your Configuration:**
   - Open your environment's `kong.auto.tfvars` file
   - Compare the `selected_azs` values with the actual AppTier subnet AZs from step 2
   
   **Example - If your AppTier subnets are in:**
   ```
   AppTier-subnet-1: us-east-1a
   AppTier-subnet-2: us-east-1b  
   AppTier-subnet-3: us-east-1d
   ```
   
   **Then your `kong.auto.tfvars` should have:**
   ```hcl
   selected_azs = ["us-east-1a", "us-east-1b", "us-east-1d"]
   ```

4. **Update and Re-deploy:**
   - Update your `kong.auto.tfvars` file with the correct `selected_azs` values
   - Commit and push your changes to GitHub
   - Re-run the entire pipeline from the beginning (not from a specific stage)

> ⚠️ **Important:** After updating the `kong.auto.tfvars` file, you must re-run the complete pipeline to ensure the Load Balancer is properly reconfigured with all required subnets.

---

### 7. Gateway Access Issues from United Office Networks

If you are unable to access gateway endpoints from United office networks, this is typically caused by missing security group rules on the Load Balancer.

**Symptoms:**
- Gateway endpoints work from external networks but not from United office locations
- Connection refused or timeout errors when accessing from corporate network
- APIs accessible from home/personal networks but blocked from office

**Root Cause:**

The Load Balancer's security group is missing the `AllUalUsersHttps` security group rule, which allows access from United's corporate network ranges.

**Solution:**

1. **Check Load Balancer Security Groups:**
   - Go to **AWS Console** → **EC2** → **Load Balancers**
   - Find your Kong gateway Load Balancer
   - Navigate to the **Security** tab
   - Check the **Security Groups** attached to the Load Balancer

2. **Verify Security Group Rules:**
   - Click on each security group attached to the Load Balancer
   - Look for **Inbound Rules**
   - Check if `AllUalUsersHttps` security group is present in the inbound rules

3. **Fix Missing Security Group:**
   - If `AllUalUsersHttps` is missing from the Load Balancer security groups:
   - **Re-run your infrastructure pipeline** (not just a specific stage)
   - This will automatically add the required `AllUalUsersHttps` security group rule

4. **Verify Access:**
   - After the pipeline completes successfully
   - Test gateway endpoint access from United office networks
   - Endpoints should now be accessible from corporate locations

> 🔧 **Quick Fix:** Simply re-running the infrastructure pipeline will automatically configure the Load Balancer with the correct security group rules, including `AllUalUsersHttps` for United office network access.

---
