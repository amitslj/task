---
title: Amazon Simple Notification Service (SNS)
tags:
  - Optimization
  - Cost Optimization
---

Here are some ways to optimize costs for Amazon Simple Notification Service (SNS): 

**Part of Templates**

* **Utilize Message Filtering:** Use SNS message filtering to prevent unnecessary message deliveries to subscribers. This can help reduce the number of messages sent and lower costs

**Recommended Best Practices**

**Admin & Dev Recommendations**

   * **Right-Size Usage:** Regularly review SNS usage to understand messaging needs. Adjust the number of topics and subscriptions based on actual requirements to avoid unnecessary charges.

   * **Clean Up Unused Resources:** Regularly audit SNS configuration and remove any unused topics, subscriptions, or resources. This helps avoid incurring costs for resources that are no longer needed.

   * **Monitor and Optimize:** Monitor your SNS costs with Dynatrace to identify trends and areas for optimization. Set up alerts for unexpected spikes in usage

   * **Monitor and Analyze Costs:** Regularly use [Harness CCM](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/ce/perspectives/UjPOOkabT6OfO0zyMplQrQ/name/AWS?folderId=&folderName=All%20Perspectives&timeRange=%7B%22from%22%3A%222024-12-01%22%2C%22to%22%3A%222024-12-31%22%7D&groupBy=%7B%22identifier%22%3A%22BUSINESS_MAPPING%22%2C%22identifierName%22%3A%22Cost%20Categories%22%2C%22fieldId%22%3A%22zSeT-fKLSbuPodjSUd9Tig%22%2C%22fieldName%22%3A%22AppCI%22%7D&aggregation=%22DAY%22&chartType=%22column%22&filters=%5B%7B%22type%22%3A%22VIEW_ID_CONDITION%22%2C%22values%22%3A%5B%22Amazon%20Simple%20Notification%20Service%22%5D%2C%22operator%22%3A%22IN%22%2C%22field%22%3A%7B%22fieldId%22%3A%22awsServicecode%22%2C%22fieldName%22%3A%22Service%22%2C%22identifier%22%3A%22AWS%22%2C%22identifierName%22%3A%22AWS%22%7D%7D%5D) to track running hours and usage. Analyze untagged resources to identify and eliminate orphaned resources that contribute to unnecessary charges.
