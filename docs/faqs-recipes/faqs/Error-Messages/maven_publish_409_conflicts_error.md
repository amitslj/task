---
title: Maven Publish fails with 409 conflict errors
tags:
  - Maven
---

## Purpose

Maven deploy or publish is failing due to 409 conflicts error.

```bash
[ERROR] Failed to execute goal org.apache.maven.plugins:maven-deploy-plugin:2.8.2:deploy-file (default-cli) on project utility.xclr.common: Failed to deploy artifacts: Could not transfer artifact com.ual.xclr:utility.xclr.common:pom:0.718.D.6A from/to ualmaven (https://artifactorycloud.ual.com/artifactory/v-maven): transfer failed for https://artifactorycloud.ual.com/artifactory/v-maven/com/ual/xclr/utility.xclr.common/0.718.D.6A/utility.xclr.common-0.718.D.6A.pom, status: 409 Conflict -> [Help 1]
```

## Solution

* Make sure the maven artifact build verison matches the maven artifact publish version to avoid 409 conflicts.
* The issue is usually due to the version deviation.

### Build Artifact Log

![build](../images/maven_build_artifact.png)

### Publish Artifact Log

![publish](../images/maven_publish_artifact.png)
