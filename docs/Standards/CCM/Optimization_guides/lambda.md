---
title: Amazon Lambda
tags:
  - Optimization
  - Cost Optimization
---

Cost savings while using Lambda mostly comes from how the function is designed.  Here are some ways to optimize costs for Amazon Lambda:

   | Best Practices                  | Available in CFT | Cost Optimization Value (1-5) | Automation Difficulty (1-5) |
   |---------------------------------|------------------|-------------------------------|-----------------------------|
   | Optimize function duration      | ✅                | 4                             | 2                           |
   | Use Graviton2 processor         | ✅                | 4                             | 2                           |
   | Use provisioned concurrency     | ✅                | 2                             | 2                           |
   | Use CDN caching                 | ❌                | 4                             | 2                           |
   | Lambda Insights                 | ✅                | 5                             | 2                           |
   | Increase the BatchSize property | ❌                | 2                             | 2                           |
   | Use execution reuse             | ❌                | 2                             | 2                           |


**Part of Templates**

* **Optimize Function Duration:** Setting appropriate timeout on function to prevent it from running longer than necessary saves cost.

   - Harness Workflow Options:

      *  Timeout: 300 seconds (Default)

   - [Reference](https://repost.aws/knowledge-center/ecs-fargate-service-auto-scaling)

* **Use Graviton2 Processor:** Lambda functions powered by Graviton2 can run more efficiently and cost less.

   - Harness Workflow Options:

      * Processor Architecture: arm64, x86_64

   - [Reference](https://aws.amazon.com/blogs/aws/announcing-aws-graviton2-support-for-aws-fargate-get-up-to-40-better-price-performance-for-your-serverless-containers/)

* **Use Provisioned Concurrency:** Pre-warm Lambda functions to reduce cold start times and avoid unnecessary invocations.
   - Harness Workflow Options:

      * Enable provisioned concurrency: Yes, No (Default)
      * Concurrent amount: To be determined by Application
   - [Reference](https://aws.amazon.com/lambda/pricing/#Provisioned_Concurrency_Pricing)
* **Use CDN Caching:** For calls that return data that doesn't frequently change, use CDN, such as Akamai, CloudFront caching in front of API Gateway.
   - Harness Workflow Options:

      * Enable CloudFront caching: Yes (Default), No
   - [Reference](https://d9nich.medium.com/%EF%B8%8F-how-to-cache-aws-lambda-responses-with-amazon-cloudfront-and-lambda-edge-3d937679ff14#:~:text=%F0%9F%8F%97%EF%B8%8F%F0%9F%9A%80%F0%9F%92%BEBuilding%20a,the%20%E2%80%9CCreate%20Distribution%E2%80%9D%20button.)

* **Lambda Insights:** Lambda Insights on AWS CloudWatch can help troubleshoot performance issues that could add to the cost of the service.
   - Harness Workflow Options:

      * Enable Lambda Insights: Yes (Default), No
   - [Reference](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-insights.html)

* **Increase the BatchSize Property:** For Lambda functions triggered by SQS, increase the number of items in an SQS queue sent to Lambda per invocation.
   - Harness Workflow Options:

      * Is function triggered by SQS?: Yes, No (Default)
      * Batch size: 4 (Default)
   - [Reference](https://aws.amazon.com/blogs/compute/estimating-cost-for-amazon-sqs-message-processing-using-aws-lambda/#:~:text=Lambda%20sends%20as%20many%20records,number%20of%20concurrent%20Lambda%20invocations)

**Recommended Best Practices**

**Admin & Dev Recommendations**

   * **Use the Lambda Power Tuning tool:** Automatically find the optimal memory configuration for cost, performance, or balanced. Application team is responsible to perform the optimization.
      - [Reference](https://github.com/alexcasalboni/aws-lambda-power-tuning)

   * **Minimize deployment package size:** Reduce the time it takes to download and unpack the package.
      - [Reference](https://aws.amazon.com/blogs/compute/optimizing-your-aws-lambda-costs-part-1/)
   * **Use execution reuse:** Initialize SDK clients and database connections outside the function handler.
      - [Reference](https://aws.amazon.com/blogs/compute/optimizing-your-aws-lambda-costs-part-1/)
   * **Monitor and Analyze Costs:** Regularly use [Harness CCM](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/ce/perspectives/UjPOOkabT6OfO0zyMplQrQ/name/AWS?folderId=&folderName=All%20Perspectives&timeRange=%7B%22from%22%3A%222024-12-01%22%2C%22to%22%3A%222024-12-31%22%7D&groupBy=%7B%22identifier%22%3A%22BUSINESS_MAPPING%22%2C%22identifierName%22%3A%22Cost%20Categories%22%2C%22fieldId%22%3A%22zSeT-fKLSbuPodjSUd9Tig%22%2C%22fieldName%22%3A%22AppCI%22%7D&aggregation=%22DAY%22&chartType=%22column%22&filters=%5B%7B%22type%22%3A%22VIEW_ID_CONDITION%22%2C%22values%22%3A%5B%22AWS%20Lambda%22%5D%2C%22operator%22%3A%22IN%22%2C%22field%22%3A%7B%22fieldId%22%3A%22awsServicecode%22%2C%22fieldName%22%3A%22Service%22%2C%22identifier%22%3A%22AWS%22%2C%22identifierName%22%3A%22AWS%22%7D%7D%5D) to track running hours and usage. Analyze untagged resources to identify and eliminate orphaned resources that contribute to unnecessary charges.
