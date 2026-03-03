---
tags:
  - AWS
  - ECS
---

# Provision ECS Cluster and IAM Access Policy

Amazon ECS clusters are logical groupings of container instances that you can place tasks on. Clusters provide a way to organize and manage your containerized applications effectively. The primary purposes of ECS clusters are: </br>

- **Resource Management**: Clusters allow you to manage and allocate resources for your containers. You can have multiple clusters for different environments, projects, or applications. </br>

- **Isolation**: Clusters provide a level of isolation, enabling you to segment your containers based on different requirements, such as security, scalability, or performance. </br>

- **Container Instances**: These are Amazon EC2 instances that run the ECS agent and are registered to the cluster. Container instances can be provisioned using different Amazon Machine Images (AMIs) depending on your requirements. </br>

- **Tasks**: Tasks are the units of work in ECS. They run on container instances within clusters. Each task can run one or more containers. </br>

- **Services**: Services manage the scheduling of tasks on clusters. They help maintain the desired number of tasks and handle scaling, updates, and deployments. </br>

- **Load Balancers**: ECS services can be associated with load balancers to distribute incoming traffic to the tasks within the cluster. </br>

??? "Expand to view Cloudformation yaml for ECS Cluster"

    === ":fontawesome-brands-github:{ .github } ecs.yaml"

       ```yaml
              ---
              AWSTemplateFormatVersion: "2010-09-09"
              Parameters:
                AppCI:
                  Type: String
                Env:
                  Type: String
                  AllowedValues:
                    - dev
                    - qa
                    - stg
                    - prd
                CreateEcsCluster:
                  Type: String
                  Default: "true"
                  AllowedValues:
                    - "true"
                    - "false"

              Conditions:
                CreateEcsCluster:
                  Fn::Equals:
                    - !Ref CreateEcsCluster
                    - true


              Resources:
                ECSCluster:
                  Type: AWS::ECS::Cluster
                  Condition: CreateEcsCluster
                  Properties:
                    ClusterName: !Sub ${AppCI}-cluster-${Env}
                    ClusterSettings:
                      - Name: containerInsights
                        Value: enabled
                    Tags:
                      - Key: ApplicationCI
                        Value: !Ref AppCI
                      - Key: Env
                        Value: !Ref Env
                      - Key: Name
                        Value: !Sub ${AppCI}-cluster-${Env}

              Outputs:
                EcsClusterArn:
                  Description: A reference to the AWS ECS Cluster
                  Condition: CreateEcsCluster
                  Value: !GetAtt ECSCluster.Arn
       ```

![ECS Cluster](../../../images/ecs-resource.png)
