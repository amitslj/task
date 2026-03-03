---
title: Implementing Step-Group Template for Terraform (Script Based)
tags:
  - harness
  - terraform
  - wiz
  - iac-scan
  - security
---

# Implementing the Wiz Step-Group Template for Terraform

This guide explains how to implement the **Wiz IaC Scan Step-Group** (`stgrp-Wiz-CI` or `stgrp-Wiz-Custom_CD`) when your pipeline uses **Terraform**.  
Unlike CloudFormation, Terraform pipelines must produce a **Terraform Plan JSON output** so that Wiz can scan the planned infrastructure for compliance and vulnerabilities.

---

## 1. Add the Wiz Step-Group Template

| #   | Action | Screenshot |
|-----|---------|-------------|
| **1** | Open **Pipeline Studio** → Select the stage containing **Terraform Plan**. | <img src="../../../images/harness_pipeline_ex.png" width="200"/> |
| **2** | Click **➕ Add Step** → **Add Step Group**. | <img src="../../../images/harness_use_template.png" width="200"/> |
| **3** | Search for **“Wiz”**, choose the correct template (`stgrp-Wiz-CI` or `stgrp-Wiz-Custom_CD`), and click **Use Template**. | <img src="../../../images/harness_select_template.png" width="200"/> |
| **4** | Ensure the step-group sits **immediately after** your `terraform plan` step and **before** any `terraform apply`. | <img src="../../../images/verify_stepgroup.png" width="200"/> |
| **5** | Update your Terraform shell script steps as described below. | <img src="../../../images/Wiz_Scan_Inputs_Default.png" width="200"/> |
| **6** | Save & **Run** the pipeline. The execution view will show **Wiz IaC Scan**; green = pass, red = fail. | <img src="../../../images/run_pipeline.png" width="200"/> |

!!! tip
    Store a stage with the Wiz step-group already embedded in your shared stage library—then drag-and-drop it into new pipelines.

---

## 2. Update Terraform Shell Script Steps

Wiz scans Terraform by reading the **JSON representation of the Terraform Plan** file.  
If this JSON is missing or malformed, the scan will fail and the pipeline will be blocked.  
Therefore, every Terraform pipeline **must** modify its `plan` commands as shown below.

!!! note
    The Wiz step automatically detects the Terraform JSON file path (`/harness/tfplan_<+pipeline.executionId>.json`) and passes it as input to the scan — no manual configuration required.

### Before

```
terraform plan -var-file="$TFVARS_FILE"
```

### After

```
terraform plan -var-file="$TFVARS_FILE" -out=/harness/tfplan_<+pipeline.executionId>
terraform show -no-color -json /harness/tfplan_<+pipeline.executionId> > /harness/tfplan_<+pipeline.executionId>.json
```

### Explanation

* `-out=/harness/tfplan_<+pipeline.executionId>`  
  Generates a binary plan file saved in the `/harness` working directory, uniquely named per pipeline execution.
* `terraform show -no-color -json …`  
  Converts the plan file into JSON format, which the Wiz step-group consumes automatically.

!!! warning
    If these commands are missing or the JSON file cannot be found, the Wiz IaC Scan step will **fail**, causing the entire pipeline to halt.

---

## 3. Input Source Options

Teams can provide these variables in **three different ways** depending on their pipeline setup and change frequency:

1. **Input Sets** – Define values interactively each time the pipeline is run via Input Sets.
Defaults:
<img src="../../../images/Wiz_Scan_Inputs_Default.png" width="400"/>

Input Set:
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

* Confirm that your Terraform Plan executes successfully and produces both `.tfplan` and `.json` outputs in `/harness/`.  
* Check that the **Wiz IaC Scan** step detects and reads the JSON file correctly.  
* Review logs for messages like `Parsing Terraform plan JSON from /harness/tfplan_<+pipeline.executionId>.json`.

---

## 5. Next Steps

Once your Terraform script and Wiz step-group are configured:

* Verify the **scan results** in the Harness execution logs.  
* Remediate any high or critical findings.  
* Review enforcement details in the [Wiz Scan Compliance page](../Wiz-Scan-Compliance.md).

---
