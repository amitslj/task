## 🛠️ Troubleshooting: Pipeline Failures (Solace)

### 1. Re-running a Failed Pipeline

If your Solace pipeline fails, you have two options to re-run it:

1. **Re-run from the last failed stage**  
   - Use this when the failure was caused by a temporary issue (e.g., network glitch or external dependency outage).  
   - Saves time by skipping all previously successful stages.

2. **Re-run from a specific stage**  
   - Use this if you want to restart from a particular point in the pipeline.  
   - Helpful for isolating and testing a single part of the Solace deployment without running the full pipeline.

---

### 2. Re-running the Full Pipeline After Configuration Changes

If you’ve modified any of the following files after a failure:

- `solace.auto.tfvars`  
- `pipeline_input.json`

Then:

- ❗ You **must re-run the entire pipeline from the beginning**.

> ⚠️ Skipping this step may lead to **inconsistent Solace configurations**, such as mismatched broker settings or partially applied Terraform changes.

---

### 3. Updating Configurations: Use GitHub, Not Harness UI

All configuration updates for Solace must be made **directly in your GitHub repository**.

- Do **not** modify configurations from the Harness UI.  
- Ensure that changes in GitHub are properly aligned with the correct identifiers and input structure.

> ⚠️ Editing configurations outside of GitHub may lead to deployment or validation errors as shown below.  
![Errors](../solace/Images/pipeline-error-example.jpeg)
