# Harness RBAC Standards

## Introduction
Harness is the enterprise tool for United for CI/CD processes and is widely used by large number of users. It becomes imperative that this tool follows standardized authentication and authorization. This document does *not* cover in detail the role based access controls (RBAC) for harness, but covers the standards that were adopted to implement RBAC.

## Pre-requisites
In Harness we have the account United Airlines Inc at the top of the hierachy, followed by the Organizations which are primarily 14 TechAreas and under them are the multiple projects. 

For role based access control we have the

- Users
- User groups
- Service Accounts
- Roles
- Resource groups

User groups in Harness are mapped to Azure Directory (AD) in United. The following are some significant user groups existing in Harness

- `UAL-Harness-Admin-DGG` admin group that has account admin privileges in account scope
- `UAL-Harness-Contributors-DGG` contributors group that had account and all child resources in scope
- `UAL-Harness-{TechArea}-{AppCI}-Admin-DGG` project scope admin privileges
- `UAL-Harness-{TechArea}-{AppCI}-Execute-DGG` project scope execute privileges

below diagram depicts the relationship between the AD groups in harness and their role bindings and role-resource groups

![current state](images/Harness%20RBAC%20Model.png)

harness follows a hierarchical model for RBAC. That means that the account level user groups will supersede the org level and project level user groups

![hierarchy](images/Harness%20RBAC%20Hierarchy.png)

## Project Admin controls
The project admin user groups in Harness `UAL-Harness-{TechArea}-{AppCI}-Admin-DGG` is role bound to `project-admin` role.

This role elevates the privileges of the project admin to create other user groups manually which do not map to the AD scheme thus leading to maintenance and security loopholes.

As a standard, all permissions shown in the role binding will be removed.

## Harness Admin controls
The account level admin user group `UAL-Harness-Admin-DGG` is a widely permissive user group. Users under this group can easily create/edit/delete most of the harness resources and pose a considerable security risk. The permissions for the following access control will be restricted to view only.

## Super Admin
A super admin group `UAL-Harness-Super-Admin-DGG` user group will have admin privileges account level and only managers and above in the hierarchy will be part of this group to enforce tighter RBAC.

## Org level controls
Project admin and project execute user groups mentioned above provide access to only project level scope under any Organisation. There may be a need to provide users with access to multiple projects under an organisation or multiple organisations. Adding users to all of the projects under one or more project level user groups via AD SCIM process is very cumbersome and does not provide a good user experience.

This is addressed by creating Org level user groups that can be managed by AD SCIM integration. By creating mutliple Org level user groups, users can be mapped to multiple orgs and projects under them without having to grant them account scope privileges. For example a user group is created for each of `AirportOps, Baggage, CustomerTechnology, DataAnalytics` etc. Why this approach would work as opposed to just the one Org level user group? Creating just one Org level user group would pose security risk of granting users permissions to all Organisations. Creating one user group per org will restrict users in creating/editing/deleting of account level resources such as pipeline templates/secrets/connectors etc. and permit access only to their org and underlying projects.

These organisation level user groups will be bound by `Organisation User` role that will have enough privileges to create/edit pipelines, shared resources, environments, secrets and connectors. The `Organisation User` role will exist in all Organisations within harness and will be mapped to the Org level user groups.

![harness org user group](images/Harness%20RBAC%20Future%20state.png)

## Roles and permissions
Below table describes the various roles and permissions

### Access-Delegate

| Function                  | View | Create | Edit | Delete | Access | Manage |
|---------------------------|------|--------|------|--------|--------|--------|
| Administrative functions  | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| cloud cost management     | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| Infrastructure as code    |      |        |      |        |        |        |
| Supply chain assurance    |      |        |      |        |        |        |
| continuous error tracking |      |        |      |        |        |        |
| gitops                    | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| environment groups        | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| developer portal          |      |        |      |        |        |        |
| service reliability       | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| services                  | :white_check_mark: | :x: | :x: | :x: | :white_check_mark: | :x: |
| shared resources          | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| policies                  | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| feature flags             |      |        |      |        |        |        |
| security tests            | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| chaos                     |      |        |      |        |        |        |
| discovery                 |      |        |      |        |        |        |
| code                      |      |        |      |        |        |        |
| environments              | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| pipelines                 | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |     

### Account Read Only

| Function                  | View | Create | Edit | Delete | Access | Manage |
|---------------------------|------|--------|------|--------|--------|--------|
| Administrative functions  | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| cloud cost management     | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| Infrastructure as code    |      |        |      |        |        |        |
| Supply chain assurance    | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| continuous error tracking | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| gitops                    | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| environment groups        | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| developer portal          |      |        |      |        |        |        |
| service reliability       | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| services                  | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| shared resources          | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| policies                  | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| feature flags             |      |        |      |        |        |        |
| security tests            | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| chaos                     | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| discovery                 | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| code                      | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| environments              | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| pipelines                 | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |

