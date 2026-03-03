---
title: EKS
tags:
  - Optimization
  - Cost Optimization
---
# Elastic Kubernetes Service (EKS) Optimization Guide

The primary goal of this document is to provide best practices for EKS implementations to increase efficiency and reduce the costs by adhering to all of the recommended pillars such as Security, Reliability, Cluster-Autoscaler, Networking, Scalability and Observability.

  - [Cost Measurements and Unit Metrics ](#cost-measurements-and-unit-metrics)
  - [Harness Cloud Cost Optimization Guidelines](#harness-cloud-cost-optimization-guidelines)
  - [Additional Best Practices](#additional-best-practices)
  - [Part of Templates](#part-of-templates)
  - [Admin & Dev Recommendations](#admin--dev-recommendations)

### Cost Measurements and Unit Metrics 

**Multi-tenant clusters for cost efficiency, simplified management, enable centralized management, reduced overhead**

- **Recommendations:**
    
    - Analysis Tools:

        *   Namespace Categorization: Review and organize namespaces based on usage. Group resources by applications or services to improve management and isolation.

        *   Cost Calculation: Use [Harness Perspective](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/ce/perspectives/59HauL50TSOS77Yl3QTVJA/name/Cluster?folderId=&folderName=All%20Perspectives&timeRange=%7B%22from%22%3A%222024-10-01%22%2C%22to%22%3A%222024-10-31%22%7D&groupBy=%7B%22identifier%22%3A%22CLUSTER%22%2C%22identifierName%22%3A%22Cluster%22%2C%22fieldId%22%3A%22clusterName%22%2C%22fieldName%22%3A%22Cluster%20Name%22%7D&aggregation=%22DAY%22&chartType=%22column%22&filters=%5B%7B%22field%22%3A%7B%22identifier%22%3A%22CLUSTER%22%2C%22identifierName%22%3A%22Cluster%22%2C%22fieldId%22%3A%22clusterType%22%2C%22fieldName%22%3A%22Cluster%20Type%22%7D%2C%22operator%22%3A%22IN%22%2C%22values%22%3A%5B%22K8S%22%5D%7D%5D) to analyze and track cluster costs.

        *   Resource Quotas: Regularly review Kubernetes resource quotas to ensure efficient allocation.

    - Metrics: 
        *   Track total cluster cost by application, namespace, or pod. Monitor CPU and memory usage per service for optimal resource allocation.

    - Best Practices:

        *   Categorize the namespaces- Namespaces should be segregated based on usage
            
        *   Limit access to the non-namespaced resources that allow to create or update or delete the cluster scoped resources
            
        *   Leverage Horizontal Pod autoscaler- Limit to 2 as the minimum scaling limit and 4-5 as the maximum limit. This should be estimated based on the resource utilization and continuous monitoring of the pods.
            
        *   Graviton Instances- Use for more efficient compute in multi-tenant setups to reduce costs with GP3.
            
        *   Spot Instances- Optimize cost efficiency with Spot instances for non-critical tenant workloads (e.g., Dev/QA).
            
    - Resources:

        [Kubernetes Multi tenancy with Amazon EKS: Best practices and considerations](https://www.clickittech.com/saas/kubernetes-multi-tenancy/)

        [Kubernetes Multi-Cluster: Why and When To Use Them](https://www.qovery.com/blog/kubernetes-multi-cluster-why-and-when-to-use-them/)

**Evaluate the cluster autoscaler configuration, ensuring minimum and maximum node limits support workload demands**

- **Recommendations:**

    - Analysis Tools:

        *   Datadog: Monitor autoscaling metrics and node counts([Node Metrics](https://ual.datadoghq.com/orchestration/explorer/node?query=applicationci%3Abbt&explorer-na-groups=false&highlight=%5B%5D&netviz=sent_vol%3A%3A%2Ctcp_r_pct%3A%3A%2Crtt%3A%3A&panel_tab=metrics&ptfu=false))

        *   DynaTrace: Track HPA events and cluster performance([Node Metrics](https://nic55601.apps.dynatrace.com/ui/apps/dynatrace.classic.kubernetes/ui/entity/KUBERNETES_CLUSTER-FBE195735DA96B06?gtf=-2h&gf=all&sessionId=Gg_44pHy9YFhYE2V))

        *   Cluster Autoscaler: Automatically adjusts nodes based on pod resource requirements.

        *   AWS Auto Scaling Groups: Configure minimum and maximum node limits.

    - Metrics:
        *   Ensure the autoscaler configuration meets minimum workload needs. Review historical scaling behavior and monitor node count trends using Datadog or DynaTrace.

    - Best Practices:

        *   Assess whether these instances are still necessary for your current or upcoming projects. Resize instances to match their workload requirements.

        *   Regularly review and optimize the size and type of node groups to ensure they are aligned with the workload requirements.
            
        *   Test autoscaling configurations under different load conditions to ensure they meet performance and cost requirements.
        
        *   Implement Horizontal Pod Autoscaler (HPA) and Cluster Autoscaler to dynamically adjust the number of pods in a deployment based on observed CPU, Memory utilization or other selected metrics.
            
        *   Cluster Autoscaler configuration should be started with the minimum of 2 and maximum of 4 in Dev, QA, STG and adjusted accordingly in prod.
            
        *   Analyze peak workloads and ensure max node capacity is sufficient and tuned accordingly.
            
        *   Instance Type Selection- Align with diverse workloads (e.g., CPU, memory, or GPU-heavy) using multi-node groups.
            
        *   Cluster Autoscaling is being managed in United, potentially we should leverage Karpenter to speed up and manage scaling operations.
            
        *   Clusters should look to target ~70-80% utilization, and be looking to scale around the 80%+ mark.
            
        *   Buffers space and scaling criteria need to be considered based on app behavior.

    - Resources:
        [Cluster-Autoscaler - EKS Best Practices Guides](https://aws.github.io/aws-eks-best-practices/cluster-autoscaling/)

**Evaluate the existing Node type, size, usage and determine the instance price per hour**

- **Recommendations:**

    - Analysis Tools:

        *   [AWS Pricing Calculator](https://calculator.aws/) 

        *   Datadog or Dynatrace or $kubectl top nodes/pods

        *   [Instances Chart](https://aws.amazon.com/ec2/instance-types/)

        *   [AWS EC2 Pricing](https://aws.amazon.com/ec2/pricing/on-demand/ "https://aws.amazon.com/ec2/pricing/on-demand/")

    - Best Practices:

        *   Mix node types in the cluster to accomodate a variety of workload requirement.
            
        *   Use resource requests and limits in pod specifications to ensure that pods are scheduled on nodes with adquate resources.
            
        *   After performing the tests, analyze the data to understand how each node type and size performed and update the EC2 instance configurations based on the results.

        *   Decide between using EC2 instances for more control over the nodes or Fargate for serverless Kubernetes pods to optimize cost and management overhead.
        
        *   Use Graviton2 or Graviton3 instances to potentially lower costs.

    - Resources:

        [Architecting Kubernetes clusters — choosing a worker node size](https://learnk8s.io/kubernetes-node-size)

**Evaluate the need for spinning up the clusters in multiple regions for lower environments**

- **Recommendations:**

    - Analysis Tools:

        *   Evaluate application requirements for multi-region clusters.

        *   Assess data consistency needs.

        *   Use cost tools like AWS Pricing Calculator and Harness Cloud Cost Management([Harness](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/ce/perspectives/59HauL50TSOS77Yl3QTVJA/name/Cluster?folderId=&folderName=All%20Perspectives&timeRange=%7B%22from%22%3A%222024-10-01%22%2C%22to%22%3A%222024-10-31%22%7D&groupBy=%7B%22identifier%22%3A%22CLUSTER%22%2C%22identifierName%22%3A%22Cluster%22%2C%22fieldId%22%3A%22clusterName%22%2C%22fieldName%22%3A%22Cluster%20Name%22%7D&aggregation=%22DAY%22&chartType=%22column%22&filters=%5B%7B%22field%22%3A%7B%22identifier%22%3A%22CLUSTER%22%2C%22identifierName%22%3A%22Cluster%22%2C%22fieldId%22%3A%22clusterType%22%2C%22fieldName%22%3A%22Cluster%20Type%22%7D%2C%22operator%22%3A%22IN%22%2C%22values%22%3A%5B%22K8S%22%5D%7D%5D)).

    - Metrics:

        *   Regional cost comparison to compare resource costs between regions

        *   Latency and performance by checking cross-region deployment improves performance

    - Best Practices:

        *   Managing multiple clusters can introduce additional complexity and costs or if there is a regulatory compliance. While it's generally advisable to consolidate clusters in Dev and QA environments whenever possible, there may be specific use cases, such as high availability or disaster recovery, where the benefits of multiple clusters outweigh the drawbacks.
            
        *   Use Vertical Pod Autoscaling for assessing and right sizing in lower environments. This will enable to benchmarking when load testing to see where it scaled up to for fine tuning requests/limits. 

**Evaluate the cost for persistant storage attached to the worker nodes using EBS volumes per month**

- **Recommendations:**

    - Analysis Tools:

        *   AWS Pricing Calculator and Harness Cloud Cost Management([Harness](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/ce/overview)).

        *   $kubectl describe pvc for persistent volume claims.

        *   Monitoring with ([Datadog](https://ual.datadoghq.com/orchestration/resource/persistentVolumeClaim?explorer-na-groups=false&panel_tab=yaml&resource-na-groups=false)) or ([Dynatrace](https://nic55601.apps.dynatrace.com/ui/apps/dynatrace.classic.dashboards/#dashboard;gtf=-2h;gf=all;es=KUBERNETES_CLUSTER-KUBERNETES_CLUSTER-FBE195735DA96B06%7Csolace-eim-us-east-1;id=6b38732e-7d72-4200-be06-61672d0b3f65)).

    - Metrics:

        *   Cost per GB/Month: Track storage costs based on usage.

        *   Storage Utilization: Monitor persistent volume claims (PVC) usage.

        *   EBS Volume Types: Evaluate performance and cost efficiency.

        *   Snapshot Lifecycle Policies: Ensure efficient backup and cost control.

        *   Unused Volumes: Identify and manage idle storage.

    - Best Practices:

        *   Assess Necessities:    
            *   Unused Volumes: Determine if any volumes are no longer in use and can be safely deleted.
                
            *   Low-Utilization Volumes: For volumes that are being used but have low utilization, consider whether they can be resized or consolidated.
        
        *   Optimization Options:
            
            *   Snapshot and Delete: If a volume is not currently needed but may be required in the future, consider taking a snapshot for backup and then deleting the volume to save costs.
                
            *   Terminate Unnecessary Volumes: Delete volumes that are no longer needed to immediately reduce costs.
                
            *   Use EBS GP3 volumes.
                
            *   Use EBS optimized instances for higher performance.
                
            *   Encrypt EBS volumes.
                
            *   Backup important GP3 volumes.
                
            *   Implement EBS snapshots lifecycle policies.

            *   Use ephemeral storage for temporary data and persistent volumes for data requiring durability, choosing the right storage class to balance performance and cost.

            *   Optimize the use of Amazon EBS and EFS for persistent storage, considering lifecycle policies and throughput requirements.

            *   Choose the appropriate storage class for Persistent Volumes to balance performance and cost.
        

    - Resources:

        [Learn how to ensure efficient AWS EBS cost optimization with the strategies mentioned in this blog.](https://www.lucidity.cloud/blog/aws-ebs-cost-optimization)

**Analyze the pod metrics to see how much cpu and memory the microservices are consuming**

- **Recommendations:**

    - Analysis Tools:

        *   ([Datadog](https://ual.datadoghq.com/orchestration/resource/pod?query=kube_namespace%3Aebi-collab-qa&explorer-na-groups=false&panel_tab=metrics&ptfu=false&resource_group=kube_container_name&resource_mode=cpu&resource-na-groups=false)) or ([Dynatrace](https://nic55601.apps.dynatrace.com/ui/apps/dynatrace.classic.kubernetes.workloads/ui/entity/CLOUD_APPLICATION_INSTANCE-9EFCC37254C29720?gtf=-2h&gf=all&sessionId=qut5b9k6zydvCk_I)) to analyze historical data.

    - Metrics:

        *   CPU and Memory Usage: Monitor consumption per pod.

        *   Average and Peak Usage: Track typical and maximum resource usage patterns.

    - Best Practices:

        *   Analyze pod resource usage in Dev to fine-tune resource requests and limits, then promote these optimized settings to QA, STG, and Prod. Establish meaningful min/max/desired configurations to effectively scale pods based on performance and stability.
            
        *   Should be required for all services, unless there is some specific reason a service cannot scale. 

    - Resources:

        [How to Optimize kubernetes Pod CPU And Memory Utilization? - GeeksforGeeks](https://www.geeksforgeeks.org/how-to-opimize-kubernets-pod-cpu-and-memory-utilization/)

### Harness Cloud Cost Optimization Guidelines
**[Prerequisite-EKS Connector Setup for CCM Cost Visibility](https://united-dt.atlassian.net/wiki/spaces/ENTERPRISE/pages/976060451/Automation+Script+for+EKS+connector+creation)**

1.  **Nodepool Rightsizing**: Set CPU, memory, node count, and instance preferences to optimize performance. Understand the number of nodes running in your environments and assess if they are properly utilized, including average CPU/memory usage per node. Rightsizing recommendations for overall nodes are available but may overestimate optimization potential.
    
2.  **Workload and Pod Rightsizing**: Set performance-optimized limits/requests for CPU and memory. Pod-level rightsizing recommendations are also available to optimize resource allocation at a granular level.
    
3.  **Stopping Unused Instances**: Identify and stop any unused instances to minimize unnecessary costs.
    
4.  **Cost Insights and Recommendations**: Set up cost connector access for recommendations or other insights into your EKS cluster from Harness. Assess Harness recommendations and compare them with utilization data to make informed decisions.
    
5.  **Cluster Efficiency**: Use Datadog and Dynatrace to compare request versus utilization to identify over-allocated pod requests. Analyze cluster perspectives for breakdowns and efficiency scoring based on namespace and workload to identify optimization opportunities.
    
6.  **Utilization and Sizing**: Understand the relative sizing of services based on utilization data to identify where resources may be over- or under-allocated.
    
7.  **Assess Harness recommendations**: [Compute - EKS Best Practices Guides](https://aws.github.io/aws-eks-best-practices/cost_optimization/cost_opt_compute/#right-size-your-workloads)  
    

### Additional Best Practices
       
1.  **Elasitc Network Interface (ENI):**   
    *  Use the Secondary CIDR blocks to overcome address exhaustion, improved network performance and to support IPv6.        
        
2.  **Logging, Monitoring, and Observability**:  
    *   Datadog/Logging Rate:   
        *   Assess if the application is over-logging. Consider reducing verbose logging in production.         
        *   Evaluate if logs sent to Datadog can be optimized or if some logs can be directed to more cost-effective solutions like Dynatrace.            
    *   CloudWatch Logs: Use CloudWatch for essential monitoring, setting appropriate retention policies to manage costs.
        
    *   Third-party Tools: Evaluate the cost and functionality of third-party tools like Datadog and Dynatrace for logging and monitoring, ensuring that logging levels are appropriately set to avoid unnecessary costs.
        
3.  **Security Enhancements**:    
    *   **IAM Roles for Service Accounts (IRSA)**: Use IRSA to assign fine-grained IAM roles to pods, minimizing the permissions granted to each pod.
    
    *   **Kubernetes Network Policies**: Implement Kubernetes network policies to control the flow of traffic between pods and namespaces, enhancing security.
        
    *   **Secrets Management**: Use AWS Secrets Manager to securely store and manage sensitive information.
        
4.  **Cost Management**:    
    *   **AWS Cost Explorer**: Use AWS Cost Explorer to analyze and understand your EKS spending patterns.

    *   **Harness Cloud Cost Management**: Utilize Harness Cloud Cost Management to monitor and manage Kubernetes spending directly, providing real-time cost insights and optimization recommendations.
        
    *   **Tagging and Resource Allocation**: Implement detailed tagging to allocate costs accurately and identify opportunities for optimization.
    
    *   **Savings Plans:** Consider AWS Savings Plans for a flexible pricing model that can save money on EKS workloads with predictable usage.

    *   **Budgets and Alerts**: Set up AWS Budgets and configure alerts to manage costs proactively.

5.  **CI/CD and Automation**:  
    *   **Automated Deployment Pipelines**: Implement automated deployment pipelines using Harness to streamline deployments and rollbacks, reducing manual errors and downtime.
        
6.  **Application Deployment Strategies**: 
    *   **Canary Deployments**: Use canary deployment strategies to roll out updates gradually, minimizing the risk of negatively impacting all users simultaneously.
        
    *   **Blue/Green Deployments**: Implement blue/green deployment techniques to reduce downtime and risk by running two identical production environments.
        
7.  **Service Mesh Enhancements**: 
    *   **AWS App Mesh**: Consider integrating AWS App Mesh to manage service-to-service communication more efficiently, providing end-to-end visibility and network traffic control.
        
8.  **Sustainability**: 
    *   **Carbon Footprint Reduction**: Consider the environmental impact of your deployments. Optimize resource usage and select regions/data centers with greener energy sources to reduce the carbon footprint.
        
9.  **Compliance and Governance**:
    *   **Policy as Code**: Use tools like OPA (Open Policy Agent) with Gatekeeper to enforce policies and ensure compliance across your Kubernetes clusters.
        
    *   **Wiz Admission Controller:** Consider integrating Wiz Admission Controller to enforce compliance policies and for enhanced security posture for your Kubernetes clusters.
        
10.  **Developer Productivity**:
    *   **Skaffold**: Use Skaffold for easy and repeatable Kubernetes development, enabling developers to build, push, and deploy applications seamlessly.
        
11.  **Infrastructure as Code (IaC):** 
    *   **Terraform and CloudFormation:** Use Terraform or AWS CloudFormation to define and manage your EKS infrastructure as code, enabling repeatable and consistent deployments.
        
12.  **Pod Scheduling and Affinity:**
    *   **Node Affinity and Anti-affinity:** Use node affinity and anti-affinity rules to control which nodes your pods can be scheduled on, optimizing for performance and cost.
        
    *   **Taints and Tolerations:** Implement taints and tolerations to ensure critical workloads are prioritized on specific nodes.
        
13.  **Capacity Reservations:** 
    *   **Reserved Instances:** Evaluate the use of reserved instances for predictable workloads to reduce costs compared to on-demand instances.
        
14.  **Backup and Disaster Recovery:**
    *   **ETCD Backups:** Regularly back up ETCD to ensure you can restore your cluster state in case of failures.
        
    *   **Cross-region Replication:** Consider cross-region replication of critical data to enhance disaster recovery capabilities.
        
15.  **Application Optimization:**      
    *   **Optimized Docker Images:** Use optimized and minimal Docker images to reduce the size and improve the start-up time of your containers.
        
16.  **Multi-cluster Management:** 
    *   **Cluster Federation:** Explore Kubernetes federation to manage multiple clusters for high availability and disaster recovery.
        
    *   **Cluster Management Tools:** Consider leveraging tools like Rancher or OpenShift for managing multiple EKS clusters from a single interface.
        
17.  **Service Optimization:**
    *   **API Gateway and Load Balancers:** Optimize the use of API Gateway with Kong and load balancers to handle traffic efficiently and reduce costs.
        
18.  **Container Registry**: 
    *   **Artifactory Cloud or ECR**: Use Amazon ECR or Artifactory Cloud for storing, managing, and deploying Docker container images. Consider lifecycle policies to clean up unused images.

### Part of Templates

Here are some ways to optimize costs for Amazon Elastic Kubernetes Service (EKS) on an EC2 cluster:

| Best Practices                      | Available in CFT | Cost Optimization Value (1-5) | Automation Difficulty (1-5) |
|-------------------------------------|------------------|-------------------------------|-----------------------------|
| Leverage Spot Instances             | ❌                | 5                             | 2                           |
| Use VPC peering or transit gateways | ❌                | 1                             | 4                           |
| Scheduled Scaling                   | ❌                | 4                             | 4                           |
| Step Scaling                        | ❌                | 4                             | 4                           |


### Admin & Dev Recommendations
* **Leverage Spot Instances**: Using spot instances will help reduce the cost as they are generally cheaper and swapping nodes in EKS environment is a non-critical operation.

* **Auto shut-off non production environment**: Reduce the number of nodes in use during non-working hours in development environments.
    - Harness Workflow Options:
      * Estimated usage: Regular hours, non-regular hours

* **Use VPC peering or transit gateways**: Connect VPCs without traffic reaching the internet to connect to resources in other VPCs or AWS accounts.

* **Monitor and Analyze Costs:** Regularly use [Harness CCM](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/ce/perspectives/UjPOOkabT6OfO0zyMplQrQ/name/AWS?folderId=&folderName=All%20Perspectives&timeRange=%7B%22from%22%3A%222024-12-01%22%2C%22to%22%3A%222024-12-31%22%7D&groupBy=%7B%22identifier%22%3A%22BUSINESS_MAPPING%22%2C%22identifierName%22%3A%22Cost%20Categories%22%2C%22fieldId%22%3A%22zSeT-fKLSbuPodjSUd9Tig%22%2C%22fieldName%22%3A%22AppCI%22%7D&aggregation=%22DAY%22&chartType=%22column%22&filters=%5B%7B%22type%22%3A%22VIEW_ID_CONDITION%22%2C%22values%22%3A%5B%22Amazon%20Elastic%20Container%20Service%20for%20Kubernetes%22%5D%2C%22operator%22%3A%22IN%22%2C%22field%22%3A%7B%22fieldId%22%3A%22awsServicecode%22%2C%22fieldName%22%3A%22Service%22%2C%22identifier%22%3A%22AWS%22%2C%22identifierName%22%3A%22AWS%22%7D%7D%5D) to track running hours and usage. Analyze untagged resources to identify and eliminate orphaned resources that contribute to unnecessary charges.

* **Scheduled Scaling:** [Reference](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-scheduled-scaling.html)

* **Step Scaling:** [Reference](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-step-scaling-policies.html)

**Additional References:**

- [Introduction - EKS Best Practices Guides](https://aws.github.io/aws-eks-best-practices/)  
- [Home - EKS Best Practices Guides](https://aws.github.io/aws-eks-best-practices/scalability/docs/)  

- [The theory behind scaling - EKS Best Practices Guides](https://aws.github.io/aws-eks-best-practices/scalability/docs/scaling_theory/)  

- [Cloud Financial Management Framework - EKS Best Practices Guides](https://aws.github.io/aws-eks-best-practices/cost_optimization/cfm_framework/)  

- [autoscaler/cluster-autoscaler/FAQ.md at master · kubernetes/autoscaler](https://github.com/kubernetes/autoscaler/blob/master/cluster-autoscaler/FAQ.md#how-does-scale-down-work)  

- [Proactive autoscaling of Kubernetes workloads with KEDA and Amazon CloudWatch | Amazon Web Services](https://aws.amazon.com/blogs/mt/proactive-autoscaling-of-kubernetes-workloads-with-keda-using-metrics-ingested-into-amazon-cloudwatch/)  

- [For the Love of God, Stop Using CPU Limits on Kubernetes (Updated) | Robusta](https://home.robusta.dev/blog/stop-using-cpu-limits)  

- [Resource Management for Pods and Containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/#requests-and-limits)  

- [sort kubernetes nodes by age · GitHub](https://gist.github.com/rbtr/43bb60874f67443ea909b6d56537d242#file-kubectl-get-nodes-by-age "https://gist.github.com/rbtr/43bb60874f67443ea909b6d56537d242#file-kubectl-get-nodes-by-age") 