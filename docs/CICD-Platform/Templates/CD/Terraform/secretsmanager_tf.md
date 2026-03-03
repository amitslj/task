# Secrets Manager Setup

<br>

![Project](media/secrets-manager.png)

<br>

This documentation provides guidance on creating Secrets Manager with STATIC secrets.

## Steps to create Secrets Manager Setup
 pipeline

1. Log in to the specific project on Harness.

<br>

![Project](media/project.PNG)

<br>

2. Click on projects settings and select **Harness Secrets** within the project and create a **Secret** as per below screenshots ordered.

![Harness secrets](media/secretsmanager_tf_harness-secrets.PNG)

![Harness secrets](media/secretsmanager_tf_harness-secrets_click.PNG)

![Harness secrets](media/secretsmanager_tf_harness-secrets_setup.PNG)

<br>

3. Click on **'Pipelines'** and **Create** a pipeline.

<br>

![Create Pipeline](media/secretsmanager_tf_pipepline.PNG)

<br>

4. Provide the **Name** of the pipeline and click on **Start**. Click on **Add Stage** and select **Use Template**.

<br>

![Use Template](media/secretsmanager_tf_stage_selection.PNG)

<br>

5. For setting up Secrets Manager, use stage template **stgt-secrets-manager**. Select the template and click on **Use Template**.

<br>

![Secretsmanager Template](media/secretsmanager_tf_stage_template.PNG)

<br>

6. Provide the name of the stage and click on **Set up stage** and **Save**.

<br>

![Setup Stage](media/secretsmanager_tf_setupstage.PNG)

<br>

## **Executing the Pipeline**

**Please follow the below steps to execute the pipeline:**

1. Click on **Run** option on the top right-side corner of the page to execute the pipeline as shown below: 

    ![Execute the backend pipeline](media/secretsmanager_tf_executing_pipepline.PNG)

    - **Provide the stage variable values as shown below:**

    1. **Secretsmanager_name:** Input the **Secrets Manager name** (eg: elf/dev/elf-test/secret/solace-users).
    2. **region:** Select the specific **Region** (eg: us-east-1, us-east-2).
    3. **secrets_recovery_window:** Pass the **Number of days** needed to prevent from **Complete deletion** of the secrets.
    4. **secrets_identifier:** This is value of **Identifier** from **Harness Secerts** created for the secret in very **First Step** (eg: elf-solace-secrets).
    5. **action:** Select **Apply** or **Destroy** based on requirement. If you need to have **Creating** or **Destroying** secrets.
    6. **username:** Input the **Username** for the **Secrets** i.e., key value.

- **Refer as shown below for stage variables:**
    
    ![passing stage varibles for secretsmanager](media/secmgr.png)
    
3. Please select **usernamepassword** as **secret_type** for username and password values and give the value of secret_identifier as **<+secrets.getValue('passwordid')>** as expression where **passwordid** is a sample project level harness secret identifier . Use the option of **plaintext** if you want a plaintext secret.

4. After passing all the values, Click on Run Pipeline.

5. **Secrets Manager** resource will be created in **Key value** pairs, where **Key** would be **Username**(runtime input) and **Value** would be **Harness Secret** value saved within harness secrets and additional required property(i.e. replica) **Replica Secrets Manager** in **us-east-2** region will be created on **Successful** run of the pipeline. Likewise for **plaintext** option selected.


## **Improvements**


# Mitigating the Issue with AWS Secrets Manager Policy Configuration

- To mitigate the security issue identified, the policy has been updated with the following changes:

- The Resource has been narrowed down to the specific ARN of the secret, instead of using a wildcard (*). A Condition has been added to restrict the action to only the current AWS account. This ensures that only principals from the same account as the one making the request can access the secret. Please refer below screenshot for the updated conditional configuration:

    "Action" : "secretsmanager:GetSecretValue",
    "Resource" : "arn of the secret resource",
    "Condition" : {
      "StringEquals" : {
        "aws:PrincipalAccount" : "aws account number"
      }
    }

## References & Changelog

- Secrets Manager creation template link :
 [stgt-secrets-manager](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtsecretsmanager/template-studio/Stage?versionLabel=1.0.0)


## Release Notes
[Harness Template Location](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/admin/settings/templates/stgtsecretsmanager/template-studio/Stage?versionLabel=1.0.0)

<details>


  <summary>### v1.0.0 (STABLE)</summary>

  <b>#### New Features</b><br>
  * SECRETSMANAGER template <br>

</details>