### harness-contributors

| Function                  | View | Create | Edit | Delete | Access | Manage |
|---------------------------|------|--------|------|--------|--------|--------|
| Administrative functions  | :white_check_mark: | :white_check_mark: | :white_check_mark: | :x: | :x: | :x: |
| cloud cost management     | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| Infrastructure as code    |      |        |      |        |        |        |
| Supply chain assurance    |      |        |      |        |        |        |
| continuous error tracking |      |        |      |        |        |        |
| gitops                    |      |        |      |        |        |        |
| environment groups        | :white_check_mark: | :white_check_mark: | :white_check_mark: | :x: | :white_check_mark: | :x: |
| developer portal          |      |        |      |        |        |        |
| service reliability       | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| services                  | :white_check_mark: | :x: | :x: | :x: | :x: | :white_check_mark: |
| shared resources          | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :x: | :white_check_mark: |
| policies                  | :white_check_mark: | :white_check_mark: | :white_check_mark: | :x: | :x: | :x: |
| feature flags             | :white_check_mark:| :white_check_mark: | :white_check_mark: | :x: | :x: | :x: |
| security tests            | :white_check_mark: | :white_check_mark: | :white_check_mark: | :x: | :x: | :x: |
| chaos                     | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :x: | :x: |
| discovery                 |       |       |      |         |           |        |
| code                      |       |       |      |         |           |        |
| environments              | :white_check_mark: | :white_check_mark: | :white_check_mark: | :x: | :white_check_mark: | :x: |
| pipelines                 | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :x: | :x: |

### Account Admin

| Function                  | View | Create | Edit | Delete | Access | Manage |
|---------------------------|------|--------|------|--------|--------|--------|
| Administrative functions  | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| cloud cost management     | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| Infrastructure as code    |  :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| Supply chain assurance    | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| continuous error tracking | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| gitops                    | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| environment groups        | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| developer portal          | :white_check_mark:    | :white_check_mark:      | :white_check_mark:      | :white_check_mark:        | :white_check_mark:        | :white_check_mark:        |
| service reliability       | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| services                  | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| shared resources          | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| policies                  | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| feature flags             | :white_check_mark:     | :white_check_mark:       | :white_check_mark:     | :white_check_mark:       | :white_check_mark:       | :white_check_mark:       |
| security tests            | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| chaos                     | :white_check_mark:     | :white_check_mark:       | :white_check_mark:     | :white_check_mark:      | :white_check_mark:      | :white_check_mark:       |
| discovery                 | :white_check_mark:      | :white_check_mark:       | :white_check_mark:     | :white_check_mark:       | :white_check_mark:       | :white_check_mark:       |
| code                      | :white_check_mark:     | :white_check_mark:       | :white_check_mark:     | :white_check_mark:       | :white_check_mark:       | :white_check_mark:      |
| environments              | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| pipelines                 | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |

### Organisation User

| Function                  | View | Create | Edit | Delete | Access | Manage |
|---------------------------|------|--------|------|--------|--------|--------|
| Administrative functions  | :white_check_mark: | :white_check_mark: | :white_check_mark: | :x: | :x: | :white_check_mark: |
| cloud cost management     |  |  |  |  |  |  |
| Infrastructure as code    | :white_check_mark:     |  :white_check_mark:      | :white_check_mark:     |  :x:      |  :x:      | :white_check_mark:       |
| Supply chain assurance    | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| continuous error tracking | :white_check_mark: | :white_check_mark: | :white_check_mark: | :x: | :x: | :x: |
| gitops                    | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| environment groups        | :white_check_mark: | :white_check_mark: | :white_check_mark: | :x: | :x: | :white_check_mark: |
| developer portal          |      |        |      |        |        |        |
| service reliability       | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| services                  | :white_check_mark: | :white_check_mark: | :white_check_mark: | :x: | :x: | :white_check_mark: |
| shared resources          | :white_check_mark: | :white_check_mark: | :white_check_mark: | :x: | :x: | :white_check_mark: |
| policies                  | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| feature flags             |  :white_check_mark:    |  :white_check_mark:      | :white_check_mark:     |  :x:      |  :x:      |   :x:     |
| security tests            | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| chaos                     | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| discovery                 |  |  |  |  |  |  |
| code                      | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| environments              | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :x: | :white_check_mark: |
| pipelines                 | :white_check_mark: | :white_check_mark: | :white_check_mark: | :x: | :x: | :x: |
| software engineering insights | :white_check_mark: | :x: | :x: | :x: | :x: | :x: |
| webhooks | :white_check_mark: | :white_check_mark: | :white_check_mark: | :x: | :x: | :x: |