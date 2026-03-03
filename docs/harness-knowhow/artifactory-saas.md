---
tags:
  - Artifactory
---

# United Cloud Artifactory

United has 2 instances of Artifactory.
1. [On Premise Self Hosted Artifactory](https://artifactory.ual.com/) - https://artifactory.ual.com/ - On prem hosted and managed artifactory with anonymous pull/push for internal network.
2. [SAAS Based Managed Artifactory](https://artifactorycloud.ual.com/) - https://artifactorycloud.ual.com/ - Cloud hosted managed SAAS platform artifactory. Authentication required for push/pull due to being public facing.




## 1. On Premise Artifactory

https://artifactory.ual.com/

On premise artifactory has been around for many years, and is hosted in our on premise data center NDC. The goal is to ramp down dependencies and eventually retire this platform in favor of the SAAS version.

Until recently this was the center for all container pulling/pushing and library sourcing for various code languages. The SAAS version was purchased in order to better accomodate the scaling of data and demand, as well as reduce the network bandwidth for constant image pulling.

TODO - document details for:
   * docker-releases-local vs docker-local
   * Pulling/pushing from TeamCity
   * Interfacing with CI and service library sourcing.


## 2. SAAS (Cloud) Artifactory

https://artifactorycloud.ual.com/ - Sign in with SSO

Cloud artifactory was brought in to allow for better scaling, and the directive is for all workloads to begin shifting over here.

The main shift when moving to cloud artifactory is the need to have to authenticate for pull/push actions. This comes into play when:
1.  Application teams write their library sourcing files (package.json, pom.xml, etc.) they must point to here.
    1.   Authentication is required for local builds when configured to source from the SAAS platform, so local auth is required or alternative definitions.
2.   Dockerfiles will need to authenticate at build time, or a new process will need to be established.
3.   Pushing images and artifacts in CD pipelines will required authentication.
4.   Pulling images/artifacts in AWS will required authentication credentials.

### Interfacing ECS Fargate and TeamCity CI jobs to use Artifactory Cloud

This is [the AWS documentation for connecting ECS Fargate to private registries.](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/private-auth.html)

The docker-local folder is now named l-docker.

There is active data replication going from on premise artifactory to the cloud version - so the l-docker folder is nearly in sync with the on prem docker-local.

This is an example procedure for how to migrate your existing CI/CD jobs for ECS Fargate to pull from Artifactory Cloud.

[Here is the CI job where this was performed successfully.](https://teamcity.ual.com/admin/editRunType.html?id=buildType:OetDevOpsTeam_NetworkRevenueMgmtDwjPlaceholder_ServiceCiJobs_Backend&runnerId=RUNNER_15312&cameFromUrl=%2Fadmin%2FeditBuildRunners.html%3Fid%3DbuildType%253AOetDevOpsTeam_NetworkRevenueMgmtDwjPlaceholder_ServiceCiJobs_Backend%26init%3D1&cameFromTitle=)

[Respective CD job](https://teamcity.ual.com/buildConfiguration/OetDevOpsTeam_NetworkRevenueMgmtDwjPlaceholder_DevDeployments_DevServiceCdDeployments_BackendRpDeploy?mode=builds)

#### 1. Update your CI job to push to cloud
In our CI jobs, we will need to adjust the image push path to have a new base URL and directory. To do this I created a new parameter artifactory for the artifactory.saas.path

> artifactory.ual.com:443/dockerlocal/oet-devops-team/%app_ci%/%image.name%

to 

> artifactorycloud.ual.com/l-docker/oet-devops-team/%app_ci%/%image.name%

The image path which is passed onto the CD job will need to be updated to reference this new image base path instead:
> image.path = %artifactory.saas.image_path%:%app.version%



Update the Docker Push step to push to cloud artifactory.
```bash
echo "%artifactory.cloud.rw.token%" \
  | docker login -u "%artifactory.cloud.rw.user%" --password-stdin artifactoryunited.jfrog.io

docker push %image.path%
```

There are 2 parameters which are referenced from TeamCity root project which were setup by the Artifactory tools team:
- %artifactory.cloud.rw.token%
- %artifactory.cloud.rw.user%

There are used to interractively login to docker and push the images. There may be a way to do it with the docker step in TeamCity, but this is the working model thus far.

Then theh image.path must be passed onto the CD job appropriately for sourcing from the new path. This is based on the started kit naming, and it should pass to the CD job in the same way so long as the image.path is being referenced as a dependency parameter. If a non-standard CI/CD link is in place then adjustments need to be made accordingly.

#### 2. Update the IAM permissions for the ECS Execution role.

Before deployment, a number of other adjustments need to be made first in the ECS Service configurations IAM role.

I have added a new policy onto the ECS execution - **This role is overprovisioned, and the resources scope needs to be limited**. In the future it should be limited to only reading the exact secrets arns from the PCR account. 

The policy **${AppCI}-oet-artifactory-secret-read-policy** was added in line with documentation.

[Here is the codepipeline.yaml where this was added on](https://github.ual.com/OET-DevOps-Team/Infra-DWJ/blob/master/CodePipelineCFT/codepipeline.yaml#L434)

```yaml
  IAMRoleExecutionRoleEcs:
    Type: AWS::IAM::Role
    Properties:
      RoleName: !Sub 'devops-oet-${AppCI}-ecs-execution-role-${AWS::Region}'
      PermissionsBoundary: !Sub 'arn:aws:iam::${AWS::AccountId}:policy/AppPolicy_${AppCI}'
      AssumeRolePolicyDocument:
        Version: '2012-10-17'
        Statement:
          - Sid: StatementEcsTrust
            Effect: Allow
            Principal:
              Service: ecs-tasks.amazonaws.com
            Action: sts:AssumeRole
          - Effect: Allow
            Principal:
              Service: ecs.application-autoscaling.amazonaws.com
            Action: sts:AssumeRole
      Policies:
        - PolicyName: !Sub ${AppCI}-oet-ECS-Task-Execution-Role-Policy
          PolicyDocument:
            Statement:
            -
              Effect: Allow
              Action:
                - 'logs:CreateLogStream'
                - 'logs:PutLogEvents'
              Resource: !Sub arn:aws:cloudwatch:*:${AWS::AccountId}:*${AppCI}*
        - PolicyName: !Sub ${AppCI}-oet-artifactory-secret-read-policy
          PolicyDocument:
            Statement:
            -
              Effect: Allow
              Action:
                - 'kms:Decrypt'
                - 'ssm:GetParameters'
                - 'secretsmanager:GetSecretValue'
              Resource: "*"
      ManagedPolicyArns:
        - "arn:aws:iam::aws:policy/service-role/AmazonECSTaskExecutionRolePolicy"
      Tags:
        - Key: ApplicationCI
          Value: !Ref AppCI
        - Key: SystemRole
          Value: FS
        - Key: Region
          Value: !Sub ${AWS::Region}
        - Key: Environment
          Value: !Ref AppEnv
        - Key: AppName
          Value: !Ref AppName
        - Key: ApplicationContactDL
          Value: !Ref ApplicationContactDL
        - Key: RegulatoryControls
          Value: !Ref RegulatoryControls
        - Key: RiskDataClass
          Value: !Ref RiskDataClass
        - Key: SLALevel
          Value: !Ref SLALevel
```

The secrets for accessing artifactory are currently stored in a central account to make it easier to reference and maintain them. They are stored in the PCR devops account, and there are 2 sets of secrets
```
1. "arn:aws:secretsmanager:us-east-2:022904534727:secret:dql-artifactory-credentials-lower-G1cbX9" - Lower environment secrets
2. TODO - Add upper secret ARN
```

Anyone with the access to the PCR account can navigate and view these secrets and the policy. Reading the secret is permitted for account account which falls under the UAL Organization in AWS.

The strategy for the credentials still needs to be fully hashed out. Having a lower/upper credential could be helpful also in the future if they want to secure segment only scanned images to be read in prod or something like that. Also can help for rotating/updating secrets in incremental fashion.


#### 3. Update the ECS task definition images to point at artifactory cloud and reference the RepositoryCredentials

Create a common parameter to reference this.

TODO - create a better strategy for knowing which secret to read. Perhaps SSM parameters or something like that do we dont have to do hard coded mappings in the CFN.

[Create a common parmaeter to reduce redundancy.](https://github.ual.com/OET-DevOps-Team/Infra-DWJ/blob/master/Services/ecs-alb-endpoint.yaml#L140)
```yaml
  ArtifactorySecretArn:
    Type: String
    Default: arn:aws:secretsmanager:us-east-2:022904534727:secret:dql-artifactory-credentials-lower-G1cbX9
```

2. Reference these credentials for each image that is deployed in the task definition:

[Update the application service image](https://github.ual.com/OET-DevOps-Team/Infra-DWJ/blob/master/Services/ecs-alb-endpoint.yaml#L140)
```yaml
          Image: !Sub ${ImagePath}
          RepositoryCredentials:
            CredentialsParameter: !Ref ArtifactorySecretArn
```

[Update the datadog image to the cloud v-docker path.](https://github.ual.com/OET-DevOps-Team/Infra-DWJ/blob/master/Services/ecs-alb-endpoint.yaml#L191) Also add in the RepositoryCredentials section.
```yaml
        - Name: !Sub ${AppCI}-datadog-agent
          Image: artifactorycloud.ual.com/v-docker/datadog/agent:latest
          RepositoryCredentials:
            CredentialsParameter: !Ref ArtifactorySecretArn
          PortMappings:
            - ContainerPort: 8126 # Import the value that is set at the SG and LB level
              HostPort: 8126
              Protocol: tcp
          Essential: true
          Environment:
```

[Update the log router image to the cloud v-docker path.](https://github.ual.com/OET-DevOps-Team/Infra-DWJ/blob/master/Services/ecs-alb-endpoint.yaml#L220) Also add in the RepositoryCredentials section.
```yaml
        - Name: !Sub ${AppCI}-log-router
          Image: artifactorycloud.ual.com/v-docker/amazon/aws-for-fluent-bit:latest
          RepositoryCredentials:
            CredentialsParameter: !Ref ArtifactorySecretArn
          Essential: true
          FirelensConfiguration:
            Type: fluentbit
            Options:
              enable-ecs-log-metadata: "true"
          DockerLabels:
            com.datadoghq.ad.tags: !Ref AppCI
```

3. Deploy

- Deploy the updated IAM execution role however it was created.
- Rerun the CI with the new image endpoint to push to.
- Deploy the CD job with the above template updates made to ECS
  - Ensure that the updated path is passing to the ECS creation template as expected.


That's it!

Feel free to each out to Jim Bendoraitis for questions about this implementation.