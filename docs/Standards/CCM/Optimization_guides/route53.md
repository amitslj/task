---
title: Amazon Route 53
tags:
  - Optimization
  - Cost Optimization
---

Here are some ways to optimize costs for Amazon Route 53: 

  | Best Practices              | Available in CFT | Cost Optimization Value (1-5) | Automation Difficulty (1-5) |
  |-----------------------------|------------------|-------------------------------|-----------------------------|
  | Create Alias Records        | ✅                | 1                             | 2                           |
  | Use Private Hosted Zones    | ✅                | 1                             | 2                           |
  | Increase Time to Live (TTL) | ❌                | 3                             | 2                           |

**Part of Templates**

* **Create Alias Records:** Use alias records where possible, as they do not incur charges for DNS queries. This is particularly useful for routing traffic to AWS resources like CloudFront distributions or Elastic Load Balancers.

* **Use Private Hosted Zones:** For internal resources, create private hosted zones. Queries to private hosted zones do not incur charges, which can help reduce costs associated with public DNS queries.

**Recommended Best Practices**

**Admin & Dev Recommendations**

* **Increase Time to Live (TTL):** Set a higher TTL for your DNS records. This reduces the frequency of queries to Route 53, as resolvers will cache the records for longer periods, leading to lower query-related charges.
  - Harness Workflow Options:
    * Record Name: Provided by application team
    * TTL: 300 seconds

* **Delete Unused Hosted Zones:** Regularly review your hosted zones and delete any that are no longer in use. You incur monthly charges for each hosted zone, so removing unnecessary ones can lead to significant savings.

* **Delete Unused Health Checks:** Regularly audit your health checks and remove any that are not in use. Health checks incur charges based on the endpoints they monitor, so eliminating unnecessary checks can save costs.

* **Monitor and Analyze Costs:** Regularly use [Harness CCM](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/ce/perspectives/UjPOOkabT6OfO0zyMplQrQ/name/AWS?folderId=&folderName=All%20Perspectives&timeRange=%7B%22from%22%3A%222024-12-01%22%2C%22to%22%3A%222024-12-31%22%7D&groupBy=%7B%22identifier%22%3A%22BUSINESS_MAPPING%22%2C%22identifierName%22%3A%22Cost%20Categories%22%2C%22fieldId%22%3A%22zSeT-fKLSbuPodjSUd9Tig%22%2C%22fieldName%22%3A%22AppCI%22%7D&aggregation=%22DAY%22&chartType=%22column%22&filters=%5B%7B%22type%22%3A%22VIEW_ID_CONDITION%22%2C%22values%22%3A%5B%22Amazon%20Route%2053%22%5D%2C%22operator%22%3A%22IN%22%2C%22field%22%3A%7B%22fieldId%22%3A%22awsServicecode%22%2C%22fieldName%22%3A%22Service%22%2C%22identifier%22%3A%22AWS%22%2C%22identifierName%22%3A%22AWS%22%7D%7D%5D) to track running hours and usage. Analyze untagged resources to identify and eliminate orphaned resources that contribute to unnecessary charges.