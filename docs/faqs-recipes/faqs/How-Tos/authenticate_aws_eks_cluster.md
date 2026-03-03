---
title: How to Authenticate into AWS EKS Cluster
tags:
  - EKS
  - AWS
---

## Purpose

How to Authenticate into AWS EKS Cluster.

## Solution

!!! tip "Pre-Requisites"

    Please go through the pre-requisites to authenticate into AWS EKS cluster.

    - [x] [NodeJs] - Click on the link to install nodejs version >16 on your windows/linux/mac operation system.
    - [x] [Artifactory-Identity-Token] - Click on the link to generate cloud artifactory Identity Token.
    - [x] [aws-cli] - Click on the link to install aws-cli tool on your windows/linux/mac operation system.
    - [x] [kubectl] - Click on the link to install kubectl tool on your windows/linux/mac operation system.
    - [x] [ual-utils] - Click on the link to install `ual-utlis` tool to authenticate into AWS account.

    [NodeJs]: https://nodejs.org/en/download
    [Artifactory-Identity-Token]: https://jfrog.com/help/r/platform-api-key-deprecation-and-the-new-reference-tokens/introducing-jfrog-access-and-identity-tokens
    [aws-cli]: https://aws.amazon.com/cli/
    [kubectl]: https://kubernetes.io/docs/tasks/tools/#kubectl
    [ual-utils]: https://github.com/United-Airlines-Org/ual-utils

To authenticate into AWS EKS Cluster, please follow below instructions steps.

* Make sure the `ual-utlis` tool is installed on the machine, execute the below command to confirm the version.

```shell
ual --version
```

![ual version](../images/ual-utlis-version.png)

* Authenticate into `tss` using your united ID and password. Once you're account is validated it will send a DUO push notification to successfully authenticate into TSS. The credentials will be save locally to authenticate into AWS in the next steps.

```shell
ual tss load-credential
```

![tss login](../images/tss-login.png)

* Execute the below command to authentication into PROD or Non-PROD AWS account.

```shell
ual aws auth --id nppid -a

ual aws auth --id ppid -a
```

![aws login](../images/aws-login.png)

* Select the AWS account you want to authenticate.

![aws account login](../images/aws-account-login.png)

* Execute the below command to setup kubeconfig to authenticate into a specific EKS cluster.

```shell
aws eks update-kubeconfig --region <region> --name <eks_cluster_name>
```

![EKS auth](../images/eks-auth.png)

* Now you should be able to access the EKS cluster with native kubectl commands.
