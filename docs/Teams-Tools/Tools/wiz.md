---
title: Wiz
tags:
  - Wiz
---

CFN snippets and documentation for how to solve Wiz Issues

For each issue solved, please document the following:
1. Make the sub section header the issue's title.
2. Link to a CFN template with an example of a remediated resource.
3. Link to AWS documentation and/or CFN documentation that explains the field/fix.
4. Provide context about how the remediation was resolved.
5. Document if there is app impact, or deployment impact.
6. Is there any cases where this would be permitted as an exception?
7. Include your name as the author for credit and questions.

## Starting Outline
[Implementation Example](Link Goes Here)

[AWS CFN Documentation](Link Goes Here)

[Additional AWS Documentation](Link Goes Here)

Author: **Author goes here**
### Remediation
### Application impact
### Exceptions
# Critical Level Vulnerabilities
## EC2 instances must have United's required security agents: Crowdstrike

# High Level Vulnerabilities
## 1a. ELBv2 Application Load Balancer should not support insecure negotiation policy
## 1b. ELBv2 Application Load Balancer should allow TLSv1.2 or higher
## 1c. Application Load Balancer (ALB) should use TLSv1.2 or higher

[Implementation Example](https://github.ual.com/OET-DevOps-Team/Infra-AUP/blob/master/CodePipelineArtifacts/CFN/lb-frontend.yaml#L234)

[EKS Implementation Example](https://github.ual.com/OET-DevOps-Team/Infra-CBA/blob/d63daa563b36634f280ed2900eb0d5f1f16b8991/KubernetesSetup/HELM/shared-alb/us-east-1/values-dev.yaml#L25)

[AWS CFN Documentation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-elasticloadbalancingv2-listener.html#cfn-elasticloadbalancingv2-listener-sslpolicy)

[AWS SSL Policy Doc](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/create-https-listener.html#describe-ssl-policies)

Author: Jim Bendoraitis
### Remediation
This remediation is related to the load balancer listeners that are setup for the app's Application Load Balancers. If we do not specify an SSL Policy to assign on the load balancer listener, then it will default to a policy which allows TLS 1.1 and TLS 1.0 - which are considered insecure negotiation policies.

In order to remediate this, set the sslpolicy field for the ALB's HTTPS listener to "ELBSecurityPolicy-TLS-1-2-Ext-2018-06".

This only applies to HTTPS listeners - HTTP listeners (Port 80) should be removed from the environments, or a security exception requested if it is part of the design as a redirect to HTTPs.

**TODO**: Include a portion about how to resolve this problem for ALBs created by EKS' ALB Ingress controller.

### EKS Remediation
At a high level, the solution is the same. You must apply the sslpolicy "ELBSecurityPolicy-TLS-1-2-Ext-2018-06" to either an NLB or ALB. 

For NLBs created by a [Service Resource](https://kubernetes.io/docs/concepts/services-networking/service/), you must add the Kubernetes annotation "service.beta.kubernetes.io/aws-load-balancer-ssl-negotiation-policy: ELBSecurityPolicy-TLS-1-2-Ext-2018-06". Most of our applications have this resource in a file named service.yaml, but it could be in any Kubernetes yaml file.

For ALBs created by a [Ingress Resource](https://kubernetes.io/docs/concepts/services-networking/ingress/), you must add the Kubernetes annotation "alb.ingress.kubernetes.io/ssl-policy: ELBSecurityPolicy-TLS-1-2-Ext-2018-06" . Most of our applications have this resource in a file named ingress.yaml, but it could be in any Kubernetes yaml file.

### Application impact
Update requires no interruption to the running load balancer's behaviors. If removing an HTTP listener, then all redirect behavior will no longer work.

If the application team does not have their web servers in their container frontends configured to support TLS 1.2, or relies on other transport protocols, then there will be rework or updates necessary for their containers.

App teams should validate connectivity behavior, redirects, and do general UAT when this change is implemented.

### Exceptions
There are not many cases where an exception would make sense, unless an HTTP listener is allowed for redirect functionality.

## 2. VM instance running unpatched operating system with Critical/High vulnerabilities released over a year ago
Author: Veeramanikandan Eswaran

### Remediation:

1. Inspect the evidence to see the affected compute group and managed VMs:
      If the compute group or the managed VMs are stale, remove them.
2. Access the VM and run the appropriate update command:
      [Amazon Linux](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/al2-live-patching.html)
      [Ubuntu](https://ubuntu.com/security/livepatch)
      [RHEL](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/7/html/kernel_administration_guide/applying_patches_with_kernel_live_patching)
      Windows - use Windows update agent
3. Update the compute instance group image to the latest version:
      If the image is public, ensure you specify the latest version.
      If the image is private, build a new and patched version.
      
### Application Impact:
The application running on the VM would get interrupted during the reboot, so checking with the application team before applying the patches on the VM is highly recommended. Also, We would recommend validating and confirming the application behavior with them after the instance is back online.

## 3. EBS Volume Is Not Encrypted
Author: Veeramanikandan Eswaran  

### Remediation:

Follow these steps to encrypt EBS at rest:

1. Login to the AWS Management Console navigate to EC2 https://console.aws.amazon.com/ec2/
2. Under 'Elastic Block Store' select 'Volumes'.
3. Select the non-encrypted instance to encrypt.
4. Click the 'Actions' button and select 'Create Snapshot'.
5. Enter the snapshot name and click 'Create Snapshot'.
6. Under 'Elastic Block Store' click 'Snapshots'.
7. Select the created snapshot and under 'Actions' click 'Copy'.
8. Mark the 'Encryption' and select the relevant key and click 'Copy'.
9. Select the new EBS snapshot.
10. Click 'Actions' and select 'Create Volume'.
11. Select the appropriate options and make sure the volume Encryption is selected (Encrypt this volume).
12. Click 'Create Volume'.
13. Select the unencrypted volume and in the 'Actions' select 'Detach Volume'.
14. Click 'Yes, Detach'.
15. Select the new encrypted EBS volume.
16. Click 'Actions' and select 'Attach Volume'.
17. In the 'Attach Volume' menu enter the EC2 instance ID and the device name for attachment.
18. Click 'Attach'.

Other Option - "Updating and Rotating an AMI with an encrypted volume in the EC2 launch template would be another option."
      
### Application Impact:
As we know, After the instance has launched and running, we can modify only the DeleteOnTermination parameter for the attached volumes without interrupting it and updating any other parameter results in instance replacement. Some application teams won't agree to replace their instances since they have to re-create the application environment on the server. The above steps would require downtime so, checking with the application team before attaching the encrypted volume to the instance is highly recommended.

## 4. ELBv2 should allow HTTPS traffic only

[Implementation Example](https://github.ual.com/OET-DevOps-Team/Infra-AUP/blob/a06ad2f47f78fbeda2b1dd3216c48be71f179c9f/CodePipelineArtifacts/CFN/lb-frontend.yaml#L221)

[EKS Implementation Example](https://github.ual.com/OET-DevOps-Team/Infra-CBA/blob/d63daa563b36634f280ed2900eb0d5f1f16b8991/KubernetesSetup/HELM/shared-alb/us-east-1/values-dev.yaml#L24)

[AWS CFN Documentation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-elasticloadbalancingv2-listener.html)

[AWS ALB Listener Doc](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-listeners.html)

Author: Malcolm Bouchee
### Remediation
This issue is related to having a Load Balancer endpoint accessible for either just HTTP or both HTTP and HTTPS . This can be resolved by having only listeners with a TLS protocol port (usually 443) that use an SSL Certificate. 

Please make sure that application teams have requested a United Airlines provided cert via Venafi and have imported that cert into Amazon Certificate Manager (ACM). Once that has been completed the arn of that newly imported cert will be used to attach it to the ALB or NLB.

### EKS Remediation
For NLBs created by a [Service Resource](https://kubernetes.io/docs/concepts/services-networking/service/), confirm that the listen-ports annotation has only port 443 configured "service.beta.kubernetes.io/aws-load-balancer-ssl-ports: '[{"HTTPS": 443}]'".  The cert arn annotation would look like "service.beta.kubernetes.io/aws-load-balancer-ssl-cert: arn:aws:acm:awsregion:awsaccountnumber:certificate/XXXX-XXX-XXXXX-XXX " with X being any character.

For ALBs created by a [Ingress Resource](https://kubernetes.io/docs/concepts/services-networking/ingress/), confirm that the listen-ports annotation has only port 443 configured "alb.ingress.kubernetes.io/listen-ports: '[{"HTTPS": 443}]'". The cert arn annotation would look like "alb.ingress.kubernetes.io/certificate-arn: arn:aws:acm:awsregion:awsaccountnumber:certificate/XXXX-XXX-XXXXX-XXX" with X being any character. 

### Application Impact:
Same as [Other ELBv2 Wiz Fixes](https://github.ual.com/SCORE-Cloud-Resources/Wiz-Remediations/blob/master/README.md#application-impact-1)
# Medium Level Vulnerabilities
## 5. S3 Bucket Not Configured With 'Block public access'
[Implementation Example](https://github.ual.com/OET-DevOps-Team/Infra-BYS/blob/master/CodePipelineCFT/codepipeline.yaml#L54)

[AWS CFN Documentation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3-bucket-publicaccessblockconfiguration.html)

[AWS S3 Blocking Public Policy Doc](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html)

Author: Aamir Hashmi
### Remediation

This remediation is related to the S3 bucket access policy that are setup for either Infrastructure and/or app's S3 buckets. If we don't specify the access control block public access on any S3 buckets, it will default to the wide open access to all the AWS users publicly - which is highly insecure.

Inorder to remediate this security issue, we'd need to add the following S3 bucket configuration properties during the declaration/defining of S3 buckets:

  PublicAccessBlockConfiguration:
    BlockPublicAcls: true
    BlockPublicPolicy: true
    IgnorePublicAcls: true
    RestrictPublicBuckets: true

### Application impact
Update requires no interruption to the S3 buckets. This remediation has already been applied and tested on one of our Infrastructure S3 buckets all the way from Dev to Prod w/o any issues. But highly recommend that the App teams should validate if they're using any of their S3 buckets for functionality purposes. For instance, notifications coming out to/from the S3 buckets upon contents adding/updating or deleting via Lambda trigger etc.

## 6a. Data stored in SQS must be encrypted with Server Side Encryption.
## 6b. Queue Server Side Encryption Disabled.
Author: Veeramanikandan Eswaran

### Remediation:

[AWS - SQS Developer Guide](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-server-side-encryption.html)

[AWS - Receive events from S3](https://aws.amazon.com/premiumsupport/knowledge-center/sqs-s3-event-notification-sse/)

[CFN reference for a KMS key creation](https://github.ual.com/OET-DevOps-Team/Infra-CPR/blob/master/Services/kms.yaml)

[CFN reference for attaching a KMS key to SQS queue](https://github.ual.com/OET-DevOps-Team/Infra-CPR/blob/master/Services/SplitFileBucket.yaml#L49)

[CFN reference for lambda execution role permission](https://github.ual.com/OET-DevOps-Team/Infra-CPR/blob/master/CodePipelineCFT/codepipeline.yaml#L820)

### Application Impact:
If you associate an encrypted queue with a Lambda function but Lambda doesn't poll for messages, add the kms:Decrypt permission to your Lambda execution role.

Note the following restrictions:
1. Your queue and the Lambda function must be in the same AWS Region.
2. An encrypted queue that uses the default key (AWS managed CMK for Amazon SQS) cannot invoke a Lambda function.

So please make sure you have encrypted the queue with the CMK (Customer Managed Key), and the lambda execution role has sufficient access to perform the required KMS actions. Also, We would recommend validating and confirming the application behavior with the application team once we have enabled the encryption at rest.

## 7a. Data stored in SNS must be encrypted with Server Side Encryption.
## 7b. SNS Topic Encryption Disabled.
Author: Veeramanikandan Eswaran

### Remediation:

[AWS - SNS Encryption Guide](https://docs.aws.amazon.com/sns/latest/dg/sns-server-side-encryption.html)

[AWS - Receive events from Cloudwatch](https://aws.amazon.com/premiumsupport/knowledge-center/cloudwatch-receive-sns-for-alarm-trigger/)

[CFN reference for a KMS Key creation](https://github.ual.com/OET-DevOps-Team/Infra-CPR/blob/master/Services/kms.yaml)

[CFN reference for a KMS Key Policy](https://github.ual.com/OET-DevOps-Team/Infra-CPR/blob/master/Services/kms.yaml#L148)

[CFN reference for attaching a KMS key to SNS Topic](https://github.ual.com/OET-DevOps-Team/Infra-CPR/blob/master/Services/SplitFileBucket.yaml#L200)

### Application Impact:
If you associate an encrypted SNS topic with a CloudWatch Alarm and it doesn't complete the action when it triggers, add the relevant kms permission to your KMS key policy.

Note the following restrictions:
1. Your queue and the Lambda function must be in the same AWS Region.
2. An encrypted SNS topic that uses the default key (AWS managed CMK for Amazon SNS) can't receive events from CloudWatch because We can't modify the key policy to the default key.

So please make sure you have encrypted the SNS with the CMK (Customer Managed Key), and the KMS key policy has sufficient access to perform the KMS actions to receive events from CloudWatch. Also, Validating and confirming the CloudWatch Alarm behavior with the application team once we have enabled the encryption at rest for an SNS topic is highly recommended.