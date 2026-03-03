# Harness User Documentation - Wiz IAC Scan Step Template

## Wiz Infra Scan Step Template
### Introduction:

The Wiz IAC Scan Step Template is integrated into your Harness pipeline to enable security scanning of your Infrastructure as Code (IAC). This guide will walk you through the configuration of the necessary fields in the pipeline.

## Pipeline Configuration Overview

The pipeline consists of three main steps that are part of the Wiz IAC Scan stage:
1.	Git Clone Step (gitclone)
2.	Wiz Scan IAC Step (wizscanIAC)
3.	Wiz Gate Check Step (Wiz_Gate_Check)
You will need to provide specific values for the environment variables within each of these steps.

## Stage: Wiz Scan IAC
### Execution Steps


- This stage includes three steps: Git Clone, Wiz Scan IAC, and Wiz Gate Check. Here’s how to configure them:

## Step 1: Git Clone (gitclone)

- The Git Clone step is responsible for fetching the code from your repository before the Wiz scan can be applied.

### Environment Variables
- **repoName (Key)**: The name of the repository from which to clone the code.
- **Value**: Provide the repository name (e.g., CPE-IT.Platform.Devops.Terraform).
- **branch (Key)**: The branch of the repository that should be cloned.
- **Value**: Provide the branch name (e.g., main).
        ![image1](media/Wiz%20gitclone.PNG)




## Step 2: Wiz Scan IAC (wizscanIAC)

The Wiz Scan IAC step scans the infrastructure code for potential vulnerabilities and misconfigurations using Wiz.

### Environment Variables
- **scanPath (Key)**: The path to the folder or file where the IAC code is located in the repository.
- **Value**: Provide the relative path to the IAC code (e.g., CPE-IT.Platform.Devops.Terraform).
        ![image2](media/wizscanIAC.PNG)

## Step 3: Wiz Gate Check (Wiz_Gate_Check)

The Wiz Gate Check step evaluates the results from the Wiz scan and decides whether the pipeline should continue based on the severity of the findings.

### Environment Variables
- scanPath (Key): This refers to the path where the scan results are stored after the Wiz scan.
- Value: Provide the relative path where the scan results are saved (e.g., CPE-IT.Platform.Devops.Terraform).
        ![image3](media/Wiz_Gate_Check.PNG)

## Wiz scan status check

This guide will walk you through the process of creating a Wiz Scan Status Check pipeline in Harness. The pipeline checks the status of the Wiz scan results and determines whether to proceed with subsequent stages based on the outcomes. You can configure any AWS service with this status check step template, which will provide a 'yes' or 'no' response before proceeding with the infrastructure deployment.

## To create the Wiz Scan Status Check Pipeline, follow these steps:

**Create a New Pipeline:**
- Navigate to your Harness application and create a new pipeline for Wiz Scan Status Check with template stgt-cd-ecs-cluster
- This pipeline will handle the process of checking the status of your Wiz scan results.

- Open the Template in a New Tab:
In the opened template, locate the wiz-infra-status-check step, which is used to check the status of the Wiz scan results.

- Provide Template Inputs:
You will need to configure specific inputs for the wiz-infra-status-check step. These inputs should be providedas Script Input Variables.

## Script Input Variables Configuration Examples

For the wiz-infra-status-check step, configure the following Script Input Variables:

| **Name**   | **Type** | **Value**      |
|------------|----------|----------------|
| repo_id    | String   | ECS_trigger    |
| cron_id    | String   | ecscluster_cron|

**NOTE** The two variables mentioned in the template must be created using triggers. This process may need to be handled through the scan pipeline. Please ensure that these variables are created as required before proceeding with the pipeline execution (or) reach out to CPE-IT-TravelOps-Platform-DevOps@united.com.
![image4](media/wiz.4.PNG)

## Pipeline Configuration Overview

After configuring the wiz-infra-status-check step with the required template inputs, your pipeline will check the status of the Wiz scan and allow you to proceed based on the scan’s results.

## Conclusion

Once you’ve set up the Wiz Scan Status Check Pipeline and configured the necessary Script Input Variables, your pipeline will be able to check the status of the Wiz scan results and take appropriate actions based on the findings. This ensures that your pipeline progresses safely and securely, only proceeding if the infrastructure scan results are satisfactory.








