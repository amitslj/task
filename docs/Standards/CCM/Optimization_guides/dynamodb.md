---
title: Amazon DynamoDB
tags:
  - Optimization
  - Cost Optimization
---

[DAX Cluster Sizing Guide](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.sizing-guide.html)


- [Evaluate your costs at the table level](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/CostOptimization_TableLevelCostAnalysis.html)
- [Evaluate your table capacity mode](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/CostOptimization_TableCapacityMode.html)
- [Evaluate your table's auto scaling settings](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/CostOptimization_AutoScalingSettings.html)
- [Evaluate your table class selection](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/CostOptimization_TableClass.html)
- [Identifying your unused resources](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/CostOptimization_UnusedResources.html)
- [Evaluate your table usage patterns](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/CostOptimization_TableUsagePatterns.html)
- [Evaluate your Streams usage](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/CostOptimization_StreamsUsage.html)
- [Evaluate your provisioned capacity for right-sized provisioning](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/CostOptimization_RightSizedProvisioning.html)

DynamoDB charges for reading, writing, storing data, and optional features. Pricing is predictable, and you can calculate costs using simple math. 

Here are some ways to optimize costs for Amazon DynamoDB:

   | Best Practices                 | Available in CFT | Cost Optimization Value (1-5) | Automation Difficulty (1-5) |
   |--------------------------------|------------------|-------------------------------|-----------------------------|
   | Choose the Right Capacity Mode | ✅                | 4                             | 1                           |
   | On-Demand Capacity             | ✅                | 4                             | 1                           |
   | Provisioned Capacity           | ✅                | 4                             | 1                           |
   | Enable Cost Allocation Tags    | ✅                | 1                             | 2                           |
   | Optimize Table Class           | ✅                | 3                             | 2                           |


**Part of Templates**

* **Choose the Right Capacity Mode:**

  * **On-Demand Capacity:** This mode automatically adjusts to your workload, making it ideal for unpredictable traffic. However, monitor usage to avoid unexpected costs.
  * **Provisioned Capacity:** If your traffic is predictable, set a fixed number of read and write units. Use Auto Scaling to adjust capacity based on demand, which can help optimize costs.

   - Harness Workflow Options:

      * Capacity Mode: On-Demand (Default), Provisioned

* **Optimize Table Class:** Select the appropriate table class based on your access patterns. For example, Standard tables are suitable for most workloads, while Infrequent Access tables can save costs for less frequently accessed data
  - Harness Workflow Options:

      * Table Class: Standard (Default), Infrequent

* **Enable Cost Allocation Tags:** Use tags to categorize and track costs at the table level. This helps you analyze spending and identify areas for optimization.

   - Harness Workflow Options:

      * Application CI:
      * Environment: sbx, dev, qa, stg, prd
      * App Sub Function

   - [Reference](https://united-dt.atlassian.net/wiki/spaces/C3/pages/817332304/Tagging+Standards)

**Recommended Best Practices**

**Admin & Dev Recommendations**

   * **Efficiently Store Large Items:** If you store large items, consider breaking them into smaller pieces or using Amazon S3 for large binary objects. This can reduce storage costs in DynamoDB.

   * **Lower Stream Costs:** If you use DynamoDB Streams, ensure you only enable them for tables that require it. Review your stream usage and adjust accordingly.

   * **Monitor and Analyze Usage:** Regularly review your usage patterns with Dynatrace metrics. Identify underutilized resources, such as unused tables or Global Secondary Indexes (GSIs), and remove them to cut costs

   * **Review Backup and Restore Strategies:** Use on-demand backups judiciously and consider the costs associated with point-in-time recovery. Regularly clean up old backups to avoid unnecessary charges.

  * **Monitor and Analyze Costs:** Regularly use [Harness CCM](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/ce/perspectives/UjPOOkabT6OfO0zyMplQrQ/name/AWS?folderId=&folderName=All%20Perspectives&timeRange=%7B%22from%22%3A%222024-12-01%22%2C%22to%22%3A%222024-12-31%22%7D&groupBy=%7B%22identifier%22%3A%22BUSINESS_MAPPING%22%2C%22identifierName%22%3A%22Cost%20Categories%22%2C%22fieldId%22%3A%22zSeT-fKLSbuPodjSUd9Tig%22%2C%22fieldName%22%3A%22AppCI%22%7D&aggregation=%22DAY%22&chartType=%22column%22&filters=%5B%7B%22type%22%3A%22VIEW_ID_CONDITION%22%2C%22values%22%3A%5B%22Amazon%20DynamoDB%22%5D%2C%22operator%22%3A%22IN%22%2C%22field%22%3A%7B%22fieldId%22%3A%22awsServicecode%22%2C%22fieldName%22%3A%22Service%22%2C%22identifier%22%3A%22AWS%22%2C%22identifierName%22%3A%22AWS%22%7D%7D%5D) to track running hours and usage. Analyze untagged resources to identify and eliminate orphaned resources that contribute to unnecessary charges.



