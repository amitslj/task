---
title: Harness SAST/SCA Enforcement (Veracode)
tags:
  - security
  - compliance
  - pipelines
  - veracode
  - sast
  - sca
---

# Overview

United Airlines’ Platform Engineering team enforces application security and compliance automatically in **Harness** pipelines by using **Veracode** for Static Application Security Testing (SAST) and Software Composition Analysis (SCA).

This enforcement combines:

* **Veracode SAST/SCA Scans** to detect flaws in first-party code and vulnerabilities in third-party open-source libraries.
* A **Custom Risk Rating Algorithm** that contextualizes Veracode findings against internal business data (e.g., CMDB, CISA KEV) to create a prioritized risk score.
* **Harness STO (Security Test Orchestration)** to ingest, display, and gate on these security results directly within the pipeline.

Together, these controls guarantee that every application build meets corporate and regulatory security standards before it can be deployed.

!!! tip "Veracode Step Group CICD Templates"

    !!! info "Veracode Step Group CI Templates"

        Please find the Harness Standard Veracode CI Account Level Templates stable version v1.0.0.

        [stgrp-Veracode-CI](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgrpVeracodeCI/template-studio/StepGroup/?branch=main&versionLabel=v1.0.0) - Click here to view the Veracode CI Step Group template.

    !!! info "Veracode Step Group CD Templates"

        Please find the Harness Standard Veracode CD Account Level Templates stable version v1.0.0.

        [stgrp-Veracode-CD](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgrpVeracodeCD/template-studio/StepGroup/?versionLabel=v1.0.0) - Click here to view the Veracode CD Step Group template.

        [Documentation](./veracode-cd.md) - Click here to view the Veracode CD Step Group Template User Guide.

---

## 2. Mandatory Step-Group Templates

You must add **one** of the following step-group templates to your pipeline. This is mandatory for all applications that build an artifact.

| Template | Version | Use Case |
|:---|:---|:---|
| `stgrp-Veracode-CI` | `v1.0.0` | Standard **CI stages** that build artifacts (e.g., Docker images, JARs, ZIPs). |
| `stgrp-Veracode-CD` | `v1.0.0` | **Custom CD** or **Deploy stages** that perform a build *within* the stage. |

!!! danger "Do **NOT** create custom Veracode steps"
    These templates are pre-configured with the exact scan settings, risk algorithm, and STO ingestion steps required by the Application Security Program. Custom steps or modified step groups *will* be rejected during enforcement.

---

## 3. Implementing the Step-Group Template

| # | Action | Screenshot <br> (Click image to view) |
|:---|:---|:---|
| **1** | Open **Pipeline Studio** → select the **CI stage** (for `stgrp-Veracode-CI`) or the **Custom/Deploy stage** (for `stgrp-Veracode-CD`). | <img src="../../../images/harness_pipeline_ex.png" width="200"/> |
| **2** | Click **➕ Add Step** → **Add Step Group**. | <img src="../../../images/veracode_scan_insert.png" width="200"/> |
| **3** | Search for **“Veracode”**, pick the correct template (`stgrp-Veracode-CI` or `stgrp-Veracode-CD`) and **Use Template**. | <img src="../../../images/veracode_use_template.png" width="200"/> |
| **4** | Verify the step group sits **after** your artifact is built (e.g., after `mvn package` or `docker build`) but **before** any deployment or artifact promotion. | <img src="../../../images/veracode_scan_insert2.png" width="200"/> |
| **5** | Configure the template inputs as described in the section below (e.g., `Veracode_profile_name`, `Artifact_path`). | <img src="../../../images/veracode_scan_inputs.png" width="200"/> |
| **6** | Save & **Run** the pipeline. The execution view shows **Veracode STO Ingestion**; green = pass, red = fail. | <img src="../../../images/run_pipeline.png" width="200"/> |

---

## 4. Template Inputs

When you add the Veracode step-group template, you must configure its inputs. These parameters tell the Veracode scanner what to scan and where to find it.

| Parameter | Required? | Description | Default Value |
|:---|:---:|:---|:---|
| **`Veracode_profile_name`** | **Yes** | The Veracode Application Profile name. This must match the name in the Veracode platform. | `<+stage.variables.AppCi> <+stage.variables.ServiceName>` |
| **`Veracode_sandbox_name`** | **Yes** | The Veracode Sandbox name to use for the scan. | `<+stage.variables.ServiceName>` |
| **`Veracode_scan_name`** | **Yes** | A unique name for this specific scan, typically a Git tag or commit SHA. | `<+<+codebase.tag>.toLowerCase()>` |
| **`Artifact_path`** | **Yes** | The path on the build container to the artifact you want to scan. <br> (e.g., `target/my-app.jar`, `app.zip`, `my-image.tar`) | `<+<+codebase.tag>.toLowerCase()>.zip` |

---

## 6. Enforcement Timeline

!!! info "Key dates (Central Time)"
    * **2025-11-17** – *Template enforcement*: Pipelines missing the `stgrp-Veracode-CI` or `stgrp-Veracode-CD` template ⇒ **pipeline will warn you**.
    * **2026-01-12** – *Template enforcement*: Pipelines missing the `stgrp-Veracode-CI` or `stgrp-Veracode-CD` template ⇒ **pipeline fails**.
    * **2026-02-02** – *Lower environments*: Pipelines must pass the Veracode scan with no unmitigated High or Critical flaws.
    * **2026-02-16** – *All environments (including Prod)*: Pipelines must pass the Veracode scan with no unmitigated High or Critical flaws.

