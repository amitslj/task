# Blue/Green with MeshService and MeshHTTPRoute on EKS and ECS

This document details the comprehensive implementation of a robust Blue/Green deployment strategy. This strategy leverages the advanced capabilities of MeshService and MeshHTTPRoute, specifically within the environments of Amazon Elastic Kubernetes Service (EKS) for container orchestration and Amazon Elastic Container Service (ECS) for container management. The aim is to ensure high availability, minimize downtime during updates, and provide a seamless rollback mechanism for applications deployed within these AWS ecosystems.

---

## Specific Kong Mesh Requirements

This section details the Kong Mesh requirements for Blue/Green deployments, focusing on MeshService and MeshHTTPRoute resources for defining services and managing L7 traffic splitting. It covers their usage in both Kubernetes (EKS) and Universal (ECS) environments.

- **MeshService** — the routable, discoverable service unit inside Kong Mesh.
    - **Kubernetes (EKS):** generated automatically from Service objects; uses cluster IPs and Kubernetes DNS — you rarely, if ever, create MeshService by hand on EKS.
    - **Universal (ECS):** generated automatically from dataplane inbounds or via registration; you'll pair it with Route 53 Private Hosted Zone records that resolve to your workloads inside the VPC.

- **MeshHTTPRoute** — L7 HTTP routing and traffic-splitting (weights), plus filters like request mirroring. It supersedes legacy TrafficRoute for HTTP.

---

## Target Architecture (Both Platforms)

This section outlines the architectural principles and operational steps for implementing a Blue/Green deployment strategy across both EKS and ECS environments. It details how to leverage Kong Mesh features for seamless, high-availability rollouts.

- Run two versions of a service: **blue** (stable) and **green** (candidate).
- Ensure each version is addressable as its own MeshService.
- Attach one MeshHTTPRoute that targets the "front-door" MeshService and splits traffic across blue/green with `backendRefs.weight`. Adjust weights over time (`100/0 → 90/10 → … → 0/100`).
- *(Optional)* Use request mirroring to send a % of live requests to green without impacting users.

---

## EKS (Kubernetes Zone) Guide — "Just Use Services"

This section provides a detailed guide for implementing Blue/Green deployments within Kubernetes environments, specifically on Amazon Elastic Kubernetes Service (EKS). It focuses on leveraging Kubernetes Services to automatically generate MeshService resources and utilizing MeshHTTPRoute for precise traffic management and splitting.

### 1) Prereqs

Kong Mesh installed on your EKS cluster (Helm or kumactl). You do not need to configure Transparent Proxying — Kubernetes mode handles this for you.

### 2) Define Versioned Services

Create two Service objects that select different Deployment versions:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: backend-service-green
  labels:
    group: mzms-test
spec:
  selector:
    app: backend-green
  ports:
    - protocol: TCP
      port: 8080
      targetPort: 80
      appProtocol: http  # needed for built-in
  type: ClusterIP

---
apiVersion: v1
kind: Service
metadata:
  name: backend-service-blue
  labels:
    group: mzms-test
spec:
  selector:
    app: backend-blue
  ports:
    - protocol: TCP
      port: 8080
      targetPort: 80
      appProtocol: http  # needed for built-in
  type: ClusterIP
```

Kong Mesh will automatically generate MeshService resources from these. You don't author MeshService YAML yourself on EKS.

### 3) Create a MeshMultiZone Service

```yaml
type: MeshMultiZoneService
name: backend-service-bluegreen
mesh: <your_mesh>
spec:
  selector:
    meshService:
      matchLabels:
        group: mzms-test
        k8s.kuma.io/namespace: <your_namespace>
  ports:
  - port: 80
    appProtocol: tcp
