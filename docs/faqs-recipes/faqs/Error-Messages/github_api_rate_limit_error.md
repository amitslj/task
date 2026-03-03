---
title: How to resolve github api rate limit exceeded error
tags:
  - Harness
  - Github
---

## Purpose

How to resolve github api rate limit exceeded error in harness.

When you try to execute harness pipelines, you might run into github api rate limit exceeded error as GitHub limits the number of REST API requests that you can make within a specific amount of time.

```shell
API rate limit exceeded for user ID 102833628. If you reach out to GitHub Support for help, please include the request ID 2478:30DA:7D3E8C9:10112996:653D6A9.
```

![Github Rate Limit Error](../images/github_rate_limit_error.png)

## Solution

!!! info "Github Limits"

    GitHub limits the number of REST API requests that you can make within a specific amount of time. This limit helps prevent abuse and denial-of-service attacks, and ensures that the API remains available for all users.

    You can use a personal access token to make API requests. Additionally, you can authorize a GitHub App or OAuth app, which can then make API requests on your behalf.
    
    All of these requests count towards your personal rate limit of 5,000 requests per hour. Requests made on your behalf by a GitHub App that is owned by a GitHub Enterprise Cloud organization have a higher rate limit of 15,000 requests per hour. Similarly, requests made on your behalf by a OAuth app that is owned or approved by a GitHub Enterprise Cloud organization have a higher rate limit of 15,000 requests per hour if you are a member of the GitHub Enterprise Cloud organization.

    If you exceed your primary rate limit, you will receive a 403 or 429 response, and the x-ratelimit-remaining header will be 0. You should not retry your request until after the time specified by the x-ratelimit-reset header.

    Click on the link [here](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api) to know more information about github api rate limits.

To resolve github api rate limit exceeded error in harness pipelines, please follow below instructions steps.

* Please click on the link [here](../How-Tos/create_github_harness_connector_wehbook.md#harness-webhook) to create harness webhook to sync the harness entities with github repo.

!!! question "Assistance"

    Please create a github issue, if you need further assistance.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Github-Issue] - Click on the link to submit a new github issue for github rate limit issue.

    [Github-Issue]: https://github.com/United-Airlines-Org/community-hub/issues/new/choose
