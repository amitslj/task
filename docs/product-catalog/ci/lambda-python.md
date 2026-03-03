---
title: Lambda-Python-CI
tags:
  - CI
  - Lambda-Python
  - Templates
  - Product Catalog
---

!!! abstract "Lambda-Python-CI"

    **Description:** The lambda-python CI template can be adapted to compress various .py file types from specified directories and include additional folders based on specific conditions. By modifying the file extension and folder names, it can be customized to suit different project structures and requirements. Additionally, the inclusion of dependency checks ensures that all necessary packages are installed before zipping the files, enhancing the template's utility for deployment and distribution tasks.

    **Owners:** Platform Engineering Team

    **Source Code Repo:** https://github.com/United-Airlines-Org/Harness.Contributors.DRY-Templates-Depot

    **Harness Template:** Click [here](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/settings/templates/stgt_lambdacipython/template-studio/Stage/?branch=main&versionLabel=v1.0.3) to view standard lambda-python-ci template.

    **Document Links:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Lambda-Python-CI]: Please go through the standard harness Lambda-Python-CI templates guide.

    [Lambda-Python-CI]: ../../documentation/templates/stage/ci/lambda/stgt-ci-lambda-python/README.md

    **Architecture Diagram:**

    <div style="width: 640px; height: 480px; margin: 10px; position: relative;"><iframe allowfullscreen frameborder="0" style="width:640px; height:480px" src="https://lucid.app/documents/embedded/a89dc343-4daa-4287-b586-c0480c93ca89" id="EZjkTQgKlHS5"></iframe></div>

    **Key Features:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Standard naming convention check in alignment with veracode/sonarqube/artifactory and follows tagging standards.
    - [x] Enabled Security Integration with major CI/CD tools (e.g., Veracode, SonarQube).
    - [x] Colorized highlight output.
    - [x] Enhanced error handling.

    **Use Cases:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Check for .gitmodules File: The script begins by checking if a .gitmodules file exists in the current directory. If the file is found, it logs a warning message
    - [x] Extract Submodule URL: It extracts the URL of the submodule from the .gitmodules file using a regular expression. If a URL is found, it logs the URL at the debug level.
    - [x] Extract Repository Name: The script then extracts the name of the GitHub repository from the URL by removing the .git suffix. If the repository name is successfully extracted, it logs the name at the debug level.
    - [x] Create Directory in Temporary Location: A new directory named after the repository is created in the specified temporary directory ($tmp_dir).
    - [x] Locate the Target Directory: The script defines the root directory as the current working directory and attempts to find the target submodule directory using the find command. If the target directory is not found, it logs an error message.
    - [x] Clone the Submodule: If the target directory is found, the script logs a critical message and clones the submodule repository into the working directory using the provided credentials.
    - [x] Copy Python Files: After cloning, the script lists the contents of the cloned repository and copies all .py files from the submodule directory to the newly created directory in the temporary location. It logs each step of this process.
    - [x] Error Handling and Logging: Throughout the script, various logging statements (uaLog) are used to log messages at different severity levels (e.g., debug, warn, error, critical). This helps in tracking the script's execution flow and identifying issues.

    **Compliance/Security:** Follows organization’s security standards and compliance requirements (Veracode and Wiz).

    **Support/SLA:** 99.9% uptime, with support response within 4 hours during business days.

    **Intake Requests:** Click here to submit content requests via the [Content Request Form](https://github.com/United-Airlines-Org/community-hub/issues/new/choose).

    **Roadmap/Further Plans:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Enabling CI Security Gating (Q4 2024)
    - [x] Golden CICD Pipeline Templates (Q4 2024) 
    - [x] Defined CICD Support Path (Q4 2024)

    **Metrics/Reporting:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Number of projects using templates.
    - [x] Number of pipelines using the standard template for each version.

    **Change Log:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] v1.0.5 (2024-08-15): Enhanced CI Workflow with security gating workflow.

    **Feedback:** Click here to [Provide feedback via Feedback Form](https://github.com/United-Airlines-Org/community-hub/issues/new?assignees=v123604_ual&labels=feedback&projects=&template=feedback.md&title=%5BPlatform+Community+Hub+Feedback%5D+).

    **Training/Onboarding:** Click here to view [CI&CD template demo](https://platform.ual.com/Trainings/Harness-Trainings/harness_ci_templates_demo/).
