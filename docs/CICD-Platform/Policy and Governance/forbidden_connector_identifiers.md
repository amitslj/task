---
title: Forbidden Connector Identifiers usage
tags:
  - Harness
  - Connectors
  - Policy
  - OPA
  - Governance
---

## Objective

This Harness policy enforces governance on the usage of infrastructure connectors in Harness by disallowing specific connectors when used in environment-level infrastructure definitions.

## Policy Scope

- Platform: Harness
- Applies To:
  - Environment’s Infrastructure Definitions
  - Infrastructure specifications under each environment

- Validation Point: During pipeline execution

## Allowed

- Infrastructure definitions that use connectors other than the denied one.

- The connectors which basically doesn't start with dry-harness*

- Use your application specific connector wihch are intended only for the conection to your specific EKS account. Below best describes the application specific connectors
![appci_connectors](../Policy%20and%20Governance/images/policy_gov_1.png)

## Blocked

Use of any connector ID that matches a denied list, as below. These connector’s are not permitted for usage in the projects(application CI’s) as these are designed solely for setting up the Harness Delegates. Please refer the below disallowed connectors:
!!! note "Connector Identifiers List"
    === ":fontawesome-regular-bell:{ .bell } connector identifiers"
        ```
        dryharnesscdnewdevqa,
        dryharnesscdnewdevqadr,
        dryharnesscinewdefault,
        dryharnesscinewdefaultdr,
        dryharnesscdnewnonprod,
        dryharnesscdnewnonproddr,
        dryharnesscdnewprod,
        dryharnesscdnewproddr,
        dryharnesscdnewstage,
        dryharnesscdnewstagedr,
        dryharnessfargatewindowcdng,
        dryharnessarm64cing,
        dryharnessekscdnonproduseast1prd,
        dryharnessekscdnonproduseast2prd,
        dryharnesseksciuseast1prd,
        dryharnessekscdnonproduseast2prdCostaccess,
        dryharnessekscdproduseast2prd,
        dryharnessfargatewindowuseast1prd

        ```
Below is the image which best describes the usage of connectors under Infrastructure Definitions
__Environments → Infrastructure Definitions → Infrastructure → Cluster Details → Connector__
![infra definition](../Policy%20and%20Governance/images/policy_gov_2.png)

If any pipeline uses the above mentioned denied list's connector then the Policy is evaluated and displays the error message as below
![error msg](../Policy%20and%20Governance/images/policy_gov_3.png)

__Note:__ The policy evaluates both CD & Custom stage types

## CI stage Check

This policy evaluates the usage of connectors under infrastructure section of the pipeline. Below picture describes it
As per the stage type `CI` only CI based connectors are allowed. Please check the below images for better understanding
![ci connector](../Policy%20and%20Governance/images/policy_gov_4.png)
__CI Stage with CI connector__
![cd connector](../Policy%20and%20Governance/images/policy_gov_5.png)
__CI Stage with CD connector__

In the above image, it violates the usage as CD connector is being used under CI stage which is not permitted. Hence, Policy flags it and denies the execution

## Integration

- This policy is integrated into the Governance module in Harness.
- Enforced on every pipeline run where infrastructure is evaluated.
- Violation results in halting the pipeline execution until corrected.

## Developer guide

To avoid policy violations:

- Use only connectors which are not listed in the denial list and choose appropriate connector as per the stage type. ( CI → CI & CD → CD )

- Reach out to `harness-operatons@united.com` if you believe an exception is needed or create a [Jira Service management](https://united-dt.atlassian.net/servicedesk/customer/portal/2039/group/2148/create/2260) ticket
