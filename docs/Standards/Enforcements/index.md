---
title: Harness Controls Enforcement
tags:
  - security
  - compliance
  - pipelines
---

# Overview

United Airlines’ Platform Engineering team enforces security and compliance automatically in **Harness** pipelines by combining:

* **Open Policy Agent (OPA)** policies—policy‑as‑code that blocks non‑compliant Terraform/Terragrunt plans or CloudFormation Deployments.  
* **Wiz** Infrastructure‑as‑Code (IaC) scans for deep vulnerability and configuration analysis.

Together, these controls guarantee that every infrastructure deployment meets corporate and regulatory standards.

---

## 1. OPA Policies in Harness

??? abstract "What is OPA?"
    [Open Policy Agent](https://www.openpolicyagent.org/) is an open‑source policy engine that evaluates JSON plans (such as Terraform `plan` output) against high‑level rules you define in Rego.  
    Harness invokes OPA automatically so any violation stops the pipeline **before** resources are created.

### How we use it

* Terraform/Terragrunt **plan** output is passed to OPA.
* Policies check for:
    * Non‑approved AWS regions
    * Public S3 buckets
    * Security‑group ports >1024  
    * [and over 130 other rules](https://app.wiz.io/reports/compliance/framework/77c38706-60c8-4487-8efd-171101918d4e#%7E%28expandedCategoryIds%7E%28%7E%27956d95f3-f399-4bed-9782-a0b3eec2fe57%29%29)
* **Violation ⇒ pipeline fails** until code is fixed.

---

## 2. Mandatory Step‑Group Templates

Add **one** of the following *immediately after* the `plan` stage (Terraform / Terragrunt) and *before* any CloudFormation or Terraform deployment:

| Template | Version | Use case |
|----------|---------|----------|
| [stgrp‑Wiz‑CI](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgrpWizCI/template-studio/StepGroup/?versionLabel=v1.0.0) | `v1.0.0` | Standard CI pipelines |
| [stgrp‑Wiz‑Custom_CD](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgrpWizCustom_CD/template-studio/StepGroup/?versionLabel=v1.0.0) | `v1.0.0` | Custom CD pipelines |

!!! danger "Do **NOT** create custom Wiz steps"
    These templates are pre‑configured with the exact scan settings required by the AWS Security Controls Enforcement Program. Custom steps, step groups, etc. *will* be rejected during enforcement.


---

## 3. Implementing the Step-Group Template

| #   | Action                                                                                       | Screenshot <br> (Click image to view)                  |
|-----|----------------------------------------------------------------------------------------------|------------------------------------|
| **1** | Open **Pipeline Studio** → select the stage containing **Terraform Plan** / **CloudFormation Preview**. | <img src="../../../images/harness_pipeline_ex.png" width="200"/> |
| **2** | Click **➕ Add Step** → **Add Step Group**.                                                  | <img src="../../../images/harness_use_template.png" width="200"/>    |
| **3** | Search for **“Wiz”**, pick the correct template (`stgrp-Wiz-CI` or `stgrp-Wiz-Custom_CD`) and **Use Template**. | <img src="../../../images/harness_select_template.png" width="200"/>  |
| **4** | Verify the step group now sits between **Plan** and **Apply**.                              | <img src="../../../images/verify_stepgroup.png" width="200"/>    |
| **5** | Adjust template inputs (IaC Type, or CloudFormation Specific Inputs). ; See these pages for both [CloudFormation](Cloudformation-Template-Implementation.md) or [Terraform (Shell Script)](Terraform-Custom-Template-Implementation.md) Implementations.                          | <img src="../../../images/Wiz_Scan_Inputs_Default.png" width="200"/>  |
| **6** | Save & **Run** the pipeline. The execution view shows **Wiz IaC Scan**; green = pass, red = fail. | <img src="../../../images/run_pipeline.png" width="200"/>          |

!!! tip
    Store a stage with the Wiz step-group already embedded in your shared stage library—then drag-and-drop it into new pipelines.


---

## 4. Template Inputs

When you add the `stgrp-Wiz-CI` or `stgrp-Wiz-Custom_CD` template, you'll need to configure its inputs. These parameters tell the Wiz scanner what kind of code you're scanning and where to find it.

| Parameter | Required? | IaC Type | Description |
| :--- | :---: | :--- | :--- |
| **`IacType`** | **Yes** | All | Specifies the Infrastructure-as-Code tool being used. <br> **Input:** Select `tf` for Terraform/Terragrunt or `cfn` for CloudFormation from the dropdown menu. |
| `cfnGithubRepoName` | No | CFN Only | The name of the GitHub repository where the CFN template is located (e.g., `my-app-repo`). |
| `cfnGithubRepoBranch` | No | CFN Only | The branch in the GitHub repository to pull the CFN template from (e.g., `main`). |
| `cfnGithubRepoPath` | No | CFN Only | The full path to the CFN template within the specified repository and branch. |

!!! note "Automatically Populated Inputs"
    The following inputs are configured automatically by the Harness pipeline and **should not be changed**:
    * **`appCI`**: Populated from the Harness Project's `ApplicationCI` tag.
    * **`terraformJsonFilePath`**: When using the standard Terraform `plan` step, Harness automatically passes the path of the generated JSON plan to this input.
---

## 5. Wiz Scan Compliance

### IaC Enforcement Framework

The **[IaC‑Enforcement‑Framework](https://app.wiz.io/reports/compliance/framework/77c38706-60c8-4487-8efd-171101918d4e#%7E%28expandedCategoryIds%7E%28%7E%27956d95f3-f399-4bed-9782-a0b3eec2fe57%29%29)** Wiz Compliance Framework blocks:

* Critical or High vulnerabilities  
* Misconfigurations that breach CIS AWS, PCI‑DSS, NIST 800‑53, or company standards

### Pass criteria

* **0** Wiz policy violations  
* All vulnerabilities **resolved** or **suppressed with an approved exception**

Pipeline fails until remediation or an approved exception is attached.

---

## 6. Enforcement Timeline

!!! info "Key dates (Central Time)"
    * **2025‑10‑13** – *Template enforcement*: Missing step‑group template ⇒ **pipeline fails**.  
    * **2025‑11‑10** – *Lower environments*: Must pass Wiz scan with no High or Criticals.  
    * **2025‑12‑08** – *All environments*: Must pass Wiz scan with no High or Criticals.

---

## 7. Logging & Debug Guide

1. Open the failed pipeline run.  
2. Expand the **Wiz Scan** step.  
3. The log shows:
   * `POLICY VIOLATION: …` – copy the resource ID and rule name.  
   * Direct links to the Wiz findings page.  

*(Annotated screenshots will be added soon.)*

---

## 8. Common Errors & Fixes

| Error | When it appears | Resolution |
|-------|-----------------|------------|
| **Missing Step Group Template** | After 2025‑06‑02 | Insert `stgrp‑Wiz‑CI` *or* `stgrp‑Wiz‑Custom_CD` immediately after the plan stage. |
| **Wiz Scan Failed** | After 2025‑06‑23 (lower) / 2025‑07‑09 (all) | Fix the misconfiguration or request an exception in Wiz **before** re‑running the pipeline. |

## 9. Override Process (Short-Term and Long-Term)

In specific cases where teams must bypass the Wiz IaC Scan or Harness enforcement template, two override paths are available. These are designed for rare and time-sensitive situations only and are monitored closely by **CDR** to ensure responsible use.

### Short-Term Override (48 Hours)

* **Purpose:** To temporarily allow **production deployments** that would otherwise be blocked by Wiz IaC Scan enforcement.
* **Approval:** *No formal approval required.*
* **Duration:** 48 hours — after which enforcement automatically resumes.
* **Usage:** Intended strictly for emergency or critical production deployments.  
  CDR monitors usage metrics to ensure the process is not abused.
* **Form:** [Submit the short-term override request →](https://united.service-now.com/hrportal?id=sc_cat_item&table=sc_cat_item&sys_id=c06e23258742a2d0a912eacd8bbb3596&searchTerm=cloud%20security%20request%20for%20emergency%20harness%20deployment)

### Long-Term Override (Extensions or Exceptions)

* **Purpose:** For teams that require more time to implement the Wiz template or have **extenuating circumstances** preventing compliance.
* **Approval:** Required — CDR will review requests to ensure valid justification.
* **Duration:** Determined by CDR upon review (30 / 60 / 90 days typical).
* **Outcome:** Approved teams will not be penalized for Wiz vulnerabilities or lack of template implementation during the approved period.
* **Form:** [Submit the long-term override request →](https://united.service-now.com/hrportal?id=sc_cat_item&table=sc_cat_item&sys_id=970f194a874ee69094b44377cebb3567&searchTerm=cloud%20security%20request%20for%20emergency%20harness%20deployment)

!!! warning "Use Overrides Responsibly"
    These overrides are **not** a replacement for remediation or template adoption.  
    Teams are expected to resolve issues and re-enable standard gating as soon as possible.

---

## 10. Support

* **Weekly Office Hours** – live troubleshooting & Q&A.  
* **Harness Operational Contact** – pipeline YAML, stage configuration.  
* **Security Architect (CDR)** – policy interpretation, exception process.
* **[AO DevSecOps Support Group](https://united-dt.atlassian.net/servicedesk/customer/portal/2039)** - General Pipeline and Development Support

---

## 11. Team Action Checklist

- [ ] Add the correct step‑group template.  
- [ ] Review every pipeline run for Wiz/OPA results.  
- [ ] Remediate violations quickly or file an exception.  
- [ ] Attend office hours during the warning phase.

