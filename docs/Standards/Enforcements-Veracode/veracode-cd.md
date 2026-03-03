---
title: Veracode CD Gating Step Group Template Guide
tags:
  - Veracode
  - Harness
  - SAST
  - SCA
  - Security
  - CD
---

## Overview

This guide explains how to implement the **Veracode CD Step-Group** (`stgrp-Veracode-CD`) in your **Custom CD** or **Deploy stages**. This template fetches pre-built artifacts from the CI stage and performs Static Application Security Testing (SAST) and Software Composition Analysis (SCA) to identify vulnerabilities during the deployment process.

The template includes an **intelligent risk rating algorithm** that contextualizes Veracode findings against internal business data (CMDB, CISA KEV) to create prioritized risk scores, helping teams focus on the most critical vulnerabilities first.

!!! info "Veracode CD Templates"

    Please find the Harness Standard Veracode CD Account Level Templates stable version v1.0.0.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [stgrp-Veracode-CD] - Click here to view the veracode CD `Step Group` Template.
    - [x] [stgt-cd-veracode-scan] - Click here to view the veracode CD `Stage` Template.

      [stgrp-Veracode-CD]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgrpVeracodeCD/template-studio/StepGroup/?versionLabel=v1.0.0
      [stgt-cd-veracode-scan]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdveracodescan/template-studio/Stage/?branch=main&versionLabel=v1.0.0

![veracode cd workflow](../images/veracode-cd-workflow.png)

!!! danger "Why Veracode CD Scans Are Essential Despite CI Integration"

   [emoji search]: ../reference/icons-emojis.md#search

    - [x] **Separate Pipeline Operations:** CI and CD operate as independent pipelines with different security purposes - CI prevents bad code from being built, while CD provides fresh security validation with latest threat intelligence right before production deployment.

    - [x] **Fire-and-Forget CI Flow:** When CI scans exceed configured time thresholds, artifacts are pushed to Artifactory without security validation. CD scans become the **primary security checkpoint** in these scenarios.

    - [x] **Evolving Threat Intelligence:** While scan results remain static, new CVEs are continuously discovered for existing components and vulnerability intelligence (severity scores, CISA KEV status, exploitability ratings) gets updated, requiring fresh policy evaluation against the latest threat landscape.

    - [x] **OPA Policy Enforcement:** CD pipeline's OPA policies act as the final security gatekeeper, detecting and blocking critical vulnerabilities from reaching production regardless of when they were discovered.

    - [x] **Defense-in-Depth Strategy:** This creates a robust multi-layer approach where CD scans ensure no risky deployments slip through to production, even when CI scans were bypassed due to time constraints or when new threats emerge post-build.
---

### Usage

#### Step Group Template

- View the [Veracode CD step group template](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgrpVeracodeCD/template-studio/StepGroup/?versionLabel=v1.0.0) at the account level.

- Click on the custom deploy stage to integrate veracode CD step by selecting `use template` option.
![veracode cd use](../images/veracode-cd-use-template.png)

- Now select the veracode CD template stable version `v1.0.0` and click on `use template`.
![veracode cd select](../images/veracode-cd-select-template.png)

- Click on `Apply Changes` to integrate the selected veracode CD template into the harness pipeline.
![veracode cd apply](../images/veracode-cd-template-apply.png)

- Click on `save` to complete the veracode CD step group template integration.
![veracode cd save](../images/veracode-cd-pipeline-save.png)

- Create below runtime input pipeline variable.
![veracode cd pipeline variables](../images/veracode-cd-pipeline-variables.png)

- Make sure to update the veracode CD step group template default input variables to pipeline variables for better handling.
![veracode cd pipeline expression](../images/veracode-cd-pipeline-expression.png)

