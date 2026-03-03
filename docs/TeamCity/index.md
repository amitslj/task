---
title: Teamcity Overview
tags:
  - Teamcity
---

**TEAMCITY CI/CD Deployments Overview**

**Table of contents:**

1.  Starter Kit Introduction

2.  TeamCity CI

3.  TeamCity CD

4.  Important Notes

**Introduction:**

All the applications that our team currently support is predominantly
Microservice based. The DevOps team builds the necessary infrastructure
for the application function through CI and application team holds a
certain level access to run the jobs in the CD deployments.

By cloning the starter kit, we deploy the basic infrastructure -- the
most of applications infrastructure are ECS Fargate, EKS & Lambda
services. We need a unique CI job for every service that is deployed.

**Starter Kit Deployments:**

By running the codepipeline.yaml-- a cloud formation script, as a part
of the starter kit initial deployment, it creates the load balancer and
IAM roles to be consumed by the services for the application.

-   The naming convention followed for the created stack is
    Devops-oet-appci, which created after the CFN deployment. For
    example

![](media/image1.png){width="6.5in"
height="3.4458333333333333in"}

Figure 1: Cloud Formation Stack created by the running the Starter Kit

-   For deploy any new application and a new environment for the
    application, start with a new CI/Cd deployment.

-   For every service that is used in the application pipeline, in the
    CI deployment link with the respective CD pipeline. A sample
    dependency link is as shown in the below Figure 2.

**TeamCity CI Deployments:**

In the organization structure of SCORE DevOps team, we follow the
"tag-based" deployments for every job that is run inside the TeamCity.
To check on the deployed version of the job, we can check it with the
Commit ID.

-   To debug or modify the CI job, click on the Edit Configuration on
    the top.

-   **General Settings:**

1.  If we change the name -- the Build Configuration ID stays the same.

2.  If the Build Configuration ID is regenerated because of change in
    the Name, check on the dependencies related to the ID.

3.  The Artifact path s -- the docker build will not have a specific
    Artifact path, but for other builds, like the Lambda Build, we can
    directly pass the Zip files from CI to CD jobs.

-   **VCS Root:**

Initially, we need to configure the VCS root by editing the existing VCS
root within the CI job that has been deployed by the Starter Kit.

1.  The VCS Root is the location to link the GitHub code base, which is
    provided by the App team. Provide the link in the **Fetch URL**
    section.

2.  In the Branch Specification -- mention +:refs/tags/\* to include all
    the branches from the repo.

3.  The "Use tags as branches" should be enabled to have the tag-based
    deployments working properly.

4.  In the Authentication settings, we should mention our team's service
    account -- "svc-oet-devops" to enable the login from the service
    account.

5.  After Test Connection is successful, install the webhooks for the
    git location to have relatively speed builds.

-   **Build Steps:**

There are two standard builds followed for the apps, the Docker Build &
Lambda Build, which will have two different ways of output artifacts.

For a docker service build, we are going to output a docker container as
artifact and is passed to the CD job. For a Lambda, the building code is
zipped to a file and will be consumed by the lambda service.

**Docker Build:**

1.  There are 8 build steps as the suggested by the templates which
    follows from performing a docker build to performing a Veracode scan
    of the pushed docker artifact.

2.  In the Docker build, we specify the Docker path. A numerous
    templates are present in the deployed application for reusability.

3.  WIZ: The Wiz container scan -- security scan against the container
    in line -- if fails the job will fail.

4.  Docker Push: The same image path is taken reference for pushing the
    built image. To Check the path -- go-to Parameters and check the
    image path or append or amend the changes. The pushed artifact also
    works based on the Tags and thus it is important to check the Tag

5.  SonarQube: The Artifact then goes through the SonarQube for the Code
    Quality Testing. The build steps are run on the docker agents

6.  Veracode: The final steps are the Veracode Scanning -- security
    scanning of the built artifact. The artifact is zipped and finally
    ran on the Sandbox scan with the help of Veracode team.

**Lambda Build:**

> The Lambda builds are similar to the Docker Builds. It has a similar
> execution steps except for the Build Steps. For an example, deploying
> a CI lambda job has 5 build steps as shown in the Figure 2 below.

![](media/image2.png){width="6.5in"
height="3.4805555555555556in"}

Figure 2: Sample Lambda Build Steps

-   **Triggers:**

Triggers are setup based on the Application Team requests. The triggers
are as below:

![](media/image3.png){width="6.5in"
height="2.703472222222222in"}

Figure 3: Triggers

-   **Agent Requirements:**

There are two CI agents -- they are called docker agents and they are
not specific to the docker builds.

1.  DockerAgentEKS -- runs in the cloud on EKS cluster. It can Auto
    Scale to 30

2.  DockerAgent -- runs on the on-prem. It only has 4 agents and thus it
    will be time consuming to run a single job on these agents.

**CD Deployments:**

For each service CI job, we have a respective CD deployment job that
needs to be deployed. For example, every ECS Fargate Frontend CI job
will have Frontend Deploy -- Fargate Node as the CD job. Refer to the
Infra-DSD application for more details. The Glimpse of the CD dependency
is as below.

![](media/image4.png){width="6.5in"
height="3.136111111111111in"}

Figure 4: CI/Cd job dependency

**Important Notes:**

-   The access in the TeamCity is Project Level and is configured in the
    Parameters section of the hierarchical. The subprojects are to be
    created inside the Build Configuration Templates to get the
    hierarchical access to the remaining environments.

-   In each environment, we have a separate subproject for the
    infrastructure deployment & the service CD deployments. Because the
    dev team will have access to only service CD deployments but not the
    infra deployments.

-   The DataDog log forwarder is the pre-requisite for the Lambda
    deploy.

-   The service account "svc-oet-devops" is a read-only github service
    account.

-   A Node.JS template in the Build step is an example template for the
    Lambda service.

-   The Artifactory runs on our Data Center and thus, we should be in
    network when trying to access it.

-   All the Build Steps in the CI are run on the Docker Containers to
    ensure there will be no halting due to the dependencies.
