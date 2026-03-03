---
title: Amazon Kinesis
tags:
  - Optimization
  - Cost Optimization
---

Here are some ways to optimize costs for Amazon Kinesis: 

  | Best Practices             | Available in CFT | Cost Optimization Value (1-5) | Automation Difficulty (1-5) |
  |----------------------------|------------------|-------------------------------|-----------------------------|
  | Optimize Shard Usage       | ✅                | 3                             | 2                           |
  | Optimize Data Retention    | ✅                | 3                             | 2                           |
  | Leverage Reserved Capacity | ✅                | 4                             | 2                           |


**Part of Templates**

* **Choose the Right Kinesis Service:** AWS offers multiple services like Kinesis Data Streams, Kinesis Data Firehose, and Kinesis Data Analytics. Select the one that best fits your use case to avoid unnecessary expenses
  - Harness Workflow Options:
    * Kinesis Service: Streams (Default), Firehose, Analytics

* **Optimize Shard Usage:** Kinesis streams are divided into shards, each with associated costs. Monitor your data ingestion rates and adjust the number of shards using the UpdateShardCount API to ensure you're not over-provisioning.
  * [Reference](https://reintech.io/blog/cost-optimization-strategies-aws-kinesis#google_vignette)

* **Optimize Data Retention:** Kinesis charges based on the amount of data ingested and the retention period. If your application doesn’t require long-term access to historical data, consider reducing the retention period.

* **Leverage Reserved Capacity:** For predictable workloads, consider purchasing reserved capacity for your Kinesis streams. This can lead to significant savings compared to on-demand pricing

**Recommended Best Practices**

**Admin & Dev Recommendations**

   * **Efficient Consumer Applications:** Design your consumer applications to process data efficiently. Use enhanced fan-out to allow multiple consumers to share the same stream without competing for throughput, which can help reduce costs.
      * [Reference](https://docs.aws.amazon.com/whitepapers/latest/cost-modeling-data-lakes/cost-optimization-in-analytics-services.html)
  
  * **Pre-process Data:** Reduce the amount of data ingested by pre-processing it before sending it to Kinesis. This can help lower both storage and processing costs
  
  * **Monitor with Dynatrace:** Set up Dynatrace to track metrics and identify inefficiencies. Alerts can help you manage scaling decisions proactively, ensuring you only pay for what you need

  * **Analyze Costs with Harness:** Regularly review your spending patterns using [Harness CCM](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/ce/perspectives/UjPOOkabT6OfO0zyMplQrQ/name/AWS?folderId=&folderName=All%20Perspectives&timeRange=%7B%22from%22%3A%222024-12-01%22%2C%22to%22%3A%222024-12-31%22%7D&groupBy=%7B%22identifier%22%3A%22BUSINESS_MAPPING%22%2C%22identifierName%22%3A%22Cost%20Categories%22%2C%22fieldId%22%3A%22zSeT-fKLSbuPodjSUd9Tig%22%2C%22fieldName%22%3A%22AppCI%22%7D&aggregation=%22DAY%22&chartType=%22column%22&filters=%5B%7B%22type%22%3A%22VIEW_ID_CONDITION%22%2C%22values%22%3A%5B%22Amazon%20Kinesis%22%2C%22Amazon%20Kinesis%20Analytics%22%2C%22Amazon%20Kinesis%20Firehose%22%5D%2C%22operator%22%3A%22IN%22%2C%22field%22%3A%7B%22fieldId%22%3A%22awsServicecode%22%2C%22fieldName%22%3A%22Service%22%2C%22identifier%22%3A%22AWS%22%2C%22identifierName%22%3A%22AWS%22%7D%7D%5D). This tool helps identify unexpected increases in usage, allowing you to adjust your strategy accordingly