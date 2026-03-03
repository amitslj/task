---
title: Kong Module Release Notes
description: Version history, improvements, bug fixes, and changes for the Kong service.
---

# Kong Release Notes

This page contains the full release history for the Kong terraform modules, including release candidates (RC) and final versions.

Each release entry is appended automatically by our Release Automation workflow.

---

## ⚠️ Important: Release Candidates (RC) Are Not Officially Supported

Release candidate versions — those containing the `-rc` suffix — are **pre-release builds intended for internal validation only**.  
They:

- **are not supported** in production  
- **may contain incomplete or experimental features**  
- **may be replaced or removed entirely** before the final release  
- **should be used only for testing and documentation preview purposes**

Final releases (`vX.Y.Z` without `-rc`) are the **only versions considered stable and supported**.

---

## How Releases Are Structured

Each release includes:

- **Version tag** — Semantic versioning (`vX.Y.Z`), with `-rc` suffixes for prereleases  
- **Release date** — Generated from the time the release is created  
- **Feature highlights** — New features, enhancements, and breaking changes  
- **Bug fixes** — Corrections and improvements  
- **Internal changes** — Refactors or non-user-impacting improvements  

---

# Release History

*(New releases are appended below this line in reverse chronological order)*

---
<!-- RELEASE-NOTES-START -->

<!-- RELEASE-v1.4.0-rc-START -->

## [v1.4.0-rc] - 2026-02-27
### ⚙️ Miscellaneous Tasks

- *(workflow)* Improved changelog rendering logic (#246)
- *(workflow)* Improved logic used for RC version bump
### 🚀 Features

- *(ecs)* Added blue/green dataplane upgrade support for ecs and eks gateway (#205)
- *(eks)* Added blue/green dataplane upgrade support for ecs and eks gateway
- *(eks)* Added blue/green eks deployment support for cluster version (#204)
- *(gateway-service)* Added support for oidc upstream claims (#208)
- *(eks)* Added support for toggling off gateway-green cname record (#213)
- *(eks)* Increased resource allocation to gateway backup service (#214)
- *(eks)* Added kic control plane and dataplane support (#220)
- *(mesh)* Update ECS mesh zone lookup defaults (#217)
- *(ecs)* Updated tracing sample rate from 1.0 to 0.1 (#222)
- *(eks)* Updated tracing sample rate from 1.0 to 0.1 (#221)
- *(gateway-services)* Added request transformer plugin via strip_appci feature (#224)
- *(gateway-services)* Added regex route support for request transformer (#225)
- *(ecs)* Adding debug shell for replica region for mesh (#234)
- *(gatway-services)* Added support for stripping appci via postfunction (#238)
### 🐛 Bug Fixes

- *(eks)* Corrected backup deployment labels to ensure uniqueness (#211)
- *(ecs)* Prevent duplicate CIDR keys in security group rules by using distinct()
- *(ecs)* Fix indentation in app_tier_user_subnet_cidrs_replica
- *(kic)* Fix role binding and route53 record issues (#231)
- *(ecs)* Resolve duplicate CIDR key error (#241)
<!-- RELEASE-v1.4.0-rc-END -->

<!-- RELEASE-v1.3.1-START -->

## [1.3.1] - 2026-02-26

### 🐛 Bug Fixes
- *(gateway)* Data call for all records is limited to 100 records total (#243)
<!-- RELEASE-v1.3.1-END -->

<!-- RELEASE-v1.3.0-START -->

## [1.3.0] - 2026-02-26

### 🚀 Features
- *(KIC)* KIC control plane and DataPlane. (#216)
### 🐛 Bug Fixes
- *(gateway)* Added nginx vars via template to address Uflifo perf requirements (#242)
<!-- RELEASE-v1.3.0-END -->

<!-- RELEASE-v1.2.0-START -->

## [1.2.0-rc] - 2026-01-07

### 🚀 Features
- *(ecs)* Added elb logging to resolve wiz security finding for gateway (#187)
- *(gateway-services)* Updated attributes to take x-allowed-env rather than hardcoded stg/prd (#191)
- *(ecs)* Added access logging to mesh elb to resolve wiz finding (#194)
- *(ecs)* Added az selection via module logic rather than auto.tfvars (#200)
- *(eks)* Added az selection via module logic rather than auto.tfvars
- *(ecs)* Added iam role permissions allowing konnect aws vault usage (#202)
### 🐛 Bug Fixes
- *(ecs)* Allow cluster_name to fallback to gateway/mesh name (#188)
- *(ecs)* Fixed wiz finding relating to cloudtrail cross-account access to s3 (#189)
- *(eks)* Added prd dt url logic for EKS Gateway (#192)
- *(ecs)* Added ekstier subnets to both elb and ecs security groups (#193)
<!-- RELEASE-v1.2.0-END -->

<!-- RELEASE-v1.1.2-START -->

## [1.1.2-rc] - 2025-12-12

### 🚀 Features
- *(ecs)* Migrate OTEL from sidecar to centralized service for mesh components (#154)
- *(ecs)* Added support for multiple ecs gateways in single account (#171)
- *(ci)* Added sync of release notes to platformhub kong releases page (#172)
- *(ecs)* Added support for custom autoscaler policy overrides (#183)
### 🐛 Bug Fixes
- *(logging)* Fix ingestion of dataplane, otel, log router logs to dynatrace (#148)
- *(ci)* Fix rc release not always version bumped (#161)
- *(ecs)* Add default auto scaling configurations for stg and prd (#164)
- *(ci)* Ensure rc changelog documentation is complete
- *(ci)* Ensure all changes since last stable tag are included in changelog
- *(mesh)* Mesh transparent proxy route53 bugfix (#167)
- *(mesh)* Upgrade dp and cp default version to 2.12.3
- *(eks)* Fix cyclic dependency issue (#170)
- *(ecs)* Added suppression for election related errors from s3-backup container (#169)
- *(gateway-service)* Added support for hour-day-month in rate limiting plugin (#173)
- *(gateway-service)* Added support for hour-day-month in rate limiting plugin (#174)
- *(eks)* Increased gateway replicas in stg and prd (#175)
- *(ci)* Added multiple cosmetic improvements to release notes rendering (#177)
- *(ecs)* Ensured that default autoscaler policy is already passed in stg/prd (#179)
- *(mesh)* Fix transparent_proxy_zone_name to always return a value (#180)
- *(ci)* Ensure latest stable updates latest tag
- *(ci)* Ensure that all changes since last stable release are included in rc documentation (#165)
### ⚙️ Miscellaneous Tasks
- *(eks)* Bump dynatrace operate to version 1.6.3 (#176)
<!-- RELEASE-v1.1.2-END -->





<!-- New release notes automatically go above older ones -->
<!-- RELEASE-NOTES-END -->


