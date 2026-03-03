**SCORE DevOps EKS standard setup Documentation:**

**Introduction:**

At present, our team handles the following applications that has the
standardized EKS clusters:

-   CGM -- A Single-Tenant cluster

-   CBA -- A Multi-Tenant cluster

-   BBT

-   BAW

-   DCC

-   ADH

-   AYM

-   CGC

-   BIP

All the applications use the either AWS Managed Control Plane or , in
which we will only set up the cluster and the nodes inside the cluster.
As the control plane is created and set up, we attach number of nodes as
per our requirements that will have the pods running as EC2 servers
which pickup different workloads.

The instances running will use the standard AWS AMI, for an example --
the CGM application has the standard AMI provided by AWS which has an
optimized AWS Linux instance running on it that comes out of the box
with the EKS plugins.

**EKS Code Pipeline and CFN setup:**

We take CGM as the base example to explain the code setup for EKS
cluster. Apart from the standard steps for the DevOps flow in the
TeamCity, that generally has CI/CD role and troubleshooting jobs, for
the EKS there are EKS configuration and initialize the EKS clusters in
the CGM Dev environment.

-   The CI/CD role has a CFN for the Worker Node policy creation which
    has been standardized to follow the united standards. The policy
    gives permission to the EKS nodes and the control plane to be able
    to communicate with each other or to access any of the controls that
    they might need.

> **Code Pipeline script**:

-   The next step after the CI/CD role deployment is to deploy the code
    pipeline CFN and as a standard practice, we should create necessary
    SSM parameters for the CFN consumption. The repo and the TC job link
    for the CGM are as given

