---
title: Implementing Step-Group Template for CloudFormation
tags:
  - harness
  - cloudformation
  - wiz
  - iac-scan
  - security
---

# Implementing the Wiz Step-Group Template for CloudFormation

This guide explains how to implement the **Wiz IaC Scan Step-Group** (`stgrp-Wiz-CI` or `stgrp-Wiz-Custom_CD`) when your pipeline uses **AWS CloudFormation**.  
The process is nearly identical to the Terraform/Terragrunt implementation, with the exception of four required CloudFormation-specific inputs.

---

## 1. Add the Wiz Step-Group Template

| #   | Action | Screenshot |
|-----|---------|-------------|
| **1** | Open **Pipeline Studio** → Select the stage containing **CloudFormation Preview** or **Plan** step. | <img src="../../../images/harness_pipeline_ex.png" width="200"/> |
| **2** | Click **➕ Add Step** → **Add Step Group**. | <img src="../../../images/harness_use_template.png" width="200"/> |
| **3** | Search for **“Wiz”**, choose the correct template (`stgrp-Wiz-CI` or `stgrp-Wiz-Custom_CD`), and click **Use Template**. | <img src="../../../images/harness_select_template.png" width="200"/> |
| **4** | Verify the step-group sits **At the beginning** of your IaC pipeline. | <img src="../../../images/Wiz_Scan_Insert_CFN.png" width="200"/> |
| **5** | Configure template inputs as described below (IaC Type and CloudFormation-specific inputs). | <img src="../../../images/Wiz_Scan_Inputs_Default.png" width="200"/> |
| **6** | Save & **Run** the pipeline. The execution view will show **Wiz IaC Scan**; green = pass, red = fail. | <img src="../../../images/run_pipeline.png" width="200"/> |

!!! tip
    Store a stage with the Wiz step-group already embedded in your shared stage library—then drag-and-drop it into new pipelines.

---

## 2. Configure CloudFormation Inputs

When adding the Wiz step-group for CloudFormation, four specific inputs must be configured.  
Each defines how the Wiz scanner locates and scans your CloudFormation YAML templates.

---

### 5a. `IacType`

* **Required:** Yes  
* **Value:** `cfn`  
* **Description:** Identifies the Infrastructure-as-Code type used for the scan.  
  For CloudFormation pipelines, always set `IacType` to `cfn`.  
  This ensures the Wiz scanner expects CloudFormation YAML or JSON syntax and applies the appropriate policy set.

---

### 5b. `cfnGithubRepoName`

* **Required:** Yes  
* **Example:** `my-team-service-templates`  
* **Description:** The name of the **GitHub repository** containing your CloudFormation YAML files.  
  This value tells the Wiz step where to clone or fetch your templates from during the scan.  
  Use the same repository name as shown in your GitHub URL (for example: `https://github.com/united-airlines/my-team-service-templates` → repo name = `my-team-service-templates`).

---

### 5c. `cfnGithubRepoBranch`

* **Required:** Optional (defaults to `main`)  
* **Default:** `main`  
* **Description:** The branch within your GitHub repository from which Wiz should retrieve the YAML templates.  
  Leave this as `main` unless your templates live on another branch or change dynamically between runs.  
  Example alternate values: `develop`, `feature/cfn-refactor`.

---

### 5d. `cfnGithubRepoPath`

* **Required:** Yes  
* **Description:** Defines the path(s) to your CloudFormation YAML files. Multiple formats are supported:

  | Format | Example | Behavior |
  |:--|:--|:--|
  | **Single file** | `infrastructure/main.yml` | Scans a single YAML file. |
  | **Multiple files** | `cfn/vpc.yml,cfn/ec2.yml` | Scans each file listed, comma-separated. |
  | **Directory** | `cfn/templates/` | Scans all YAML files within that directory. |

  Wiz will recursively detect and evaluate all YAML files provided through any of the supported input forms.

---

## 3. Input Source Options

Teams can provide these variables in **three different ways** depending on their pipeline setup and change frequency:

1. **Input Sets** – Define values interactively each time the pipeline is run via Input Sets.
<img src="../../../images/Wiz_Scan_Inputs_Default.png" width="400"/>

<img src="../../../images/Wiz_Scan_Input_Set.png" width="400"/>

2. **Pipeline Defaults** – Pre-populate default values for every pipeline run (recommended for static pipeline configurations).  
<img src="../../../images/Wiz_Scan_Default_Inputs.png" width="400"/>

3. **Harness Expressions** –  Use expressions like `<+pipeline.variables.repo_branch>` when inputs vary from run-to-run or across environments.
<img src="../../../images/Wiz_Scan_Expression_Input.png" width="400"/>

!!! note
    Using Harness Expressions is ideal when multiple services share the same template or when automation pipelines dynamically determine repository or path values.

---

## 4. Validation

Before running your pipeline:
* Ensure the paths and repository references are valid and accessible via the Harness GitHub connector.  
* Verify that CloudFormation YAMLs can be read by Wiz (no syntax errors, valid resources).  
* Run a test scan in a lower environment to confirm successful Wiz ingestion.

---

## 5. Next Steps

Once the Wiz step-group has been added and configured:
* Validate the **scan results** in the Harness pipeline logs.  
* Review any violations reported by Wiz and remediate accordingly.  
* Proceed to the [Wiz Scan Compliance page](../Wiz-Scan-Compliance.md) for enforcement details and pass criteria.

---
