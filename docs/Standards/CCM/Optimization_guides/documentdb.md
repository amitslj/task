---
title: Amazon DocumentDB
tags:
  - Optimization
  - Cost Optimization
---

By implementing these strategies, you can effectively manage and reduce your Amazon DocumentDB costs while maintaining performance and reliability:

Here are some ways to optimize costs for Amazon DynamoDB:

   | Best Practices                   | Available in CFT | Cost Optimization Value (1-5) | Automation Difficulty (1-5) |
   |----------------------------------|------------------|-------------------------------|-----------------------------|
   | Choose the Right Instance Type   | ✅                | 4                             | 2                           |
   | Utilize Single-Instance Clusters | ✅                | 2                             | 2                           |
   | Enable Auto-Scaling for Storage  | ❌                | 4                             | 3                           |
   | Use Cost Allocation Tags         | ✅                | 1                             | 1                           |
   | Implement Document Compression   | ❌                | 3                             | 2                           |


**Part of Templates**

* **Choose the Right Instance Type:** Use small size nodes for development and testing, as they are significantly cheaper than larger instance types. This can help reduce costs while still providing adequate performance for smaller workloads
   - [Reference](https://aws.amazon.com/blogs/database/optimizing-for-cost-with-amazon-documentdb-with-mongodb-compatibility/)

* **Utilize Single-Instance Clusters:** For non-production environments where high availability isn't critical, consider using a single-instance cluster. This setup is still durable due to Amazon DocumentDB's architecture, which replicates data across multiple Availability Zones.

* **Use Cost Allocation Tags:** Tag your resources to track costs more effectively. This allows you to see where your spending is going and identify areas for potential savings.

   - Harness Workflow Options:

      * Application CI:
      * Environment: sbx, dev, qa, stg, prd
      * App Sub Function

   - [Reference](https://united-dt.atlassian.net/wiki/spaces/C3/pages/817332304/Tagging+Standards)

**Recommended Best Practices**

**Admin & Dev Recommendations**

* **Enable Auto-Scaling for Storage:** Amazon DocumentDB automatically scales storage as needed, so you only pay for what you use. This feature helps avoid over-provisioning and reduces costs associated with unused storage.

* **Implement Document Compression:** Use the document compression feature to reduce storage usage and I/O costs. Compressed documents can be significantly smaller, leading to lower storage expenses

   - [Reference](https://aws.amazon.com/blogs/database/unlock-cost-savings-using-compression-with-amazon-documentdb/)

* **Stop Clusters When Not in Use:** For development and testing, stop your DocumentDB clusters when they are not needed. You won't incur charges for compute resources while the cluster is stopped.

* **Monitor and Optimize Usage:** Regularly check your usage metrics through Dynatrace. Monitoring CPU utilization and connection counts can help identify underutilized resources that can be downsized or terminated.

   - [Reference](https://cloudchipr.com/blog/documentdb-cost-optimization)

* **Set Up Billing Alerts:** Create billing alerts to notify you when your costs exceed certain thresholds. This proactive approach can help you manage unexpected expenses

* **Monitor and Analyze Costs:** Regularly use [Harness CCM](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/ce/perspectives/UjPOOkabT6OfO0zyMplQrQ/name/AWS?folderId=&folderName=All%20Perspectives&timeRange=%7B%22from%22%3A%222024-12-01%22%2C%22to%22%3A%222024-12-31%22%7D&groupBy=%7B%22identifier%22%3A%22BUSINESS_MAPPING%22%2C%22identifierName%22%3A%22Cost%20Categories%22%2C%22fieldId%22%3A%22zSeT-fKLSbuPodjSUd9Tig%22%2C%22fieldName%22%3A%22AppCI%22%7D&aggregation=%22DAY%22&chartType=%22column%22&filters=%5B%7B%22type%22%3A%22VIEW_ID_CONDITION%22%2C%22values%22%3A%5B%22Amazon%20DocumentDB%20%28with%20MongoDB%20compatibility%29%22%5D%2C%22operator%22%3A%22IN%22%2C%22field%22%3A%7B%22fieldId%22%3A%22awsServicecode%22%2C%22fieldName%22%3A%22Service%22%2C%22identifier%22%3A%22AWS%22%2C%22identifierName%22%3A%22AWS%22%7D%7D%5D) to track running hours and usage. Analyze untagged resources to identify and eliminate orphaned resources that contribute to unnecessary charges.