# Terraform Pipeline Onboarding Guide

## Introduction

Welcome to our Terraform pipeline, designed to simplify Infrastructure as Code (IaC) for teams deploying infrastructure across AWS, Azure, GCP, Kubernetes, and on-premises environments. This guide is for newcomers and teams with minimal Terraform experience, enabling you to deploy secure, compliant infrastructure in minutes using our pre-built modules and Harness pipeline templates. Our solution abstracts complex HashiCorp Configuration Language (HCL) through `auto.tfvars` templates, automates Terraform workflows, and enforces enterprise security and governance standards. This onboarding guide provides step-by-step instructions to get started, with examples and resources to ensure success.

> **Note**: Our pipeline currently supports a templating approach with `auto.tfvars` files rather than raw HCL to ensure simplicity and consistency. Support for raw HCL is planned for the future, so stay tuned for updates.

## Prerequisites

Before using the pipeline, ensure you have:

- Access to the United GitHub organization (a new repository will be created as part of this process).
- A Harness project for your AppCI:
  - If not, submit a ServiceNow request.
  - Upon request completion:
    - Two Active Directory groups will be created for your application.
    - The Application Service Owner in CMDB will be assigned as the owner of the AD groups.
  - Provide team members with access to the following AD groups:
    - **Developers**: `UAL-Harness-<Technology-Area>-<AppCI>-Execute-DGG`
    - **Admins**: `UAL-Harness-<Technology-Area>-<AppCI>-Admin-DGG`
  - Use the "Active Directory Object - Group Management" HelpHub form to add team members using their Regular ID.
- An AWS account. If you need a new AWS account, follow the Cloud Environment Request process.
- Basic familiarity with Git for cloning repositories and committing changes.
- Access to the Wiz dashboard for viewing IaC scan results (optional, but provides more detail than pipeline console logging).

Contact Platform Engineering for access or setup assistance.

## Step-by-Step Onboarding

### Step 1: Create a New IaC Repository for Your AppCI

Our Terraform modules (e.g., for AWS S3, VPCs, EKS clusters) are stored in their respective GitHub repositories. The pipeline automatically clones the appropriate module repositories based on the provided `auto.tfvars` template.

You need to create your own IaC repository for your AppCI if one does not already exist. All new Platform Engineering IaC pipelines require the following repository naming format: `ual.iac-aws-%APPCI%`. The AppCI tag should be added to the repository when created. If your AppCI uses the new Kong Gateway and Mesh pipelines, you may already have this repository; if so, you can reuse it.

![Repository Naming Example](image-20250730-193310.png)

### Step 2: Configure the Basic Repository Structure

