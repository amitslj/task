---
title: Migrate to new Harness CI Delegate
tags:
  - Harness
  - CI
  - Delegate
---

# Introduction

In the current state, the United Enterprise in Harness tool uses a single delegate for Continuous Integration (CI). The existing CI uses the kubernetes connector name as `dry-harness-ci-default` and the delegate selector being `dry-harness-ci-default` as well.

![harness ci delegate connector](../images/harness_ci_connector.png)

This harness CI delegate is running on old EKS cluster version and is not optimized for the scalability and performance required to support thousands of CI pipelines enperprise wide. As a result, a new delegate for CI is implemented on the new infrastructure running latest EKS versions with disaster recovery that will enhance the scalability, reliability and security. The below section describes how to migrate the pipelines in harness to use the new CI delegate. The existing CI delegate and EKS cluster will be decommissioned.

# How to use the new CI delegate

To use the new CI delegate in the pipelines, choose the connector to be `dry-harness-ci-new-default` or `dry-harness-ci-new-default-dr` for the kubernetes cluster and namespace as `harness-delegate` under infrstructure section of the build stage as shown below

![new delegate connector](../images/harness_ci_connector_new.png)

!!! Tip "Delegate Selector"
    For the delegate selector use `dry-harness-ci-ng`. Harness manager will pick the best available and performing delegate from either the primary or the DR region.

