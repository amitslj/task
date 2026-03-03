---
title: How to update a custom property value in a GitHub repository.
tags:
  - GitHub
---

## Purpose
How to set the value of a custom property on a repository in GitHub. GitHub has introduced a new feature to apply custom properties to a repository. The custom properties are metadata in the form of a key-value pair that allows for better organization of repositories. Custom properties are only able to be updating by repository owners and GitHub admins. For additional information regarding GitHub custom properties, please read the GitHub documentation about custom properties. (https://docs.github.com/en/organizations/managing-organization-settings/managing-custom-properties-for-repositories-in-your-organization)

The Application Security team has started an initiative to use the AppCI custom property to map repositories to their corresponding AppCI value in CMDB. By implementing this feature across all repositories (old and new) in the United-Airlines-Org GitHub, it will allow the Application Security team to correlate security findings from repositories to their respective AppCIs. In addition, having up to date AppCI metadata in the repositories will help organize GitHub so developers can better understand the organization of the repositories with respect to their applications and will assist new developers during their onboarding, as well as assist GitHub administrators archiving outdated repositories.

## Solution

!!! question "Assistance"

    Please go through the instructions on setting the custom property below and if you still need assistance, please reach out to the Application Security team.

By default, all repositories under the United-Airlines-Org GitHub organization have an AppCI custom property applied. This is a required field for all repositories and has a default value of “Unassigned”. In order to update this value, the user must be an administrator of the repository.

- To access this value, navigate to the repository homepage in GitHub. In the “About” section of the repository, there is a link to “Custom properties”:

![image](../images/custom_properties_in_about.png)

- Click on the “Custom properties” link to view the value of the AppCI custom property.

![image](../images/appci_value_in_custom_properties.png)

- To change the value of the custom property, navigate to the repository settings page. There you will find a “Custom properties” page where the AppCI value can be set. Click the Edit button to set the value.

![image](../images/custom_property_with_edit_button.png)

- Once the value has been updated, click “Save changes” to save the value.

![image](../images/set_appci_value_and_save.png)