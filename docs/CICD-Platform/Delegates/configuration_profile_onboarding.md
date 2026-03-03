---
title: How to onboard harness delegates with configuration profiles
tags:
  - Harness
  - Delegates
---

This is a runbook describing step-by-step instructions on the onboarding of Harness Delegates with configuration profiles. By following this runbook, it is possible to create Harness delegates that act as workhorses to perform tasks in the CICD pipelines within Harness. If there is a need to create various configuration profiles of the delegates, and not work with only one single delegates, this runbook provides the steps to accomplish. This addresses use-cases wherein there is a necessity to create various configuration profiles based on the tools/libraries/software that are required to run the tasks in the CICD pipelines. For example, it is possible to create a bare minimum default configuration profile with a set of tools/software installed via the init-script and have additional configuration profiles for other specific tasks for instances AWS profile for performing tasks in AWS infra, Terraform profile to add infra-as-code related libraries and so on and so forth.

## Pre-requisite

As a pre-requisite to onboarding the configurationprofile, please note that the older images of Harness Delegate i.e. 1.x.xxxxx is based on the Debian while the new versions of the harness delegates i.e. 23.xx.xxxxx are Fedora based. As a result the init-script changes are required before onboarding the delegates. Below is the sample `init-script.sh` file for reference.

??? "Expand to view sample init-script.sh script"

    === ":fontawesome-brands-github:{ .github } init-script.sh"

       ```sh
            echo "TechArea: Customermobile-Inflight"
            echo "Env: NONPROD"
            echo "Profile: default"
            
            #mandatory commands
            microdnf install yum -y
            microdnf update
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
            yum update
            
            #Optional Commands
            
            #jq installation
            yum install jq -y
            #curl
            yum install curl -y
            #zip
            yum install zip -y
            #unzip
            yum install unzip -y
       ```

To install utilities software, use yum package manager. For other utilities like AWS CLI, Terraform, Terragrunt etc., follow the regular process of downloading the binary and moving the executable to the bin folder.

!!! Note "Harness Delegate Helm Package"

    Helm is already packaged and installed in the harness delegate image and hence it is not required to install Helm. It is found under the path /opt/harness-delegate/client-tools/helm/

Below is the OS related information of the Harness Delegate.

![Harness Delegate OS info](../Delegates/images/harness_delegate_os_info.png)

## Instructions

* Below are the step-by-step guide on onboarding the configuration profiles to the new Harness Hosting Infra EKS clusters in both primary and DR regions.
To onboard the configuration profiles to the new clusters, create and checkout a feature branch on [Harness Delegate Github Repository](https://github.com/United-Airlines-Org/Harness.Contributors.DRY-DelegateSetup).

* Under your techarea and under the 'configuration-profiles’ directory, there are environment specific directories that exist namely ‘nonprod’, ‘prod’ and ‘stage’. Within the intended environment specific directory, create a directory that represents your profile. For example, if you wish to create an ‘aws' profile under the nonprod env, create a directory called ‘aws’ under ‘nonprod’ directory and add your init-script.sh (please reference screen capture below).

![Harness Delegate Folder Structure](../Delegates/images/harness_delegate_folder_structure.png)

!!! Tip "Legacy Harness Delegate uses debian"

    A note of caution while adding init-script.sh. Legacy harness delegates use ‘Debian’ based Ubuntu Linux OS while the new versions of Harness Delegates use ‘Fedora’ based Red Hat Enterprise Linux OS. Please ensure to add Fedora based Linux commands in your init-script.sh for successful installation of the delegate. Please see Pre-requisite section above.

* Add your values-cd.yml file under values folder.

* Commit the files to the feature branch and push the branch to the origin.

* Create a Pull Request (PR) against the master branch and get it reviewed by one of the Harness Contributors. 6. Once the PR is reviewed and merged to master, it will trigger a an orchestrator Harness pipeline that will invoke the onboarding pipeline and onboard the delegates to the new infra clusters

* To test the new delegate setup in Harness pipeline(s), define the delegate selector created from Step #5 above in the pipeline stage. For example the delegate would appear as `<techArea>-<env>-<profile>-<region>-cd-ng` for non-default profiles and as `<techArea>-<env>-<region>-cd-ng` for default profile.

![Harness Delegate Version Updated](../Delegates/images/harness_delegates_updated.png)

!!! Info "Harness Delegate Profile Name"

    Please do not use lengthy profile names as the name of the delegate is restricted to total of 56 characters. The delegate name also includes techArea, env, region so please choose short profile names.

* (Optional Step) related to the above important information. If all the steps in a stage of a pipeline need to be executed in the same delegate that was picked in the first place, add a step of type ‘Shell Script’ as a very first step in the pipeline. Within the step assign a shell variable to capture the hostname something like `echo $HOSTNAME` in the optional configuration of the ‘Shell Script’ step, add a Script Output Variables as shown in the below snapshot.

![Harness Delegate Hostname](../Delegates/images/harness_delegate_hostname.png)

* In the subsequent pipeline steps, configure the delegate selector to use pipeline variables expression `<+pipeline.stages.sample.spec.execution.steps.ShellScript_1.output.outputVariables.delegateName>` as shown in the below snapshot.

![Harness Delegate Expression](../Delegates/images/harness_delegate_expression.png)
