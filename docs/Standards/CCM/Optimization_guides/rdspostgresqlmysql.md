---
title: Amazon RDS PostgreSQL/MySQL
tags:
  - Optimization
  - Cost Optimization
---

Here are some ways to optimize costs for Amazon RDS PostgreSQL/MySQL:

   | Best Practices                 | Available in CFT | Cost Optimization Value (1-5) | Automation Difficulty (1-5) |
   |--------------------------------|------------------|-------------------------------|-----------------------------|
   | Optimize Storage               | ✅                | 4                             | 3                           |
   | Automate Backups and Snapshots | ✅                | 3                             | 2                           |
   | Use Reserved Instances (RIs)   | ❌                | 4                             | 1                           |
   | Right-Size Your Instances      | ✅                | 3                             | 1                           |
   | Leverage Read Replicas Wisely  | ✅                | 2                             | 3                           |
   | Use Dynatrace Monitoring       | ✅                | 1                             | 3                           |


**Part of Templates**

* **Optimize Storage:** Choose the appropriate storage type for your workload. For many applications, General Purpose SSD is sufficient, while Provisioned IOPS SSD is better for I/O-intensive workloads. Also, regularly review and delete unused storage volumes

   - Harness Workflow Options:

      * Storage Type: General Purpose SSD (Default), Provisioned IOPS SSD

* **Automate Backups and Snapshots:** Set up automated backups and snapshots to manage storage costs effectively. Be mindful of your backup retention policies to avoid unnecessary charges for old snapshots

   - Harness Workflow Options:

      * Enable Backup: Yes (Default), No
      * Retention Period: 15 days (Default)

* **Right-Size Your Instances:** Regularly monitor your RDS instances' performance metrics. If an instance is underutilized (e.g., low CPU or memory usage), consider downsizing to a smaller instance type.

* **Leverage Read Replicas Wisely:** If you’re using read replicas, ensure they are necessary. If the primary instance is underutilized, consider reducing the number of replicas or downsizing them

* **Use Dynatrace Monitoring:** Regularly analyze usage aspect of RDS to identify heavy usage on clusters.  Identify which aspect of usage is high - I/O, storage, snapshots, instances, etc.

**Recommended Best Practices**

**Admin & Dev Recommendations**

   * **Use Reserved Instances (RIs):** By committing to a one- or three-year term for your RDS instances, you can achieve significant savings compared to on-demand pricing.



   * **Clean Up Unused Resources:** Identify and terminate any unused or idle RDS instances. Instances that haven’t had any connections for a specified period (like a month) can often be safely removed.

   * **Monitor Data Transfer Costs:** Keep an eye on data transfer costs, especially if your RDS instances are communicating with other AWS services. Optimize your architecture to minimize unnecessary data transfers.

   * **Monitor and Analyze Costs:** Use [Harness CCM](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/ce/perspectives/UjPOOkabT6OfO0zyMplQrQ/name/AWS?folderId=&folderName=All%20Perspectives&timeRange=%7B%22from%22%3A%222024-12-01%22%2C%22to%22%3A%222024-12-31%22%7D&groupBy=%7B%22identifier%22%3A%22BUSINESS_MAPPING%22%2C%22identifierName%22%3A%22Cost%20Categories%22%2C%22fieldId%22%3A%22zSeT-fKLSbuPodjSUd9Tig%22%2C%22fieldName%22%3A%22AppCI%22%7D&aggregation=%22DAY%22&chartType=%22column%22&filters=%5B%7B%22type%22%3A%22VIEW_ID_CONDITION%22%2C%22values%22%3A%5B%22Amazon%20Relational%20Database%20Service%22%5D%2C%22operator%22%3A%22IN%22%2C%22field%22%3A%7B%22fieldId%22%3A%22awsServicecode%22%2C%22fieldName%22%3A%22Service%22%2C%22identifier%22%3A%22AWS%22%2C%22identifierName%22%3A%22AWS%22%7D%7D%5D) to regularly analyze your spending patterns. This helps identify unexpected cost spikes and areas where you can optimize your usage.