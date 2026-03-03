---
title: Perspectives by Cluster
tags:
  - CCM
  - Harness
  - CCM Instructions
---

# Harness CCM Perspectives by Cluster

!!! Notes "This document's main purpose is to help teams implement recommendations and optimize AWS resources usage to reduce the total cost incurred and monitor the cost trends after recommendations are applied."

Let's start with `Recommendations`, a feature within Harness that analyzes AWS Cloud utilization metrics to supply guidance on potential cost-reduction strategies and optimization of cloud resources. 

## How to use

Login to [Harness](https://app.harness.io/ng/#/account/H6rHO8vtQYKelD_wgjnMpA/home/get-started) via SSO and navigate to Cloud Costs.  
![screenshot_1](../../images/clusters/1.png)

Choose Cloud Costs from Navigation Menu, then click Recommendations, which shows a list with resource name (Account/Cluster/Service), Monthly Savings, Potential Monthly Spend, Recommended Action, and so forth. 
See [CCM Recommendations Link](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/ce/recommendations).
![screenshot_2](../../images/clusters/2.png)

Click on the lines in the top right corner of the screen (beside Select a saved filter) to filter based on AppCI or other options available. 
![screenshot_3](../../images/clusters/3.png)

For example, to filter by AppCI, select Cluster Labels, find ApplicationCI label, and search/select desired AppCI (in the screenshot adq) and click Apply. 
![screenshot_4](../../images/clusters/4.png)

Choose the account and service from the list for which you wish to see recommendation. 
![screenshot_5](../../images/clusters/5.png)

As highlighted in the screenshot, the current CPU and Memory usage is significantly higher than what the service requires. The red indicators show that the current usage stands at 2048 for CPU and 1024 for Memory. However, our service needs suggest that we can optimize these resources without compromising performance. 

By implementing the recommended changes, we estimate a substantial monthly cost reduction of approximately $30, bringing the monthly expenses down to $11. This optimization not only ensures efficient resource utilization but also translates into a noteworthy cost saving. 
![screenshot_6](../../images/clusters/6.png)

Once you apply these recommendations, you can monitor the cost trends for the service via Perspectives by Cluster Dashboards. Choose Perspectives and navigate to Cluster perspective as shown below. 
![screenshot_7](../../images/clusters/7.png)

The default view is Grouped by the Cluster: Cluster Name. There are currently more than 700+ clusters. 
![screenshot_8](../../images/clusters/8.png)

Click Group By option Region to see the total cluster cost by each region. 
![screenshot_9](../../images/clusters/9.png)

By hovering over the graph and clicking on the dot, you can drill down to the specific region. 
![screenshot_10](../../images/clusters/10.png)

You can see that Region filter is added in the +add filter field.
![screenshot_11](../../images/clusters/11.png)

Now, you can click Group By option Cluster and select Cluster Name to get a list of clusters in the region selected. 
![screenshot_12](../../images/clusters/12.png)

You can click +add filter as shown below. Select Cluster and Cluster Name IN to choose/search desired cluster. Click anywhere else to close the +add filter pop-up form. 
![screenshot_13](../../images/clusters/13.png)

Total cluster cost details are shown for the selected cluster in the specific region.  
![screenshot_14](../../images/clusters/14.png)

To further drill down to see the cost incurred by each service in the selected cluster, navigate to Group By option Cluster and select ECS Service as shown below.  
![screenshot_15](../../images/clusters/15.png)

You get the breakdown of the total cost spent by each service for the selected cluster. 
![screenshot_16](../../images/clusters/16.png)

We can further drill down by the environment. Click +add filter and choose Label. Then, in the search field, enter env in lowercase and select the desired environment: dev, qa, stg or prd.
![screenshot_17](../../images/clusters/17.png)

Then, for example, check dev. 
![screenshot_18](../../images/clusters/18.png)

Now we can see the amount spent by all services for the ADQ AppCI services in dev only for Last 7 Days.
You can choose the period from Last 7 Days to other options as shown in the below screenshot. 

![screenshot_19](../../images/clusters/19.png) 

For example, This Month. 
![screenshot_20](../../images/clusters/20.png) 

We can drill down to specific service by clicking on the respective color on the graph corresponding to the service name in the ECS Service by cost list.  
![screenshot_21](../../images/clusters/21.png)

You can see a drastic decrease in Total Cost for the service when recommended service resizing was applied.  

![screenshot_22](../../images/clusters/22.png) 

Please explore other filtering options in the Group By to understand different cluster perspectives total cost.  

We recommend implementing these adjustments to align our resources more closely with the actual needs of the service. If you have any questions or need the recommendations further clarified, please feel free to reach out. We are eager to work together to ensure the best utilization of the resources and cost effectiveness.

