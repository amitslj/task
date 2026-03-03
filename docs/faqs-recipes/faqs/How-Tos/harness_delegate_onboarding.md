---
title: Harness Delegate Onboarding
tags:
  - Harness
  - Delegates
  - IDP
---

# Harness Delegate Onboarding

This document describes step-by-step instructions on how to onboard Harness delegates with configuration profiles using the developer portal workflows in Harness. It is possible to add new delegate configuration profile or edit an existing profile using this workflow. If there is a need to create various configuration profiles of the delegates, and not work with only one single delegates, this document provides the steps to accomplish. This addresses use-cases wherein there is a necessity to create various configuration profiles based on the tools/libraries/software that are required to run the tasks in the CICD pipelines. For example, it is possible to create a bare minimum default configuration profile with a set of tools/software installed via the init-script and have additional configuration profiles for other specific tasks for instances AWS profile for performing tasks in AWS infra, Terraform profile to add infra-as-code related libraries and so on and so forth.

## Step-by-step guide

1. Navigate to [harness delegate onboarding developer portal](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/idp/create/templates/default/delegate-onboarding-automation)

2. Choose from the drop down, the TechArea for which the harness delegate need to be onboarded/modified

![Step 2](../images/delegate_onboarding_1.png)

3.Click on 'Add Item' under profile details

![Step 3](../images/delegate_onboarding_2.png)

4.Enter profile name, select the environment from the drop down (nonprod,stage,prod) and click on choose file to attach the profile init-script.sh file

![Step 4](../images/delegate_onboarding_3.png)

