---
title: Amazon Secrets Manager
tags:
  - Optimization
  - Cost Optimization
---

Here are some ways to optimize costs for Amazon Secrets Manager:

   | Best Practices                 | Available in CFT | Cost Optimization Value (1-5) | Automation Difficulty (1-5) |
   |--------------------------------|------------------|-------------------------------|-----------------------------|
   | Utilize Cost Allocation Tags   | ✅                | 1                             | 2                           |
   | Use Automated Rotation Wisely  | ✅                | 1                             | 2                           |
   | Optimize the Number of Secrets | ✅                | 2                             | 2                           |


**Part of Templates**

* **Tagging Resources:** Tag your secrets to track costs more effectively. This allows you to analyze spending patterns and identify areas for potential savings.

   - Harness Workflow Options:

      * Application CI:
      * Environment: sbx, dev, qa, stg, prd
      * App Sub Function

   - [Reference](https://united-dt.atlassian.net/wiki/spaces/C3/pages/817332304/Tagging+Standards)

* **Use Automated Rotation Wisely:** While automated secret rotation is a great feature, ensure it’s only enabled for secrets that require it. This can help manage the number of API calls and associated costs.

   - Harness Workflow Options:

      * Rotate secret: Yes (Default), No
      * Rotate after: 30 days (Default)

* **Optimize the Number of Secrets:** Regularly review and delete any secrets that are no longer needed. Each secret incurs a monthly charge, so minimizing the number of stored secrets can lead to significant savings.
      - [Reference](https://myrestraining.com/blog/aws/uncovering-the-cost-of-aws-secrets-manager-pricing/)


**Recommended Best Practices**

**Admin & Dev Recommendations**


   * **Reduce API Calls:** Monitor and optimize the number of API calls made to Secrets Manager. Each call adds to your costs, so batching requests or caching secrets locally when appropriate can help reduce the frequency of calls
      - [Reference](https://aws.amazon.com/secrets-manager/pricing/)

   * **Choose the Right Storage Options:** If you have large secrets, consider whether all data needs to be stored in Secrets Manager. For example, storing large binary objects in S3 and only keeping necessary metadata in Secrets Manager can save costs

   * **Monitor Costs with Harness CCM:** Set up billing alarms in [Harness CCM](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/ce/perspectives/UjPOOkabT6OfO0zyMplQrQ/name/AWS?folderId=&folderName=All%20Perspectives&timeRange=%7B%22from%22%3A%222024-12-01%22%2C%22to%22%3A%222024-12-31%22%7D&groupBy=%7B%22identifier%22%3A%22BUSINESS_MAPPING%22%2C%22identifierName%22%3A%22Cost%20Categories%22%2C%22fieldId%22%3A%22zSeT-fKLSbuPodjSUd9Tig%22%2C%22fieldName%22%3A%22AppCI%22%7D&aggregation=%22DAY%22&chartType=%22column%22&filters=%5B%7B%22type%22%3A%22VIEW_ID_CONDITION%22%2C%22values%22%3A%5B%22AWS%20Secrets%20Manager%22%5D%2C%22operator%22%3A%22IN%22%2C%22field%22%3A%7B%22fieldId%22%3A%22awsServicecode%22%2C%22fieldName%22%3A%22Service%22%2C%22identifier%22%3A%22AWS%22%2C%22identifierName%22%3A%22AWS%22%7D%7D%5D) to track your spending on Secrets Manager. This proactive approach can help you identify unexpected increases in costs and adjust your usage accordingly.
