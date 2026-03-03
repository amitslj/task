# SCM Standards

## Introduction
The following establishes a standardized naming convention for repositories to ensure consistency, clarity, and ease of identification across projects. Following this standard helps in better organization, maintainability, and scalability of the repositories.

### Repository Naming Convention
When creating the repository, the repository name should follow the following standard format: 

`<TechArea>.<ApplicationCI>.<ApplicationCI>-<servicename>-<servicetype>`

+ `<TechArea>` - Represents the technology area of the application (e.g., AirportOps, Baggage-cargo, N4C). 
+ `<ApplicationCI>` - Application name (e.g., AAP, BJB, CXP, DXB) 
+ `<Servicename>` - Service name (e.g., SimulatorAdmin, PremiuimServices-BFF, PNRMgmt-PNRSearch) 
+ `<Servicetype>` - Service type (e.g., MS, UI, Lambda)

#### Example of a Standard Repository Name
For an application under the *AirportOps* technology area, with *AAP* as the application CI, and a repository for the *Simulator Admin-MS*, the standard repository name would be: 

`AirportOps.AAP.AAP-SimulatorAdmin-MS`

#### Repository standard template
[United-Airlines-Org/AODevSecOps.SandBox.SandBox-testrepo-MS](https://github.com/United-Airlines-Org/AODevSecOps.SandBox.SandBox-testrepo-MS)

### Branch Standardization
+ When a new repository is created, a branch named main is automatically created by default. 
+ The default branch only appears when you add source code or a README file to the repository.

#### Renaming Default Branch
+ As per the standard, the default branch should be renamed from main to master. 
+ This ensures consistency with existing repositories and aligns with internal development workflows.

#### Steps to Rename the Default Branch
+ Navigate to the repository in the Git 
+ Open the Branches settings. 
+ Rename the main branch to master.

![1](images/scm_standard_1.png)
![2](images/scm_standard_2.png)

### Branch Naming Conventions
To maintain consistency and improve collaboration, we follow a structured branch naming convention. This ensures clarity in identifying the purpose of a branch and helps streamline the development process.

#### Branch Naming Format
Each branch should be named using the following format

`[branch-type]/[ticket-number]-[short-description]`

+ `[branch-type]`: Indicates the purpose of the branch (feature, bugfix, hotfix, support). 
+ `[ticket-number]`: Refers to the associated issue/ticket number from the project management tool (e.g., JIRA.).
+ `[short description]`: A brief, meaningful description of the branch’s purpose.

#### Branch Types & Examples
1. Feature Branches (feature/) Used for developing new features.
    + Example: feature/1234-add-user-authentication
2. Bug Fix Branches (bugfix/) Used for fixing bugs identified during development or testing.
    + Example: bugfix/5678-fix-login-error 
3. Hotfix Branches (hotfix/) Used for urgent fixes that need immediate deployment to production.
    + Example: hotfix/9101-patch-security-vulnerability 
4. Support Branches (support/) Used for maintenance, configuration updates, or other non-feature-related work.
    + Example: support/1122-update-deployment-script 

!!! Tip "Note"

    + Always use lowercase letters for branch names. 

    + Use hyphens (-) to separate words in descriptions. 

    + Keep descriptions concise and meaningful. 

    + Ensure the branch is linked to a ticket number for tracking.

#### Setting Branch Protection Rules After Renaming a Branch
Once the branch has been renamed, it is important to configure branch protection rules to maintain code integrity and ensure proper review processes. 

Steps to Add Branch Protection Rules: 

Navigate to Branch Settings: 

+ Go to the repository settings. 
+ Click on Branches 
+ Click on Add classic branch protection rule
![3](images/scm_standard_3.png)
+ Add the Branch name pattern as master
![4](images/scm_standard_4.png)

#### Enable Required Pull Request Reviews
Check the option Require pull request before merging

+ Set the number of required approvers to 2 (recommended standard)
![5](images/scm_standard_5.png)
+ After enabling Require pull request before merging Click on Create
![6](images/scm_standard_6.png)
+ And in the repository general settings enable Delete head branches automatically
![7](images/scm_standard_7.png)

### Documentation
Maintain up-to-date documentation within the repository, including a README.md file that provides an overview, setup instructions, and usage guidelines

### Manage access
For managing access, you will see the following groups added as teams. Never add individuals to the teams manually. Anyone requiring access to the repositories should be added to the designated AD groups.
Steps to manage team access 

+ Navigate to the repository settings 
+ Click on Collaborators and teams, below you will see the Add teams' option as shown in below image
![8](images/scm_standard_8.png)
+ Add your AD group as shown in below image
![9](images/scm_standard_9.png)
+ After adding this AD Group repository is ready to use

### GitHub Cloud Repository Forking Disable
Forking of repositories within the organization is strictly prohibited to ensure code security and compliance. Admins must disable forking at both the organization and repository levels.

#### Steps to Disable Forking in GitHub
Disable Forking at the Repository Level

+ Go to Settings -> General. 
+ Scroll to Features. 
+ Uncheck Allow forking. 
![10](images/scm_standard_10.png)
+ Click Save changes

### GitHub Cloud Tag
1. Image Tag
    + Used to label artifacts in JFrog Artifactory, enabling promotion to higher environments and managing Artifactory limitations effectively
    + Format: <Image URL>:<Image Version>
        + Image URL: `artifactorycloud.ual.com:443/dockerlocal/harness/<TechDomain>/<ApplicationCI>/<Environment>/<Service>`
        !!! Tip "Example"
            artifactorycloud.ual.com:443/dockerlocal/harness/airportops/aap/dev/apis-checkinapis:2.0.13
2. Git Tag
    + Purpose: Links source code to image tags for enhanced traceability and aligns it with build versions through the CI/CD pipeline.  Critical for identifying source code tied to production releases.
    + Standards: The source code is tagged twice in its lifecycle
        + Continuous Integration Tag: <ArtifactImageVersion>
        !!! Tip "Example"
            Example: 2.0.13
        + Production Release Tag: release-<ArtifactImageVersion>
        !!! Tip "Example"
            Example: release-2.0.13