??? example "Sample Pipeline YAML integration with veracode CD step Group Template"

    Below is the complete YAML configuration of a sample custom CD pipeline with the Veracode CD step group template integration.

    === ":fontawesome-brands-github:{ .github } Sample-CD-Pipeline.yaml"

        ```yaml
           pipeline:
            projectIdentifier: CVE
            orgIdentifier: HRCorp
            tags: {}
            stages:
                - stage:
                    name: Deployment Approval
                    identifier: Deployment_Approval
                    tags: {}
                    template:
                    templateRef: Deployment_Approval
                    versionLabel: V1
                - stage:
                    name: deploy_reactapi
                    identifier: deploy_exportapi
                    description: ""
                    type: Deployment
                    spec:
                    deploymentType: ECS
                    service:
                        serviceRef: reactapi
                        serviceInputs:
                        serviceDefinition:
                            type: ECS
                            spec:
                            artifacts:
                                primary:
                                primaryArtifactRef: <+input>
                                sources: <+input>
                            variables:
                                - name: cpu
                                type: String
                                value: <+input>
                                - name: memory
                                type: String
                                value: <+input>
                                - name: minCapacity
                                type: String
                                value: <+input>
                                - name: maxCapacity
                                type: String
                                value: <+input>
                                - name: ASPNETCORE_ENVIRONMENT
                                type: String
                                value: <+input>
                                - name: desiredCount
                                type: String
                                value: <+input>
                    environment:
                        environmentRef: <+input>
                        deployToAll: false
                        environmentInputs: <+input>
                        serviceOverrideInputs: <+input>
                        infrastructureDefinitions: <+input>
                    execution:
                        steps:
                        - stepGroup:
                            name: veracode-cd
                            identifier: veracodecd
                            template:
                                templateRef: account.stgrpVeracodeCD
                                versionLabel: v1.0.0
                                gitBranch: main
                                templateInputs:
                                steps:
                                    - step:
                                        identifier: ValidationCheck
                                        template:
                                        templateInputs:
                                            type: Container
                                            spec:
                                            envVariables:
                                                VeracodeAppName: <+pipeline.variables.VeracodeProfileName>
                                                SandboxName: <+pipeline.variables.VeracodeSandboxName>
                                                Tag: <+pipeline.variables.VeracodeScanName>
                                    - step:
                                        identifier: Veracode_SB_check
                                        template:
                                        templateInputs:
                                            type: Container
                                            spec:
                                            envVariables:
                                                VeracodeAppName: <+pipeline.variables.VeracodeProfileName>
                                                SandboxName: <+pipeline.variables.VeracodeSandboxName>
                                                MaxScanTime: <+pipeline.variables.VeracodeMaxScanTime>
                                                Tag: <+pipeline.variables.VeracodeScanName>
                                    - step:
                                        identifier: FetchScanOutput
                                        template:
                                        templateInputs:
                                            type: Container
                                            spec:
                                            envVariables:
                                                VeracodeAppName: <+pipeline.variables.VeracodeProfileName>
                                                SandboxName: <+pipeline.variables.VeracodeSandboxName>
                                                ArtifactVersion: <+pipeline.variables.VeracodeScanName>
                                    - step:
                                        identifier: RiskRatingAlgorithm
                                        template:
                                        templateInputs:
                                            type: Container
                                            spec:
                                            envVariables:
                                                SANDBOX_NAME: <+pipeline.variables.VeracodeSandboxName>
                                                ARTIFACT_VERSION: <+pipeline.variables.VeracodeScanName>
                                    - step:
                                        identifier: PolicyPromotionScan
                                        template:
                                        templateInputs:
                                            type: Container
                                            spec:
                                            envVariables:
                                                VeracodeAppName: <+pipeline.variables.VeracodeProfileName>
                                                SandboxName: <+pipeline.variables.VeracodeSandboxName>
                                                tag: <+pipeline.variables.VeracodeScanName>
                                                ArtifactPath: <+pipeline.variables.VeracodeScanName>.zip
                                    - step:
                                        identifier: DockerImagePromotion
                                        template:
                                        templateInputs:
                                            type: Container
                                            spec:
                                            envVariables:
                                                IMAGE: <+pipeline.variables.DockerImagePath>
                                                TAG: <+pipeline.variables.VeracodeScanName>
                                variables:
                                    - name: VeracodeProfileName
                                    type: String
                                    value: <+pipeline.variables.VeracodeProfileName>
                                    - name: VeracodeSandboxName
                                    type: String
                                    value: <+pipeline.variables.VeracodeSandboxName>
                                    - name: VeracodeScanName
                                    type: String
                                    value: <+pipeline.variables.VeracodeScanName>
                                    - name: VeracodeUploadArtifactPath
                                    type: String
                                    value: <+pipeline.variables.VeracodeScanName>.zip
                                    - name: VeracodeMaxScanTime
                                    type: String
                                    value: <+pipeline.variables.VeracodeMaxScanTime>
                                    - name: Env
                                    type: String
                                    value: <+stage.variables.Environment>
                                    - name: VeracodeRunPolicyScan
                                    type: String
                                    value: "true"
                                    - name: DockerImageReleasePromotion
                                    type: String
                                    value: "true"
                                    - name: DockerImagePath
                                    type: String
                                    value: <+pipeline.variables.DockerImagePath>
                                    - name: DockerImageTag
                                    type: String
                                    value: <+pipeline.variables.VeracodeScanName>
                        - step:
                            type: ShellScript
                            name: ImagePromotion
                            identifier: ImagePromotion
                            spec:
                                shell: Bash
                                executionTarget: {}
                                source:
                                type: Inline
                                spec:
                                    script: |-
                                    #!/bin/bash
                                    echo "promoting <+artifacts.primary.imagePath>/<+artifacts.primary.tag> to l-docker-releases"
                                    #user="<+secrets.getValue('account.Harness_Jfrog_RW_User')"
                                    #password="<+secrets.getValue('account.Harness_JfrogRW')"
                                    data='{"targetRepo": "l-docker-releases","dockerRepository": "'"$imagepath"'","copy": true}'
                                    echo $data
                                    curl -v -u $user:$password -X POST "https://artifactorycloud.ual.com/api/docker/l-docker/v2/promote" --header 'Content-Type: application/json' --data '{"targetRepo": "l-docker-releases","dockerRepository": "'"$imagepath"'","copy": true}'
                                environmentVariables:
                                - name: user
                                    type: String
                                    value: <+pipeline.variables.Jfrogusername>
                                - name: password
                                    type: String
                                    value: <+pipeline.variables.jfrogpassword>
                                - name: imagepath
                                    type: String
                                    value: <+artifacts.primary.imagePath>/<+artifacts.primary.tag>
                                outputVariables: []
                            timeout: 10m
                            when:
                                stageStatus: Success
                                condition: <+env.name> eq 'prd'
                        - step:
                            type: EcsRollingDeploy
                            name: ECS Rolling Deploy
                            identifier: ECS_Rolling_Deploy
                            spec:
                                sameAsAlreadyRunningInstances: false
                                forceNewDeployment: false
                            timeout: 40m
                        rollbackSteps: []
                    tags: {}
                    failureStrategies:
                    - onFailure:
                        errors:
                            - AllErrors
                        action:
                            type: StageRollback
            variables:
                - name: Jfrogusername
                type: Secret
                description: ""
                required: false
                value: account.Harness_Jfrog_RW_User
                - name: jfrogpassword
                type: Secret
                description: ""
                required: false
                value: account.Harness_JfrogRW
                - name: Environment
                type: String
                description: ""
                required: false
                value: <+input>.default(dev).allowedValues(dev,qa,stg,prd)
                - name: VeracodeProfileName
                type: String
                description: ""
                required: false
                value: <+input>
                - name: VeracodeSandboxName
                type: String
                description: ""
                required: false
                value: <+input>
                - name: VeracodeScanName
                type: String
                description: ""
                required: false
                value: <+input>
                - name: VeracodeMaxScanTime
                type: String
                description: ""
                required: false
                value: <+input>
                - name: DockerImagePath
                type: String
                description: ""
                required: false
                value: <+input>
            identifier: CVE_CD_React_API
            name: CVE_CD_React_API
            timeout: 45m
        ```

