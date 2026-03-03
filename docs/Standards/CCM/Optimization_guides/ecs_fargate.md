---
title: ECS Fargate
tags:
  - Optimization
  - Cost Optimization
---

Initial ECS Fargate optimization playbook to build on:

1. Check filtered recommendations
2. Understand the suggestions
3. Understand if the optimizations make sense based on your application behavior:  
   a. Account for network, vertical scaling (threading), autoscaling setup, resource buffer, etc.
4. Understand if options like Fargate spot may make sense for your use case:  
   a. Implement shutdown handlers to gracefully shut down  
   b. Only use in lower environments if production risk is high or significant rework is necessary  
5. Implement right sizing in lower environments
6. QA/load test the lower environments
7. Migrate to higher environments
8. Measure the changes in your cost

[Optimize costs for AWS Fargate tasks on Amazon ECS](https://docs.aws.amazon.com/prescriptive-guidance/latest/optimize-costs-microsoft-workloads/optimizer-ecs-fargate.html)

Optimizing cost for ECS on Fargate can significantly reduce your AWS bill while maintaining performance. By implementing these strategies, you can achieve a balance between cost efficiency and high performance for your ECS workloads.

Here are some key strategies:

| Best Practices           | Available in CFT | Cost Optimization Value (1-5) | Automation Difficulty (1-5) |
|--------------------------|------------------|-------------------------------|-----------------------------|
| Utilize Autoscaling      | ✅                | 4                             | 4                           |
| Tagging Resources        | ✅                | 1                             | 1                           |
| Use Graviton2 processor: | ❌                | 4                             | 2                           |
| Leverage Spot Instances  | ✅                | 5                             | 1                           |
| Savings Plans            | ❌                | 5                             | 1                           |
| Scheduled Scaling        | ✅                | 4                             | 4                           |
| Step Scaling             | ❌                | 4                             | 5                           |
| Predictive Scaling       | ❌                | 4                             | 5                           |


**Part of Templates**

* **Utilize Autoscaling:** Automatically add or remove ECS tasks based on demand to only pay for resources when needed.

   - Harness Workflow Options:

      *  Which auto scaling strategy to use?: Target tracking.

   - [Reference](https://repost.aws/knowledge-center/ecs-fargate-service-auto-scaling)

* **Tagging Resources:** Tag your ECS and Fargate resources following UAL tagging standards to improve cost allocation and visibility. This helps in managing infrastructure costs systematically across different teams and environments.

   - Harness Workflow Options:

      * Application CI:
      * Environment: sbx, dev, qa, stg, prd
      * App Sub Function

   - [Reference](https://united-dt.atlassian.net/wiki/spaces/C3/pages/817332304/Tagging+Standards)

* **Use Graviton2 Processor:** Graviton2 processors provide better price-performance for ECS on Fargate.

   - Harness Workflow Options:

      * Processor Architecture: arm64, x86_64

   - [Reference](https://aws.amazon.com/blogs/aws/announcing-aws-graviton2-support-for-aws-fargate-get-up-to-40-better-price-performance-for-your-serverless-containers/)

* **Leverage Spot Instances:** For non-production environments, consider using Fargate Spot, which allows you to run tasks at a lower cost by utilizing spare capacity in AWS.
   - Harness Workflow Options:

      * Workload Type: Batch processes, web services

**Recommended Best Practices**

**Admin & Dev Recommendations**

   * **Savings Plans:** [Use Compute Savings Plans](https://aws.amazon.com/savingsplans/compute-pricing/) to cover your ECS and Fargate costs. These plans offer flexible discounts similar to Reserved Instances.

   * **Monitor and Analyze Costs:** Regularly use [Harness CCM](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/ce/perspectives/UjPOOkabT6OfO0zyMplQrQ/name/AWS?folderId=&folderName=All%20Perspectives&timeRange=%7B%22from%22%3A%222024-12-01%22%2C%22to%22%3A%222024-12-31%22%7D&groupBy=%7B%22identifier%22%3A%22BUSINESS_MAPPING%22%2C%22identifierName%22%3A%22Cost%20Categories%22%2C%22fieldId%22%3A%22zSeT-fKLSbuPodjSUd9Tig%22%2C%22fieldName%22%3A%22AppCI%22%7D&aggregation=%22DAY%22&chartType=%22column%22&filters=%5B%7B%22type%22%3A%22VIEW_ID_CONDITION%22%2C%22values%22%3A%5B%22Amazon%20Elastic%20Container%20Service%22%5D%2C%22operator%22%3A%22IN%22%2C%22field%22%3A%7B%22fieldId%22%3A%22awsServicecode%22%2C%22fieldName%22%3A%22Service%22%2C%22identifier%22%3A%22AWS%22%2C%22identifierName%22%3A%22AWS%22%7D%7D%5D) to track running hours and usage. Analyze untagged resources to identify and eliminate orphaned resources that contribute to unnecessary charges.

* **Scheduled Scaling:** [Reference](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-scheduled-scaling.html)

* **Step Scaling:** [Reference](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-step-scaling-policies.html)

* **Predictive Scaling:** [Reference](https://aws.amazon.com/about-aws/whats-new/2024/11/predictive-scaling-for-amazon-ecs-services/)