---

## 5. Veracode Scan Compliance

### SAST/SCA Enforcement Framework

The pipeline will fail if the Veracode scan identifies flaws that meet the failure criteria. All results are ingested into the **Harness STO** dashboard, which acts as the single source of truth for compliance.

### Pass Criteria

* **0** Critical or High severity flaws (SAST or SCA) that are "New" or "Re-opened".
* All flaws must be **Resolved** (fixed in code), **Mitigated by Design**, or **Suppressed with an approved exception** in the Veracode platform.

The pipeline will fail and block deployment until remediation is complete or a formal exception is approved.

---

## 7. Logging & Debug Guide

1.  Open the failed pipeline run.
2.  Expand the **Veracode** step-group.
3.  Check the logs for the following steps:
    * `run_sandbox_scan`: Look for errors here if the scan itself failed (e.g., invalid artifact path, authentication error).
    * `Risk Rating Algorithm`: Review logs here if the risk scoring failed.
    * `Veracode_STO Ingestion`: This log will show the pass/fail results and a direct link to the Harness STO dashboard to view the flaws.
4.  Click the link in the STO step log to view the full list of violations in Harness.

---

## 8. Common Errors, Fixes & Considerations

| Error | When it appears | Resolution |
| :--- | :--- | :--- |
| **Missing Step Group Template** | After 2025-12-01 | Insert `stgrp-Veracode-CI` *or* `stgrp-Veracode-CD` immediately after your artifact build step. |
| **Veracode Scan Failed** | `run_sandbox_scan` step | The scan itself failed. Check the step logs. This is usually caused by an incorrect `Artifact_path` (file not found) or invalid Veracode credentials. |
| **STO Ingestion Failed** | `Veracode_STO Ingestion` step | The scan passed, but the pipeline failed the compliance gate. Click the STO link in the logs, review the "New" Critical/High flaws, and remediate them in your code or in the Veracode platform. |
| **Risk Rating Algorithm Failed** | `Risk_Rating_Algorithm` step | This is an internal error. Contact the Platform Engineering team for support. |

### What to expect post adding the Veracode Scan step group:

* **Increased CI Execution Time:** Pipeline execution time may increase, as the CI flow now incorporates the Veracode scan and validation steps.
* **Detailed Scan Logs:** Execution logs will provide comprehensive details on scan status, duration, any errors encountered, and notifications for any required manual intervention.
* **Automatic Scan Handling:** To prevent conflicts, the template will automatically terminate any existing stuck scans on the Veracacode sandbox before initiating a new one.
* **Strict Security Gating:** The CI flow will be blocked (gated) on all Critical and High severity SAST (Static) and SCA vulnerabilities. (See Enforcement Timeline) Remediation is required to proceed. 
* **Centralized Vulnerability Reporting:** Following the scan, all identified violations are ingested and displayed with full details in the Harness STO 'Vulnerabilities' tab.

---

## 9. Override Process (Hotfix, Short-Term, and Long-Term)

### Short-Term Override (48 Hours)

* **Purpose:** To temporarily allow **production deployments** that would otherwise be blocked by Veracode scan enforcement.
* **Approval:** *No formal approval required.*
* **Duration:** 48 hours — after which enforcement automatically resumes.
* **Usage:** Intended strictly for emergency or critical production deployments. CDR monitors usage metrics to ensure the process is not abused.
* **Form:** [Submit the short-term override request →](https://united.service-now.com/hrportal?id=sc_cat_item&table=sc_cat_item&sys_id=c06e23258742a2d0a912eacd8bbb3596&searchTerm=cloud%20security%20request%20for%20emergency%20harness%20deployment)

### Long-Term Override (Extensions or Exceptions)

* **Purpose:** For teams that require more time to implement the Veracode template or have **extenuating circumstances** preventing compliance.
* **Approval:** Required — CDR will review requests to ensure valid justification.
* **Duration:** Determined by CDR upon review (30 / 60 / 90 days typical).
* **Outcome:** Approved teams will not be penalized for Veracode vulnerabilities or lack of template implementation during the approved period.
* **Form:** [Submit the long-term override request →](https://united.service-now.com/hrportal?id=sc_cat_item&table=sc_cat_item&sys_id=970f194a874ee69094b44377cebb3567&searchTerm=cloud%20security%20request%20for%20emergency%20harness%20deployment)

---

## 10. Support

* **Weekly Office Hours** – live troubleshooting & Q&A.
* **Harness Operational Contact** – pipeline YAML, stage configuration.
* **Security Architect (CDR)** – policy interpretation, exception process.
* **[AO DevSecOps Support Group](https://united-dt.atlassian.net/servicedesk/customer/portal/2039)** - General Pipeline and Development Support

---

## 11. Team Action Checklist

- [ ] Add the correct step-group template (`stgrp-Veracode-CI` or `stgrp-Veracode-CD`) after your artifact build step.
- [ ] Configure the `Veracode_profile_name` and `Artifact_path` inputs.
- [ ] Run a test pipeline and review the scan results in the Harness STO dashboard.
- [ ] Remediate violations quickly or file an exception in Veracode.
- [ ] Attend office hours during the warning phase if you have questions.
