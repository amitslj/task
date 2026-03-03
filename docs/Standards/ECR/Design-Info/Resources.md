# Resources Information

## Centralized Public-to-Private ECR Image Management and Downstream Replication with Observability 

### Overview
This document outlines the resources/components used for securely pulling images from Public Amazon ECR, scanning them, and distributing to downstream AWS accounts using a centralized private ECR system. The solution includes custom authentication, observability via Dynatrace, and automated resource provisioning and automated failover using custom domain through Route53.

-  **Pull-through cache** for efficient and secure image fetching
- **Custom domain** via ALB and Route 53 for private image pull access
- Rotating authentication tokens via AWS Secrets Manager and Lambda
- Continuous health monitoring with a heartbeat Lambda
- Image Scanning with Wiz
- Replication to downstream AWS accounts
- Monitoring and observability using Dynatrace
- Automatic ECR region failover using Route53
- Dynatrace API connection creation with API token for sending the ECR Events to Dynatrace (without Firehose subscription)


## Workflow Overview

### Pulling Public Images into a Central Private ECR
  We start by creating a private ECR repository in a centralized AWS account (“Central PCR Account”) using cloudformation stack. This private repository 
  uses a pull-through cache rule, which means it can automatically fetch images from Public ECR (like public.ecr.aws/datadog/agent) and cache them 
  locally.Engineers can now reference this central repository instead of directly hitting Public ECR, this improves speed, security and control.
  
### Exposing ECR with a Custom Domain
  To simplify access, we’ve set up a custom domain (e.g., **us-east-1.ecr.stg.evd.aws.ual.com**) that maps to the private ECR repository
  by placing an Application Load Balancer (ALB) in front of the ECR endpoint URI, Creating a Route 53 DNS record that points the domain to 
  the ALB with enforces HTTPS-only connections, ensuring secure traffic.

### Handling ECR Authentication with Rotating Tokens
  Pulling from ECR requires a login token that expires for every 12 hours. We store this token securely in AWS Secrets Manager. A Lambda function 
  automatically generates a new token every 8 hours and updates the secret. This way, downstream services i.e. ECS (for now) always get a fresh login 
  token to access the private repo.

### Monitoring Repository Access and Health
  To make sure image pulls don’t break silently, we have a “heartbeat” Lambda function. Every 5 minutes, it tries to pull a known image 
  (**region**.ecr.**environment**.evd.aws.ual.com/heartbeatcheck/aws-observability/aws-for-fluent-bit:latest) using the current 
  token. If it encounters issues like 403 Unauthorized errors, it immediately triggers the token rotation Lambda to get a new token. This ensures that 
  login issues are fixed before it escalated or anyone even notices.

### Scanning Pulled Images for Vulnerabilities
  Once the image is pulled into the private ECR (Central PCR account), it goes through a security scan using  Wiz. If the scan finds no critical or high 
  vulnerabilities, the image is marked as safe to share. If vulnerabilities are found, the image is blocked from moving further — and a security team can 
  be notified. Based on the further approval image can be pushed to downstream accounts.

### Pushing Images to Downstream AWS Accounts
  For non-vulnerable/approved images, we automatically push them to downstream AWS accounts. Before pushing, the system checks if the destination 
  repository already exists. If not, it creates it with the right name and permissions then the image (with its tag) is pushed to each target account’s ECR.

### Monitoring with Dynatrace
  We have integrated this entire setup with Dynatrace for observability. It monitors, Lambda errors or failures (e.g., heartbeat or token issues), ECR 
  metrics like image pulls, failures and alerts for token problems or scan failure.