- Now execute the harness CD pipeline by clicking on `RUN` and provide the required variables.
![veracode cd pipeline run](../images/veracode-cd-run-pipeline.png)

- Veracode CD step group will be executed successfully.

!!! abstract "veracode cd execution"

    This section provides the veracode cd step group template execution logs.

    !!! tip "Veracode CD sandbox scan logs and vulnerabilities"
       
         ![veracode cd pipeline log](../images/veracode-cd-step-log.png)
    
    !!! tip "Veracode CD risk rating logs and vulnerabilities"
       
         ![veracode cd pipeline risk rating](../images/veracode-cd-risk-rating-log.png)

#### Stage Template

- View the [Veracode CD stage template](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdveracodescan/template-studio/Stage/?branch=main&versionLabel=v1.0.0) at the account level.

- Add new stage by clicking on `+` icon and the select `use template` option.
![veracode cd stage use](../images/veracode-cd-stage-use-template.png)

- Now select the veracode CD stage template stable version `v1.0.0` and click on `use template`.
![veracode cd stage select](../images/veracode-cd-stage-use-template.png)

- Click on `Apply Changes` to integrate the selected veracode CD stage template into the harness pipeline.
![veracode cd stage apply](../images/veracode-cd-setup-stage-template.png)

- Click on `save` to complete the veracode CD stage template integration.
![veracode cd stage save](../images/veracode-cd-stage-save-template.png)