> Repo: [OET-DevOps-Team/Infra-CGM: Infrastructure automation for the
> CGM (Cargo Freight Scan)
> (ual.com)](https://github.ual.com/OET-DevOps-Team/Infra-CGM)

TC job: [AirportOps - CGM - Cargo Freight Scan --- TeamCity
(ual.com)](https://teamcity.ual.com/project/OetDevOpsTeam_AirportOpsCargoFreightScan?mode=builds#all-projects)

-   The codepipeline.yaml creates the security groups for the EKS
    cluster and is called the baseline security group which is then
    attached to the EKS control Plane.

-   The control plane security group is also created through the code
    pipeline which is wide open -- generally the CidrIP is 0.0.0.0/0 and
    is narrowed down in the future. This might be because to get traffic
    from anywhere, able to do maintenance or to get different services
    communicate through it.

-   For the nodes that will be attached to the control plane, we create
    a Node Instance Role that will give permission for the service
    account to be able to assume and the Managed Policy ARN will have
    the worker Node policy attached to it which is from the CI/CD role.

-   A Node Instance Profile is also created as the Nodes are EC2
    instances -- This gives the instances the ability to assume the IAM
    role.

-   The code pipeline also has the standard builds, the first build is
    to create the control plane and later the node group

> **Control Plane File:**

-   The EKS-CP files has Kubernetes Versions, which will be updated
    after the Amazon releases a Major Version. The update process of the
    version for the whole EKS cluster takes noticeable time after the
    deployment.

-   The subnet is specified to the defined AppSubnets and the attached
    resources also has the Roles attached -- the standard Service Role
    of the EKS which is used by all the clusters

-   The Resources that get attached also has the earlier created
    Baseline security group and the control plane security group for
    having no trouble while communicating.

> **Parameters:**

-   Each environment has separate parameters defined for the Control
    Plane and the Node Group.

-   The Control plane parameters again has the Major version of
    Kubernetes mentioned in the parameters section.

Note: During the Major Version updates the version mentioned in the
parameters needs updated as well.

-   The Node Group parameters has the Image ID -- the AMI that will be
    running the instances. The standard SSM parameter will be referenced
    in the Image ID.

For reference: [Infra-CGM/eks-ng.json at master ·
OET-DevOps-Team/Infra-CGM
(ual.com)](https://github.ual.com/OET-DevOps-Team/Infra-CGM/blob/master/CodePipelineArtifacts/Parameters/dev/eks-ng.json)

> **Node Group File:**

-   The Node Group file takes the parameters like Image ID and the
    Cluster Name and several other parameters from the defined SSM
    parameters.

-   A Node security group, Ingress and Egress rules are defined in this
    file. For the Ingress, we allow the traffic between Node security
    group and Control plane security group which allows the
    communication between them.

-   In the Node Group, we either have Auto scaling groups or the Managed
    Node groups (the managed node group has different resource
    identifier and is more managed version compared to the traditional
    Auto scaling group)

-   The major difference between the two groups is that when there is an
    update to the AMI, the managed NG makes the upgrade smoother.

Ref of Managed Node Groups: [Infra-BBT/create-eks-ng.yaml at master ·
OET-DevOps-Team/Infra-BBT
(ual.com)](https://github.ual.com/OET-DevOps-Team/Infra-BBT/blob/master/CodePipelineArtifacts/BBTCORE/create-eks-ng.yaml)

-   The NodeGroup also has the Metric collection that collects the
    Memory metrics and a 1-Minute Basis and Compute metrics at a
    1-Minute Basis.

-   The Node Launch Template is the standard EC2 Launch Template (it is
    the same in the Managed Node group template), in which there are
    some tags specific to the Kubernetes

![](Media/image1.png){width="3.5761220472440947in"
height="1.00832895888014in"}

Figure 1: Tags Specific to K8s in the NodeGroup

-   The user Data in the yaml file is the standard bash script that runs
    a numerous command in which the below figure 2 shows the
    installation of the falcon-sensor, the CloudWatch metrics, SSM agent
    and a few other based on the requirements.

-   The line 298 from Figure 2, shows the command that bootstraps the
    EC2 instances to be able to plugin to the cluster control plane.

> ![](Media/image2.png){width="5.055680227471566in"
> height="2.8519225721784776in"}
>
> Figure 2: EKS Node Group User Data script

**Kubernetes Setup Folder:**

Once the Control Plane is setup and the nodes are attached, the cluster
will be configured. The setup is usually performed in the EKS
configurations build configuration -- the CGM has various build steps
that are not run every time but will be run based on the necessity.

-   To get access to the cluster, we deploy the Config Mag that allow us
    to connect to the cluster, the config map script for the dev
    environment link for CGM is - [Infra-CGM/cluster-configmap-dev.yml
    at master · OET-DevOps-Team/Infra-CGM
    (ual.com)](https://github.ual.com/OET-DevOps-Team/Infra-CGM/blob/master/KubernetesSetup/cluster-configmap-dev.yml)

-   This is the map for the roles to different configurations within the
    cluster, also it has sections that gives access to the DevOps
    service accounts and the l3 roles into the cluster

-   The kuectl cli will give more information on the pods and gets the
    list of applications running and other info with the help of the
    namespaces.

-   The login to the cli is through using the saml logging script --
    please refer to the onboarding document for the help to the saml
    login. The login uses the IAM roles to log into the AWS.

-   The logs can be accessed through the cli to help debug the issues
    easily.

-   In the build steps, there is also ingress controller -- this allows
    the pods to be able to setup their own ALB and Alb end points to be
    able to route traffic to the pods.

> **Cluster AutoScaler:**

-   This is an important piece that can be seen in the Node group yaml
    file and the build step to initialize the server

-   If the auto scaling to be performed based on the memory metrics, the
    hpa (horizontal pod autoscaler) auto scaler metrics server has to be
    deployed.

-   The cluster autoscaler is used for scaling up the nodes -- this
    helps in the auto scaling of nodes when there is a auto scaling of
    pods and reaches a certain limit.

**EKS Features:**

-   The cluster auto scaler is to be always configured for all the EKS
    clusters.

-   The Tagging of resources is to be done after the cluster formation
    as there is no way to tag the cluster in the cloud formation
    template for EKS -- The tagging is done in the control plane

-   EKS private end points -- The public access for the cluster can be
    disabled to only access it from inside the VPC.

> Note: If the user is using VDI, the cluster will not be directly
> accessed as they are usually private. To overcome this issue, the
> clusters can be reached through using the Jumpbox in the Operations
> Technology for now and they are given SSM permissions to be able to
> connect the cluster over SSH.
