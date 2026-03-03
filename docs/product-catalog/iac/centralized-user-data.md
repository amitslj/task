---
title: Centralized User Data
tags:
  - Centralized User Data
  - Utilities
  - Product Catalog
---

!!! abstract "Centralized User Data"

    **Description:** A centralized guide to install the CDR required agents into the standalone EC2 instances & EKS nodes.

    **Owners:** Platform Engineering Team

    **Source Code Repo:** https://github.com/United-Airlines-Org/Enterprise-Platform-Engineering.Central-EC2-Userdata

    **Harness Template:** NA

    **Document Links:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [User-Guide]: Please go through the centralized user guide.

    [User-Guide]: ../../Standards/centralized-userdata/enduser_document.md

    **Architecture Diagram:**

    <div style="width: 640px; height: 480px; margin: 10px; position: relative;"><iframe allowfullscreen frameborder="0" style="width:640px; height:480px" src="https://lucid.app/documents/embedded/bbe60b6f-e3c5-45e8-b1ff-1cda132fd2bb" id="TxBkmtPi9rDA"></iframe></div>

    **Key Features:**
    
    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Sourcing all required Binaries from a central S3 location.
    - [x] Automation of binary updates in application instances whenever there is a new update available.
    - [x] Enhanced authentication to fetch binaries without using Secrets or Tokens.

    **Use Cases:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Maintains automated security & governance when adopted.
    - [x] Eliminates the chance of new Wiz vulnerabilities due to agent installation failures.

    **Compliance/Security:** Follows organization’s security standards and compliance requirements (Veracode and Wiz).

    **Support/SLA:** 99.9% uptime, with support response within 4 hours during business days.

    **Intake Requests:** Currently through Emails & MS Teams 

    **Roadmap/Further Plans:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] Ongoing maintenance & Support
    - [x] Installation POC for multiple OS
    - [x] Intake discussions for bug fixes
    - [x] Dynatrace integration

    **Metrics/Reporting:**

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] In channel with POC using AWS API 

    **Change Log:** Click [here](https://united-dt.atlassian.net/wiki/spaces/ENTERPRISE/pages/786825276/Release+Details+-+Version+1.0.0) to view the change log.

    **Feedback:** Currently through Emails & MS Teams

    **Training/Onboarding:** This section will get updated with a video on the training external customers, internal Technical training & Support training to ACE Devsecops.