- Click on `Run Pipeline` option to execute the veracode CD workflow.
![veracode cd stage run](../images/veracode-cd-stage-runPipeline.png)

---

### Required Variables

When adding the Veracode CD step-group, the following variables must be configured. Each defines how the Veracode scanner identifies your application, sandbox environment, and artifact location for security scanning.

![veracode cd variables](../images/veracode-cd-variables-stepGroup.png)

| Parameter | Required? | Default Value | Description |
|:---|:---:|:---|:---|
| **`VeracodeProfileName`** | **Yes** | `<+project.tags.ApplicationCI> <+stage.variables.ServiceName>` | The Veracode Application Profile name that must match exactly with the profile configured in the Veracode platform. This profile contains your application's security policies, scan configurations, and historical vulnerability data. **Example:** `MyTeam MyService` or `PlatformEng UserManagementAPI` |
| **`VeracodeSandboxName`** | **Yes** | `<+stage.variables.ServiceName>` | The Veracode Sandbox name used to isolate this scan from production scans. Sandboxes allow teams to test security fixes and validate remediation without affecting the main application profile. **Example:** `UserManagementAPI`, `PaymentService`, `NotificationEngine` |
| **`VeracodeScanName`** | **Yes** | `<+input>` | A unique identifier for this specific scan instance, typically using Git tags, commit SHAs, or build numbers. This helps track scan results across different builds and enables historical comparison of security posture. **Example:** `v1.2.3`, `main-abc123def`, `release-2024-12-12` |
| **`VeracodeUploadArtifactPath`** | No | `<+stepGroup.variables.VeracodeScanName>.zip` | Path of the artifact file on the container that needs to be scanned. Be careful with the extension - `.zip` or `.jar`. **Example:** `myapp-v1.2.3.zip`, `service.jar` |
| **`VeracodeMaxScanTime`** | No | `15` | Maximum time (in minutes) to wait for the Veracode scan to complete before timing out. Adjust based on your artifact size and complexity. |
| **`Env`** | **Yes** | `dev` | Environment name for deployment. Allowed values: `dev`, `qa`, `stg`, `prd`. Only `stg` environments are enabled for Docker image promotion to release repository. |
| **`VeracodeRunPolicyScan`** | No | `true` | Whether to enable or disable Veracode policy scan. Allowed values: `true`, `false`. |
| **`DockerImageReleasePromotion`** | No | `true` | Whether to promote Docker image to `l-docker-release` registry after successful scan. Allowed values: `true`, `false`. |
| **`DockerImagePath`** | **Yes** | `<+input>` | The Docker image path that needs to be promoted to the release repository. **Example:** `myteam/myservice` |
| **`DockerImageTag`** | **Yes** | `<+input>` | The Docker image tag that needs to be promoted to the release repository. **Example:** `v1.2.3`, `latest`, `<+codebase.tag>` |

---

### Pre-Validation

Before running your pipeline, ensure the following:

#### Pre-Run Checklist

- **Veracode Profile Exists:** Verify the `VeracodeProfileName` matches an existing application profile in the Veracode platform.

- **Sandbox Configuration:** Confirm the `VeracodeSandboxName` is properly configured and accessible.

