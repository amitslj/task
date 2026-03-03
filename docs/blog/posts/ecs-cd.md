---
date: 2023-11-08
authors: [Arun]
categories:
  - ECS CD
title: ECS CD Standard Template
---

## V1.0.0

!!! info "ECS CD Template"

      - [X] [Template]  - Click on the link to view the harness stage ECS CD template v1.0.0 version.
      - [x] [Documentation] - Click on the link to view the updated documentation for v1.0.0 template.

      [Template]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtcdecs/template-studio/Stage/?versionLabel=v1.0.0
      [Documentation]: ../../documentation/templates/stage/cd/stgt-cd-ecs/README.md

- Gitclone step is added to clone `EHA.Plaform.Harness-Infra-Common` repostory to fetch ecs cloudformation manifest files and export.py script to dynamically source parameters. </br>
- Export custom step to export ecs application environment, region and service specific parameters to be rendered during run-time. </br>
- ECS Rollback deployment using services and environments to deploy applicaiton to ECS.
- export.py script is used to source all the environment , region and service specific parameters from the single parameters.json file and it will render to the ECS deployment based on the input paramaters environment, service and region.
- Datadog logs have been enabled for the ECS containers running application using DD_SOURCE.
