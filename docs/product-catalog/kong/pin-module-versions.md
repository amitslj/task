# 📘 **Pinning Kong Terraform Module Versions in `pipeline_inputs.json`**

To ensure consistent, stable, and predictable deployments across environments, application teams must manage Terraform module versions explicitly in their `pipeline_inputs.json`.

This document describes **when and how to pin module versions**, and what happens when a version is not pinned.

---

# Why Pin a Terraform Module Version?

Our Kong modules evolve over time as we continually iterate and add features. New releases may introduce:

* new features
* bug fixes
* behavior changes

**Pinning a version ensures that your environment deploys a specific, known, and tested module release.**
This prevents unexpected drift when new versions are published and ensures no unplanned drift exists between your environments. 

---

# Where to Pin Versions (Recommended Approach)

Different environments have different tolerance for change. The recommended strategy is:

| Environment              | Recommendation              | Reason                                                          |
| ------------------------ | --------------------------- | --------------------------------------------------------------- |
| **prd**                  | **Always pin a version**    | Ensures stable, deterministic production releases               |
| **stg**                  | **Always pin a version**    | Staging should always mirror production stability               |
| **qa**                   | Optional                    | Teams may pin for predictability or may use the latest in main  |
| **dev**                  | Optional                    | Not pinning allows rapid iteration with the latest module       |

---

# What Happens If You *Do Not* Pin a Version?

If `terraform_module_version` is **omitted**, the pipeline automatically fetches:

```
the latest module version from the main branch
```

This is convenient for development, but not recommended for stable production environments. However we do leave this decision up to application teams and their individual preferences. 

---

# Example: `pipeline_inputs.json`

Below is an example showing the correct structure for a pinned version (v1.0.3) in this case:

```json
{
  "environments": {
    "dev": {
      "domain": "operationstechnology",
      "appci": "dxo",
      "account_id": "302263044255",
      "region": "us-east-1",
      "environment": "dev",
      "multi_region": false,
      "microaccount_suffix": true,
      "email_distribution": "nick.dinel@united.com",
      "create_kong_mesh_controlplane": false,
      "create_kong_mesh_policy": false,
      "deploy_kong_mesh_to_ecs": false,
      "kong_mesh_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\Ace-Platform-Engineering\\Automated-NonProd\\Certs\\KongGateway\\konnect.dev.dxo.aws.ual.com",
      "kong_mesh_policy_folder": "dev/mesh_policy",
      "enable_mesh_transparent_proxy": false,
      "create_kong_gateway_controlplane": false,
      "deploy_kong_gateway_to_ecs": true,
      "kong_gw_dp_cert_dn": "\\VED\\Policy\\CertificateAuthority\\UnitedAirlines\\United-Corp1_2Years\\Ace-Platform-Engineering\\Automated-NonProd\\Certs\\KongGateway\\konnect.dev.dxo.aws.ual.com",
      "terraform_tfvars": "iac_tf/kong/ecs/nick-0/dev/kong.auto.tfvars",
      "terraform_version": "1.12.0",
      "terraform_module_version": "v1.0.3"
    }
  }
}
```

---

# Recommended Patterns

## **Pinned Version (Recommended for `prd`, `stg`)**

```json
"terraform_module_version": "v1.0.3"
```

This ensures deployments always use this exact version.

---

## **Not Pinned (Allowed for `dev`, `qa`)**

Simply **omit** the field:

```json
// No terraform_module_version field
```

The pipeline will automatically fetch:

```
the latest module version from main
```

Useful when testing new features or validating upcoming changes.

---

# Upgrade Workflow for Application Teams

When a new version of the module is released:

1. Change the pinned version in your environment(s)
2. Submit a pull request to your repository
3. Pipeline will apply the updated module version
4. Validate in `dev` → promote to `qa` → promote to `stg` → release to `prd`

Example update:

```diff
- "terraform_module_version": "1.0.3"
+ "terraform_module_version": "1.0.4"
```

---

# Common Pitfalls to Avoid

### Pinning only in `prd` but not in `stg`

This results in staging and production running different module versions.

### Pinning outdated versions for too long

Teams should periodically update pinned versions (monthly or quarterly recommended).

### Forgetting to pin before a production change

Always ensure that `prd` explicitly references a known stable version.

---

# FAQ

### **Q: If I pin in dev, can I still test latest changes?**

Yes — temporarily remove the field:

```json
// remove terraform_module_version
```

Run your test, then restore the pinned value.

---

### **Q: What if the module version is invalid or doesn't exist?**

The pipeline will fail early with a clear error during the module checkout stage.

---

### **Q: If omitted, what exact version is used?**

The build fetches the **latest version from `main`**, not prereleases or feature branches.

---

# Summary

**Always pin versions in production and staging environments.**
Optionally pin in dev/qa based on your release strategy.
Omitting the field defaults to the newest module version from `main`.

This ensures stability where needed and flexibility where appropriate.

<br>
<br>

# Additional Documentation on our Terraform Module Checkout Process

## Overview

Our Terraform module checkout process ensures that:

1. Both **tags** and **branches** can be used as input to the terraform_module_version toggle.
2. **Semantic version tags** are normalized to include a leading `v` if omitted (e.g., `1.2.3` → `v1.2.3`).
3. **Release candidates (`-rc`)** are supported and automatically fall back to the stable version if the RC tag no longer exists.
4. Branch names are used as-is and are not modified.
5. The process avoids detached HEAD warnings and other common issues when checking out tags.

---

## Checkout Logic

1. **Detect Semantic Version**
   - If the version string matches a semantic version (with or without `v`), it is treated as a tag.
   - Examples: `v1.2.3`, `1.2.3`, `1.2.3-rc`.

2. **Normalize Version**
   - If a semantic version is missing a leading `v`, prepend `v`.
   - Example: `1.2.3-rc` → `v1.2.3-rc`.

3. **Clone Repository**
   - If the repository does not exist locally, it is cloned.
   - Tags are cloned with `--branch` and `--single-branch` to avoid detached HEAD messages.
   - Branches are cloned normally.

4. **Checkout Version**
   - If a tag exists, it is checked out directly.
   - If an RC tag does not exist, the system attempts to checkout the stable version (without `-rc`).
   - Branches are checked out as provided.

5. **Logging**
   - Normalization actions and fallback attempts are logged.
   - Errors raise exceptions for the calling script to handle.

---

## Examples

| User Input           | Normalized Version   | Exists? | Checked Out Version  | Type   | Notes                   |
| -------------------- | -------------------- | ------- | -------------------- | ------ | ----------------------- |
| `v1.2.3`             | `v1.2.3`             | yes     | `v1.2.3`             | Tag    | Already correct         |
| `1.2.3`              | `v1.2.3`             | yes     | `v1.2.3`             | Tag    | Prepended `v`           |
| `1.2.3-rc`           | `v1.2.3-rc`          | yes     | `v1.2.3-rc`          | Tag    | RC tag exists           |
| `1.2.3-rc`           | `v1.2.3-rc`          | no      | `v1.2.3`             | Tag    | Fallback to stable      |
| `feature/foo`        | `feature/foo`        | n/a     | `feature/foo`        | Branch | Used as-is              |
| `hotfix/bar`         | `hotfix/bar`         | n/a     | `hotfix/bar`         | Branch | Used as-is              |

---

## Key Points

* **Normalization only applies to semantic version tags.** Branch names are never modified.
* **RC and prerelease versions** automatically fallback to the stable release if the tag does not exist.
* **All errors** (missing tags, invalid versions) raise exceptions; the calling script decides whether to exit.
* This approach ensures consistent module checkout behavior and predictable versioning across environments.

---
