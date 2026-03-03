---
title: Teamcity Infra Builds
tags:
  - Teamcity
---

# Documentation for the Build & Deployment processes of OET-DevOps

## Table of Contents

### [General Infrastructure Information](#general-infrastructure-information)

- [GitHub Repositories](#github-repositories)

- [Servers](#servers)

- [Environment(s)](#environments)

- [Environment Specific Folder structures](#environment-specific-folder-structures)

### [Build/Upload Processes -- Creating CICD Role(s) & Update CodePipeline Artifacts](#buildupload-processes----creating-cicd-roles--update-codepipeline-artifacts)

- [General Settings](#general-settings-1)

- [Version Control Settings](#version-control-settings-1)

- [Build Steps](#build-steps-1)

- [Parameters](#parameters-1)

- [Agent Requirements](#agent-requirements-1)

### [Deployment Process](#deployment-process)

[TeamCity CloudFormation based deployments via CodePipeline
service](#teamcity-cloudformation-based-deployments-via-codepipeline-service)

- [General Settings](#general-settings-2)

- [Version Control Settings](#version-control-settings-2)

- [Build Steps](#build-steps-2)

- [Triggers](#triggers)

- [Dependencies](#_Dependencies_2)
- [Parameters](#parameters-2)

- [Agent Requirements](#agent-requirements-2)

### [What is expected from the Dev. team](#what-is-expected-from-development-teams)

## **General Infrastructure Information**

### **GitHub Repositories**

> For setting up the TeamCity builds for any new projects, we use the
> following GitHub project location to host all the Infra related source
> files: (with default master branch only):
>
> <https://github.ual.com/OET-DevOps-Team>
>
> As part of our DevOps standard, it's highly recommended to create a
> new Application specific repo. with the following format:
>
> ***"Infra-{ApplicationCI Name}"***
>
> And then you can categorize your stack files (either yaml or json)
> under the 'CodePipelineArtifacts' folder and place your main Code
> Pipeline stack file under the 'CodePipelineCFT' folder levels. In this
> way, you won't need to change all the scripts/command references under
> the TeamCity build jobs for compression and uploading those artifact
> files/folders.
>
> **Note:**
>
> If come across with any login issues or can't access the above repo.
> then you'd need to access github.ual.com with your AD credentials for
> the first time and then once your profile gets setup in the GitHub
> database, then your account/FileID can be looked up by the
> Lead/Manager to get you added in the above repo.

### **Servers**

- At present, EKS based clusters and FarGate clusters options are
    available for deploying application specific containers/images as
    they both can work with the ECS option.

- Artifactory repository browser can also be used for hosting docker
    images in the repository:

> <https://artifactory.ual.com/artifactory/webapp/\#/artifacts/browse/tree/General/dockerlocal>

- CloudFormation templates and CodePipeline AWS service are being
    standardized and used for automated Infrastructure deployments of
    all the renowned AWS infrastructure components across all the
    environments.

### **Environment(s)**

> Following are the environments available for most of the application's
> releases:

- **DEV**

- **QA**

- **STAGE/UAT**

- **PRODUCTION**

### **Environment Specific Folder structures**

> All of our Application specific Infra TC builds are located here:
>
> [Teamcity OET-DevOps-Team Link](https://teamcity.ual.com/admin/editProject.html?projectId=OetDevOpsTeam)
>
> Under TeamCity Sub-project area, once you create your own App.
> specific sub-project, it's highly recommended to create environment
> specific folder structures for each Infrastructure environment so that
> all the respective TC build jobs can be managed and organized in a
> better way. For instance, as shown in the snapshot below:
>
> ![](Media/image1.png){width="3.5083333333333333in"
> height="2.279676290463692in"}

## **Build/Upload Processes -- Creating CICD Role(s) & Update CodePipeline Artifacts**

> For the OET DevOps Team projects, the projects have been created under
> the 'Subprojects' section area as shown in the below hierarchical
> path:
>
> **Administration -\> Root project -\> OET DevOps Team**
>
> This is the dashboard or a Project Home area to host any of the App.
> Dev team's specific Infrastructure subprojects where it contains the
> Build Configurations as well as having a desired option of
> creating/leveraging templates and nested subprojects appropriately. As
> an example, we'll navigate through the template build configuration
> steps of the following templates to create/define all the build
> process steps in detail:

a.  **Create CI/CD Role for an AppCI**

b.  **Update CodePipeline Artifacts**

```{=html}
<!-- -->
```

a.  **Template - Create CI/CD Role for an AppCI:**

### **General Settings**

> This is the very first step in any TeamCity build configuration
> template. We have named the
>
> standardized naming convention as '*Create CI/CD Role for an AppCI*'.

### **Version Control Settings**

> The Version Control Settings (VCS) is the 2^nd^ build step where we
> need to attach the VCS root repository, i-e, 'Infra-Common'. Common
> CloudFormation templates used for Infrastructure Provisioning across
> Applications are hosted in that repository located here:
>
> <https://github.ual.com/OET-DevOps-Team/Infra-Common>
>
> Once the VCS root settings are setup/configured with all the details
> and then properly tested through the Test Connection button, then we
> can save and attach that VCS root in this build step as shown in the
> below snapshot.
>
> ![](Media/image2.png){width="6.5625in"
> height="1.4416666666666667in"}

### **Build Steps:**

a.  **Template - Create CI/CD Role for an AppCI Template:**

> This is the main step where depending on the project's requirements,
> we can define all the relevant build steps in the order we want the
> project to get built. In this CI/CD Role build configuration, we've
> added the following build steps in the sequential order:

1. ***AWS Login***

2. ***Execute Role Creation CFN***

3. ***Execute Worker Node Policy Creation CFN***

4. ***CleanUp***

```{=html}
<!-- -->
```

1. **AWS Login**

> Runner type : **Command Line**
>
> Step Name : **AWS Login**
>
> Execute step : **If all previous steps finished successfully**
>
> Custom Script: sudo awslogin \'%aws_region%\' \'%aws_login_hash%\'
>
> **Explanation:**
>
> Through TeamCity build, it always get logged in on the AWS
> environments by using the Sudo login method through the above cmd.
> Both 'aws_region' and 'aws_login_hash' parameter value needs to be
> checked and updated explicitly via the Parameters link.

2. ***Execute Role Creation CFN***

> This step has been defined to deploy and setup the CICD based roles
> that are required to interface with application specific AWS
> components/services:

- Step name : **Execute Role Creation CFN**

- Execute Step : **If all previous steps finished successfully**

- Run : **Custom Script**

- Working directory : **blank**

- Custom Script : **cd CFN**

> **aws cloudformation deploy \--no-fail-on-empty-changeset --template
> appci-deploy-role.yml \--stack-name
> %aws_cicd_role_creation_stack_name% \--parameter-overrides
> AppCI=%aws_tag_appci% DevOpsSvcAccountRole=%aws_svc_account_arn%
> \--profile saml \--tags ApplicationCI=%aws_tag_appci%
> RiskDataClass=\"%aws_tag_riskdataclass%\"
> MaintenanceWindow=\"%aws_tag_maintwin\"
> InternalExternal=\"%aws_tag_internalexternal%\"
> DataRetentionPeriod=\"%aws_tag_dataretention%\"
> SLALevel=\"%aws_tag_slalevel%\"
> RegulatoryControls=\"%aws_tag_regulatory_controls%\"
> ApplicationContactDL=\"%aws_tag_appcontact%\" \--capabilities
> CAPABILITY_NAMED_IAM**
>
> **cd ..**
>
> **Explanation:**
>
> Through AWS CLI (Command Line Interface) utility, the cloudformation
> template with the AppCI specific name defined under the Parameters
> link gets deployed on AWS environment. For instance, the cmd uses the
> stackname with the variable as '%aws_cicd_role_creation_stack_name%'
> which gets the transformed value as:
> 'devops-oet-%aws_tag_appci%-create-cicd-role', where 'aws_tag_appci'
> is the Application CI name: for instance 'tub' or 'scm' which we also
> use it for tagging purpose (all must be in lower case).
>
> The field 'DevOpsSvcAccountRole' needs to be defined as the full AWS
> Service account ARN value, which means what role the command can
> execute the stack from. For instance, incase of Dev role, we can
> provide the following format:
>
> "arn:aws:iam::418558995298:role/DEV-svc-aws-ota-dev"
>
> Rest of all other switches/variables being passed in this cmd. are
> just the properties that have been defined in its CloudFormation
> template which can get overridden during the run time execution of
> this build. For instance:
>
> ![](Media/image3.png){width="4.95in"
> height="3.1492793088363955in"}

3. ***Execute Worker Node Policy Creation CFN***

> This step has been defined to create and execute the policy creation
> for EKS (Elastic Kubernetes Service) Worker Nodes that are required to
> provide Common set of base permissions on its nodes.
>
> Following are the plugin parameters being used:

- Step name : **Execute Role Creation CFN**

- Execute Step : **If all previous steps finished successfully**

- Run : **Custom Script**

- Working directory: **blank**

- Custom Script : **cd CFN**

> **aws cloudformation deploy \--no-fail-on-empty-changeset \--template
> appci-eks-workernode-policies.yml \--stack-name
> %aws_worker_node_pol_creation_stack_name% \--parameter-overrides
> AppCI=%aws_tag_appci% \--profile saml \--tags
> ApplicationCI=%aws_tag_appci%
> RiskDataClass=\"%aws_tag_riskdataclass%\"
> MaintenanceWindow=\"%aws_tag_maintwin\"
> InternalExternal=\"%aws_tag_internalexternal%\"
> DataRetentionPeriod=\"%aws_tag_dataretention%\"
> SLALevel=\"%aws_tag_slalevel%\"
> RegulatoryControls=\"%aws_tag_regulatory_controls%\"
> ApplicationContactDL=\"%aws_tag_appcontact%\" \--capabilities
> CAPABILITY_NAMED_IAM**
>
> **cd ..**
>
> **Explanation:**
>
> Through AWS CLI utility option, the cloudformation template
> '*appci-eks-workernode-policies.yml*' has been used to provide common
> base permissions on all the EKS based worker nodes that could be
> required for any specific application. The stack name in this cmd has
> been provided with the variable declared as
> '%aws_worker_node_pol_creation_stack_name%' which gets the transformed
> value as 'devops-oet-%aws_tag_appci%-create-workernode-policies',
> whereas the value for 'aws_tag_appci' variable will get the same
> that's being used in the above cmd line option during role
> creation/execution step. All the other remaining variable/switch
> values can get the same values as being used in the above role
> creation/execution step as explained above.

4. ***CleanUp***

> In this step, following cmds. have been used to delete/remove any
> stored credentials and to remove any specific configuration entries:
>
> rm -f \~/.aws/config - Purpose: To remove the default region based
> information from the aws config file:
>
> rm -f \~/.aws/credentials: Purpose: To remove the default credentials
> being stored as default options under the credentials file.
>
> rm -f \~/.kube/config -- Purpose: To remove the EKS based config. file
> created for the EKS clusters.
>
> rm -rf \~/.kube -- To remove the default credentials being stored as
> default options for EKS clusters.

b.  **Template - Update CodePipeline Artifacts Template (Build Steps):**

```{=html}
<!-- -->
```

1. **Compress CodePipeline Artifacts folder:**

> Runner type : **Command Line**
>
> Step Name : **AWS Login**
>
> Execute step : **If all previous steps finished successfully**
>
> Custom Script : **cd CodePipelineArtifacts**
>
> **zip -r ../%codepipeline_artfct_versioned_zip_name% \***
>
> **cd ..**
>
> **Explanation:**
>
> In this Command line step, we change the dir. to get it set to
> 'CodePipelineArtifacts' first, and then we compress and zip up that
> whole directory and get it assigned to this variable called
> *'%codepipeline_artfct_versioned_zip_name%*, where that variable value
> has been declared and defined with a zip file name called
> *'infracfn.zip'* naming convention. This is a standard format which
> we're following through across all the different App CI projects for
> Infrastructure automation.

2. **AWS Login:**

> Same build step as defined and explained under the Create CI/CD role
> section
>
> above.

3. **Create CodePipeline S3 Bucket**

> Runner type : **Command Line**
>
> Step Name : **Create CodePipeline S3 Bucket**
>
> Execute step : **If all previous steps finished successfully**
>
> Custom Script : **if aws s3 ls \"s3://%aws_codeppl_s3_bucket%\"
> 2\>&1**
>
> **grep -q \'NoSuchBucket\'**
>
> **then**
>
> **aws s3api create-bucket \--profile saml \--bucket
> %aws_codeppl_s3_bucket%**
>
> **aws s3api put-bucket-versioning \--bucket %aws_codeppl_s3_bucket%
> \--versioning-configuration Status=Enabled \--profile saml**
>
> **aws s3api put-bucket-encryption \--bucket %aws_codeppl_s3_bucket%
> \--server-side-encryption-configuration \'{ \"Rules\":
> \[{\"ApplyServerSideEncryptionByDefault\": {\"SSEAlgorithm\":
> \"AES256\"}}\]}\' \--profile saml**
>
> **aws s3api put-bucket-tagging \--bucket %aws_codeppl_s3_bucket%
> \--profile saml \--tagging
> \'TagSet=\[{Key=\"ApplicationCI\",Value=\"%aws_tag_appci%\"},{Key=\"RiskDataClass\",Value=\"%aws_tag_riskdataclass%\"},{Key=\"MaintenanceWindow\",Value=\"%aws_tag_maintwin%\"},{Key=\"InternalExternal\",Value=\"%aws_tag_internalexternal%\"},{Key=\"DataRetentionPeriod\",Value=\"aws_tag_dataretention\"},{Key=\"SLALevel\",Value=\"%aws_tag_slalevel%\"},{Key=\"RegulatoryControls\",Value=\"%aws_tag_regulatory_controls%\"},{Key=\"ApplicationContactDL\",Value=\"%aws_tag_appcontact%\"}\]\'**
>
> **fi**
>
> **Explanation:**
>
> In this build step, through the Command line option, first we create
> the bucket name with the variable passed as %aws_codeppl_s3_bucket%
> which is declared and defined via the Parameters link. Once the
> CodePipeline based S3 bucket gets created, then we apply the
> versioning, encryption and tagging formats on the same created bucket.
> For versioning, it ensures that all the changes on any S3 objects can
> get versioned inorder to recover any deleted/removed objects
> accidentally. For Encryption, we're leveraging the default server side
> encryption method rule, i-e, *"SSEAlgorithm\": \"AES256\"*. And for
> tagging, we can supply the same tag-based parameters under the
> Parameters section just like we usually define in the CloudFormation
> templates. The value gets overridden during the run time execution of
> the build.
>
> Key to note here in all the commands that all these cmds. use the
> --profile SAML switch for getting authenticated into the AWS
> environment.

4. **Upload Artifact Zip:**

> Runner type : **Command Line**
>
> Step Name : **Upload Artifact Zip**
>
> Execute step : **If all previous steps finished successfully**
>
> Custom Script : **aws s3 cp %codepipeline_artfct_versioned_zip_name%**
>
> **s3://%aws_codeppl_s3_bucket% \--profile saml**
>
> **Explanation:**
>
> In this build step, through the Command line option, we copy that
> zipped artifact file (which was copied from the earlier step) into
> another code pipeline-based variable called as
> *%aws_codeppl_s3_bucket%.* The value of this variable can be declared
> and defined via Parameters link with the following proper naming
> convention:
>
> ![](Media/image4.png){width="5.453250218722659in"
> height="0.4486111111111111in"}

5. ***CleanUp:***

> Same build step as defined and explained under the Create CI/CD role
> build section above.

## **Parameters**

> The 'Parameter's link provides an option to define three types of
> variables which can be used during the configuration of build steps.
> Following build parameters are available in any of the TeamCity build
> steps:

- ***Environment Variables***

- ***System Properties***

- ***Configuration Parameters***

> Configuration parameters (no prefix) are only meant to share settings
> within a build configuration. They are the primary means for
> customizing a build configuration which is based on a template or uses
> a meta-runner.
>
> There is a set of predefined parameters provided by TeamCity and
> administrators can also add custom parameters based on the needs and
> requirements. For any App. CI build, we've leveraged the use of
> Configuration parameters specifically in the build scripts. It's also
> possible that the variables/parameters you define under the Parameters
> tab may or may not be used during the build script but build process
> doesn't get errored out in that case. But if any custom variables are
> defined in the scripts then those must also need to be defined under
> this parameters link area.
>
> We can use the references by using the notion '%%' signs in any of the
> variables/parameters defined so that it can use the reference values
> appropriately. The references can be custom made or can be a set of
> pre-defined parameters provided by TeamCity. For instance:
>
> **Configuration Parameters:**

*aws_tag_appci* = **tub**

> **Note**: When specifying the path of any console utilities, please
> make sure to use double back slashes since the single slash is not
> supported in TeamCity.

## **Agent Requirements**

> The 'Agent Requirements' section provides a view of Explicit
> Requirements and 'Build Steps Requirements'. Explicit Requirements
> gives an option to lists all the requirements that the build agents
> should meet to execute the builds. When a build agent registers on the
> TeamCity server, it provides information about its configuration,
> including its environment variables, system properties and additional
> settings specified in the buildAgent.properties file.
>
> The administrator can specify required environment variables and
> system properties for a build configuration on the Build Configuration
> Settings. For instance, if a particular build configuration must run
> on a build agent running Windows, the administrator specifies this by
> adding a requirement that the teamcity.agent.jvm.os.name system
> property on the build agent must contain the Windows string. For
> instance:
>
> ***Parameter Name = teamcity.agent.jvm.os.name***
>
> ***Condition = contains***
>
> ***Value = Windows Server 2008 R2***
>
> If the properties and environment variables on the build agent do not
> fulfill the requirements specified by the build configuration, then
> the build agent is incompatible with this build configuration. The
> Agent Requirements page lists both compatible and incompatible agents.
> Since TeamCity 10.0, multiple agent requirements for a single
> parameter can be added now. The conditions are treated as \'and\' to
> determine compatible agents.
>
> For our Infra project requirements, we've environment specific
> dedicated TC pool agents. For DEV env pool, we've defined the
> following explicit requirements inorder to have a dedicated env.
> specific pool agents available to process/execute the build:
>
> ***Teamcity.agent.name starts with value oet-cicd-tcagent-***
>
> ![](Media/image5.png){width="5.368968722659668in"
> height="2.1756944444444444in"}

## **Deployment Process**

### **TeamCity CloudFormation based deployments via CodePipeline service**

> For deploying all the infrastructure resources into the Cloud Pipeline
> component/service on AWS, we've created a dedicated configuration
> template for this purpose. Here are the details for that template:

**- Update CodePipeline Template:**

### **General Settings**

> This is the very first step in any TeamCity build configuration
> template. We have named the
>
> standardized naming convention as '*Create CI/CD Role for an AppCI*'.

### **Version Control Settings**

> The Version Control Settings (VCS) is the same build step which has
> been explained under the build/upload process section earlier. The
> only difference is that we need to create and attach the application
> specific VCS root repository via this navigational link. For e.g:
> '*App-TUBDEV*' etc.
>
> Once the VCS root settings are setup/configured with all the details
> and then properly tested through the 'Test Connection' button, then we
> can save and attach that VCS root in this build step as shown in the
> below snapshot.
>
> ![](Media/image6.png){width="6.493055555555555in"
> height="1.6583038057742783in"}

### **Build Steps:**

i.  **AWS Login**

> Runner type : **Command Line**
>
> Step Name : **AWS Login**
>
> Execute step : **If all previous steps finished successfully**
>
> Custom Script : sudo awslogin \'%aws_region%\'
>
> \'%aws_login_hash%\'
>
> **Explanation:**
>
> Same build step as defined and explained under the Create CI/CD role
> section
>
> above.

ii. **Deploy CloudFormation:**

> Runner type : **Command Line**
>
> Step Name : **Deploy CloudFormation**
>
> Execute step : **If all previous steps finished successfully**
>
> Custom Script : **cd CodePipelineCFT**
>
> **aws cloudformation deploy \--no-fail-on-empty-changeset \--template
> %cfn_template_name% \--stack-name %cfn_stack_name%
> \--parameter-overrides
> %aws_s3_codeppl_artfct_key%=\"%codepipeline_artfct_versioned_zip_name%\"
> \--profile saml \--tags ApplicationCI=%aws_tag_appci%
> RiskDataClass=\"%aws_tag_riskdataclass%\"
> MaintenanceWindow=\"%aws_tag_maintwin%\"
> InternalExternal=\"%aws_tag_internalexternal%\"
> DataRetentionPeriod=\"%aws_tag_dataretention%\"
> SLALevel=\"%aws_tag_slalevel%\"
> RegulatoryControls=\"%aws_tag_regulatory_controls%\"
> ApplicationContactDL=\"%aws_tag_appcontact%\" \--capabilities
> CAPABILITY_NAMED_IAM**
>
> **cd ..**
>
> **Explanation:**
>
> Through the AWS Cmd. Line option, we're using the 'Deploy
> CloudFormation' cmd. to deploy the CloudFormation template along with
> supplying different parameter switches as well. Key thing to note here
> is that we are using both %cfn_template_name% and %cfn_stack_name% as
> its switches. Whenever we deploy CloudFormation scripts/templates, it
> always requires a stack name through which the defined resources can
> be deployed properly. We normally deploy the main Infra code pipeline
> yaml file where it contains the Deploy Pipeline stage blocks where
> some nested stacks can be called in the order they need to be
> executed. The main Infra code pipeline yaml file as an example can be
> created with a standard naming convention as:
>
> *tub-setup-core-infra-codepipeline.yaml*
>
> The command also uses the S3 CodePipeline Artifact key which has been
> declared with an overridden standard variable value as:
>
> *'%aws_s3_codeppl_artfct_key' = InfraS3BucketObjectKey*
>
> Rest of all other tagged based variables have also been used and
> tested to ensure that all those variables can also be tagged during
> runtime.

iii. **Start Pipeline Execution**

> Runner type : **Command Line**
>
> Step Name : **Start Pipeline Execution**
>
> Execute step : **If all previous steps finished successfully**
>
> Custom Script : **aws CodePipeline start-pipeline-execution --**
>
> **name %code-pipeline-name% \--profile saml**
>
> **Explanation:**
>
> Here in this build step, we're leveraging the AWS 'CodePipeline'
> component/service for executing the CodePipeline of multiple stacks
> which we've created in the above step. It calls the main code pipeline
> stack to execute which was created in the above step. Then it makes
> the nested calls on all the dependent stacks. Where they are specified
> to run in the order under the 'DeployPipeline' Stage blocks via the
> main Infra Code Pipeline CloudFormation template.

**For example:**

> DeployPipeline:
>
> Type: AWS::CodePipeline::Pipeline
>
> Properties:
>
> Name: !Sub \'\${AWS::StackName}-cpl\'
>
> RoleArn: !Sub \'arn:aws:iam::\${AWS::AccountId}:role/devops-oet-\${ApplicationCI}-deploy-cicd-role\'
>
> ArtifactStore:
>
> Type: S3
>
> Location: !Ref \'ArtifactS3Bucket\'
>
> Stages:
>
> - Name: DefineS3Sources
>
> Actions:
>
> - Name: InfraCfn
>
> ActionTypeId:
>
> Category: Source
>
> Owner: AWS
>
> Provider: S3
>
> Version: \'1\'
>
> Configuration:
>
> S3Bucket: !Sub \'devops-oet-\${ApplicationCI}-cfnscr-\${AWS::Region}-\${AWS::AccountId}\'
>
> S3ObjectKey: !Sub \'\${InfraSourceCfnS3BucketKey}\'
>
> OutputArtifacts:
>
> - Name: InfraCfnSource
>
> RunOrder: 1
>
> - Name: tubEC2SecurityGroupTubFrontend
>
> Actions:
>
> - Name: CreateSecurityGroupChangeSet
>
> ActionTypeId:
>
> Category: Deploy
>
> Owner: AWS
>
> Provider: CloudFormation
>
> Version: \'1\'
>
> InputArtifacts:
>
> - Name: InfraCfnSource
>
> Configuration:
>
> ActionMode: CHANGE_SET_REPLACE
>
> RoleArn: !Sub \'arn:aws:iam::\${AWS::AccountId}:role/devops-oet-\${ApplicationCI}-deploy-cicd-role\'
>
> StackName: !Sub \'\${AWS::StackName}-SGGroup-setup\'
>
> ChangeSetName: !Sub \'\${ApplicationCI}-SGGroupSetup-ChangeSet\'
>
> TemplateConfiguration: !Sub \'InfraCfnSource::Parameters/\${AppENV}/tub-SGGroupSetup-params.json\'
>
> TemplatePath: InfraCfnSource::tub-SGGroupSetup.yaml
>
> OutputArtifacts:
>
> - Name: SGGroupChangeSet
>
> RunOrder: 2
>
>
>
> - Name: ExecuteSecurityGroupChangeSet
>
> ActionTypeId:
>
> Category: Deploy
>
> Owner: AWS
>
> Provider: CloudFormation
>
> Version: \'1\'
>
> InputArtifacts:
>
> - Name: SGGroupChangeSet
>
> Configuration:
>
> ActionMode: CHANGE_SET_EXECUTE
>
> ChangeSetName: !Sub \'\${ApplicationCI}-SGGroupSetup-ChangeSet\'
>
> RoleArn: !Sub \'arn:aws:iam::\${AWS::AccountId}:role/devops-oet-\${ApplicationCI}-deploy-cicd-role\'
>
> StackName: !Sub \'\${AWS::StackName}-SGGroup-setup\'
>
> OutputArtifacts:
>
> - Name: SGGroupChangeSetResult
>
> RunOrder: 3  

iv. ***CleanUp***

> Same build step as defined and explained under the Create CI/CD role
> build section above.

### **Triggers**

> Inorder to implement the CICD pipeline feature, we've also added a new
> trigger called '***VCS Trigger***' option under the '***Triggers***'
> link where it waits to poll the latest SCM changes from the VCS root
> repository to get the build triggered automatically. In this way, upon
> each code check-in into the repository, all the latest CodePipeline
> resources can be deployed in an automated manner.

### **Dependencies**

> We can also leverage the feature of '**Snapshot Dependencies**'
> through the link '***Dependencies***' on this build configuration
> level so that the parent/child build chain process can be established
> between this 'Deploy Pipeline' template/build with its associated
> parent build Upload Code Pipeline Artifacts.

### **Parameters**

> All types of Parameter variables have already been defined under the
> above Build/Upload Process section via the 'Parameters' link in
> detail. For the scope of Deploy Pipeline template, by default, we can
> pre-define some of the following configuration variables so that they
> can get inherited in any build configurations appropriately:
>
> ![](Media/image7.png){width="6.392761373578303in"
> height="4.991666666666666in"}

### **Agent Requirements**

> Same concepts as explained in the Agent Requirements link under the
> Build/Process section above.

## **What is expected from Development Team(s)**

> Following are the list of items which we expect that the development
> teams can co-operate with us based on the following suggested
> approach:

i.  Provide OET DevOps team with a complete and finalized architectural
    diagrams with what exactly is needed along with its purpose.

ii. Provide OET DevOps team with the detailed documentation for all the
    areas of their application resources inorder to have a complete and
    better understanding of the workflow and application architecture.
