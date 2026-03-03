# Best Practices for Managing Infrastructure as Code

## Overview

This document outlines best practices for managing Infrastructure as Code (IaC) using Git-based workflows, ensuring secure branch management, rigorous code reviews, and a reliable release process. Our goal is to maintain a robust, secure, and compliant IaC pipeline where all deployments occur from the protected `main` branch, and feature branches are merged via pull requests (PRs). These practices apply to our Terraform (or OpenTofu) configurations in our AWS environment, supporting our Platform Engineering team’s mission to deliver scalable and secure infrastructure.

## 1. Branch Management Best Practices

### 1.1 Branching Strategy

Adopt a simplified Git branching model to streamline collaboration and ensure stability:

- **Main Branch**:
  - The `main` branch is the single source of truth for IaC code.
  - All deployments to AWS environments (e.g., dev, staging, prod) originate from `main`.
  - `main` is protected to prevent direct pushes and enforce PR-based merges.
- **Feature Branches**:
  - Create short-lived feature branches (e.g., `features/add-s3-bucket`, `bugfix/update-iam-role`) from `main` for new features, bug fixes, or infrastructure changes.
  - Name branches descriptively: `<type>/<short-description>` (`type` should be one of `features/`, `bugfix/`, `hotfix/`).
  - Feature branches are deleted after merging to keep the repository clean.
- **Avoid Long-Lived Branches**:
  - No branches should be long-lived outside of `main`. All other feature branches should be deleted once merged. Those features should correspond to user stories, which typically will only have a single sprint duration.
  - If forced to maintain a feature branch for any length of time, merge changes from `main` frequently to avoid having many merge conflicts when raising your pull request back to `main`.

### 1.2 Branch Creation and Management

- **Create Feature Branches**:
  ```bash
  git checkout main
  git pull origin main
  git checkout -b feature/<description>
  ```
- **Keep Branches Updated**:
  - Regularly rebase or merge `main` into feature branches to avoid conflicts:
    ```bash
    git checkout feature/<description>
    git rebase main
    ```
- **Commit Guidelines**:
  - Use clear, atomic commits with descriptive messages (e.g., “Add S3 bucket for logs”). Include user story references where possible.
- **Clean Up**:
  - Delete merged branches after PR approval:
    ```bash
    git push origin --delete feature/<description>
    ```

## 2. Branch Security Best Practices

### 2.1 Protect the Main Branch

- **Branch Protection Rules**:
  - Enable branch protection for `main`:
    - Prevent direct pushes to `main`.
    - Require at least one PR approval before merging.
    - Enforce status checks (e.g., linting, formatting) before merging as necessary.
    - Restrict force pushes and branch deletion.
  - Example GitHub branch protection settings:
    - Require PR reviews: 1+ approvers from Platform Engineering.
    - Require checks: linting, security scans, cost estimation.
    - Dismiss stale PR approvals on new commits.
- **Access Control**:
  - Ensure that a limited number of people have admin access on your repository.

## 3. Code Review Best Practices

### 3.1 Pull Request Process

