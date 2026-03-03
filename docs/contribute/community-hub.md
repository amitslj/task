---
tags:
  - Contribute
  - Mkdocs
---

# Community Hub

`Community Hub` documentation portal has been developed using `MkDocs` - a fast, simple and downright gorgeous static site generator that's geared towards building project documentation. Documentation source files are written in Markdown, and configured with a single YAML configuration file.
Read more about the tool [here](https://www.mkdocs.org/#mkdocs).

We have made use of AWS ECS to host this website, and using harness CICD pipelines to build and deploy the mkdocs application.

!!! info "You can also go through the Platform Community Hub Demo [Here](../Trainings/Harness-Trainings/community-hub-demo.md)"

## Pre-Requisite

Clone the `platform community hub` github repository.

```shell
git clone git@github.com:United-Airlines-Org/community-hub.git
```

## Installation

### Install with a Package Manager

If you have and use a package manager (such as apt-get, dnf, homebrew, yum, chocolatey, etc.) to install packages on your system, then you may want to search for a "MkDocs" package and, if a recent version is available, install it with your package manager (check your system's documentation for details). That's it, you're done! Skip down to [Getting Started](#getting-started).

If your package manager does not have a recent "MkDocs" package, you can still use your package manager to install "Python" and "pip". Then you can use pip to install MkDocs.

#### Installing MkDocs using pip

Install the `mkdocs` and other necessary packages using `pip3`:

> Note: The requirments.txt file is located in the community-hub root repository.

```python
pip3 install -r requirements.txt
```

### Getting Started

After cloning this project and considering that you have reached this stage after following the [installation](#installation) guide along with `mkdocs.yml`, just follow any one of the below methods to test the website on your [localhost](http://localhost:8000):

#### Mkdocs way!

In this method, you would use `mkdocs serve` command as below:

```python
$ mkdocs serve
INFO    -  Building documentation...
INFO    -  Cleaning site directory
INFO    -  The following pages exist in the docs directory, but are not included in the "nav" configuration:
             - GettingStarted/index.md
             - Harness/info.md
             - Onboardings/index.md
             - Onboardings/OET EKS OverView/Traing on EKS Cluster Setup.md
             - Skeleton/Tools/sonar.md
             - Skeleton/Tools/Veracode/index.md
             - Trainings/index.md
             - Trainings/adv-training.md
             - Trainings/cd.md
             - Trainings/ci.md
             - Trainings/templates.md
             - application/harness.md
             - best-practices/index.md
             - best-practices/standards/index.md
             - best-practices/standards/harnesscommunity.md
             - best-practices/standards/tagging.md
             - faq/index.md
             - faq/ApplicationHelp/serviceupdate.md
             - faq/Devops-Links/untagged-assets/assets.md
             - faq/Harness-Showcase/index.md
             - harness-knowhow/index.md
             - harness-knowhow/artifactory-saas.md
             - on-prem-docs/README.md
             - on-prem-docs/SSMInstallations/Media/SSMInstallation.md
             - support/index.md
[I 191125 18:05:35 server:296] Serving on http://127.0.0.1:8000
```

and you now should have the portal up and running on your [localhost](http://localhost:8000)

### How to Contribute

#### Branching Strategy

The Harness Pipelines are triggered when a author's branch is merged to the main, or a pull request is submitted against main. This means that when a PR is submitted from an author's branch to the main branch will render the "Review" instance of the MkDocs Community Hub Website automatically. This rendered content is found at [https://review.platform.ual.com].

Similarly, when changes that are approved in the PR are merged into main, a pipeline is triggered to publish these approved changes to the production, or public, version of the site. When a merge to main from author's branch is performed a pipeline is triggered to publish these changes to the instance of the site found at [https://platform.ual.com].

![tbd-branching-stratergy](images/tbd_branching_stratergy.png)

#### Where the docs are residing?

You would find all of the content for this portal residing under `docs/` location, which you should be able to see straight up after swithcing to the new branch after cloning.

#### Structure of docs

The structure should be something like below:

```shell
├── Dockerfile
├── README.md
├── docs
│   ├── CICD-Platform
│   │   └── index.md
│   ├── GettingStarted
│   │   └── index.md
│   ├── GithubActions
│   │   └── index.md
│   ├── Harness
│   │   └── info.md
│   ├── Onboardings
│   │   ├── MemberOnboarding
│   │   │   ├── Media
│   │   │   │   ├── image1.png
│   │   │   │   ├── image10.png
│   │   │   │   ├── image11.png
│   │   │   │   ├── image12.png
│   │   │   │   ├── image13.png
│   │   │   │   ├── image14.png
│   │   │   │   ├── image15.png
│   │   │   │   ├── image16.png
│   │   │   │   ├── image17.png
│   │   │   │   ├── image2.png
│   │   │   │   ├── image3.png
│   │   │   │   ├── image4.png
│   │   │   │   ├── image5.png
│   │   │   │   ├── image6.png
│   │   │   │   ├── image7.png
│   │   │   │   ├── image8.png
│   │   │   │   └── image9.png
│   │   │   └── newmember.md
│   │   ├── OET EKS OverView
│   │   │   ├── Media
│   │   │   │   ├── image1.png
│   │   │   │   └── image2.png
│   │   │   └── Traing on EKS Cluster Setup.md
│   │   ├── TeamsToKnow
│   │   │   └── Teams.md
│   │   └── index.md
│   ├── Skeleton
│   │   └── Tools
│   │       ├── Artifactory-saas.md
│   │       ├── Veracode
│   │       │   ├── AppTeam
│   │       │   │   ├── Veracode.md
│   │       │   │   └── VeracodeDevops
│   │       │   │       └── media
│   │       │   │           ├── image1.png
│   │       │   │           ├── image10.png
│   │       │   │           ├── image2.png
│   │       │   │           ├── image3.png
│   │       │   │           ├── image4.png
│   │       │   │           ├── image5.png
│   │       │   │           ├── image6.png
│   │       │   │           ├── image7.png
│   │       │   │           ├── image8.png
│   │       │   │           └── image9.png
│   │       │   ├── DevOps
│   │       │   │   ├── Veracode.md
│   │       │   │   └── VeracodeSCORE
│   │       │   │       └── media
│   │       │   │           ├── image1.png
│   │       │   │           └── image2.png
│   │       │   └── index.md
│   │       ├── datadog.md
│   │       ├── github.md
│   │       ├── sonar.md
│   │       ├── sonarqube.md
│   │       └── wiz.md
│   ├── TeamCity
│   │   ├── StarterKit
│   │   │   ├── CodePipelineArtifacts
│   │   │   │   └── CFN
│   │   │   │       ├── application-ssm-params.yaml
│   │   │   │       ├── dynamodb-tables.yaml
│   │   │   │       ├── ecs-cluster-frontend.yaml
│   │   │   │       ├── lambda-resources.yaml
│   │   │   │       └── sqs-queues.yaml
│   │   │   ├── CodePipelineCFT
│   │   │   │   ├── codepipeline.yaml
│   │   │   │   ├── ssm-values
│   │   │   │   │   └── dev.json
│   │   │   │   └── ssm.yml
│   │   │   ├── Services
│   │   │   │   ├── ecs-api-service.yaml
│   │   │   │   ├── ecs-service.yaml
│   │   │   │   └── lambda-listener.yaml
│   │   │   └── index.md
│   │   ├── TeamCity.md
│   │   ├── TeamcityInfra
│   │   │   ├── InfraDeployments.md
│   │   │   └── Media
│   │   │       ├── image1.png
│   │   │       ├── image2.png
│   │   │       ├── image3.png
│   │   │       ├── image4.png
│   │   │       ├── image5.png
│   │   │       ├── image6.png
│   │   │       └── image7.png
│   │   └── media
│   │       ├── image1.png
│   │       ├── image2.png
│   │       ├── image3.png
│   │       └── image4.png
│   ├── Trainings
│   │   ├── adv-training.md
│   │   ├── cd.md
│   │   ├── ci.md
│   │   ├── index.md
│   │   └── templates.md
│   ├── application
│   │   ├── harness.md
│   │   └── index.md
│   ├── best-practices
│   │   ├── index.md
│   │   └── standards
│   │       ├── harnesscommunity.md
│   │       ├── index.md
│   │       └── tagging.md
│   ├── contribute
│   │   ├── community-hub.md
│   │   ├── index.md
│   │   ├── pipeline.md
│   │   └── template.md
│   ├── faq
│   │   ├── ApplicationHelp
│   │   │   ├── inputset.md
│   │   │   ├── request_veracode_profile.md
│   │   │   ├── runpipeline.md
│   │   │   └── serviceupdate.md
│   │   ├── Devops-Links
│   │   │   ├── Artifactory
│   │   │   │   └── migrations.md
│   │   │   ├── crossaccount
│   │   │   │   ├── Media
│   │   │   │   │   ├── LoginDetails.jpg
│   │   │   │   │   ├── LoginInfo.jpg
│   │   │   │   │   ├── RoleSwitch.jpg
│   │   │   │   │   ├── STG.png
│   │   │   │   │   ├── STGinfo.png
│   │   │   │   │   └── Tagging.png
│   │   │   │   └── rolelogin.md
│   │   │   └── untagged-assets
│   │   │       └── assets.md
│   │   ├── Harness-Showcase
│   │   │   └── index.md
│   │   ├── Help
│   │   │   ├── OfficeHours
│   │   │   │   └── officehours.md
│   │   │   └── cloudrequest
│   │   │       └── supportrequest.md
│   │   └── index.md
│   ├── harness-knowhow
│   │   ├── artifactory-saas.md
│   │   └── index.md
│   ├── index.md
│   ├── on-prem-docs
│   │   ├── README.md
│   │   └── SSMInstallations
│   │       └── Media
│   │           └── SSMInstallation.md
│   └── support
│       └── index.md
```

Here you can see that we have created a main folder for topic inside `docs/` and have placed all of our markdowns inside that folder.
Images are to be placed under `static/` sub-folder inside your topic folder, as depicted above.

> Tip1: Please make sure that you strictly follow markdown hierarchy while creating files, as the Table of Contents auto-created for each page heavily depends on how well the file is structured. An ill-structured markdown would not have a proper ToC generated using this framework. Please refer examples available to get some idea on this.

> Tip2: Try to paste contents from consoles instead of screenshots, as that gives users a chance to search by text!

#### Building the menu tabs for new topics

If you are adding a brand new topic and its contents, you would also need to add them onto your `mkdocs.yml` so that it would be reflected on the GUI under menu items. To do so, head over to the file and add your topics and structure under `nav:` section as below:

```yaml
nav:
- Home:
  - index.md
  - Onboardings:
    - Application Onboarding:
      - Core Process: application/index.md
    - New Member Onboarding:
      - Onboarding process: Onboardings/MemberOnboarding/newmember.md
      - Teams To know: Onboardings/TeamsToKnow/Teams.md
- CICD Platform:
  - CICD-Platform/index.md
  - Harness:
    - CI Guide: documentation/Common-Ci-Guide.md
    - Delegates:
      - Common Delegates: documentation/Common-Delegates.md
      - Delegate NextGen CI Helm Chart: documentation/delegate_nextgen_ci_helm_chart.md
      - Delegate NextGen CD Helm Chart: documentation/delegate_nextgen_cd_helm_chart.md
    - Templates:
      - CI Templates:
        - NodeJS CI: documentation/.harness/templates/stage/ci/stgt-ci-nodejs/README.md
        - Java CI: documentation/.harness/templates/stage/ci/stgt-ci-java/README.md
        - Dotnet CI: documentation/.harness/templates/stage/ci/stgt-ci-dotnet/README.md
```

Sections and Sub-sections are to be created accordingly so that they would appear on the portl as intended.

#### Building metadata for markdown content

Now with the roll out of tags/labels, automatic grouping of content based on topics is done using the _metadata_ associated with markdown files. Most of them are currently lacking this data. We will be adding them on a logical basis going forward. This would also include upstream _templates_ documentation as well.

To achieve this, we need to add two items for any eligible markdown file:

```markdown
---
description: Validation certificate error
tags:
 - nodejs
---
```

`tags` is what helps our framework to understand how the content has to be grouped. We have created most popular _tags_ under _docs/tags/_ and we would need to add-on to this list if we are introducing more tags in future. For existing tags, all you need to do is add these metadata to any existing or new markdown files and Community Hub would automagically refresh the corresponding `tag` in realtime (in local) or with the help of a follow-up commit and pipeline execution in Harness.

#### Creating re-directing URLs

Due to various reasons we would need to tweak existing content and the foremost one in that list would be to adhere to a compliance policy. To facilitate recent D&I policy roll out we might have to rename a few files which would then cause broken bookmarked links among various Customers. To handle that scenario, you can rename any existing file to maintain this compliance and create an entry to the _mkdocs.yml.j2_ under the `redirects` section as below:

```yaml
    redirect_maps:
          'documentation/dotnet_ci.md': 'documentation/.harness/templates/stage/ci/stgt-ci-dotnet/README.md'
```

> More details under [here](https://pypi.org/project/mkdocs-redirects/){:target="_blank"}

#### Contributors of content is auto-added to docs

With the latest roll out, all Contributors of a content within Community Hub would be automatically captured and published at the bottom of every page based on the commits made to the file.

#### Testing changes on local

Please make sure that you test out all your changes on your local, before making code commits. For further instructions on testing it on your local, follow the [getting started](#getting-started) guide above.

#### Merging your changes onto Community Hub

##### Pre-requisite

- Always ensure that you commit changes to your custom branch created and **not** directly to `main`.
- Your dev changes should always be merged and tested on review page using pull requests first sent to `main`.

- Make sure that your branch is always merged with `main` branch before submitting PRs, to ensure that you are not facing any _conflicts_. You can try something like below:

```yaml
  git merge main
```

from your local branch to get this done.

##### Submit a Pull Request

Once you make sure that there are no conflicts, go ahead and submit a Pull Ruquest. You should be able to review your changes using the endpoint [https://review.platform.ual.com/](https://review.platform.ual.com/) from within the PR.

![PR-Community-Hub](../contribute/images/pr-community-hub-cicd.png)

Github PR will be updated with comments once the harness CICD pipeline is started with the pipeline url details and after the pipeline is successfully completed with the status.

![gh_pr_comments](../contribute/images/gh_pr_comments.png)

![gh_pr_comments-1](../contribute/images/gh_pr_comments-1.png)

Harness CICD will be triggered automatically when a new PR is created in github.
![Review-Community-Hub](../contribute/images/review-community-hub-cicd.png)

Harness CICD will be triggered automatically when a PR is merged into main branch.
![Community-Hub](../contribute/images/community-hub-cicd.png)

Once this pipeline is successfully reviewed and approved and merged, you can go ahead with validation as below:

| Branch                    | Endpoint                                                                                          | Harness Pipeline |
|---------------------------|---------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------
| main                      | [https://platform.ual.com/](https://platform.ual.com/) | [Community-Hub](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/OperationsTechnology/projects/DSD/pipelines/communityhubcicd/pipeline-studio/?storeType=INLINE)|
| All others                | [https://review.platform.ual.com/](https://review.platform.ual.com/)    | [Review-Community-Hub](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/OperationsTechnology/projects/DSD/pipelines/ReviewCommunityHub/pipeline-studio/?storeType=INLINE) |

??? info "Please go through the quick demo video here"

![type:video](../contribute/images/community-hub-contribute.mp4)