- **Artifact Availability:** Ensure the CI stage has successfully built and stored the artifact that will be fetched for scanning.

- **Artifact Path Accuracy:** Verify the artifact path points to the correct location where the pre-built artifact is stored.

- **Docker Image Path:** If using Docker promotion, verify the `DockerImagePath` is correctly configured.

- **Harness Connector:** Confirm your pipeline has access to the Veracode connector and proper authentication credentials.

---

### Standard CD Templates Integration

The Veracode CD step group template is integrated into standard CD templates[ECS, EKS and Lambda] on a custom branch, providing teams with pre-configured deployment stages that include security scanning capabilities. This integration eliminates the need for manual step group configuration and ensures consistent security enforcement across all deployments.

These integrated templates combine the standard CD deployment functionality with the Veracode security scanning workflow, offering a streamlined approach to secure deployments.

#### ECS CD

The ECS CD template provides a complete deployment solution for Amazon Elastic Container Service with integrated Veracode security scanning. This template includes all necessary steps for container deployment while automatically performing security validation through the Veracode CD step group.

![veracode cd select](../images/veracode-cd-ecs.png)

!!! warning "Pre-Integrated ECS CD Template"

    **Template Details:**
    
    - **Version:** `v1.0.1`
    
    - **Branch:** `dev/ar-veracode-cd-stepGroup`

    - [ECS-CD Template](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdecs/template-studio/Stage/?branch=dev%2Far-veracode-cd-stepGroup&versionLabel=v1.0.1) - View the ECS CD template integrated with Veracode CD Step Group template.

    - [Sample Pipeline Execution](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/orgs/Crew/projects/EEK/pipelines/EEK_UI_CD/executions/xfGGXhQ6Tjiy2mE8zGwfzQ/pipeline?storeType=INLINE&stage=mTGkvnp2RR2ZvWPnvbffiQ) - View a sample pipeline execution using the integrated template.

#### Lambda CD

The Lambda CD template provides a complete deployment solution for AWS Lambda functions with integrated Veracode security scanning. This template includes all necessary steps for serverless deployment while automatically performing security validation through the Veracode CD step group.

!!! tip "Lambda Serverless Configuration"

    **Important:** For Lambda serverless deployments, set `DockerImageReleasePromotion` variable to `false`. This will skip the docker image promotion step from the Veracode CD workflow as image promotion is not required for Lambda serverless deployments.

![veracode cd lambda](../images/veracode-cd-lambda.png)

!!! warning "Pre-Integrated Lambda CD Template"

    **Template Details:**
    
    - **Version:** `v1.0.0`
    
    - **Branch:** `dev/ar-veracode-cd-stepGroup`

    - [Lambda-CD Template](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgtcdlambda/template-studio/Stage/?branch=dev%2Far-veracode-cd-stepGroup&versionLabel=v1.0.0) - View the Unified Lambda CD template integrated with Veracode CD Step Group template.

#### EKS CD

The EKS CD template provides a complete deployment solution for Amazon Elastic Kubernetes Service with integrated Veracode security scanning. This template includes all necessary steps for Kubernetes deployment while automatically performing security validation through the Veracode CD step group.

![veracode cd eks](../images/veracode-cd-eks.png)

!!! warning "Pre-Integrated EKS CD Template"

    **Template Details:**
    
    - **Version:** `v1.0.0`
    
    - **Branch:** `dev/ar-veracode-cd-stepGroup`

    - [EKS-CD Template](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/cd/settings/templates/stgtcdeksrolling/template-studio/Stage/?branch=dev%2Far-veracode-cd-stepGroup&versionLabel=v1.0.0) - View the EKS CD template integrated with Veracode CD Step Group template.

---

### OPA Policy Enforcement

The Veracode CD step group template includes **Open Policy Agent (OPA) policy enforcement** that automatically fails the pipeline when critical or high severity vulnerabilities are detected in either SAST (Static Application Security Testing) or SCA (Software Composition Analysis) scan reports.

!!! quote "OPA Policy Benefits"

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] **Automated Security Gates:** No manual intervention required for security enforcement.
    - [x] **Consistent Standards:** Uniform security thresholds across all deployments.
    - [x] **Early Detection:** Catches vulnerabilities before production deployment.
    - [x] **Clear Reporting:** Detailed violation messages help teams understand failures.
    - [x] **Zero False Positives:** Only fails on actual critical and high severity findings.

