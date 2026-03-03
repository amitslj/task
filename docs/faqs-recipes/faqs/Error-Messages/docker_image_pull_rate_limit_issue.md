---
title: How to resolve docker image rate limit issues in harness CI Pipeline
tags:
  - Harness
  - Docker
  - CI
---

## Purpose

How to resolve docker image rate limit issues in harness CI Pipeline.

When you try to build your image in harness CI pipeline using base dockerhub base image path directly instead of using artifactory cloud path will result in pull rate limit issues.

```shell
You have reached your pull rate limit. You may increase the limit by authenticating and upgrading: https://www.docker.com/increase-rate-limit
```

![Docker Rate Limit Error](../images/docker_rate_limit_error.png)

## Solution

!!! info "DockerHub Limits"

    You get this error when you try to pull an image from the public Docker Hub repository after you have reached your Docker pull rate limit. Docker Hub uses IP addresses to authenticate the users, and pull rates limits are based on individual IP addresses.

    For anonymous users, the rate limit is set to 100 pulls per 6 hours per IP address.
    For authenticated users with a Docker ID, the pull rate is set to 200 pulls per 6-hour period.
    If your image pull request exceeds these limits, these requests are denied until the six-hour window elapses.
    Every docker pull command execution counts against your quota regardless if the requested image is up to date or not. Hitting the request limit is a piece of cake if you deploy your application stack to a cluster.

To resolve docker image rate limit issues in harness CI Pipeline, please follow below instructions steps.

* If you are running into image pull rate limit errors when using dockerhub image path in your dockerfile as shown below. The harness delegate will try to fetch the image directly from the docker hub registry which has image pull limitations.

```shell

FROM node:16-alpine3.16

COPY . /

EXPOSE 3000

ENV NEXTJS_ASSET_PREFIX ""

ENV NODE_ENV "production"

ENTRYPOINT ["npm", "run", "start"]
```

* To fix the rate limit issues, update the base docker image path to use artifactory cloud path in the dockerfile. As the artifactory cloud registry [v-docker] is mirrored with docker hub registry to create a so-called proxy cache project that will store your last used images automatically. They can be later pulled from the proxy cache without touching the Docker Hub limit.

```shell

FROM artifactorycloud.ual.com/l-docker/dxo/ual-node-base:16-alpine

COPY . /

EXPOSE 3000

ENV NEXTJS_ASSET_PREFIX ""

ENV NODE_ENV "production"

ENTRYPOINT ["npm", "run", "start"]
```

!!! question "Assistance"

    Please go through the sample dockerfile below and if you still need assistance, please submit a github issue.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Github-Issue] - Click on the link to submit a new github issue for ECS infra template support.
    - [x] [Sample-Dockerfile]- Click on the link to view the sample dockerfile using base image from artifactory cloud virtual registry[`v-docker`].

    [Github-Issue]: https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/issues/new/choose

    [Sample-Dockerfile]: https://github.com/United-Airlines-Org/harness-helloworld-nodejs/blob/develop/Dockerfile