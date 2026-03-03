# Score DevOps and Architecture:
### Enterprise Architecture Team:

Before DevOps start their work Enterprise architecture team work with the development teams to develop, come up with their architectures, help to design any of their enhancements or solutions that they have, and generally they're supposed to review any of the different architecture diagrams and approve them before the DevOps team would take them on to go and implement. Before we start building, they will be providing us a finished architecture diagram. You can find those diagrams in the team’s chat. So, they're kind of the first people that typically engage with the development team and before we start building, they should be providing us with a finished architecture diagram which typically we'll be stored in teams

### Infrastructure and Engineering:
They manage our on Prem stuff but they also have different resources that help us with things like firewall rules or teams that help us with AD group requests or. DBA, Cloud engineering and the cloud monitoring team live under this team

### Cloud Engineering Team:
This is the team that sets up all of the VPC'S at United And they also handle creating the standard IAM roles and provisioning those automated pieces for the for the different development teams, which we rely on as well in order to fuel our CICD. So, this team has an intake form. So if there is a time when people get stuck related to VPC endpoints or like transit gateways or things that are out of our control. That's where we would instruct them to submit a cloud support request through service now.
### Enterprise Monitoring Team:
  we were looking for help with datadog or setting up data dog monitors or items like that this is the team that you would be submitting requests to.
### Cloud Security Team:
So they would help us with items like recommending how do we remediate security vulnerabilities and the questions about security findings that are in Wiz. anything in general typically about security within our AWS environments.



# Score Applications Team:
## Score DevOps and Architecture Team:


### AWS-UAL-Account-IDs
 
 So each of the technology areas that like airport OPS or baggage or crew, they actually have their own set of accounts within United So within United, we have a four account structure where we do Dev, QA, stage and prod and each of those technology areas also have the corresponding account that is uniquely isolated from each other or is independent of each other, since they're different accounts and different VPC's, so they're completely independent. So, whenever we're doing our CICD or development for our pipelines, we definitely need to do this four times. So, we should try to automate everything as much as we can. And we're also building in multiple regions so. We wanna try to parameterize out anything that may be unique to that environment. So that way we don't have to create a forked template to do the same job just twice.
 ### Service Account:
   We use our service account to create all our CI/CD roles.
## AWS Login
### Thycotic:
  When you login to thycotic you will get a MFA notification on your phone for through duo. Here there are NPPID and PPID . NPPID stands for Non privileged production ID and used to login to  Dev and QA . PPID stands for privileged Production ID to login to Stage and Production.
### Debugging Policy errors:
 If you're trying to run a job within Team City and you see that we're getting like IAM Policy errors or it's saying like permission not allowed or forbidden. That's where take a look at the different roles.  You could go to service Policy and kind of look at like the boundary policy If you try to create an IAM role and it doesn't include OET. This service account will not have the permission to be able to create it or to assume it's so. And then additionally for the service account we use this service account role to create the CICD role.
  
### AWS Regions we use mostly:
 So, within our AWS environments, we only use two regions. US-EAST-1 And US-EAST-2. We will want app team to use US-EAST-2 most That's just because North Virginia for AWS, it's one of the first regions that they push different changes to, or they introduce new services to. So, it's historically been a little bit more unstable than the other regions.
### About VPC:
   Each account will have one VPC setup and have App-tier subnets and data-tier subnets and EKS-tier subnets. App-tier subnets have all the services and all the DB s will go into data-tier subnets.
### AWS Support : 
 We have a enterprise account so we are allowed to create a different cases and different people will reach out and help us with the technical issues we are facing.

### AWS Saml login:
  Here is the saml login link that provides more information about the Saml login details.

