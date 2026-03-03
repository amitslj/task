---
title: ElastiCache
tags:
  - Optimization
  - Cost Optimization
---

ElastiCache for Redis clusters represent a distributed implementation of Redis, enabling data partitioning across multiple redis nodes. Cost optimization is an ongoing journey of fine-tuning and enhancing a workload throughout its lifecycle. The strategies outlined in this document are designed to assist you in developing and managing cost-conscious Elasticache using workloads. 

Check current costs of Elasticache for all ApplicationCIs in  [CCM Perspectives](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/ce/perspectives/OygQAB3bSkKq1Y2BNaZwjQ/name/OygQAB3bSkKq1Y2BNaZwjQ?timeRange=%7B%22to%22%3A%222024-04-30%22%2C%22from%22%3A%222024-04-01%22%7D&groupBy=%7B%22fieldId%22%3A%22zSeT-fKLSbuPodjSUd9Tig%22%2C%22fieldName%22%3A%22AppCI%22%2C%22identifier%22%3A%22BUSINESS_MAPPING%22%2C%22identifierName%22%3A%22Cost%20Categories%22%7D&aggregation=%22DAY%22&chartType=%22area%22). Make sure to add filter for specific ApplicationCI.

[Amazon ElastiCache Well-Architected Lens Cost Optimization Pillar](https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/CostOptimizationPillar.html)

