---
title: Harness CI templates
tags:
  - CI
  - Templates
  - Harness
---

!!! warning "CI Templates"

    The Harness CI templates catalog provides information about existing CI standardized template solutions.

## CI Templates

Harness CI templates catalog. This catalog provides you with templates and instructions for setting up Continuous Integration (CI) for different technologies.

### [Java](../../../documentation/templates/stage/ci/stgt-ci-java/README.md) </br>

The Java CI template is designed to streamline the Continuous Integration (CI) process for projects using Maven as the build and dependency management tool. It provides a standardized structure and predefined configuration that helps automate the build, test, and publish artifacts processes. This ./documentation outlines the usage of the Maven CI template and provides instructions on how to integrate it into your CI workflow. </br>

### [NodeJS](../../../documentation/templates/stage/ci/stgt-ci-nodejs/README.md) </br>

The NodeJS CI template enables building of stacks based on JavaScript. The build functionality works by installing the dependent NPM packages, and then invoking the build using package.json. The contents of `dist/` folder and containerized version of it are made available as a docker image and published to artifactory cloud[artifactorycloud.ual.com/l-docker] docker container registry for CD usage and reference.

Additionally this template lints the code if `lint` script is provided in the `package.json` or will perform `eslint` if `.js` files are found in the `src` directory. If none are found then reports the error in CI job log.

Furthermore, this template also enables to run application test cases if `test` script is provided in the `package.json`. `NPM_BUILD_ARGS` parameter can be used to pass custom test args.

### [DotNet](../../../documentation/templates/stage/ci/stgt-ci-dotnet/README.md) </br>

The Dotnet CI template implements the ability to restore .NET packages, build, test, pack and publish the nugest packages to cloud artifactory registry.
package .NET Framework Applications projects.

### [C](../../../documentation/templates/stage/ci/stgt-ci-c/README.md) </br>

The C CI template is designed to streamline the Continuous Integration (CI) process for C language projects using multiple build systems including Make, CMake, and Autotools. It provides automated build detection, comprehensive testing support, security scanning integration, and containerization capabilities for both library and application development workflows.

### Lambda

> Note: The current standard dotnet and java ci template versions v1.0.1 supports lambda CI builds.

#### [Lambda CI Dotnet](../../../documentation/templates/stage/ci/stgt-ci-dotnet/README.md) </br>

This Stage template would support docker build and push with Security scans for dotnet languages. This Stage template is created by combination of steps and security approved step templates.

#### [Lambda CI Java](../../../documentation/templates/stage/ci/stgt-ci-java/README.md) </br>

This Stage template would support docker build and push with Security scans for Java languages. This Stage template is created by combination of steps and security approved step templates.

#### [Lambda CI Python](../../../documentation/templates/stage/ci/lambda/stgt-ci-lambda-python/README.md) </br>

This stage template can be adapted to compress various .py file types from specified directories and include additional folders based on specific conditions. By modifying the file extension and folder names, it can be customized to suit different project structures and requirements. Additionally, the inclusion of dependency checks ensures that all necessary packages are installed before zipping the files, enhancing the template's utility for deployment and distribution tasks.

### Docker

#### [Docker Build](../../../documentation/templates/step/ci/st-dockerbuild/README.md) </br>

This template will be used to build the docker file. This also tags the docker image which will then be later used for wiz scans and docker push. </br>

#### [Docker Scan](../../../documentation/templates/step/ci/st-dockerscan/README.md) </br>

This template is used to verify the docker file and flag if there are any OnPrem Artifactory endpoints seen. This is a soft check and does not fail the pipeline. Logs will display the appropriate error message. </br>

### Sonar

#### [Sonar Scan](../../../documentation/templates/step/ci/st-sonarscan/README.md) </br>

By using this template, you can seamlessly integrate Sonar Scanner CLI into your CI pipeline to ensure code quality and identity potential issues early in development process.

#### [Sonar Coverage verify](../../../documentation/templates/step/ci/st-sonar-coverage-verify/README.md) </br>

This template will be used to verify the Sonar Scan results and code coverage results from the Sonar portal and display appropriate error messages in the logs.

#### [Sonar Scan STO DataLoad](../../../documentation/templates/step/ci/st-sonarscan-sto-dataLoad/README.md) </br>

This template will be used to 'pull' the latest Sonar Scan results from Sonar portal and push the results to Harness UI under 'Security Tests' tab post pipeline execution.

### VeraCode

#### [Veracode Scan](../../../documentation/templates/step/ci/st-veracode-sandbox-scan/README.md) </br>

This Harness step template is used for triggering a sandbox scan in Veracode. </br>

#### [Veracode App Check](../../../documentation/templates/step/ci/st-veracode-app-check/README.md) </br>

This template will validate whether a given Application Name exists as an Application Profile in Veracode. Given that an Application Profile must exist in order to trigger a new scan or validate existsing scans, this step is a prerequisite to additional Veracode security steps.

#### [Veracode Policy Status](../../../documentation/templates/step/ci/st-veracode-policystatus-ci/README.md) </br>

This step takes an application name to get the policy status as a CI Stage step. It will retrieve the latest policy status (pass/fail) for any given Application Profile Name.

#### [Veracode Trigger Policy Scan](../../../documentation/templates/pipeline/ci/pt-ci-veracode-trigger-policyscan/README.md) </br>

This step is used to trigger a Veracode Policy Scan. We perform the Sandbox Veracode scans in the standard CI pipeline flow. However, the Policy scans are done on release candidates post Stage deployment and before Production deployment. Sometimes teams who have not yet set up a proper CICD pipeline flow miss the Policy Scans to be triggered which is a Security requirement before deploying the artifact to Production.

#### [Veracode Promote Scan](../../../documentation/templates/step/ci/st-veracode-promotescan-ci/README.md) </br>

This step takes Veracode app name / Sandbox Scan name and / Tag Value as input and retrieves back the status if sandbox scan is available and if available promotes the scan to policy in few minutes.

#### [Veracode Scan STO Data Load](../../../documentation/templates/step/ci/st-veracode-sandbox-results-load/README.md) </br>

This template will be used to 'load' the sandbox scan results from the shared location specified in st-veracode-sandbox-load into STO.

#### [Veracode Status Check](../../../documentation/templates/step/ci/st-veracode-scan-time-check/README.md) </br>

This Harness step template is used for checking how long the latest veracode sandbox scan took

### Cache

#### [Restore S3 Cache](../../../documentation/templates/step/ci/st-restoreS3cache/README.md) </br>

This template will be used to 'restore' the NuGet Packages or Maven Dependencies from S3 bucket and helps to make the builds faster. </br>

#### [Save S3 Cache](../../../documentation/templates/step/ci/st-saveS3cache/README.md) </br>

This template will be used to 'save' the NuGet Packages or Maven Dependencies from S3 bucket and helps to make the builds faster. </br>

### Wiz

#### [Wiz Image Scan](../../../documentation/templates/step/ci/st-wizscanimage-verify/README.md) </br>

This template will be used to run Wiz scan and store the results in a json file which is later converted and used as sto wiz input.

### Git

#### [Git Clone](../../../documentation/templates/step/ci/st-gitclone/README.md) </br>

This template will be used to 'clone' any git repository from [United github org](https://github.com/United-Airlines-Org/) </br>
