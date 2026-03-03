# End User Document for CDR required Agent Installations

## Introduction

The EC2 UserData Modification script is intended to give the application teams with ability to download the binaries more effectively and follow the united's CDR standards of agent installations with ease. Following this approach will ensure that:

- The Applications will have new security compatible Binary Versions installed in the instances by following the mentioned one-time setup
- The Application teams need not concern with the monitoring of new binary releases or managing with updates in their CFN scripts.

This initiative has a [Shell Script](https://github.com/United-Airlines-Org/Enterprise-Platform-Engineering.Central-EC2-Userdata/blob/main/ec2-userdata-from-s3.sh) that is stored in the `[Cloudengtemplates]` bucket, which will be executed dynamically based on your environment. The shell script installs the CDR required binaries into your EC2/EKS Node group instances after you embed the below suggested infra changes into your yaml files.

The Operating Systems Supported through this approach: </br>

| OS  | S3 Folder Path  | Status |
| ------------ |---------------| -----|
| Linux         | EC2/userdata/binaries/aws-linux-2 | Completed |
| Linux-2023    | EC2/userdata/binaries/aws-linux-3 | Completed |
| Ubuntu        | EC2/userdata/binaries/ubuntu  |  In Progress |
| Graviton      | EC2/userdata/binaries/graviton | In progress |
| Windows       | TBD | TBD |

For the current Windows related agent installations, follow the (Cloud Engineering Guide) [document](https://coe.ual.com/Cloud/_layouts/15/start.aspx#/SitePages/Create%20AWS%20Linux%202%20instance%20using%20AWS%20AMIs.aspx) from the CE team.

## Agents Installed

Through the help of the [Shell Script](https://github.com/United-Airlines-Org/Enterprise-Platform-Engineering.Central-EC2-Userdata/blob/main/ec2-userdata-from-s3.sh) the following current CDR required agents are installed.

- Amazon SSM Agent
- Falcon-Sensor
- Splunk Agent
- Datadog Agent/Dynatrace OneAgent (Installs only on EC2 Instance & skips on the EKS Node Instances)

## Contacts for Support

Please send an email to [`Ace-Platform-Engineering@united.com`] for following the standard process of support. For Bugs or issues in the agents, please raise a [UserData Issues](https://github.com/United-Airlines-Org/Enterprise-Platform-Engineering.Central-EC2-Userdata/issues).

- Vijaya Naishadam [`VijayaVLB.Naishadam@united.com`]
- Karthikeyan, Gangavarapu: [`karthikeyan.gangavarapu@united.com`]
- Jim Bendoraitis [`jim.bendoraitis@united.com`]

!!! note "Note for Application Teams"

    ACE team currently works to ensure that all subsequent releases of the agents will have security compliant binaries. Instances consuming this flow should be recreated periodically, otherwise the new userdata script will not be retrieved.

## New Binaries Versions Release Strategy

- Whenever there is a new binary version released, after the POC, the final version of the shell script will be updated into the CE bucket NonProd directory location.
- After one week of the NonProd release, if there are no blockers observed from the application teams, the latest script will be pushed into the CE prod location.
- All the binary versions will be stored in the CE bucket for future references (until further disclosure).

## Pre-requisties

The logic to dynamically pull the environment specific Shell script has a pre-requisite on thw IAM role policy update & having "Environment" as a variable in the IaC sprits.  

- The IAM policy update will help to "Get" the CDR required agent versions from the S3 directory.
- The Logic mentioned in the centralized userData needs the parameter "Environment" to dynamically read application environment. The variable can be changed accordingly to your IaC requirements.

### Update the IAM Role(s) Policy

The IAM Role(s) associated with the stand-alone EC2 Instance or EKS Node group needs to be updated with the below mentioned S3 Policy:

```shell
      PolicyDocument:
        Version: 2012-10-17
        Statement:
          - Sid: GetObjectCrossAccountS3Bucket
            Effect: Allow
            Action:
              - s3:GetObject
              - s3:ListBucket
            Resource:
              - arn:aws:s3:::cloudengtemplates/*
              - arn:aws:s3:::cloudengtemplates/
```

For existing EC2 instances after the update, verify if the changes are applied to the IAM roles. The Demo IAM Role with the Instance permissions can be found at [Demo-Instance-Profile-Role](https://github.com/United-Airlines-Org/Enterprise-Platform-Engineering.Central-EC2-Userdata/blob/Demo/Instance_Role.yaml) yaml file.

### Update the Parameters Section in the CFN SCript

The below Environment parameter is necessary for smooth script execution in creating the instance

```Shell
    Parameters:  
      
      Environment:
          Type: String
          Description: Name you use for this environment
          AllowedValues: 
            - dev
            - qa
            - stg
            - prd
      ## Your remaining parameters
```
### Metadata for IMDSV2 Instances
!!! note "Information for Application Teams"

    Instance Metadata Tags are not enabled automatically in IMDSV2 instances, they need to be explicitly enabled in your IAC code

The IMDSv1 instances use to have the metada enabled all the time but the IMDSv2 versions needs an explicit metadata enablement. The Centralized userdata Solution has a dependency on the ApplicationCI, and Environment tags for the instanceswhich is used for the agent installations, specially for the SSM parameter finding for the Dynatrace installation. The metadata can be enabled as below:

```Shell
        MetadataOptions:
          HttpEndpoint: enabled
          HttpTokens: required # Enforcing IMDSv2
          HttpPutResponseHopLimit: 1
          InstanceMetadataTags: enabled
```
The CFN script reference for the IMDSV2 Instances - (YAML configuration) [https://github.com/United-Airlines-Org/Enterprise-Platform-Engineering.Central-EC2-Userdata/blob/ad0264aab7580ca86acc9a6aca2a69ae1dd59d80/instance-cfn.yaml#L158]

### Dynatrace Agent

!!! note "Note for the Observability Agent Installation"

    The observability agents are installed only onto the EC2 standalone instances and will be skipped for the EKS nodes. The EKS nodes should use `Helm Chart` for the Observability Agent Installations

The pre-requisite for the Dynatrace OneAgent installation is to have a SSM Parameter to store the Dynatrace API key with a standard naming convention - `"{APPLICATION_CI}-dynatrace-api-key"`. The Centralized userdata function utilizes the SSM parameter to decide whether to install either Dynatrce or Datadog agent. [Dynatrace SSM parameter Logic Check Link] (https://github.com/United-Airlines-Org/Enterprise-Platform-Engineering.Central-EC2-Userdata/blob/d72a24e60635291cbfa29affc5e5adfab7cd7144/ec2-userdata-from-s3.sh#L168)  
  
### Tags

The other pre-requisite is the Tagging Standards from the CE team. For more information on the Tagging process, dive into the follow [document](https://coe.ual.com/Cloud/_layouts/15/start.aspx#/Cloud%20Wiki/AWS%20Cloud%20Tagging%20Policy.aspx)

## CFN Shell Script Modification - Working CFN Script Example

Check if your CFN Userdata Section already contains the script to install agents. Remove those and include the below code:

```Shell
        UserData:
          Fn::Base64:
              
            | # Ensure this is the latest EC2 Userdata from the Platform Team
              #!/bin/bash
              ## The EC2 Instance bootstrap script to further configure the EC2 instances based on requirements.
              ##
              ## The EC2 Instance Bootstrap script logs can be found in the '/var/log/cloud-init-output.log' file.
              ## The security agents installed can be found in the format of '/tmp/dd-mm-yyyy_hr-min-ec2_user-data.log'.
              ## The file can be viewed using the 'cat' command and shows the agents installation logs.
              ## Refer to the following article to setup logging: https://aws.amazon.com/premiumsupport/knowledge-center/ec2-linux-log-user-data/
              ##
              ## Execute 'systemctl status' to see what processes are running
              ##
              #install awscli
              #sudo yum install -y awscli

              ## Logic for the Dynamic Environment selection & the Agents installation through Shell Script ##
              
              if [[ "${Environment}" = "dev" || "${Environment}" = "qa" ]]; then
              
              ## Download the custom EC2 User Data Script to install United Security & Networking related Agents on the EC2 instances
                aws s3api get-object \
                  --bucket cloudengtemplates \
                  --key EC2/userdata/scripts/nonprod/latest.sh \
                  latest.sh
                sudo bash latest.sh
              
              else
              
                aws s3api get-object \
                  --bucket cloudengtemplates \
                  --key EC2/userdata/scripts/prod/latest.sh \
                  latest.sh
                sudo bash latest.sh
              
              fi
              ## Logic Ends ##

              ## Download and run the post provisioning setup so users can use their regular ID to access for the instance instead of a key pair.
              aws s3api get-object \
                --bucket cloudengtemplates \
                --key postprovisioning/linux/v0.28/setup-pp_x86 \
                /tmp/setup-pp_x86

              chmod 755 /tmp/setup-pp_x86
              sudo /tmp/setup-pp_x86

## UPDATE THE REST OF USERDATA SECTION WITH YOUR CODE ##
```

Apply the changes and verify the changes are applied successfully. A sample script with the updated userdata section can be referred using the link - [Userdata Script Reference](https://github.com/United-Airlines-Org/Enterprise-Platform-Engineering.Central-EC2-Userdata/blob/Demo/ec2-stack/ec2-pcr-instance-stack.yaml)

## Verification of the Installed Agents

Once the script changes are incorporated and the application pipelines are deployed with the new changes, verify the agent installations using the following commands

- Log into the Instance created with the above made changes
- Navigate to the /tmp folder
- check for the file in the format of dd-mm-yy_hr-min-ec2_user-data.log
- If you "cat" the log file, all the failed/installed agents logs will be shown

More information on the Installed Agents are as shown in this [document](https://united-dt.atlassian.net/wiki/spaces/ENTERPRISE/pages/edit-v2/720372081)

### Changelog

### [`01/23/2025`]

Owners : Vijaya Naishadam [`VijayaVLB.Naishadam@united.com`]

- The Platform Engineering team released the new versions of Falcon-Sensor version `7.17` & Splunk agent version `9.2.2`
- The `If Logic` is enhanced with the Dynatrace Agent logic for facilitating the customers who migrated to Dynatrace

### [`05/09/2025`]

Owners : Vijaya Naishadam [`VijayaVLB.Naishadam@united.com`]

- The new versions of Falcon-Sensor version `7.22` & Splunk agent version `9.3.2` are relased into the centralized userdata

### [`06/11/2025`]

Owners : Vijaya Naishadam [`VijayaVLB.Naishadam@united.com`]

- A bug fix with an enhanced logic of shell script to check all the kubernetes components was released
- The new versions of Falcon-Sensor version `7.32` & Splunk agent version `9.4.2` are relased into the centralized userdata

  ### [`07/23/2025`]

Owners : Mohd Meesam [`mohd.meesam@united.com`]

- The new versions of Falcon-Sensor version `7.24` is relased into the centralized userdata
