---
title: Base IAM role Automation
tags:
  - Harness
  - IAM
  - IDP
---

# Base IAM Role Automation

For creating any resource (like an EC2 instance, ECS, EKS, Lambds, DynamoDB etc.) in AWS from any deployment pipeline on the Harness platform, the pipeline requires an assume IAM role connected with the target AWS account. This IAM role is known as the base IAM role or AppCI IAM role (more so because the target AWS account is specific for an application or AppCI).

Now this base IAM role is created based on the need and on demand with respect to the AWS service that is being created. The base IAM role is attached with AWS policies that govern the privileges to create/edit/delete resources in the AWS account. In order to create this base IAM role from a CI/CD tool like Harness (without human intervention) we need another service account based IAM role which is called Harness CD Delegate Role that has the privileges to spin any IAM role on the target AWS account. Please note that both the Harness CD delegate role and the base IAM role reside in the target AWS account where the resources need to be created.

The whole process is now built as a self service automation using the Harness Internal Developer Platform (IDP). The IDP is fully integrated into the Harness platform and is available enterprise wide. For the base IAM role automation, a workflow is created in IDP. This document explains how to complete the workflow to get the base IAM role automation rolling and creating the IAM role in the target AWS account.

## Step-by-step guide

1. Navigate to [base role IAM developer portal](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/idp/create/templates/default/IAM-Base-Role-Creation)

2. Choose from the drop down, appropriate values

![Step 1](../images/idp_screen_4.png)

*Project AppCI* - The 3 letter application CI code.

*TechArea* - Techarea or Business unit

*Account Type* - Hub, MA or PCI_MA

*Environment* - Dev, QA, stg or prd

Attach the IAM json file consisting of the service that are required to be created and the Harness CD Delegate role ARN. (see below for reference JSON file) and click Next step
??? "Expand to view sample json file"

    === ":fontawesome-brands-github:{ .github } IAM.json"
        ```sh
            {
	        "services":[
		    "eks",
		    "dynamodb",
		    "s3",
		    "lambda",
		    "ec2",
		    "ecs",
		    "autoscaling",
		    "secretsmanager",
		    "iam",
		    "logs"
	        ],
	        "harnessCDDelegateRoleArn": "arn:aws:iam::<aws_account_number>:role/HarnessCDDelegateRole"
            }
        ```

3. One the next screen, review and verify if all information entered are corrected

![Step 2](../images/idp_screen_2.png)

Click Create. The next screen on the workflow will show the status of the form submission if the automation pipeline ran successfully or failed with an error.

## Behind the scenes
Under the hood, when the IDP workflow is submitted, it invokes a pipeline that creates a Jira sub-task that rolls up to an epic. The Jira sub-task is updated by the Harness-bot on each task it executes which can give a clear picture of the various activities that have been carried out in creation of the base IAM role.

![Step 3](../images/idp_screen_3.png)
If there are no issues with the automation pipeline, the base IAM role should be created in the respective AWS account. It is recommended to check in the AWS account if the base IAM role has been created after **1 hour** of submitting the details through the IDP workflow. In case the role is not created, please contact [Harness Operations](mailto:harness-operations@united.com)
!!! Tip "Requires a PR approval"
	The automation creates a pull request against the GitHub repository. In order for the IAM role to be created in the account, PR approval and merge to main branch is mandatory. Please follow up with harness-operations@united.com in case no role is created in the account.
