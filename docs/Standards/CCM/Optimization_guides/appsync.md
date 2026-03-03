---
title: Amazon Private AppSync
tags:
  - Optimization
  - Cost Optimization
---

Here are some ways to optimize costs for Amazon Private AppSync:

   | Best Practices | Available in CFT | Cost Optimization Value (1-5) | Automation Difficulty (1-5) |
   |----------------|------------------|-------------------------------|-----------------------------|
   | Enable Caching | ❌                | 4                             | 2                           |


**Part of Templates**

* **Enable Caching:** Configure caching on AppSync resolvers and fields that are accessed frequently but rarely change. This reduces the number of backend service calls, which can significantly lower costs.

   - Harness Workflow Options:

      * Enable Caching: Yes (Default), No
      * Caching Behavior: Full-Request (Default), Per Resolver

   - [Reference](https://elasticscale.com/reduce-aws-appsync-costs/)

**Recommended Best Practices**

**Admin & Dev Recommendations**

   * **Optimize API Calls:** Minimize the number of API calls by batching requests and using efficient query patterns. This helps reduce the cost associated with excessive API requests.

   * **Right-Size Resources:** Monitor your resource usage via Dynatrace and ensure that your AppSync instances and backend services are appropriately sized. Avoid oversizing, as it leads to unnecessary costs

   * **Delete Unused Resources:** Regularly review your AppSync configurations and delete any unused schemas, types, and resolvers. Also, remove associated Lambda functions, DynamoDB tables, etc., that are not in use

   * **Monitor and Analyze Costs:** Use [Harness CCM](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/ce/perspectives/UjPOOkabT6OfO0zyMplQrQ/name/AWS?folderId=&folderName=All%20Perspectives&timeRange=%7B%22from%22%3A%222024-12-01%22%2C%22to%22%3A%222024-12-31%22%7D&groupBy=%7B%22identifier%22%3A%22BUSINESS_MAPPING%22%2C%22identifierName%22%3A%22Cost%20Categories%22%2C%22fieldId%22%3A%22zSeT-fKLSbuPodjSUd9Tig%22%2C%22fieldName%22%3A%22AppCI%22%7D&aggregation=%22DAY%22&chartType=%22column%22&filters=%5B%7B%22type%22%3A%22VIEW_ID_CONDITION%22%2C%22values%22%3A%5B%22AWS%20AppSync%22%5D%2C%22operator%22%3A%22IN%22%2C%22field%22%3A%7B%22fieldId%22%3A%22awsServicecode%22%2C%22fieldName%22%3A%22Service%22%2C%22identifier%22%3A%22AWS%22%2C%22identifierName%22%3A%22AWS%22%7D%7D%5D) to regularly analyze your spending patterns. This helps identify unexpected cost spikes and areas where you can optimize your usage.