??? "Expand to view sample init-script.sh file"

    === ":fontawesome-brands-github:{ .github } init-script.sh"
        ```sh
            echo "TechArea: Airportops"
            echo "Env: NONPROD"
            echo "Profile: default"

            #mandatory commands
            #microdnf install yum -y
            #microdnf update
            #repository settings
            rm -rf /etc/yum.repos.d/*.repo
            cat > /etc/yum.repos.d/jfrog.repo <<'CAT'
 
            [ubi-8-baseos-rpms]
            name = Red Hat Universal Base Image 8 (RPMs) - BaseOS
            baseurl = https://{{ART_USER}}:{{ART_TOKEN}}@artifactorycloud.ual.com/artifactory/r-redhat-ubi/ubi8/8/$basearch/baseos/os
            enabled = 1
            #gpgkey = file:///etc/pki/rpm-gpg/RPM-GPG-KEY-redhat-release
            gpgcheck = 1
 
            [ubi-8-baseos-debug-rpms]
            name = Red Hat Universal Base Image 8 (Debug RPMs) - BaseOS
            baseurl = https://{{ART_USER}}:{{ART_TOKEN}}@artifactorycloud.ual.com/artifactory/r-redhat-ubi/ubi8/8/$basearch/baseos/debug
            enabled = 0
            #gpgkey = file:///etc/pki/rpm-gpg/RPM-GPG-KEY-redhat-release
            gpgcheck = 1
 
            [ubi-8-baseos-source]
            name = Red Hat Universal Base Image 8 (Source RPMs) - BaseOS
            baseurl = https://{{ART_USER}}:{{ART_TOKEN}}@artifactorycloud.ual.com/artifactory/r-redhat-ubi/ubi8/8/$basearch/baseos/source/SRPMS
            enabled = 0
            #gpgkey = file:///etc/pki/rpm-gpg/RPM-GPG-KEY-redhat-release
            gpgcheck = 1
            
            [ubi-8-appstream-rpms]
            name = Red Hat Universal Base Image 8 (RPMs) - AppStream
            baseurl = https://{{ART_USER}}:{{ART_TOKEN}}@artifactorycloud.ual.com/artifactory/r-redhat-ubi/ubi8/8/$basearch/appstream/os
            enabled = 1
            #gpgkey = file:///etc/pki/rpm-gpg/RPM-GPG-KEY-redhat-release
            gpgcheck = 1
            
            [ubi-8-appstream-debug-rpms]
            name = Red Hat Universal Base Image 8 (Debug RPMs) - AppStream
            baseurl = https://{{ART_USER}}:{{ART_TOKEN}}@artifactorycloud.ual.com/artifactory/r-redhat-ubi/ubi8/8/$basearch/appstream/debug
            enabled = 0
            #gpgkey = file:///etc/pki/rpm-gpg/RPM-GPG-KEY-redhat-release
            gpgcheck = 1
            
            [ubi-8-appstream-source]
            name = Red Hat Universal Base Image 8 (Source RPMs) - AppStream
            baseurl = https://{{ART_USER}}:{{ART_TOKEN}}@artifactorycloud.ual.com/artifactory/r-redhat-ubi/ubi8/8/$basearch/appstream/source/SRPMS
            enabled = 0
            #gpgkey = file:///etc/pki/rpm-gpg/RPM-GPG-KEY-redhat-release
            gpgcheck = 1
            
            [ubi-8-codeready-builder-rpms]
            name = Red Hat Universal Base Image 8 (RPMs) - CodeReady Builder
            baseurl = https://{{ART_USER}}:{{ART_TOKEN}}@artifactorycloud.ual.com/artifactory/r-redhat-ubi/ubi8/8/$basearch/codeready-builder/os
            enabled = 1
            #gpgkey = file:///etc/pki/rpm-gpg/RPM-GPG-KEY-redhat-release
            gpgcheck = 1
            
            [ubi-8-codeready-builder]
            name = Red Hat Universal Base Image 8 (RPMs) - CodeReady Builder
            baseurl = https://{{ART_USER}}:{{ART_TOKEN}}@artifactorycloud.ual.com/artifactory/r-redhat-ubi/ubi8/8/$basearch/codeready-builder/os
            enabled = 0
            #gpgkey = file:///etc/pki/rpm-gpg/RPM-GPG-KEY-redhat-release
            gpgcheck = 1
            
            
            [ubi-8-codeready-builder-debug-rpms]
            name = Red Hat Universal Base Image 8 (Debug RPMs) - CodeReady Builder
            baseurl = https://{{ART_USER}}:{{ART_TOKEN}}@artifactorycloud.ual.com/artifactory/r-redhat-ubi/ubi8/8/$basearch/codeready-builder/debug
            enabled = 0
            #gpgkey = file:///etc/pki/rpm-gpg/RPM-GPG-KEY-redhat-release
            gpgcheck = 1
            
            [ubi-8-codeready-builder-source]
            name = Red Hat Universal Base Image 8 (Source RPMs) - CodeReady Builder
            baseurl = https://{{ART_USER}}:{{ART_TOKEN}}@artifactorycloud.ual.com/artifactory/r-redhat-ubi/ubi8/8/$basearch/codeready-builder/source/SRPMS
            enabled = 0
            #gpgkey = file:///etc/pki/rpm-gpg/RPM-GPG-KEY-redhat-release
            gpgcheck = 1
            
            CAT
            microdnf update 
            # Install common tools
            microdnf install -y ca-certificates \
            curl \
            git \
            gnupg \
            jq \
            nodejs \
            python3-pip \
            zip \
            unzip\
            wget


            echo "------- AWS-CLI-V2 -------"
            curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
            unzip awscliv2.zip
            echo "A" | ./aws/install --update

            echo "------- Terraform -------"
            curl -O -L  "https://releases.hashicorp.com/terraform/1.5.3/terraform_1.5.3_linux_amd64.zip"
            unzip terraform_1.5.3_linux_amd64.zip
            yes | mv ./terraform /usr/bin/
            rm terraform_1.5.3_linux_amd64.zip
            # Check TF install
            terraform --version

            export HELM_VERSION="3.11.2"
            curl -Lo helm.tar.gz "https://get.helm.sh/helm-v${HELM_VERSION}-linux-amd64.tar.gz"
            tar -xvf helm.tar.gz
            mv linux-amd64/helm /usr/local/bin
            rm -rf helm.tar.gz

            # Install Serverless for Lambda
            echo "------- Serverless --------"
            curl -LO "https://github.com/serverless/serverless/releases/download/v3.27.0/serverless-linux-x64"
            mv serverless-linux-x64 /usr/local/bin/serverless
            chmod +x /usr/local/bin/serverless
        ```
!!! Tip "You can add more profiles in one go"
    You may add more profiles by clicking on 'Add Item' and following Step 4 again until you are done.

5.Click on 'Next Step' and in the next screen of the workflow, review the input values you have entered previously and click on 'Create'. The next screen will show the task status of the workflow

![Step 5](../images/delegate_onboarding_4.png)

6.A PR is raised against the GitHub repo for the changes submitted. Please contact any contributor or SPOC for the TechArea to have the PR approved. Once the PR is approved and merged to main branch, delegate changes are onboarded to the Kubernetes clusters that host the harness delegates.