1. Create a GitHub Actions workflow to ensure your Git-backed Terraform pipeline, which lives in this repository, is automatically synced to Harness:

   Create `.github/workflows/harness-pipeline-sync.yml` with the following contents:

   ```yaml
   name: Harness Pipeline Sync

   on:
     push:
       branches:
         - features/*
         - main
     pull_request:
       branches:
         - main
     workflow_dispatch:
     workflow_run:
       workflows: ["Run post-create"]
       types:
         - completed

   jobs:
     harness-sync:
       if: ${{ github.event_name != 'workflow_run' || github.event.workflow_run.conclusion == 'success' }}
       runs-on: ubuntu-latest

       steps:
         - name: Checkout Repository
           uses: actions/checkout@v4
           with:
             fetch-depth: 0

         - name: Install Dependencies
           run: |
             sudo apt-get update
             sudo apt-get install -y jq python3-pip
             pip3 install yamllint
             sudo wget https://github.com/mikefarah/yq/releases/download/v4.34.1/yq_linux_amd64 -O /usr/bin/yq
             sudo chmod +x /usr/bin/yq

         - name: Find Modified YAML Files
           id: detect_changes
           run: |
             BASE_BRANCH="main"
             if [ "${{ github.ref_name }}" == "main" ]; then
               echo "Running on the main branch after merge."
               git fetch origin $BASE_BRANCH
               PREVIOUS_COMMIT=$(git rev-parse HEAD^1)
               MODIFIED_FILES=$(git diff --name-only --diff-filter=AMRC $PREVIOUS_COMMIT HEAD -- '**/*.tfvars' '**/*.yaml' '**/*.yml' ':(exclude)iac_tf/' ':(exclude).github/' ':(exclude).input_sets/' || true)
             else
               echo "Running on a feature branch."
               git fetch origin $BASE_BRANCH
               MODIFIED_FILES=$(git diff --name-only --diff-filter=AMRC origin/$BASE_BRANCH HEAD -- '**/*.tfvars' '**/*.yaml' '**/*.yml' ':(exclude)iac_tf/' ':(exclude).github/' ':(exclude).input_sets/' || true)
             fi
             if [ -z "$MODIFIED_FILES" ]; then
               echo "No YAML files modified. Skipping further steps."
               exit 0
             fi
             MODIFIED_FILES=$(echo "$MODIFIED_FILES" | tr '\n' ' ')
             echo "Modified or added YAML files to sync: $MODIFIED_FILES"
             echo "yaml_files=$MODIFIED_FILES" >> $GITHUB_ENV

         - name: Lint YAML Files
           if: env.yaml_files != ''
           run: |
             echo "Running yamllint on modified files..."
             for file in $yaml_files; do
               echo "Linting $file..."
               yamllint -d "{extends: default, rules: {line-length: disable}}" "$file"
             done

         - name: Validate All Harness Templates
           if: github.event.pull_request.base.ref == 'main'
           run: |
             SEMVER_REGEX="^v([0-9]+)\.([0-9]+)\.([0-9]+)(-[a-zA-Z0-9]+)?$"
             ALLOWED_TAG="STABLE"
             errors=0
             for file in $(find . -type f -name "*.yaml" -o -name "*.yml"); do
               echo "Checking file: $file"
               gitTags=$(yq '.. | select(has("gitTag")) | .gitTag' "$file" || echo "")
               gitBranches=$(yq '.. | select(has("gitBranch")) | .gitBranch' "$file" || echo "")
               if [[ -n "$gitTags" ]]; then
                 while IFS= read -r tag; do
                   if [[ -n "$tag" && ! "$tag" =~ $SEMVER_REGEX && "$tag" != "$ALLOWED_TAG" ]]; then
                     echo -e "\033[31mERROR: file=$file::gitTag '$tag' is not a valid semantic version.\n\
                     \033[31mIMPORTANT: Only semantic version or STABLE tags are allowed when pushing to main.\033[31m"
                     exit 1
                   fi
                 done <<< "$gitTags"
               fi
               if [[ -n "$gitBranches" ]]; then
                 while IFS= read -r branch; do
                   if [[ -n "$branch" && "$branch" != "main" ]]; then
                     echo -e "\033[31mERROR: file=$file::gitBranch '$branch' is not 'main'.\n\
                     \033[31mIMPORTANT: If using gitBranch, only main is allowed in the merging to the main branch.\033[31m"
                     exit 1
                   fi
                 done <<< "$gitBranches"
               fi
             done
             WORK_DIR=$(pwd)
             echo "Current working directory: $WORK_DIR"
             if [[ "$errors" -eq 1 ]]; then
               exit 1
             fi
             echo "Validation passed for all Harness templates!"

         - name: Process and Sync Pipelines
           env:
             HARNESS_API_KEY: ${{ secrets.ORG_HARNESS_API_KEY }}
           run: |
             WORK_DIR=$(pwd)
             echo "Current working directory: $WORK_DIR"
             for file in $yaml_files; do
               FILE_PATH="$WORK_DIR/$file"
               echo "Processing $FILE_PATH..."
               project_id=$(yq eval '.pipeline.projectIdentifier' "$FILE_PATH" || echo "null")
               org_id=$(yq eval '.pipeline.orgIdentifier' "$FILE_PATH" || echo "null")
               pipeline_identifier=$(yq eval '.pipeline.identifier' "$FILE_PATH" || echo "null")
               version_label=$(yq eval '.pipeline.template.versionLabel' "$FILE_PATH" || echo "null")
               account_id=${{ secrets.ORG_HARNESS_ACCOUNT_ID }}
               echo "Harness Project Id: $project_id"
               echo "Harness Org Id: $org_id"
               echo "Harness Pipeline Identifier: $pipeline_identifier"
               echo "Harness Account Id: $account_id"
               echo "Version Label from file: $version_label"
               if [ "$GITHUB_REF_NAME" == "main" ]; then
                 echo "Running on the main branch. Checking if the pipeline exists..."
                 PIPELINE_EXISTS=$(curl -s -X GET \
                   "https://app.harness.io/pipeline/api/pipelines/$pipeline_identifier?accountIdentifier=$account_id&orgIdentifier=$org_id&projectIdentifier=$project_id&branch=main" \
                   -H "Load-From-Cache: false" \
                   -H "x-api-key: $HARNESS_API_KEY" | jq -r '.status')
                 if [ "$PIPELINE_EXISTS" == "SUCCESS" ]; then
                   echo "Pipeline exists. No further action required."
                   continue
                 else
                   echo "Pipeline does not exist. Creating a new pipeline..."
                   curl -i -X POST \
                     "https://app.harness.io/pipeline/api/pipelines/import?accountIdentifier=$account_id&orgIdentifier=$org_id&projectIdentifier=$project_id&connectorRef=account.PlatformEngineeringGithubCloud&repoName=${{ github.event.repository.name }}&branch=main&filePath=$file&isForceImport=true&isHarnessCodeRepo=true" \
                     -H "Content-Type: application/yaml" \
                     -H "x-api-key: $HARNESS_API_KEY" \
                     --data-binary "@$file"
                 fi
               else
                 echo "Running on a feature branch..."
                 PIPELINE_EXISTS=$(curl -s -X GET \
                   "https://app.harness.io/pipeline/api/pipelines/$pipeline_identifier?accountIdentifier=$account_id&orgIdentifier=$org_id&projectIdentifier=$project_id&branch=$GITHUB_REF_NAME" \
                   -H "Load-From-Cache: false" \
                   -H "x-api-key: $HARNESS_API_KEY" | jq -r '.status')
                 echo $PIPELINE_EXISTS
                 if [ "$PIPELINE_EXISTS" == "SUCCESS" ]; then
                   echo "Pipeline exists. No further action required."
                   continue
                 else
                   echo "Pipeline does not exist. Creating a new Pipeline with versionLabel $sanitized_branch_name."
                   curl --verbose -i -X POST \
                     "https://app.harness.io/pipeline/api/pipelines/import?accountIdentifier=$account_id&orgIdentifier=$org_id&projectIdentifier=$project_id&connectorRef=account.PlatformEngineeringGithubCloud&repoName=${{ github.event.repository.name }}&branch=$GITHUB_REF_NAME&filePath=$file" \
                     -H "Content-Type: application/yaml" \
                     -H "x-api-key: $HARNESS_API_KEY" \
                     --data-binary "@$file"
                 fi
               fi
             done
   ```

