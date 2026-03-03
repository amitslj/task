---
title: How To Create Github Harness Connector and Webhook
tags:
  - Harness
  - Github
  - Connector
  - Webhook
---

## Purpose

How To Create New Github Harness Connector and Webhook

## Solution

!!! info "Github Harness Connector Naming Standards"

    The naming convention for github harness connector should be {TechArea}-Github-Cloud

    Please find the below sample techArea github harness connector.

    ![sample_github_connector](../images/sample_github_connector.png)

### Create Github Connector

To Create New github harness connector, please follow below instructions steps.

* Login into Github with your new service account credentials by fetching them from [TSS](https://tss.ual.com/).

!!! warning "service account"

    If you haven't created the service account yet, please go through the doc [here](../How-Tos/create_new_ad_service_account.md)

* Once you have logged-in into github with your new service account, create a personal access token(classic).

!!! note "Personal Access Token Permissions"

    * The GitHub user account that you use to create the token must have admin permissions on the repo.
    ```shell
    Login Github.com via Svc Account -> Settings -> Developer Settings -> Personalized Access Tokens -> Generate New Token (classic) 
    ```
    * Provide a name and Expiration timeline after choosing the appropriate access listed 
    * The token must have all repo, user, and admin:repo_hook scopes. GitHub doesn't provide a way to scope tokens for read-only access to repos.

    ![github_pat_permissions](../images/github_pat_permissions.png)

    * Copy the PAT and save it in Harness and keep it with you for reference.
    * For GitHub organizations that use SAML single sign-on (SSO), you must authorize the token for use with SAML single sign-on.

    !!! tip "Validate Github PAT"

        You can validate your token from the command line before using it in Harness. For example:
        
        ```shell
          curl -i https://api.github.com -u <username>:<token>
        ```

* Now create harness github connector by clicking on this link [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/connectors).
* Choose connector type as `github`, and provide the standard github harness connector name as mentioned above.
![github_connector_name](../images/github_connector_name.png)
* Provide the github account details as mentioned in the snapshot below. Make sure to provide the github rep name on which the service account has admin access to test the connectivity.
![github_account_details](../images/github_account_details.png)
* Add the github username and personal access token. Make sure to `Enable API Access` and provide same token for API Authentication.
![github_connector_credentials](../images/github_connector_credentials.png)
* Choose connect to the provider as `Connect through a Harness Delegate`.
![github_connector_provider](../images/github_connector_provider.png)
* Choose any available delegate in the delegate setup section.
![github_connector_delegate](../images/github_connector_delegate.png)
* Once all the steps are completed, the connection test with github should be successful. Now you're all set to use the github harness connectors in your pipeline.
![github_connector_test](../images/github_connector_test.png)

!!! tip "Bi-directional Sync"

    Once Connector set up is completed please add a webhook for the connector so that bi-directional sync is enabled if the connector is used to save any template in GitHub Repository "Harness.Contributors.DRY-Templates-Depot"

### Harness Webhook

We have enabled Harness Git Experience bidirectionally sync feature between Harness and your Git repo.

With bidirectional sync feature for Git Experience, changes made on either the Git repo or Harness are synched automatically. This is help fixing the github rate limit issues as it is use the harness entity to fetch the required templates from the github repository instead of directly making api calls to the external github repository.

* To configure a webhook at the account or organization or project level. Follow the below steps.

!!! info "Harness Create Webhook"

    #### Account

    To configure a webhook at the account scope, go to Account Resources > Webhooks, and then select New Webhook.

    ![account_webhook](../images/account_webhook.png)

    #### Organization

    To configure a webhook at the organization scope, go to Account Resources > Organizations, select your organization, and then, in the Organization Resources section, select Webhooks.

    ![org_webhook](../images/org_webhook.png)

    #### Project

    To configure a webhook at the project scope, go to Projects, select your project, and then select Webhooks.

    ![project_webhook](../images/project_webhook.png)

* Select or create a `Harness Git Connector` for your github repo. </br>
  To create new github connector click on this [link](#create-github-connector)

![webhook_git_connector](../images/webhook_git_connector.png)

* Select the github repo where you are going to store the Harness entities. </br>

![webhook_git_repository](../images/webhook_git_repository.png)

* Enter the path to the location in the github repo that stores your Harness entities. </br>

![webhook_file_path](../images/webhook_file_path.png)

> Note: The Folder Path setting is optional. If you omit a folder path, Harness will sync everything in the repo.

* Once you click add, the webhook will be created. You can navigate to your github repo webhook settings to see the new webhook.

![github_webhook_connection](../images/github_webhook_connection.png)

* In the Harness Webhooks page, you can see the Events tab. Once you have synched an entity with the Github repo, the Git events are displayed here. You can view Git event Ids for troubleshooting.

![webhook_events](../images/webhook_events.png)