![veracode cd opa](../images/veracode-cd-opa.png)

#### Policy Overview

The OPA policy acts as a security gate that:

- **Monitors Output Variables:** Evaluates Veracode scan results through pipeline output variables
- **Enforces Zero Tolerance:** Fails the pipeline if any critical or high severity vulnerabilities are found
- **Covers Both Scan Types:** Applies to both SAST and SCA vulnerability findings
- **Provides Clear Feedback:** Returns detailed violation messages for failed security checks

#### Security Thresholds

The policy enforces the following security thresholds:

| Scan Type | Severity Level | Allowed Count | Action |
|-----------|----------------|---------------|---------|
| SAST | Critical | 0 | Fail Pipeline |
| SAST | High | 0 | Fail Pipeline |
| SCA | Critical | 0 | Fail Pipeline |
| SCA | High | 0 | Fail Pipeline |

??? example "OPA Policy Implementation"

    ```rego
    package securityTests


    import future.keywords.in
    import future.keywords.if


    deny_list := ([
      {
        "name": "VERACODE_SAST_Critical",
        "value": 0,
        "operator": ">"
      },
      {
        "name": "VERACODE_SAST_High",
        "value": 0,
        "operator": ">"
      },
      {
        "name": "VERACODE_SCA_Critical",
        "value": 0,
        "operator": ">"
      },
      {
        "name": "VERACODE_SCA_High",
        "value": 0,
        "operator": ">"
      }
    ])


    deny[msg] {
      item = deny_list_violations[i][j]
      variable := item.variable
      violation = item.violation
      
      msg := sprintf("Output Variable ['%s'] with value '%v' violates security policy: count is greater than %v", [variable.name, variable.value, violation.value])
    }


    deny_list_violations[violations] {
        input[i].name == "output"
        output_variables := input[i].outcome.outputVariables
        ov_name := object.keys(output_variables)[j]
        
        violations := [x |
            x := {
                "variable": {"name": ov_name, "value": output_variables[ov_name]},
                "violation": deny_list[k]
            }
            deny_compare(ov_name, output_variables[ov_name], deny_list[k])
            count(x.violation) > 0
        ]
        
        count(violations) > 0
    }


    deny_compare(ov_name, ov_value, rule) := true if {
      ov_name == rule.name
      rule.operator == ">"
      to_number(ov_value) > rule.value
    }


    deny_compare(ov_name, ov_value, rule) := true if {
      ov_name == rule.name
      rule.operator == "=="
      ov_value == rule.value
    }
    ```

---

### Risk Rating Analysis

The Veracode CD step-group includes an **intelligent risk rating algorithm** that enhances standard Veracode findings with contextual business data to prioritize vulnerabilities effectively.

#### How Risk Rating Works

1. **Download Veracode Results:** The template automatically downloads scan results from Artifactory Cloud in JSON format
2. **Load Application Context:** Retrieves business context data including:
   - **Application Criticality** (AppCrit) - Business importance score
   - **Regulatory Data** (RegData) - Compliance requirements factor  
   - **Network Exposure** (NetExp) - External accessibility risk
3. **Process Findings:** Analyzes each vulnerability against internal databases:
   - CMDB (Configuration Management Database) for asset context
   - CISA KEV (Known Exploited Vulnerabilities) for threat intelligence
4. **Calculate Risk Scores:** Combines technical severity with business impact to create prioritized risk ratings

#### Risk Rating Output Example

```YAML
[INFO] Downloading Veracode results from Artifactory Cloud...
[INFO] Artifactory URL: https://artifactorycloud.ual.com/l-SAST/CVE/ReactAPI/v1.0837_dev/veracode_combined_findings.json
[SUCCESS] Downloaded veracode_combined_findings.json from Artifactory Cloud
[INFO] Downloaded file size: 76474 bytes
[SUCCESS] JSON file validation passed
[INFO] AllFindings count: 62
[INFO] --- Starting Risk Calculation Script ---
[INFO] Loading Application Context for 'CVE' from /app/vuln_data/cmdb_app_context.json
[INFO] Context Loaded: AppCrit=60.0, RegData=5.0, NetExp=0.65
[INFO] Starting to process findings...
```