[Optimize the cost of your Amazon ElastiCache for Redis workloads](https://aws.amazon.com/blogs/database/optimize-the-cost-of-your-amazon-elasticache-for-redis-workloads/)

1. **Baseline Performance Metrics**:

    a. Conduct load testing to gather baseline performance metrics using the specified infrastructure. [Datadog link - Monitor Application Performance](https://ual.datadoghq.com/account/login?next=%2Fservices%3Fquery%3Denv%253Acls-prd%2520%26env%3D%252A%26fromUser%3Dtrue%26hostGroup%3D%252A%26start%3D1714418167244%26end%3D1714421767244) 

    b. Check number of nodes, node utilizations, CPU, Memory, Network incoming and outgoing bytes by node, GET and SET commands by cluster and nodes, Cache Hit rate(%) by cluster, etc.

     [Datadog Link - Elasticache cluster metrics](https://ual.datadoghq.com/account/login?next=%2Fdashboard%2Fzzt-vb7-s4h%2Funited-aws-elasticache-redis%3FfromUser%3Dfalse%26refresh_mode%3Dsliding%26view%3Dspans%26from_ts%3D1715366772631%26to_ts%3D1715370372631%26live%3Dtrue)

2. **Optimizing Read Operations with Replicas**:

    a. If all reads/writes are on primary then replicas will be sitting idle unless explicit read operations are done.

    b. Enhance performance by leveraging replicas for read operations (GET commands). 

      <span style="margin-left:20px;"></span>i. Verify if GET commands are utilizing replicas for reading. 

      <span style="margin-left:20px;"></span>ii. If not, adjust settings to ensure GET commands read from replicas, maximizing node utilization within the shard.

    c. Re-run baseline performance tests from step 1 to confirm performance stability.

3. **Adjusting Replica Count**:

    a. Reduce the number of replicas(AWS recommendation - dont need 3 read replicas for redundancy).

    <span style="margin-left:20px;"></span>i. Decrease the number of replicas configured.

    b. Validate performance by repeating the baseline performance tests from step 1.

    c. If you have more than two replicas, revisit this step as necessary to optimize performance.

    <span style="margin-left:20px;"></span>i. AWS Recommendation: Utilize one read replica for optimal performance.

4. **Instance Type Modification**:

    a. Switch to a different instance type.

    b. Assess performance by re-executing the baseline performance tests from step 1.

    c. Continue iterating through this step until optimal performance is achieved without degradation.

5. **Optimizing Shard Configuration**:

    a. Decrease the number of shards. 

    <span style="margin-left:20px;"></span>i. Adjust the shard configuration to reduce the total count.

    b. Verify performance by repeating the baseline performance tests from step 1.

    c. If needed, revisit this step iteratively until performance remains stable without degradation.

    d. Utilization Balanced Across Nodes/Shards: 

    <span style="margin-left:20px;"></span>i. **Key Hashing Optimization**: Are there opportunities to improve key hashing to evenly distribute the workload more consistently?

      <span style="margin-left:20px;"></span>1. **Adding TTL**: 

      - Examine the session data and evaluate the possibility of reducing the Time to Live (TTL) from 14 days to 1 day.

      <span style="margin-left:20px;"></span>2. **DR Usage**: 

      - Verify if DR region can have less replicas.

      <span style="margin-left:20px;"></span>3. **Lower Environments Elasticache Usage**:

      - Can Lower Environments Operate Without Cache or Deactivate Cache When Idle?

6. **General evaluation for your application**:

    a. Re-evaluate if elasticache is needed.

    b. For static data of a dotnet application in memory cache library, MemoryDB maybe optimal to use.

    c. In non prod environments turn off caching when not in use.

    d. Based on the percentage of data usage, payloads or data can be compressed or reduced.


Here are some ways to optimize costs for Amazon ElastiCache:

  | Best Practices                         | Available in CFT | Cost Optimization Value (1-5) | Automation Difficulty (1-5) |
  |----------------------------------------|------------------|-------------------------------|-----------------------------|
  | Choose the Right Node Type             | ❌                | 4                             | 2                           |
  | Implement Effective Caching Strategies | ❌                | 4                             | 3                           |
  | Automate Scaling                       | ❌                | 4                             | 3                           |
  | Consider Data Tiering                  | ✅                | 4                             | 2                           |
  | Optimize Data Transfer                 | ❌                | 2                             | 3                           |



* **Consider Data Tiering**:
    If applicable, use data tiering to store less frequently accessed data on lower-cost storage options, which can lead to significant savings
      - Harness Workflow Options:
        * Enable Data Tiering: Yes (Default), No

**Recommended Best Practices**

**Admin & Dev Recommendations**

* **Choose the Right Node Type**:
    Select an ElastiCache node type that matches your application's requirements. Start with smaller node types and monitor performance. If needed, you can scale up or out later
      - Harness Workflow Options:
        * Record Name: Provided by application team
      - [Reference](https://reintech.io/blog/cost-optimization-strategies-for-aws-elasticache)

* **Implement Effective Caching Strategies**:
    Use caching patterns like Lazy Loading and Write Through to optimize cache usage. Caching frequently accessed data can significantly reduce the load on your backend systems.

* **Automate Scaling**:
    Utilize AWS Auto Scaling to automatically adjust your ElastiCache resources based on demand. This helps ensure you're only using what you need, reducing costs during low-traffic periods
      - Harness Workflow Options:
        * Enable Auto Scaling: Yes (Default), No
        * Scale Target: CPU (Default), Memory
        * Threshold: A number
      - [Reference](https://aws.amazon.com/blogs/database/optimize-the-cost-of-your-amazon-elasticache-for-redis-workloads/)

* **Optimize Data Transfer**:
    Use Amazon VPC Endpoints for ElastiCache to minimize data transfer costs between AWS services within the same region.

* **Use Reserved Instances:** For long-term usage, consider purchasing Reserved Instances (RIs). This can provide substantial savings up to 55% compared to on-demand pricing, especially if you have predictable workloads.

* **Monitor and Right-Size Resources:** Regularly monitor your ElastiCache usage with tools like Dynatrace. Identify underutilized resources and adjust your cluster sizes accordingly to avoid over-provisioning.

* **Clean Up Unused Resources:** Regularly audit your ElastiCache clusters and delete any that are no longer in use. This prevents unnecessary charges for idle resources.

* **Monitor and Analyze Costs:** Regularly use [Harness CCM](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/ce/perspectives/UjPOOkabT6OfO0zyMplQrQ/name/AWS?folderId=&folderName=All%20Perspectives&timeRange=%7B%22from%22%3A%222024-12-01%22%2C%22to%22%3A%222024-12-31%22%7D&groupBy=%7B%22identifier%22%3A%22BUSINESS_MAPPING%22%2C%22identifierName%22%3A%22Cost%20Categories%22%2C%22fieldId%22%3A%22zSeT-fKLSbuPodjSUd9Tig%22%2C%22fieldName%22%3A%22AppCI%22%7D&aggregation=%22DAY%22&chartType=%22column%22&filters=%5B%7B%22type%22%3A%22VIEW_ID_CONDITION%22%2C%22values%22%3A%5B%22Amazon%20ElastiCache%22%5D%2C%22operator%22%3A%22IN%22%2C%22field%22%3A%7B%22fieldId%22%3A%22awsServicecode%22%2C%22fieldName%22%3A%22Service%22%2C%22identifier%22%3A%22AWS%22%2C%22identifierName%22%3A%22AWS%22%7D%7D%5D) to track running hours and usage. Analyze untagged resources to identify and eliminate orphaned resources that contribute to unnecessary charges.