2. Create the Harness Terraform pipeline as `.harness/deploy_terraform.yml`. Replace the `domain` and `appci` variables with your actual values:

   ```yaml
   ---
   pipeline:
     name: %DOMAIN%_%APPCI%_terraform_deploy
     identifier: %DOMAIN%_%APPCI%_terraform_deploy
     projectIdentifier: %APPCI%
     orgIdentifier: %DOMAIN%
     template:
       templateRef: account.terraform_deploy
       versionLabel: STABLE
       gitBranch: STABLE
       templateInputs:
         variables:
           - name: repo_name
             type: String
             value: <+input>.default(ual.iac-aws-dxo)
           - name: connector_reference
             type: String
             value: <+input>.default(account.ualiacawsdxo)
           - name: environment
             type: String
             value: <+input>.default(dev).allowedValues(dev,qa,stg,prd)
           - name: terraform_tfvars
             type: String
             value: <+input>.default(none)
   ```

3. Create an `iac_tf/pipeline_input.json` file with the following contents, replacing all values with your actual values:

   ```json
   {
     "environments": {
       "dev": {
         "domain": "%DOMAIN%",
         "appci": "%APPCI%",
         "account_id": "%AWS_ACCOUNT%",
         "region": "%PRIMARY_DEPLOYMENT_REGION%",
         "email_distribution": "%TEAM_EMAIL_DISTRO%"
       }
     }
   }
   ```

4. The final repository structure should look like this:

   ```
   .
   ├── .github
   │   └── workflows
   │       └── harness-pipeline-sync.yml
   ├── .harness
   │   └── deploy_terraform.yml
   └── iac_tf
       └── pipeline_input.json

   5 directories, 3 files
   ```

### Step 3: Select and Configure an `auto.tfvars` Template

Each module includes a sample `auto.tfvars` template to define your infrastructure. Copy the template for your desired resource (e.g., EKS cluster) and customize the variables. Only permitted variables are exposed to ensure security and compliance.

**Example `auto.tfvars` for EKS Module**:

```hcl
# File: environments/dev.tfvars
deploy_eks = {
  common = {
    env                  = "dev"                     # Environment (dev, qa, stg, prd)
    is_micro_aws_account = true                     # Indicates micro-account usage
    tech_area            = "OperationsTechnology"   # Business or tech area
    app_ci               = "dxo"                    # Application identifier
    region               = "us-east-1"              # AWS region
    selected_azs         = ["us-east-1a", "us-east-1c", "us-east-1d"] # Availability zones
  }
  eks_config = {
    create       = true                            # Enable cluster creation
    cluster_name = "[your-cluster-name]"           # Unique EKS cluster name
    eks_managed_node_groups = {
      demo = {
        node_version   = "1.32"                   # Kubernetes version
        instance_types = ["m5.xlarge"]            # EC2 instance types
        min_size       = 2                        # Minimum nodes
        max_size       = 10                       # Maximum nodes
        desired_size   = 2                        # Desired nodes
      }
    }
  }
}
```

