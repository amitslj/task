# Our Unique Approach to Terraform

## Overview

Our Terraform solution is designed to empower newcomers and teams adopting Infrastructure as Code (IaC) without requiring deep knowledge of HashiCorp Configuration Language (HCL) or Terraform workflows. By prioritizing simplicity, abstraction, and automation, our pipeline and modules enable teams to deploy secure, compliant infrastructure across AWS, Azure, GCP, Kubernetes, and on-premises environments in minutes, regardless of prior Terraform experience. Integrated with Harness pipeline templates, our solution ensures quality automation, robust security, and accessibility for all skill levels, aligning with platform engineering goals of enabling self-service infrastructure while maintaining centralized governance.

## Guiding Principles

Our Terraform solution is built on the following principles to ensure consistency, security, and developer agility:

- **Modularity and Reusability**: Develop reusable Terraform modules (e.g., for AWS VPCs, EKS clusters, Helm deployments) stored in a private GitHub repository to promote consistency and eliminate redundant HCL coding.
- **Automated Variable Management**: Leverage `auto.tfvars` files to automate environment-specific variable inputs, minimizing manual HCL edits and reducing errors.
- **Secure State Management**: Store Terraform state files in an AWS S3 backend with regional replication and segmentation for scalability and security.
- **Multi-Cloud Flexibility**: Support deployments across AWS, Azure, GCP, Kubernetes, and on-premises environments, surpassing the AWS-specific limitations of CloudFormation.
- **Pipeline Automation**: Integrate with Platform Engineering-supported Harness pipeline templates to streamline Terraform workflows, removing the need for teams to develop custom pipelines.
- **Security First**: Embed Wiz IaC security scans in pipelines to validate Terraform code and ensure compliance with enterprise security standards.
- **Standardized Governance**: Enforce standardized patterns via Platform Engineering-supported Terraform modules to ensure consistency and compliance.
- **Developer Agility**: Simplify workflows by abstracting complex HCL in modules, automating inputs, and providing clear pipeline outputs for enhanced usability.

## Core Components of Our Design

### Module-Based Simplicity

We provide reusable Terraform modules (e.g., for AWS S3, VPCs, EKS clusters, ECS clusters, Kong Gateway) stored in private GitHub repositories. These modules abstract complex HCL, requiring only simple `auto.tfvars` inputs—no HCL knowledge needed. Each module includes documentation detailing available variables, their permitted values, and default settings to ensure compliance with security and governance standards.

#### Example auto.tfvars for EKS Module

```hcl
# Configuration for provisioning a compliant EKS cluster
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
    cluster_name = "acmedev"                      # EKS cluster name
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

Our modules consume these inputs and orchestrate all required sub-modules, handling versioning and dependencies transparently. Only permitted variables are exposed, ensuring security (e.g., encryption, least-privilege access) while keeping inputs minimal and mostly optional.

### Simple Pipeline-Driven Automation

Our Harness pipeline automates Terraform workflows (`terraform init`, `plan`, `apply`, and IaC scans) with minimal user input. Teams provide only four inputs:

- **Repo_Name**: Name of the GitHub repository containing the `auto.tfvars` template.
- **Connector_Reference**: Harness Connector for cloning the repository.
- **Environment**: Deployment environment (dev, qa, stg, prd).
- **Terraform_tfvars**: Path to the `auto.tfvars` file.

#### Example Harness Pipeline Input

![Harness Pipeline Input](assets/image-20250724-163506.png)

The pipeline provides clear outputs (e.g., plan details, resource status) and integrates with our modules to ensure consistent, error-free deployments.

### Secure State Management

Terraform state management is handled transparently by our pipeline, eliminating the need for users to configure backends. Key features include:

- **Segmentation**: State files are segmented by resource, SDLC environment (dev, qa, stg, prd), and AWS account to ensure scalability and isolation. For example, each EKS cluster has a dedicated state file.
- **S3 Backend**: State files are stored in an AWS S3 bucket configured with:
  - Versioning for recovery.
  - Least-privilege bucket policies.
  - Cross-region replication to a backup bucket for disaster recovery.
- **Automation**: The pipeline automatically configures the S3 backend, aligning with best practices with no user input.
- **AWS Authentication**: The pipeline leverages AWS IAM roles for secure authentication, avoiding the need for users to manage auth-related configuration.

### Built-in Wiz IaC Scans

Our pipelines integrate Wiz IaC scanning to detect vulnerabilities in Terraform configurations. Scan results are displayed via console logs and a link to the Wiz dashboard. Since our modules are pre-scanned and remediated before release, pipeline executions typically yield clean results. The scanning step is included for compliance and comprehensive security coverage.

### No Terraform Destroy Step

To delete resources, set `create = false` in the `auto.tfvars` template (e.g., `deploy_eks.eks_config.create = false`). The pipeline’s `terraform plan` and `apply` steps will remove all associated resources, simplifying resource cleanup without a dedicated `terraform destroy` command.

## Why Our Terraform Pipeline Uses Templating Instead of Raw HCL

Our Terraform pipeline prioritizes simplicity and accessibility by supporting a templating approach with `auto.tfvars` files rather than raw HCL. This design choice abstracts complex HCL syntax, enabling teams with minimal Terraform expertise to deploy secure, compliant infrastructure in minutes. By using pre-validated, Platform Engineering-managed modules and simplified variable inputs, we reduce errors, enforce enterprise governance, and ensure security standards (e.g., encryption, least-privilege access) without requiring deep HCL knowledge. Raw HCL support is not currently offered to maintain consistency, streamline onboarding, and prevent misconfigurations, allowing all teams to focus on deployment outcomes rather than coding intricacies. We are actively exploring support for raw HCL in the future to accommodate advanced use cases. Teams should stay tuned for updates on this enhancement.