```

### 4) Route and Split with MeshHTTPRoute

```yaml
type: MeshHTTPRoute
name: http-split
mesh: <your_mesh>
spec:
  targetRef:
    kind: Mesh
  to:
    - targetRef:
        kind: MeshMultiZoneService
        name: backend-service-bluegreen
      rules:
      - matches:
        - path:
            type: PathPrefix
            value: "/"
        default:
          backendRefs:
          - kind: MeshService
            labels:
              kuma.io/display-name: backend-service-blue
            port: 80
            weight: 90
          - kind: MeshService
            labels:
              kuma.io/display-name: backend-service-green
            port: 80
            weight: 10
```

Gradually shift weights to promote green. Optionally add a `RequestMirror` filter (e.g., 5%) before sending real traffic.

---

## ECS (Universal) Guide — "Single Zone + Route 53 Private Hosted Zone"

What "works" looks like: a single Kong Mesh zone in one AWS region, backing store (for example Aurora Postgres), ECS services for your workloads (blue/green), kuma-dp sidecars per task, Route 53 Private Hosted Zone for internal DNS names, and Mesh policies (MeshHTTPRoute) for traffic control. Kong provides a public sample that stands this up with CloudFormation.

### 1) Prereqs & Discovery

- **Route 53 Private Hosted Zone:** create a private zone (e.g., `svc.internal`) and associate it with your VPC(s). Add A/AAAA (or service-discovery) records that map names (e.g., `checkout-blue.svc.internal`) to the ECS tasks/NLBs.
- **Kong Mesh zone:** deploy the Zone CP and data planes in the same region/VPC (see the reference repo/blog for a working baseline).

### 2) Register Dataplanes (Blue & Green)

In Universal, each ECS task runs your app container plus the kuma-dp sidecar. You'll provide a dataplane definition so Kong Mesh can generate MeshServices:

```yaml
type: Dataplane
mesh: default
name: checkout-blue-dp-001
networking:
  address: 127.0.0.1
  inbound:
    - port: 8080
      tags:
        kuma.io/service: checkout-blue
        version: blue
  # If this service calls others, list outbounds explicitly (Universal mode)
  outbound:
    - port: 9090
      tags:
        kuma.io/service: payments
```

A similar definition exists for `checkout-green`. These inbounds cause MeshService entities to materialize for each version. (The ECS example repo shows end-to-end provisioning patterns you can follow.)

!!! tip
    Many teams align the Private Hosted Zone record names with `kuma.io/service` tags to keep discovery and policy targeting predictable.

### 3) Route and Split with MeshHTTPRoute

Same policy model as EKS — shift weights over time:

```yaml
apiVersion: kuma.io/v1alpha1
kind: MeshHTTPRoute
mesh: default
metadata:
  name: checkout-bluegreen
spec:
  targetRef:
    kind: Mesh
  to:
  - targetRef:
      kind: MeshService
      name: checkout              # consumer-facing (stable) MeshService
    rules:
    - matches:
      - path:
          type: PathPrefix
          value: /api
      default:
        backendRefs:
        - kind: MeshService
          name: checkout-blue
          weight: 90
        - kind: MeshService
          name: checkout-green
          weight: 10
```

### 4) ECS Operational Notes

- **DNS & health:** keep Private Hosted Zone records in step with ECS Service/Task changes (or front tasks with a private NLB that the Private Hosted Zone name resolves to).
- **Auth & bootstrap:** Follow the repo/blog for bootstrap/token practices and CP connectivity in ECS. (Patterns vary: zone tokens, Konnect, etc.)

---

## Rollout Playbook (Both EKS & ECS)

1. Deploy green and validate readiness/liveness + smoke tests.
2. Ensure both versions are visible as MeshService instances (auto-generated).
3. Apply a MeshHTTPRoute with `blue=100, green=0`.
4. *(Optional)* Mirror 1–5% to green using `RequestMirror` filter.
5. Shift weights: `90/10 → 75/25 → 50/50 → 25/75 → 0/100`, watching SLOs and error budgets.
6. Promote green; retire or freeze blue for fast rollback.