- **Create PRs**:
  - Open PRs from feature branches to `main` with clear titles and descriptions (e.g., “Add storage configuration for logging”). Example: our Terraform pipeline takes Terraform Plan output from feature branches and adds that content to a PR against your `main` branch.
  - Include context: purpose, affected cloud resources, and testing steps.
  - Link to related tickets (e.g., Jira, [Confluence](#)).
- **Review Requirements**:
  - Require at least one approval from a senior team member.
  - Assign reviewers based on expertise (e.g., networking, permissions).
  - Use code owners (see section 3.3) to auto-assign reviewers.
- **Review Checklist**:
  - Verify IaC syntax and formatting.
  - Check for security issues (e.g., overly permissive permissions, public resources).
  - Ensure no hard-coded secrets or sensitive data.
  - Validate resource naming conventions.
  - Confirm backward compatibility and no unintended resource destruction.
  - FYI, most of the above are assured when using the Platform Engineering provided modules; however, this is included for completeness to cover cases where teams manage their own IaC.

### 3.2 Automated Checks

- **Linting and Validation**:
  - Run linters (e.g., for YAML, JSON, Terraform, or other IaC formats) in CI/CD to enforce code style.
  - Validate configurations to ensure correctness before merging.
- **Security Scanning**:
  - Integrate security scanning tools to detect compliance issues (e.g., SOC 2, CIS benchmarks).
  - Example scanning command (tool-specific):
- **Cost Estimation**:
  - Use cost estimation tools to evaluate resource costs in PRs.
- **Plan Preview**:
  - Run IaC plan/preview commands in CI/CD to show planned changes.
  - Post plan output as a PR comment for transparency.

### 3.3 Using a CODEOWNERS File

- **Purpose**:
  - A `CODEOWNERS` file automates code review assignments by specifying teams or individuals responsible for specific files or directories in the IaC repository. This ensures the right experts review changes, enhancing security and quality.
- **Implementation**:
  - Create a `CODEOWNERS` file in the repository root (e.g., `.github/CODEOWNERS` for GitHub, or root for GitLab/Bitbucket).
  - Define ownership rules using patterns to match files or directories, assigning them to GitHub teams, usernames, or email addresses.
  - Example `CODEOWNERS` file for an IaC repository (this is an arbitrary example, don’t use it):
    ```text
    # CODEOWNERS
    # All IaC files owned by Platform Engineering team
    * @platform-eng/infra-team
    # Networking configurations reviewed by networking specialists
    networking/* @platform-eng/networking
    # Permission configurations require security team review
    permissions/* @platform-eng/security-team
    # Environment-specific configs reviewed by environment owners
    environments/dev/* @platform-eng/dev-team
    environments/prod/* @platform-eng/prod-team @platform-eng/security-team
    # State configuration requires senior engineer review
    state/* @platform-eng/senior-engineers
    ```
- **Configuration Details**:
  - **File Location**: Place `CODEOWNERS` in `.github/` or the repository root.
  - **Syntax**: Each line specifies a file pattern followed by owners (e.g., `@username`, `@team`, or `user@example.com`).
  - **Precedence**: Later rules override earlier ones for overlapping patterns.
  - **Team Integration**: Use GitHub teams or individuals assigned to your repo. Ensure the file is kept up to date.
- **Integration with PRs**:
  - When a PR is opened, the Git provider automatically assigns reviewers based on the `CODEOWNERS` file.
  - For example, changes to `networking/vpc.yml` will notify `@platform-eng/networking` for review.
  - Combine with branch protection rules to require approvals from code owners before merging to `main`.
- **Best Practices**:
  - **Granular Ownership**: Assign specific directories (e.g., `networking/`) to domain experts to ensure thorough reviews.
  - **Multiple Owners**: Require multiple teams for critical files (e.g., `environments/prod/*`) to enforce security and compliance.
  - **Regular Updates**: Review and update the `CODEOWNERS` file quarterly to reflect team changes or new configurations.
  - **Visibility**: Document the `CODEOWNERS` structure in [Confluence](#) and train engineers on its use.
- **Security Benefits**:
  - Ensures sensitive changes (e.g., permissions, prod configs) are reviewed by security experts.
  - Reduces risk of un-reviewed changes reaching `main`.
  - Aligns with compliance requirements (e.g., SOC 2) by enforcing role-based review.
- **Example Workflow**:
  - A developer submits a PR modifying `environments/prod/config.yml`.
  - GitHub auto-assigns `@platform-eng/prod-team` and `@platform-eng/security-team` as reviewers based on `CODEOWNERS`.
  - The PR cannot merge until both teams approve, ensuring prod changes are thoroughly vetted.

### 3.4 Manual Review Guidelines

- **Focus Areas**:
  - Resource dependencies: Avoid circular dependencies or unintended deletions.
  - Idempotency: Ensure IaC deployments are safe to rerun.
  - Modularity: Use reusable configurations for common cloud resources (e.g., networking, permissions).
  - Documentation: Verify inline comments and [Confluence](#) updates for complex changes.
- **Feedback**:
  - Provide constructive, specific feedback (e.g., “Add encryption for storage configuration”).
  - Resolve comments promptly to avoid PR staleness.

## 4. IaC Release Process

### 4.1 Deployment Workflow

- **Deploy from Main Only**:
  - All cloud deployments originate from `main` after PR approval and merge.
- **CI/CD Pipeline**:
  - Automate deployments using a CI/CD tool (e.g., GitHub Actions or Harness).
  - See documentation on the [Platform Engineering Terraform pipeline](#) for an example of how to deploy Terraform.
- **Environment Isolation**:
  - Use directory structures to isolate environments. Example: see documentation on our [Terraform pipeline](#) as an example.
  - Pass environment-specific configurations via files (e.g., `auto.tfvars`).

### 4.2 Release Validation

- **Pre-Deployment**:
  - Run IaC plan/preview commands to confirm no unexpected changes.
  - Validate state file integrity using appropriate IaC tool commands.
- **Post-Deployment**:
  - Verify cloud resources using CLI or console (e.g., cloud provider’s CLI or dashboard).
  - Use automated testing frameworks to validate deployments.
- **Drift Detection**:
  - Schedule periodic plan runs to detect configuration drift.
  - Use third-party tools for automated drift detection.

### 4.3 Rollback and Recovery

- **Versioned State**:
  - Enable versioning for state file storage to recover from corruption.
- **Rollback Strategy**:
  - Revert `main` to a previous commit if a deployment fails:
    ```bash
    git revert <bad-commit>
    git push origin main
    ```
  - Re-run IaC deployment to restore the previous state.
- **Disaster Recovery**:
  - Maintain state file backups in a separate cloud storage location.
  - Document manual recovery steps in [Confluence](#) (e.g., restoring state from backup).

## 5. Additional Recommendations

- **Version Pinning**:
  - Pin IaC tool and provider versions in configuration files to ensure consistency:
    ```hcl
    provider:
      version: "~> 5.0"
    ```
- **Documentation**:
  - Document IaC changes in [Confluence](#), including configuration purposes.
  - Maintain a `README.md` in each repository with usage instructions.
- **Training**:
  - Train engineers on Git workflows and cloud security best practices.
  - Conduct regular workshops to review PR processes and pipeline updates.
- **Monitoring and Auditing**:
  - Enable audit logs for Git and CI/CD platforms to track changes.
  - Use cloud provider logging to monitor API calls triggered by IaC deployments.

## 6. Versioning

- **Adopt Semantic Versioning (SemVer)**:
  - Use `MAJOR.MINOR.PATCH` format (e.g., `v1.2.3`) for IaC repository releases.
    - **MAJOR**: Breaking changes (e.g., resource deletion, major architecture shift).
    - **MINOR**: New resources or features without breaking existing infrastructure.
    - **PATCH**: Bug fixes or minor updates (e.g., permission tweaks).
  - Example: Adding a storage resource is a MINOR bump (`v1.2.0` → `v1.3.0`), while fixing a permission is a PATCH (`v1.2.0` → `v1.2.1`).
  - Document any of your specific SemVer rules in [Confluence](#) to guide engineers.
- **Automate Versioning**:
  - Use a GitHub Actions workflow to create Git tags automatically when PRs are merged to `main`.
  - Require PRs to include labels (`major`, `minor`, `patch`) to control version increments, defaulting to `patch` if unspecified.
  - Example workflow to create tags on PR merge:
    ```yaml
    name: Version IaC
    on:
      pull_request:
        types: [ closed ]
        branches: [ main ]
    jobs:
      version:
        if: github.event.pull_request.merged == true && !contains(github.event.pull_request.labels.*.name, 'skip-version')
        runs-on: ubuntu-latest
        permissions:
          contents: write
        steps:
          - uses: actions/checkout@v3
            with:
              fetch-depth: 0
          - name: Determine Version Bump
            id: version_bump
            run: |
              PR_LABELS=$(gh pr view ${{ github.event.pull_request.number }} --json labels --jq '.labels[].name')
              if echo "$PR_LABELS" | grep -q "major"; then
                echo "bump=major" >> $GITHUB_OUTPUT
              elif echo "$PR_LABELS" | grep -q "minor"; then
                echo "bump=minor" >> $GITHUB_OUTPUT
              elif echo "$PR_LABELS" | grep -q "patch"; then
                echo "bump=patch" >> $GITHUB_OUTPUT
              else
                echo "bump=patch" >> $GITHUB_OUTPUT
              fi
            env:
              GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
          - name: Calculate New Version
            id: new_version
            uses: actions-ecosystem/action-release-version@v1
            with:
              bump: ${{ steps.version_bump.outputs.bump }}
              prefix: v
          - name: Create and Push Tag
            run: |
              git tag ${{ steps.new_version.outputs.version }}
              git push origin ${{ steps.new_version.outputs.version }}
            env:
              GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
          - name: Create Release Notes
            uses: actions/create-release@v1
            with:
              tag_name: ${{ steps.new_version.outputs.version }}
              release_name: Release ${{ steps.new_version.outputs.version }}
              body: |
                Changes in this release:
                - PR #${{ github.event.pull_request.number }}: ${{ github.event.pull_request.title }}
              draft: false
              prerelease: false
            env:
              GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
    ```
- **Tag Significant Changes**:
  - Create tags for infrastructure changes (e.g., new resources, configuration updates) but skip trivial changes (e.g., documentation updates) using a `skip-version` PR label.
- **Integrate with Deployments**:
  - Deploy specific versions by checking out tags in CI/CD pipelines:
    ```bash
    git checkout v1.2.3
    <iac-tool> apply
    ```
  - Update the deployment workflow to reference tags:
    ```yaml
    - name: Deploy IaC
      run: |
        git checkout ${{ github.event.release.tag_name }}
        <iac-tool> apply -auto-approve
      if: github.event_name == 'push'
    ```
- **Synchronize with State Files**:
  - Ensure state files in cloud storage (e.g., AWS S3) are versioned to match repository tags, as outlined in section 4.3.
  - Enable versioning for state storage to recover states corresponding to tagged commits.
- **Document Versions**:
  - Maintain a `CHANGELOG.md` in the repository for detailed change tracking.
  - Update [Confluence](#) with a version history table:

| Version | Date       | Description                     | PR Link |
|---------|------------|---------------------------------|---------|
| v1.2.3  | 2025-07-31 | Added storage for logs          | #123    |
| v1.2.2  | 2025-07-30 | Fixed permission configurations | #122    |

- **Enforce Versioning Policies**:
  - Require PR labels (`major`, `minor`, `patch`) via branch protection rules or PR templates.
  - Train engineers on SemVer and the versioning workflow during onboarding.
- **Audit and Clean Up**:
  - Periodically review tags to archive outdated versions (e.g., pre-v1.0.0).
  - Use Git commands to list and delete old tags:
    ```bash
    git tag -l
    git push origin --delete v0.1.0
    ```

## 7. Conclusion

By adopting these best practices, your team can ensure a secure, reliable, and compliant IaC repository. Deployments from the protected `main` branch, rigorous PR reviews with automated `CODEOWNERS` assignments, automated checks, and a robust release process minimize risks and enhance collaboration. Regular audits, training, and tooling updates will keep our cloud infrastructure scalable and secure. For questions or feedback, contact the [Platform Engineering team](#).