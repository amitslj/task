# Introduction to Terraform and Platform Engineering Terraform Standards

## Introduction

**Terraform**, developed by HashiCorp since 2014, is the de facto standard for Infrastructure as Code (IaC) in modern platform engineering. This open-source tool empowers platform engineers, developers, and DevOps teams to automate infrastructure provisioning with consistency, scalability, and governance across diverse environments. By codifying infrastructure in version-controlled configuration files, Terraform enables peer reviews, CI/CD integration, and compliance with enterprise standards. This document is designed for platform engineers and development teams looking to adopt Terraform for managing multi-cloud, hybrid, or on-premises infrastructure, aligning with our organization's goal of enabling self-service infrastructure while maintaining centralized control.

## What is Terraform?

Terraform is an open-source IaC tool that allows users to define, provision, and manage infrastructure resources across multiple cloud providers (e.g., AWS, Azure, Google Cloud), SaaS platforms, and on-premises environments using a declarative configuration language called HashiCorp Configuration Language (HCL). Unlike manual provisioning, Terraform treats infrastructure as code, enabling version control, repeatability, and automation. It supports enterprise needs by providing governance through reusable modules, state management, and integration with tools like Terraform Cloud for team collaboration.

For example, a platform engineering team can use Terraform to define an AWS VPC, an Azure Kubernetes cluster, or a VMware virtual machine in a single project, ensuring consistent deployments across environments. Terraform’s maturity and widespread adoption make it a cornerstone for building scalable, self-service infrastructure platforms.

## What are the Basic Terraform Steps?

Terraform automates infrastructure provisioning and management through the following key steps:

- **Write Configurations**: Users create `.tf` files in HCL to define resources (e.g., virtual machines, networks, databases) and their configurations. Below is an example of provisioning an AWS S3 bucket:

```hcl
provider "aws" {
  region = "us-east-1"
}
resource "aws_s3_bucket" "example" {
  bucket = "my-unique-bucket-name"
  acl    = "private"
}
```

- **Initialize**: Run `terraform init` to set up the working directory with necessary plugins for the target provider (e.g., AWS).
- **Plan**: Execute `terraform plan` to preview changes, generating an execution plan showing what resources will be created, modified, or destroyed.
- **Apply**: Run `terraform apply` to provision or update resources based on the plan, ensuring the infrastructure matches the desired state.
- **Manage**: Use commands like `terraform destroy` to remove resources or `terraform state` to manage the state file, which tracks the current infrastructure state. Additional commands like `terraform validate` check syntax, and `terraform fmt` standardizes code formatting for maintainability.

The `terraform state` file is also critical, mapping configurations to real-world resources. For security, state should be stored in a remote backend (e.g., AWS S3 with encryption) to prevent exposure and enable team collaboration. Terraform supports modular configurations for reusability and integrates with CI/CD pipelines (e.g., Harness) for automated deployments, making it ideal for platform engineering workflows.

## Why We Prefer Terraform Over CloudFormation

AWS CloudFormation is an IaC tool specific to AWS, using JSON or YAML to define resources. While effective for AWS-centric workflows, we prefer Terraform for the following reasons:

| Reason | Terraform Advantage |
|--------|--------------------|
| **Broader Support** | Terraform supports multiple cloud providers, SaaS vendors, and tools (e.g., AWS, Azure, GCP, Kubernetes, Helm, Kong Konnect, VMware), enabling unified management of hybrid or multi-cloud environments. For example, Terraform can manage an AWS EKS cluster and a GCP Kubernetes cluster in one project, whereas CloudFormation is limited to AWS. This allows us to write comprehensive modules supporting our diverse technology stacks, such as an EKS module that bootstraps security and observability tooling via Helm. |
| **Declarative Simplicity** | Terraform’s HCL is more concise and readable than CloudFormation’s JSON/YAML, reducing complexity. Our custom templating approach further simplifies HCL, enabling teams to use Terraform without deep expertise. |
| **Community and Ecosystem** | Terraform’s open-source nature fosters a large community, extensive provider support, and reusable modules via the Terraform Registry. This reduces development time compared to CloudFormation’s proprietary ecosystem. For instance, a VPC module from the Registry can be deployed in hours, versus days for custom CloudFormation templates. |
| **State Management** | Terraform’s state file provides a clear view of infrastructure, with robust tools for state manipulation and remote storage (e.g., S3, Terraform Cloud). CloudFormation’s stack-based approach is less flexible for complex updates. |
| **Modularity and Reusability** | Terraform’s modules allow parameterized, reusable configurations, simplifying large-scale infrastructure management compared to CloudFormation’s rigid stack templates. |
| **Tool Integration** | Terraform integrates seamlessly with tools like Ansible for configuration management, Packer for image building, and Vault for secrets, creating a unified DevOps ecosystem that CloudFormation cannot match. |

While CloudFormation integrates deeply with AWS, Terraform’s cross-platform versatility, simpler syntax, and community-driven ecosystem make it our preferred choice for managing diverse, evolving infrastructure.

## What is a Terraform Module?

A Terraform module is a reusable, self-contained set of Terraform configurations written in HCL that defines a collection of infrastructure resources (e.g., AWS VPC, EKS cluster). Modules encapsulate complex logic, exposing input variables and outputs to simplify infrastructure management while enforcing enterprise security and compliance standards. For example, a module can hard-code mandatory encryption settings while allowing teams to customize only permitted variables like instance size.

### Example Module (VPC)

```hcl
# modules/vpc/main.tf
variable "cidr_block" { type = string }
resource "aws_vpc" "main" {
  cidr_block = var.cidr_block
}
output "vpc_id" { value = aws_vpc.main.id }
```

### Usage

```hcl
module "my_vpc" {
  source      = "./modules/vpc"
  cidr_block  = "10.0.0.0/16"
}
```

Modules are versioned (e.g., v1.2.3) and sourced from our Platform Engineering-managed Git repository, the Terraform Registry, or local paths. They promote modularity, consistency, and reusability, reducing repetitive HCL while ensuring compliance with security policies (e.g., encryption, least-privilege access). In our organization, modules are reviewed and maintained to enforce standards, enabling self-service infrastructure for development teams.

## Next Steps

Start using Terraform by exploring our Platform Engineering Terraform documentation. Review [Our Unique Approach to Terraform](our_approach.md) next to understand the specifics of the Platform Engineering Terraform implementation approach.