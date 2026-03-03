#  **Kong Branching, Release, and Hotfix Workflow**

This page defines the branching model, release flow, versioning strategy, and expectations for teams consuming these modules.
The workflow was designed to best balance **safe production releases**, **structured integration testing**, and **fast feature development** while keeping `main` stable and always deployable for application teams. 

---

# **Executive Summary**

We use a three-tier branching model:

```
features/* → pre-release → main
```

with a parallel hotfix workflow:

```
hotfix/* → main → pre-release
```

### Why this model?

✔ Production (`main`) always stays stable
✔ Feature development never touches main (or your production environment) directly
✔ Integration happens in `pre-release`
✔ Hotfixes reach production instantly via a new version tag
✔ Automated sync keeps branches aligned
✔ Kong 1 Click pipeline references a specific tag of the Kong modules - fully managed by application teams. 
✔ No changes are deployed to app team environments without their explicit approval
---

# **Branch Structure**

We maintain **four types of branches**:

```
main           → stable, production, version bumps, hotfixes, tagging, only branch consumed by application teams
pre-release    → staging, integration testing, release candidates, Enterprise Architecture sign-off
features/*      → ongoing feature development
hotfix/*       → urgent production fixes
```

---

# **Normal Development Workflow**

## **1. Developers create feature branches**

```
main
 └── pre-release
       └── features/add-new-widget
```

Example:

```sh
git checkout -b features/add-new-widget
```

Features are isolated, short-lived, and merged only when ready. Teams must continually rebase against pre-release and resolve conflicts.

---

## **2. Feature branches merge into `pre-release`**

Pull requests target:

```
features/add-new-widget → pre-release
```

### Why `pre-release`?

* Acts as the **integration + staging** branch
* Keeps `main` clean and production-ready
* Allows end-to-end & cross-feature testing (integration testing)
* Allows early access / stakeholder testing of new features - no official feature support
* Allows Enterprise Architecture review and sign-off
* Prevents unstable code from leaking into production

---

## **3. CI/CD runs on `pre-release`**

When code is merged into `pre-release`, the pipeline performs:

* Runs automated Harness pipelines to validate each build permutation. Environment build and tear-down.
* Provide integration test results
* Validate that required feature documentation was included
* Optionally tag a pre-release version (`rc.1`, `rc.2`, ...)

Only when `pre-release` is stable do we release to production. That means fully tested by Enterprise Architecture and any opt-in early adopters.

---

## **4. Release to production (`pre-release` → `main`)**

A release PR is opened:

```
pre-release → main
```

This is the **release candidate** phase.

Requirements:

* PR approval
* Release notes reviewed
* Release notes used to create a new PR on Platform Hub (currently a manual process but will be automated)

Upon merge, a production release is triggered.

---

## **5. Production release occurs on `main`**

Merging into `main` triggers:

* **Version bump** (typically `minor` unless team has specified otherwise)
* Creation of a signed release tag (`v1.7.0`)

`main` must always remain stable and deployable. Teams decide whether to use the latest from main or reference a release tag.

---

## **6. Sync `main` back into `pre-release`**

After every release or hotfix:

```sh
git checkout pre-release
git pull
git merge origin/main
git push
```

In practice, this is automated using GitHub Actions (see workflow below).

This prevents divergence, especially when hotfixes land in `main` and must be immediately be moved back to pre-release.

---

# **Hotfix Workflow**

Hotfixes bypass `pre-release` to fix urgent production issues quickly.

## **1. Create a hotfix branch from `main`**

```sh
git checkout main
git pull
git checkout -b hotfix/critical-bug
```

---

## **2. Merge hotfix into `main`**

PR:

```
hotfix/critical-bug → main
```

Merging triggers:

* **Patch version bump**
* Production deployment
* Latest release tag patch version bumped (v1.7.0 -> v1.7.1)

Hotfixes should be extremely focused and small. No other features, no matter how minimal or cosmetic are supported in hotfix branches.

---

## **3. Sync hotfix into `pre-release`**

To prevent future regressions:

```sh
git checkout pre-release
git pull
git merge origin/main
git push
```

**Every hotfix must propagate into `pre-release`.**

---

# **Versioning Strategy**

### **On `main`:**

| Action                                            | Version Change |
| ------------------------------------------------- | -------------- |
| Release PR merged (`pre-release → main`)          | **minor bump** |
| Hotfix merged (`hotfix/* → main`)                 | **patch bump** |
| Major Breaking PR merged (`pre-release → main`)   | **major bump** |

*All production releases are tagged:*
`v1.7.0`, `v1.7.1`, etc.

---

### **On `pre-release`:**

* No official version bumps
* Optional prerelease identifiers can be created manually by the team on an ad-hoc basis:

  * `1.7.0-rc.1`
* Used only for integration/testing builds

---

### **On feature branches:**

* No versioning

---

# **GitHub Actions Workflow Features**

### **Feature Branches**

* Linting
* Unit tests
* Wiz Scan

---

### **Pre-release Branch**

* Full automated Harness test suite
* Integration tests
* Optional prerelease tags
* Cross-feature validation

---

### **Main Branch**

* Automatic version bump
* Release tagging (`vX.Y.Z`)

---

# **Branch Protection Rules**

### **`main`**

* Require PRs
* Require at least one or two reviewers
* Require release pipeline to pass (includes lint, wiz, checkov etc.)
* No direct pushes
* Allow PRs from:

  * `pre-release`
  * `hotfix/*`

---

### **`pre-release`**

* Require PRs
* Require Harness tests to pass
* No direct pushes
* Auto-sync from `main` allowed

---

# 🔄 **Automated Sync: `main` → `pre-release`**

`.github/workflows/sync-main-to-pre-release.yml`:

```yaml
name: Sync main to pre-release

on:
  push:
    branches:
      - main

jobs:
  sync:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
          fetch-depth: 0

      - name: Sync main → pre-release
        run: |
          git checkout pre-release
          git pull
          git merge origin/main --no-edit
          git push
```

This ensures that:

* Hotfixes flow into `pre-release`
* Releases stay consistent
* Drift between branches is eliminated

---

# 📘 **Summary**

### **Development Flow**

```
features/* → pre-release → main
```

### **Hotfix Flow**

```
hotfix/* → main → pre-release
```

### **Main handles**

✔ Stable production
✔ Version bumps
✔ Hotfixes
✔ Release tagging
✔ Production deployments

---

### **Pre-release handles**

✔ Feature integration
✔ Release candidate validation

---

### **Syncing**

✔ Always sync `main → pre-release` after:

* Releases
* Hotfixes

✔ Avoids branch drift
✔ Ensures consistent release behavior

### **Process Overview**
<p align="center">
  <img src="./Images/kongreleaseprocess.jpeg" alt="Kong Release Process" />
</p>