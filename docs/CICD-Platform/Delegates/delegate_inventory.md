---
title: Harness Delegates Inventory
tags:
  - Harness
  - Delegates
---

In the current state all the harness delegates that are used in the build and deploy pipelines are hosted in the EKS clusters in the AWS PCR account. This includes delegates for non-production and stage environments too. As the delegates are hosted in the AWS PCR account, rapid development and enhancement changes to the non-production delegates becomes cumbersome as these development changes are subject to Change Management policies since the underlying AWS account is PCR.

!!! Info "Deployment Delegates"

    Only the Harness delegates for CD have production, non-production and stage environments. Delegates for CI have production environment only.

It becomes imperative that the non-production and stage delegates are separated to their own AWS accounts. This page is dedicated to providing the new delegate inventory which resides in their own AWS accounts for non-production and stage and are available in Harness. The existing production grade delegates continue to function as usual and has no impact.

With this initiative, it is now possible to rapidly develop and enhance non-production delegates without needing any change management policies around the development changes.

## TechArea List

| `AirportOps` | `Baggage-Cargo` | `Crew`| `CustomerMobile-Inflight` | `CustomerTechnology` |
 `DataAnalytics` | `Ecommerce-Merchandising` | `EnterpriseITServices` | `HR-Corp` | `Loyalty` |
 `N4C` | `Network-RevenueMgmt` | `OperationsTechnology` | `PlatformEngineering` | `TechOps` |

## Production Delegate List

Below list describes the delegate selectors available in Harness

| Production |
| :------: |
| `{TechArea}-prod-cd-ng`, `{TechArea}-prod-useast1-cd-ng`, `{TechArea}-prod-useast2-cd-ng` |

## Non-production Delegate List

Below list describes the delegate selectors available in Harness

| Non-Production |
| :--------: |
| `{TechArea}-devqa-cd-ng`, `{TechArea}-devqa-useast1-cd-ng`, `{TechArea}-devqa-useast2-cd-ng`|

## Stage Delegate list

Below list describes the delegate selectors available in Harness

| Stage |
| :-------: |
| `{TechArea}-stg-cd-ng`, `{TechArea}-stg-useast1-cd-ng`, `{TechArea}-stg-useast2-cd-ng` |

!!! Tip "Picking the delegate selector"
    To pick the delegate selector, replace the {TechArea} with the appropriate value found above in the TechArea list.

## Code Repository

See below table for GitHub code repositories that hosts the configuration information for delegates in various environments

| Environment | GitHub Repo |
| :--------: | :--------: |
| Production | [Delegate Repo](https://github.com/United-Airlines-Org/Harness.Contributors.DRY-DelegateSetup) |
| Non-production | [Delegate Repo](https://github.com/United-Airlines-Org/Harness.Contributors.DRY-DevQaDelegateSetup) |
| Stage | [Delegate Repo](https://github.com/United-Airlines-Org/Harness.Contributors.DRY-StageDelegateSetup) |
