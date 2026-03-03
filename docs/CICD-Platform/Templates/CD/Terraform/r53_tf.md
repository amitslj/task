# Route 53 Setup

This documentation provides guidance on creating Route 53 CNAME Records and Health checks.

## Steps to create Route 53 pipeline

- Log in to the specific project on Harness.

<br>

![Project](media/project.PNG)

<br>

- Click on 'pipelines' and create a pipeline.

<br>

![Create Pipeline](media/cpipe.png)

<br>

- Provide the name of the pipeline and click on Start. Click on add stage and use the template.

<br>

![Use Template](media/uset.png)

<br>

- For setting up Route 53, use stage template stgt-cd-Route53-CNAME-ECS. Select the template and click on use template.

<br>

![Route53 Template](media/stgr53temp.png)

<br>

- Provide the name of the stage and click on set up stage and save.

<br>

![Setup Stage](media/setupstage.png)

<br>

## Steps to run Route 53 pipeline

- Open the Route53 pipeline and click on run.

## Stage Variables :

1. Actions
   * **Create Lambda Exec Role:** Run the pipeline by selecting Create Lambda Exec Role. This will create an IAM Role that would be common for AppCI per region. (This should be a one-time creation for AppCI per region). Once the IAM Role is created, we can utilize the created IAM role in the next steps by using a data block.
   * **Destroy Lambda Exec Role:** Run the pipeline by selecting “Destroy Lambda Exec Role”. This will delete the IAM role which is already created.
   * **Apply:** Run the pipeline by selecting the action as “Apply”. This will create Route53 CNAME Records and Health checks.<br>
  **NOTE: The Apply action will only work if the lambda exec role has already been created. Therefore, to create the Route53 CNAME Records and Health checks, you need to have the Lambda exec role already created. If you do not have the Lambda exec role already created, then you will need to first select "<ins>Create Lambda Exec Role</ins>" in the action menu. Once the Lambda exec role is created, you can then select "<ins>Apply</ins>" to create the Route53 CNAME Records and Health checks.**
   * **Destroy:** Run the pipeline by selecting the action as “Destroy”. This will delete Route53 CNAME Records and Health checks.

<br>

![Alt text](media/stage_var_r53.PNG)

<br>

1. **Region:** Select the region and provide the specific region (us-east-1, us-east-2) where you want to create the infra.
2. **Path:** Provide the health path according to your configuration (e.g., health).
3. **Retention in days:** Choose the value accordingly as per the requirement.
4. **Record Set Weight:** Choose the record set weight accordingly as per requirement.
6. **AlertHealthCheckEmailLevel1:** Need to pass email id to get health check alerts.
5. **Service name:** Provide the service name.
7. **Security group id:** Select the Security group id based on the region of deployment.
8. **Record name:** Provide the same CNAME record name (without domain name) e.g., "odms-api".
9. **TTL:** provide any needed value (e.g., 60, it's in seconds).
10. **Specify Environment:** Select the environment you want to deploy (dev, qa, stage, prod)
11. **Specify Infrastructure:** Select the Infrastructure as S3/infra-eks.
12. And click on Run pipeline.

**Refer to the below screenshots**

<br>


![Alt text](media/r53_input.PNG)

## SNS Topic:

* **KMS Master Key:** : AWS KMS combines secure, highly available hardware and software to provide a key management system scaled for the cloud. When you use Amazon SNS with AWS KMS, the data keys that encrypt your message data are also encrypted and stored with the data they protect.
<br>

* **Server-side encryption (SSE)** Lets you store sensitive data in encrypted topics by protecting the contents of messages in **Amazon SNS topics** using keys managed in AWS Key Management Service (AWS KMS).
<br>

* **SSE** : Encrypts messages as soon as Amazon SNS receives them. The messages are stored in encrypted form, and only decrypted when they are sent.
<br>

* The AWS managed KMS for Amazon SNS (Default) **alias/aws/sns** is selected by default.
<br>

* The AWS managed KMS for Amazon SNS for a topic, AWS KMS creates the AWS managed KMS for Amazon SNS.
<br>

* The first time you use the Publish action on a topic with SSE enabled, AWS KMS creates the AWS managed KMS for Amazon SNS.
<br>

**SNS Policy:** 
<br>

**Enforce encryption of data in transit:**

1. It's possible, but not recommended, to publish messages that are not encrypted during transit by using HTTP. However, when a topic is encrypted at rest using AWS KMS, it is required to use HTTPS for publishing messages to ensure encryption both at rest and in transit. While the topic does not automatically reject HTTP messages, using HTTPS is necessary to maintain the security standards.
<br>

2. AWS recommends that you use HTTPS instead of HTTP. When you use HTTPS, messages are automatically encrypted during transit, even if the SNS topic itself isn't encrypted. Without HTTPS, a network-based attacker can eavesdrop on network traffic or manipulate it using an attack such as man-in-the-middle.
<br>

3. To enforce only encrypted connections over HTTPS, add the **aws:SecureTransport** condition in the IAM policy that's attached to unencrypted SNS topics. This forces message publishers to use HTTPS instead of HTTP. You can use the following example policy as a guide:
<br>

4. **example policy**
<br>
{
  "Id": "ExamplePolicy",
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AllowPublishThroughSSLOnly",
      "Action": "SNS:Publish",
      "Effect": "Deny",
      "Resource": [
        "arn:aws:sns:us-east-1:1234567890:test-topic"
      ],
      "Condition": {
        "Bool": {
          "aws:SecureTransport": false
        }
      },
      "Principal": "*"
    }
  ]
}
<br>

## References & Changelog

- Rouet53 creation template link :
 [Rouet53](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdRoute53CNAMEECS/template-studio/Stage/?branch=main&versionLabel=v0.0.5)


## Release Notes
[Harness Template Location](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdRoute53CNAMEECS/template-studio/Stage/?branch=main&versionLabel=v0.0.5)

<details>


  <summary>### v0.0.5 (STABLE)</summary>

  <b>#### SNS wiz fix </b><br>
  * Route 53 template <br>

</details>