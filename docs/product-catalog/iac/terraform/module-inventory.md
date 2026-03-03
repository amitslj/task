# Terraform Module Inventory

# Terraform Modules Documentation

## Overview

This document provides a comprehensive list of our available Terraform modules, their descriptions, and links to detailed documentation. It serves as a reference for users to understand and utilize the modules effectively.

## Available Modules

| Module Name | Description | Source Repository | Documentation |
|-------------|-------------|-------------------|---------------|
| **EKS Module** | Provisions a complete Amazon EKS (Elastic Kubernetes Service) cluster with production-ready defaults, including control plane configuration, IAM roles, VPC networking, and optional bootstrap add-ons (ALB, ExternalDNS, KEDA, Kyverno, Karpenter, Metrics Server, CSI/Secret plugins, Datadog, Dynatrace, Wiz). | [ual.tf-module-aws-eks](https://github.com/United-Airlines-Org/ual.tf-module-aws-eks) | [EKS Module Documentation](./Modules/EKS/index.md) |

## Notes

- **Module Compatibility**: Ensure modules are compatible with the Terraform version used in your projects (e.g., Terraform >= 1.3.2).
- **Testing**: All modules should be tested using `terraform test` or equivalent before release.
- **Contribution**: Follow the contribution guidelines in the repository for submitting new modules or updates.
- **Contact**: For issues or questions, contact the Platform Engineering team.

## Additional Resources

- [Terraform Introduction](./introduction-to-terraform.md)
- [Terraform Best Practices](./iac-best-practices.md)
- [Terraform Onboarding Guide](./onboarding-guide.md)
