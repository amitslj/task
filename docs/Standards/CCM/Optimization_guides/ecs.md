---
title: ECS
tags:
  - Optimization
  - Cost Optimization
---

Optimizing Amazon Elastic Container Service (ECS) involves several steps to ensure that your containerized applications are running efficiently and cost-effectively. 

### Optimization Metrics to consider
- CPU 
- Memory   
- Number of tasks
- request per minute
- Thread utilizations
- U limit - [Ulimit -Link](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_Ulimit.html)
  
**Datadog Services Dashboard - Check current services’ CPU and memory utilization overall**

Check how much logs you are sending to DD:  
[Datadog Logs Link](https://ual.datadoghq.com/account/login?next=%2Fdashboard%2Fpeg-kxz-5qy%2Funited-datadog-costs---logging%3FfromUser%3Dfalse%26refresh_mode%3Dsliding%26view%3Dspans%26from_ts%3D1710875407184%26to_ts%3D1710961807184%26live%3Dtrue) - check if unnecessary logs are being sent to datadog.

### Cost Analysis Tools and Measurements

**Using Harness perspectives, see overall ECS costs for the ApplicationCI**.

Filter by **environments/regions** to further understand where the most spend is.   
    <span style="margin-left:20px;"></span>a. [CCM Perspectives Link](https://app.harness.io/auth/#/signin?action=signout&returnUrl=https%3A%2F%2Fapp.harness.io%2Fng%2Faccount%2FH6rHO8vtQYKelD_wgjnMpA%2Fce%2Fperspectives%3FfolderId%3D%2522hmwAbUO-SrigSWFYjMB1bA%2522) (Search for specific ApplicationCI to see that appci’s perspective).

**Recommendations**

1. Recommendations page will give you current CPU and Memory configurations and recommended performance or cost optimized configurations.  
   a. [CCM Recommendations Link](https://app.harness.io/auth/#/signin?action=signout&returnUrl=https%3A%2F%2Fapp.harness.io%2Fng%2Faccount%2FH6rHO8vtQYKelD_wgjnMpA%2Fce%2Frecommendations) (Filter for specific ApplicationCI to get its recommendations).
2. These recommendations gives you an idea about which service and how much to reduce based on the current CPU/Memory usage pattern. Before implementing the suggested recommendations be sure to do a performance test to finalize any configurations.
 
**Optimize Task Definitions**  

- **Resource Allocation**: Define the correct amount of CPU and memory for your containers to avoid over-provisioning.
    - Consider taking an iterative approach to right sizing.  
        <span style="margin-left:20px;"></span>i. If Harness suggests 80% reduction, perhaps try 40%.
    - Understand if the optimizations make sense based on your application behavior.  
        <span style="margin-left:20px;"></span>i. Account for network, vertical scaling (threading), autoscaling , resource buffer, etc.
 
**Implement right sizing in lower environments**:

**QA/load test the lower environments**.

1. Based on your load testing, need to assess CPU/memory/latency for the new sizing of your service with load applied. 
  a. Develop an optimized configuration based on response and thread utilization.
1. May need to go to the production level settings to sufficiently simulate the production load.
2. May be best to benchmark at many different points (more resources, and less) if you have many replicas.  
    a. Ex – If you are at 4 CPU, may try 1,2,4,8, etc.  
    b. Even if the service consumes less CPU but is thread-intensive, we allocate more CPU and monitor for a few days, then decrease gradually.  
    c. Some services gradually increase memory, which is identified as a memory leak. The dev team needs to address this issue and then service needs to be optimized once again.  
    d. Test different combinations of CPU and memory based on application business functionality and traffic.  
    e. Give extra room for threads to handle downstream latencies (to hold the connection longer to avoid impact).  

**Strategic approach considerations**:

- **Auto Scaling**: Use ECS cluster auto-scaling to efficiently automatically adjust the number of instances based on current load. One thing to keep in mind is to gather the metrics for the amount of time a task takes to come online as healthy and factor that into the scaling configuration.  
    - **Step Scaling**: Increase or decrease the number of tasks that your service runs based on a set of scaling adjustments, known as step adjustments, that vary based on the size of the alarm breach.  
    - **Schedule scaling**: Increase or decrease the number of tasks that your service runs based on the date and time.  
    - **Scaling Down DR Region**:  
      <span style="margin-left:20px;"></span>i. Run active-active between the regions for better balance between the two for better RTO for switching over.  
- **Spot Instances**: Use spot instances for cost savings with stateless or fault-tolerant services. When configuring your Service Autoscaling policy, you can specify the minimum number of regular tasks that should run at all times and then add tasks running on Fargate Spot to improve service performance in a cost-efficient way.  
    - Dev and QA spot instances very rarely get reclaimed.  
- **Autostopping**: Harness’s autostopping feature can be used to help reduce cost.  
    - Autostopping in lower environments.  
    - Turning off DR region when not testing.  
- **Threading**: Should I be using threading within my service to optimize usage within the container?  
    - Or consider in-memory caching for other purposes if you have leftover memory to meet CPU demands.
 
**Other Resources to check that are adding to ECS costs**

1. Datadog/logging rate  
    a. Is my application sending logs unnecessarily?  
    b. Am I sending informational/debug logging to Datadog which should be offloaded to elsewhere?  
2. CloudWatch Logs  
    a. Aws-logs as the log provider.  
    b. CloudWatch logs are generally not necessary for ECS because OpenSearch and Datadog already fulfill the logging and monitoring requirements.  
    c. Retention policy - make sure the retention period is set based on non-prod( 1 week) and prod(30 days) environments.  
3. Consider ECS on EC2? Is it worth?  
    a. Graviton?  
    b. Bottlerocket OS for ECS nodes.  
4. For applications supporting ARM compilation, consider Fargate Graviton for potential savings.  

**Shared systems: To do** 

1. Should I be using a different location for sourcing containers?  
    a. Can use ECR for side car images.  
    <span style="margin-left:20px;"></span>i. Can we break down artifactory spend into a more segmented/attributable fashion?  
2. Is my image unnecessarily restarting/flapping and pulling the image repetitively.  
    a. Circuit breaker to stop flapping tasks.  
    b. Can we have a datadog alert based on ECS task logs?