**Instructions**:
- Copy the template from `modules/[module-name]/examples/` and save it in the iac_tf directory. The folder convention should be as follows: `iac_tf/%module_name%/%service_name%/%environment%/auto.tfvars`.
- Customize variables like `cluster_name`, ensuring they comply with naming conventions in the module’s `README.md`.
- Save and commit the file to your repository branch.

### Step 4: Set Up the Harness Pipeline

Our Harness pipeline automates Terraform commands (`init`, `plan`, `apply`) and integrates Wiz IaC scans. The naming of the new Harness pipeline will be as follows: `%DOMAIN%_%APPCI%_terraform_deploy` and is created automatically via the GH action created in the previous step Access the pipeline in your Harness project and provide the following inputs:

- **Repo_Name**: Name of the GitHub repository (e.g., `[your-iac-repo-name]`).
- **Connector_Reference**: Harness Connector for cloning the repository.
- **Environment**: Deployment environment (e.g., `dev`, `qa`, `stg`, `prd`).
- **Terraform_tfvars**: Path to your `auto.tfvars` file (e.g., `iac_tf/%module_name%/%service_name%/%environment%/auto.tfvars`).

**Example Pipeline Input (YAML for reference)**:

```yaml
inputSet:
  repo_name: "[your-iac-repo-name]"
  connector_reference: "[harness-connector-id]"
  environment: "dev"
  terraform_tfvars: "iac_tf/%module_name%/%service_name%/%environment%/auto.tfvars"
```

**Instructions**:
- In Harness, navigate to your newly created Terraform pipeline, select “Run Pipeline,” and enter the inputs.
- The pipeline displays the Terraform plan, applies changes, and shows Wiz scan results. Check https://wiz.ual.com for detailed scan reports.

### Step 5: Monitor and Validate Deployment

- **Pipeline Output**: Review the Terraform plan and apply logs in Harness for created or modified resources.
- **Wiz IaC Scans**: Our modules are pre-scanned for vulnerabilities, so expect clean results. If issues arise, view details in WIZ (https://wiz.ual.com) or contact Platform Engineering.
- **State Management**: The pipeline automatically stores state files in an AWS S3 bucket with versioning, least-privilege policies, and cross-region replication. No configuration is needed.

### Step 6: Modify or Delete Resources

To update resources, edit the `auto.tfvars` file (e.g., change `desired_size` or add node groups) and rerun the pipeline. To delete resources, set `create = false` in the template:

```hcl
deploy_eks = {
  eks_config = {
    create = false
    # Other fields unchanged
  }
}
```

The pipeline’s `terraform plan` and `apply` steps will remove the resources.

### Step 7: Explore Advanced Features

- **Module Versioning**: Modules are versioned (e.g., `v1.2.3`) in their respective GitHub repositories. Check `README.md` for version details and upgrade instructions.
- **Future Raw HCL Support**: We plan to add raw HCL support for advanced use cases. Monitor the changelog for updates.

## Best Practices

- **Use Provided Templates**: Use the existing `auto.tfvars` templates to ensure compliance and avoid errors. Copy the relevant module template into your repository and update the required variables.
- **Branch Management**: Version control all `auto.tfvars` files for traceability. Pipeline runs against a feature branch of `auto.tfvars` will only result in a pull request in GitHub against your main branch. All Terraform `apply` activities must come from the main branch, which should be secured and always represent the state of your environment.
- **Review Wiz Scans**: Regularly check scan results to maintain security standards. Security may fail pipeline executions for security-related issues. If the Wiz scan step fails, review the identified findings.
- **Engage with Platform Engineering**: Contact Platform Engineering, @Dinel, Nick, or @Brown, Josiah for support or custom module requests.

## Troubleshooting

- **Pipeline Errors**: Check Harness logs for Terraform or Wiz scan errors. Common issues include invalid `auto.tfvars` syntax or Wiz-related findings.
- **Module Issues**: Refer to the module’s `README.md` for variable requirements or contact Platform Engineering.


We welcome feedback to improve this pipeline. Share your suggestions to help us enhance the experience for all teams.