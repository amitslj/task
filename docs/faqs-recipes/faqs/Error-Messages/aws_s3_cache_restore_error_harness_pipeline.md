---
title: How to resolve AWS S3 Cache Restore Error In Harness CI Pipeline
tags:
  - Harness
  - AWS
  - CI
---

## Purpose

How to resolve AWS S3 Cache Restore Error In Harness CI Pipeline.

When your dotnet, java or nodejs application harness CI pipeline is trying to restore cache from AWS S3 bucket it might cause a 404 error due to conflicts with the service name.

```shell
2024/02/06 16:10:42 "[IMPORTANT] restore cache, restore failed, download from <Loyalty/arv/enroll/Loyalty/arv/enrollment/root/.nuget/packages> to <Loyalty/arv/enrollment/root/.nuget/packages>, extract files from downloaded archive, pipe reader failed, tar reader <get file from storage backend, pipe writer failed, get the object, NoSuchKey: The specified key does not exist.\n\tstatus code: 404, request id: Z3WCRTS60QMC78HG, host id: 4NMqJD/lF/6p7Qv01hGqHrRDY4/OpWl8R+QRhJYe+rmr670/VzmUrS0f7thMy4fg/ToYOggAH8Y=>, archive not readable\n"

```

![AWS S3 Cache Restore Error](../images/aws_s3_cache_restore_error.png)

## Solution

To resolve resolve AWS S3 Cache Restore Error In Harness CI Pipeline, please follow below instructions steps.

* If the service name string is a subset of another service name which is already available in the S3 bucket as a key, the s3 restore cache pull is having conflicts with the naming convention while trying to use the key to pull the cache from the s3 bucket. This is a unique scenario as mostly all services share a unique name (not a string match).

* As per the below screenshot `manual_upgrade_processor` service name is a subset of `manual_upgrade_processor_report`, which is causing a conflict on which s3 bucket key needs to be used to fetch the application cache.

![AWS S3 Cache Restore Name Issue](../images/aws_s3_cache_restore_name_issue.png)

* To fix AWS S3 restore cache issue, the service name naming convention needs to be updated to a unique value instead of a subset of another service.
To update the veracode profile service name, please click on this doc [here](../How-Tos/request_update_veracode_profile.md) to submit a request with veracode team.

* Also if you want to delete the conflicting s3 bucket key, please submit a [ticket](https://united.service-now.com/hrportal?id=sc_cat_item&sys_id=64c3eacc1bb37c1c996eeb1cad4bcba3) with AODevSecOps Team with below details and send an email with the req# to `AODevOps-Technology@united.com`

```shell
AWS Account: 022904534727 
S3 Bucket name: harness-ual-artifact
 
cache key paths:
 
s3://harness-ual-artifact/<Org>/<Appci>/<serviceName>/
```
