# Risk and Mitigation Plan

## Risk assessment and Mitigation Details - AWS centralized ECR Solution

#### Risk Analysis: Custom ECR Domain with ALB vs. Native ECR Endpoint

#### Option 1: Custom ECR Domain using ALB with Route 53

#### Advantages:
Since the image pull requests use a custom domain name, teams and deployment manifests will not need to update image URLs when switching to the DR region. The failover happens transparently through DNS updates, simplifying operational management. Failover to a secondary region is managed by Harness pipelines, which automatically update Route 53 DNS records during an outage. This minimizes manual intervention in switching endpoint.
#### Disadvantages and Risks:
- #### Loss of Native IAM Authentication:
  
  - With ALB in front of ECR, native IAM-based authentication cannot be used, as IAM authentication is only supported with native ECR endpoints. This forces us to rely on token-based authentication,         which   introduces complexity and potential operational risks.
  
  - It requires token-based authentication, with tokens expiring every 12 hours. A custom Lambda function that periodically generates and distributes these tokens must handle the token renewal.

- #### Operational Overhead:

  - The custom Lambda function is responsible for generating and renewing tokens every 12 hours for 8 registries (1 for each environment per region: 4 environments × 2 regions).
  - Since these registries include vendor images, any failure in token renewal can lead to image pull failures during deployments, impacting new pod scheduling or scaling.
  - The Lambda function must be monitored closely across multiple environments to avoid token expiration, making this setup high maintenance and prone to operational risks.
  - Suppose the Lambda fails to renew the tokens or lags in doing so. In that case, production workloads can be impacted, as new pods won’t be able to pull the required images, leading to potential -        delays in deployment and scale-up operations.
- #### Increased Monitoring Requirements:
  - The Lambda function needs health checks and robust monitoring (e.g., using Amazon CloudWatch or similar tools) to ensure token renewal does not fail across environments. Alerts should be configured      to detect and mitigate potential failures before they impact production.
- #### AWS Support Uncertainty:
  - Since this solution does not use a native AWS-recommended architecture (which defaults to IAM-backed authentication), there is a potential lack of official AWS support in case of a major blocker       or incident.
 
####  Option 2: Native ECR Endpoints per Region
#### Advantages:
  - Pods can use instance profiles or Kubernetes Service Account (IRSA) to authenticate directly with ECR, eliminating the need for token-based authentication and its associated operational                overhead.
  - This setup is fully supported by AWS natively, reducing dependency on custom solutions and ensuring easier troubleshooting and assistance in case of issues.
  - ECR provides 99.9% availability and high reliability, ensuring minimal risk of image pull failures. Even during regional blips, the impact is limited to newly scheduled pods, while running             workloads remain unaffected due to local image caching.
#### Disadvantages and Risks:
- #### Regional Failover Requires Manual Intervention:
  - Native ECR endpoints are region-specific, meaning that if a region experiences downtime, failover to another region is not automatic and requires manual reconfiguration of the image pull               process or DNS changes.
  - This manual intervention can potentially increase recovery time during a regional failure, depending on the efficiency of the failover process.
- #### Blips During Regional Outages:
  - In the case of an ECR blip or temporary outage, only newly scheduled or scaling pods will be affected because they won’t be able to pull the necessary images.
  - Existing pods already running won’t experience downtime because container images are locally cached, limiting the impact and making it contained and minimal.
 
#### Recommendation: Opt for a Native ECR Endpoint with Manual Failover
- Based on the pros and cons of the 2 options listed above, using native ECR endpoints is the safer and more reliable option. The risks associated with the custom ECR domain, such as token renewal       issues, high operational overhead, and uncertain AWS support, outweigh the benefits of automatic failover.
- While native ECR endpoints require manual failover in the event of regional downtime, the impact of such downtime is minimal, as it only affects new pod image pulls, and running workloads remain       unaffected due to locally cached images.
- By leveraging native IAM authentication and mitigating the risks of manual failover through properly documented runbooks this approach provides a more secure, operationally stable, and supportable     setup with fewer points of failure.
