---
title: Unit Metrics in AWS
tags:
  - CCM
---
# Unit Metrics in AWS

## What is a Unit Metric?

At its essence, a **unit metric** is a measure of efficiency and value, akin to how fuel efficiency in a car is measured by miles per gallon. In AWS (Amazon Web Services), a unit metric measures the value or work derived from each dollar spent. This metric is typically a ratio with two parts: 
- The **numerator** represents the cost or the amount of resources utilized.
- The **denominator** indicates a "demand driver" or the reason these resources are consumed, measured in units that matter to our business.

![Unit Metric Example](https://d2908q01vomqb2.cloudfront.net/2e01e17467891f7c933dbaa00e1459d23db3fe4f/2021/02/17/unitmetric1-1.png)

## What is the Purpose of Unit Metrics?

Unit metrics serve to make AWS spending transparent and understandable. Without them, increases in the AWS bill can be confusing. Are we spending more because our business is expanding, or are we simply using AWS services inefficiently? Unit metrics help us by:

- **Measuring Efficiency**: They allow us to see how much value we're getting from AWS services versus how much we're spending, highlighting areas of both value and waste.
- **Informing Decisions**: With a clearer picture of our spending efficiency, we can make better decisions about where to increase or decrease our investment in AWS services.
- **Driving Improvements**: Monitoring these metrics over time can show us the effects of changes in our AWS usage, guiding us towards more cost-effective usage.

## What Could Be a Unit Metric for a United Application?

- **Numerator (Top of the Ratio) - Sourced from Harness**: This would be the total monthly AWS cost to run the application, including compute services (Amazon EC2), storage (Amazon S3), and databases (Amazon RDS).
- **Denominator (Bottom of the Ratio) -Sourced from AppCI Data**: The total number of active users on the application for a customer facing application. The total number of bags for a baggage related application. The total number of API calls for an internal application. etc. 

By tracking this unit metric, we can understand how changes in our application or its user base impact our AWS costs. An increasing cost per active user might signal inefficiencies or the need for optimization, whereas a decreasing trend could indicate improved efficiency, possibly through better resource management or achieving economies of scale as our user base expands.

Employing unit metrics like this empowers us to align our AWS spending more closely with the value it brings to our business, leading to more strategic and informed decision-making.

[What is a Unit Metric?](https://aws.amazon.com/blogs/aws-cloud-financial-management/what-is-a-unit-metric/#:~:text=A%20unit%20metric%20is%20a,driver%20in%20units%20of%20demand.)