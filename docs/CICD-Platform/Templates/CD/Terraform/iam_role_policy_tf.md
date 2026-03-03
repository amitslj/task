# IAM Role/Policy Creation

This documentation provides guidance on how to automate the creation and updating of IAM roles and policies using the Harness [stgt-cd-iam-role-policy](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdiamrolepolicy/template-studio/Stage/?branch=main&versionLabel=v0.0.1) template.

## Prerequisites

* Ensure that the Terraform state file and DynamoDB table are already created for the respective AppCI and environment. You can find a Harness template to automate this process at [stgt-S3-backend-tf](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtS3tfbackendtf/template-studio/Stage/?versionLabel=v1.0.2). Documentation for this template can be found at [Statefile S3 Bucket](./s3_backend_tf.md)

* Make sure you have an AWS Account-specific connector (via a specific HarnessCDDelegateRole) created for the respective AppCI under the Project level 'Connectors' section. You can refer to the sample in [the DYF project](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/setup/resources/connectors).

<br>

![Connectors](media/connectors-iam.png)

<br>


* Make sure you have created the environments under the 'Environments' section of the project. These should be selected while adding Overrides variables. The standard environment naming conventions are: dev, qa, stg, prd. You can refer to the sample in [the DYF project](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/environments).

<br>

![Environments](media/environments-iam.png)

<br>

* Ensure that the environment-specific parameters are updated under the Overrides Section Global Environment Tab. You can refer to the sample in [the DYF project](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/Customer_Technology/projects/DYF/serviceOverrides?serviceOverrideType=ENV_GLOBAL_OVERRIDE) The override variables that need to be set for this template are **account_id** and **delegate**.

<br>

![Overrides](media/overrides-iam.png)

<br>

**Note:** Only update the Project-specific variables and not the Org or Account-specific ones.

<br>

![Project Specific Overrides](media/projspecoverrides-iam.png)

<br>

## Role/Policy Creation Pipeline
* Open the pipeline to which role creation should be added in Pipeline Studio. If the pipeline does not exist yet, create a new empty pipeline with a descriptive name.

* Add a stage at the desired point in the pipeline. Select 'Use Template' and choose [stgt-cd-iam-role-policy](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdiamrolepolicy/template-studio/Stage/?branch=main&versionLabel=v0.0.1).

  * This template is capable of several actions involving IAM roles and policies. You can refer to the following subsections to see what variables need to be configured based on your desired action. If a variable is not mentioned in your desired subsection, it can be left in its default state.

    * If multiple actions are desired (e.g. create a new policy and attach it to a role) the above steps should be repeated as necessary to create a stage for each action.

### All Actions

* **ApplicationCI** should be set to your project's AppCI. It should be given as lowercase.

* **region** should be set to either **us-east-1** or **us-east-2**.

* **Environment** should be set to your project-level dev, qa, stg, or prd. Any type of infrastructure definition can be used.

### Create New Role

* **Action** should be set to **Create New Role**
  * Under Step Group: Create New Role:
    * **role_name** should be set to the desired name of the role. To follow standard naming conventions, it will be automatically prefixed with 'Harness-appci-', so you should not include this prefix in the name.
    * **assume_role_policy_document** should be set to the JSON trust policy document to be assigned to the role. An example from AWS is provided below:

      ```json
      {
        "Version": "2012-10-17",
        "Statement": {
          "Effect": "Allow",
          "Principal": {"Service": "ec2.amazonaws.com"},
          "Action": "sts:AssumeRole"
        }
      }
      ```
      [source](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-service.html) | [AWS Policy Reference Guide](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies.html)
      <br>
      <br>
      The JSON can be pasted directly into the variable without any minification or formatting.

### Create New Policy

* **Action** should be set to **Create New Policy**
  * Under Step Group: Create New Policy:
    * **policy_name** should be set to the desired name of the policy. To follow standard naming conventions, it will be automatically prefixed with 'Harness-appci-', so you should not include this prefix in the name.
    * **policy_document** should be set to the JSON policy document to be assigned to the policy. An example from AWS is provided below:

      ```json
      {
        "Version": "2012-10-17",
        "Statement": {
          "Effect": "Allow",
          "Action": "s3:ListBucket",
          "Resource": "arn:aws:s3:::example_bucket"
        }
      }
      ```
      [source](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_resource-based) | [AWS Policy Reference Guide](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies.html)
      <br>
      <br>
      The JSON can be pasted directly into the variable without any minification or formatting.

### Attach Policy to Role

* **Action** should be set to **Attach Policy to Role**
  * Under Step Group: Attach Policy to Role:
    * **role_name** should be set to the name of the role that the policy should attach to. The role name should be given exactly as it appears in AWS Console.
    * **policy_name** should be set to the name of the policy that should be attached to the given role. The policy name should be given exactly as it appears in AWS Console.

### Destroy Attachment

**This step should only be used to destroy attachments that were created using this template's Attach Policy to Role step**

* **Action** should be set to **Destroy Attachment**
  * Under Step Group: Destroy Attachment:
    * **role_name** should be set to the name of the role that the policy should be detached from. The role name should be given exactly as it appears in AWS Console.
    * **policy_name** should be set to the name of the policy that should be detached from the given role. The policy name should be given exactly as it appears in AWS Console.

### Destroy Policy

**This step should only be used to destroy policies that were created using this template's Create New Policy step**

* **Action** should be set to **Destroy Policy**
  * Under Step Group: Destroy Policy:
    * **policy_name** should be set to the name of the policy, excluding the 'Harness-appci-' prefix. It should be the same as it appeared in the policy_name variable when it was created.

### Destroy Role

**This step should only be used to destroy role that were created using this template's Create New Role step**

* **Action** should be set to **Destroy Role**
  * Under Step Group: Destroy Role:
    * **role_name** should be set to the name of the role, excluding the 'Harness-appci-' prefix. It should be the same as it appeared in the role_name variable when it was created.