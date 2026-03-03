---
title: Amazon Simple Queue Service (SQS)
tags:
  - Optimization
  - Cost Optimization
---

There are several effective strategies for reducing costs with SQS. The most important ones include utilizing the free tier efficiently, implementing long polling, batching messages, and selecting the appropriate queue type. 

Here are some ways to optimize costs for Amazon Simple Queue Service (SQS):

   | Best Practices                | Available in CFT | Cost Optimization Value (1-5) | Automation Difficulty (1-5) |
   |-------------------------------|------------------|-------------------------------|-----------------------------|
   | Choose the Right Queue Type   | ✅                | 3                             | 2                           |
   | Optimize Message Retention    | ✅                | 4                             | 2                           |
   | Use Dead-Letter Queues (DLQs) | ✅                | 3                             | 2                           |
   | Optimize Polling Frequency    | ✅                | 4                             | 2                           |
   | Implement Visibility Timeout  | ✅                | 2                             | 2                           |
   | Batch Operations              | ❌                | 2                             | 2                           |



**Part of Templates**

* **Choose the Right Queue Type:** Use Standard queues for most use cases, as they offer higher throughput and are generally cheaper than FIFO queues, which are more expensive due to their ordering guarantees.
   - Harness Workflow Options:

      * Queue type: Standard (Default), FIFO

* **Optimize Message Retention:** Adjust the message retention period to the minimum necessary for your application to reduce storage costs.

   - Harness Workflow Options:
      * Retention period: 3 days (Default)

* **Use Dead-Letter Queues (DLQs):** Use dead-letter queues to handle messages that fail processing after a certain number of attempts. This helps manage and troubleshoot problematic messages without incurring additional costs from repeated processing attempts.
   - Harness Workflow Options:

      * Enable DLQ: Yes (Default), No
      * Maximum Receives: 4 (Default)

* **Optimize Polling Frequency:** Enable long polling to reduce the number of empty responses and unnecessary API calls. This can help lower costs associated with frequent polling.
   - Harness Workflow Options:

      * Enable long polling: Yes (Default), No
      * Receive Message Wait Time: 10 sec (Default)

* **Implement Visibility Timeout:** Set an appropriate visibility timeout for your messages. If your consumers take too long to process messages, they may be retried unnecessarily, leading to increased costs. Fine-tune this setting based on your processing times.
   - Harness Workflow Options:

      * Enable Visibility timeout: Yes (Default), No
      * Visibility timeout: 6 hours (Default)

**Recommended Best Practices**

**Admin & Dev Recommendations**

   * **Batch Operations:** Use batch operations to send and receive messages, which can reduce the number of requests and lower costs.

   * **Review and Clean Up Unused Queues:** Periodically review SQS queues and delete any that are no longer in use. This helps avoid unnecessary costs associated with maintaining inactive resources.
   * **Monitor and Analyze Usage:** Regularly monitor your SQS usage with Dynatrace. Set up alarms for unexpected spikes in message volume or costs, allowing you to take action before costs escalate.
   * **Monitor and Analyze Costs:** Regularly use [Harness CCM](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/ce/perspectives/UjPOOkabT6OfO0zyMplQrQ/name/AWS?folderId=&folderName=All%20Perspectives&timeRange=%7B%22from%22%3A%222024-12-01%22%2C%22to%22%3A%222024-12-31%22%7D&groupBy=%7B%22identifier%22%3A%22BUSINESS_MAPPING%22%2C%22identifierName%22%3A%22Cost%20Categories%22%2C%22fieldId%22%3A%22zSeT-fKLSbuPodjSUd9Tig%22%2C%22fieldName%22%3A%22AppCI%22%7D&aggregation=%22DAY%22&chartType=%22column%22&filters=%5B%7B%22type%22%3A%22VIEW_ID_CONDITION%22%2C%22values%22%3A%5B%22Amazon%20Simple%20Queue%20Service%22%5D%2C%22operator%22%3A%22IN%22%2C%22field%22%3A%7B%22fieldId%22%3A%22awsServicecode%22%2C%22fieldName%22%3A%22Service%22%2C%22identifier%22%3A%22AWS%22%2C%22identifierName%22%3A%22AWS%22%7D%7D%5D) to track running hours and usage. Analyze untagged resources to identify and eliminate orphaned resources that contribute to unnecessary charges.