![veracode cd pipeline risk rating](../images/veracode-cd-risk-rating-log.png)

#### Benefits of Risk Rating

- **Prioritized Remediation:** Focus on vulnerabilities with highest business impact
- **Contextual Scoring:** Technical severity combined with business criticality
- **Automated Analysis:** No manual effort required for risk assessment
- **Consistent Methodology:** Standardized risk calculation across all applications

---

### Expected Behavior

After implementing the Veracode CD step-group, expect the following changes to your pipeline:

#### Execution Changes

- **Increased Pipeline Duration:** CD execution time will increase due to security scanning, risk analysis, and validation steps.
- **Detailed Security Logs:** Comprehensive scan status, duration, errors, and manual intervention notifications.
- **Automatic Scan Management:** The template automatically terminates stuck scans before initiating new ones.
- **Risk Rating Analysis:** Automatic download and analysis of Veracode results with contextual business data.
- **Policy Promotion:** Successful scans trigger automatic policy promotion in Veracode.
- **Docker Image Promotion:** If configured, Docker images are promoted after successful security validation.

#### Security Gating

- **Strict Vulnerability Blocking:** Pipeline fails on Critical and High severity SAST/SCA vulnerabilities.

- **Centralized Reporting:** All violations are ingested and displayed in the Harness STO 'Vulnerabilities' tab.

- **Pass Criteria:** Zero unmitigated Critical/High flaws; all issues must be resolved, mitigated, or have approved exceptions.

---

### Next Steps

Once the Veracode CD step-group has been added and configured:

#### Immediate Actions

- **Validate Scan Results:** Review the scan output in Harness pipeline logs for successful execution.

- **Review Violations:** Check any security violations reported by Veracode in the STO dashboard.

- **Remediate Issues:** Address Critical and High severity findings through code fixes or approved exceptions.

---

### Troubleshooting

#### Common Issues

- **Artifact Not Found:** When artifact is not available or path is incorrect, verify CI stage built artifact successfully and ensure artifact path is correct.

- **Profile Not Found:** When `VeracodeProfileName` is invalid, confirm the profile exists in Veracode platform.

- **Sandbox Access Error:** When `VeracodeSandboxName` is incorrect, check sandbox configuration and permissions.

- **Authentication Failed:** When credentials are missing or invalid, verify Harness Veracode connector configuration.

- **Scan Timeout:** When `VeracodeMaxScanTime` is too low, increase timeout value or contact Platform Engineering.

- **Docker Promotion Failed:** When `DockerImagePath` is invalid, verify Docker image exists and path is correct.

- **Risk Rating Failed:** When CMDB context or Artifactory access issues occur, check application context data and Artifactory connectivity.

- **JSON Validation Failed:** When Veracode results file is corrupted, re-run scan or contact Platform Engineering for support.

### Support

!!! note "Veracode CD Step Group Template Support"

    Please go through the sample harness pipelines and code below and if you still need assistance, please submit a github issue.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Veracode-CD-StepGroup-v1.0.0-Template]- Click on the link to view the Standardized Harness Veracode CD Step Group stable template.[`v1.0.0`]
    - [x] [Sample-Harness-Pipelines]- Click on the link to view the sample harness pipeline for veracode CD gating implementation.
    - [x] [Create-Github-Issue] - Click on the link to submit a new github issue for veracode CD template.

    [Veracode-CD-StepGroup-v1.0.0-Template]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgrpVeracodeCD/template-studio/StepGroup/?versionLabel=v1.0.0
    [Create-Github-Issue]: https://github.com/United-Airlines-Org/community-hub/issues/new/choose
    [Sample-Harness-Pipelines]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/HRCorp/projects/CVE/pipelines/CVE_CD_React_API/executions/KNSFxcIuRl-UmBBU858syQ/pipeline?storeType=INLINE&step=QJ02KLXxTEu-2bCW1IlT9A&stage=-pQnfSlpT3y_AYqDa8_rtg&childStage=&stageExecId=
