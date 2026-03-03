# 📘 Kong Mesh Architecture Overview

![Mesh](../../Images/mesharchitect.jpeg)

This architecture outlines the deployment of **Kong Konnect**, **Kong Mesh**, and **Kong Gateway** across multiple zones and clusters (EKS/AKS/ECS), with integrated **observability using Dynatrace**. The design supports both mesh and non-mesh services and enables centralized management, tracing, and traffic control.

---

## 🔹 Top Section: Multi-Zone Kong Mesh Architecture

### 🧭 Global Control Plane (Global CP)
- Deployed in the **Global Zone** under `EKS/AKS/ECS Global`.
- Manages the overall mesh configuration and policy distribution via **Kong Konnect**.
- Secure communication via **TLS + Token** to all **Zone CPs**.

---

### 🧱 Zone Control Planes (Zone CPs)
Each **EKS/AKS Cluster Zone** (Zone 1, Zone 2) or **Universal Zone** includes:
- A **Zone CP** connected to the **Global CP**.
- Responsible for:
  - Local data plane sync
  - Local policy enforcement
  - Health checks
  - Zone-level observability

---

### 🔀 Kong Gateway (Internal) with Mesh (Kuma/ServiceMesh enabled)
- Kong Gateway is integrated **with Kong Mesh** using `kuma-dp` (data plane proxy).
- Present in **Zone 1 and Universal Zone**.
- Envoy sidecars (Ingress/Egress) manage:
  - Mesh routing
  - Security policies
  - Observability data collection

---

### 🔁 Traffic Flow
- **Ingress/Egress proxies** manage external/internal traffic routing between services and zones.
- All services (e.g., `Echo Service`) communicate via **mTLS** through `envoy` sidecars.
- Trust and connectivity are managed with **tokens**.
- **Non-Mesh Egress** is supported using a dedicated gateway proxy.

---

### 📊 Dynatrace Integration
- Metrics and traces from **all services** and **zones** (both mesh and non-mesh) are published to **Dynatrace**.
- Observability data includes:
  - Gateway logs and traces
  - Mesh telemetry via DPPs (`envoy` proxies)
- 📌 Highlights:
  - Left: *"Metrics and tracing from all mesh zones are published to Dynatrace."*
  - Right: *"All metrics and traces are published to Dynatrace."*

---

## 🔸 Bottom Section: Kong Gateway with Konnect in Mesh Zone

Illustrates the **Kong Gateway data plane** setup inside a **Kong Mesh-enabled zone** running on `EKS/AKS/ECS`.

---

### 🧠 Kong Control Plane
- Includes the **Konnect Admin API** and **Developer Portal**.
- Supports:
  - API onboarding
  - Plugin & route configuration
  - Service lifecycle management

---

### 🟩 Ingress Controller
- Accepts traffic from external clients into the Kong environment.
- Routes requests to appropriate mesh-enabled services.

---

### 🔁 Kong Data Plane Proxy
- Handles internal traffic enforcement using Kong plugins.
- Responsibilities:
  - Authentication
  - Logging
  - Rate limiting
  - Metrics collection

---

### 🔗 Redis Integration
- Used by Kong Gateway for:
  - Rate limiting counters
  - Caching
  - Session management and plugin state

---

### 🔄 Internal Mesh Communication
- Services (A, B, C, N) are deployed as part of the **Kong Mesh zone**.
- Each service has an **Envoy sidecar proxy** for:
  - mTLS-based communication
  - Traffic control
  - Policy enforcement
- Kong plugins add functionality such as observability and rate limiting at the gateway level.

---

### ⚙️ Harness Integration
- **Harness pipelines** push Kong configuration to the control plane.
- Supports automation for:
  - API registration
  - Route/Plugin updates
  - Environment deployments

---

## 🔍 Key Components Summary

| Component               | Role                                                                 |
|------------------------|----------------------------------------------------------------------|
| **Global CP**           | Centralized configuration across all mesh zones                      |
| **Zone CP**             | Handles zone-level mesh operations                                   |
| **Ingress/Egress**      | Envoy proxies managing incoming/outgoing traffic per zone            |
| **Kong Gateway**        | Exposes services externally, applies plugins                         |
| **Dynatrace**           | Central monitoring system for logs, traces, and metrics              |
| **Redis**               | Supports rate limiting and caching                                   |
| **Harness**             | Automates CI/CD workflows and pushes configurations to Kong          |
| **Konnect Admin API**   | UI/API for service and plugin management                             |
| **Developer Portal**    | Provides self-service onboarding for API consumers                   |

---

## 🧩 Deployment Zones

| Zone Type         | Platform         | Key Features                          |
|------------------|------------------|---------------------------------------|
| **Global Zone**   | EKS/AKS/ECS      | Global CP, centralized control        |
| **Zone 1 & 2**    | EKS/AKS Cluster  | Zone CP, mesh-enabled Kong Gateway    |
| **Universal Zone**| VM-based         | External services, connected via mesh |

---
# 📘 Kong Mesh: Multi-Zone Control Plane Architecture with Delegated Gateway
![Mesh](../../Images/delegatedgateway.jpeg)

This architecture illustrates a **multi-zone Kong Mesh deployment** managed by **Kong Konnect**, integrating with **Dynatrace** for observability. The setup spans multiple Kubernetes (K8s) cluster zones with secure **mTLS**, supports both mesh and non-mesh services, and uses **Delegated Gateways** for controlled service exposure.

---

## 🌐 Konnect Global Control Plane (CP)

- **Component:** Kong Konnect + Global Control Plane (CP)
- **Location:** Centralized mesh management layer
- **Functionality:**
  - Hosts the **Konnect Mesh Global CP**
  - Connects securely with all **Zone CPs** using `TLS + Token (Konnect PAT)`
  - Manages:
    - Traffic policies
    - Mesh configuration
    - Multi-zone service communication

---

## 🧩 Zone Control Planes (Zone CPs)

### 📍 Zone 1 & Zone 2 (K8s Cluster Zones)

- Each cluster zone includes:
  - A **Zone CP** registered with the Global CP
  - Uses `TLS + PSAT Token` for secure authentication
  - Handles:
    - Local policy distribution
    - Data plane (DPP) coordination
    - Health checks and observability

---

## 🔄 Envoy Proxies and Service Mesh

### 💠 Data Plane Proxy (DPP)

- Each service (e.g., `Echo Service`) has a **sidecar Envoy proxy (DPP)**
- Ensures **mutual TLS (mTLS)** for all service-to-service traffic
- Collects telemetry (metrics, traces) for Dynatrace

### 🔀 Zone Ingress/Egress

- **Zone Ingress**: Accepts inbound requests from other zones
- **Zone Egress**: Forwards traffic to external or cross-zone services
- Securely connected using `mTLS` across all zones

---

## 📡 Non-Mesh and Production Mesh Integration

- Services outside the mesh (Non-Mesh/Prod-Mesh) communicate via:
  - **Zone Egress** → **Network Load Balancer** → **Zone Ingress**
- External endpoints can be accessed securely without compromising the mesh

---

## 📊 Dynatrace Integration

- All **metrics** and **traces** from the mesh are automatically sent to **Dynatrace**
- Ensures full observability and monitoring of:
  - Latency
  - Error rates
  - Service traffic patterns

---

## 🚪 Delegated Gateway in Kong Mesh

### 🔖 What is a Delegated Gateway?

A **Delegated Gateway** is a specialized **data plane proxy (DPP)** that:
- Exposes mesh services to **external clients** or **non-mesh systems**
- Supports:
  - **Secure ingress routing**
  - **Traffic control policies** (rate limiting, auth, etc.)
  - **North-South API exposure**

### 🛠️ How It Works in This Architecture

- Represented in the diagram (bottom corners) as DPP with **Delegated Gateway** label
- Managed by **Zone CP**, registered with **Global CP**
- Maintains **mTLS** compliance and forwards telemetry to Dynatrace
- Use cases include:
  - External API Gateway exposure
  - Legacy system integration
  - Secure boundary for mesh services

---

## 🧭 Traffic Flow Summary

| From               | To                      | Path                                | Security       |
|--------------------|--------------------------|--------------------------------------|----------------|
| External Client    | Echo Service (Zone 1/2)  | Delegated Gateway → Ingress → DPP    | mTLS (Ingress) |
| Echo Service (Z1)  | Echo Service (Z2)        | Zone Egress → NLB → Zone Ingress     | mTLS           |
| Mesh Service       | Non-Mesh External        | Zone Egress                          | mTLS           |
| All Zones          | Dynatrace                | Metrics & Traces exported            | Secure Token   |

---
# 🧾 Kong Mesh – Service-to-Service Authentication Using External CA (via PCR Account)
![Mesh](../../Images/meshpcr.jpeg)

This document explains how Kong Mesh uses an external Root Certificate Authority (CA) for secure mTLS-based service-to-service authentication, with certificate issuance managed through a **PCR Account (Platform Certificate Request Account)**.

---

## 🧠 Architecture Overview

This solution integrates:

- **Kong Mesh Global and Zone Control Planes**
- **External Root CA via Venafi with On-Prem HSM**
- **PCR Account** to request and rotate certificates
- **Delegated Gateways** for secure service exposure
- **Cross-cluster certificate and identity management**

---

## 🔁 Workflow Steps

> The numbers below match the steps in the architecture diagram.

### 1️⃣ Root CA Signing via PCR Account
- **Venafi** (on-prem) holds the **Root CA** key securely in an HSM (e.g., SafeNet).
- The **PCR Account** connects to Venafi and:
  - **Generates intermediate CAs**
  - Gets them **signed by the Root CA**
- Uses **AWS RAM (Resource Access Manager)** to interact from a shared account.

---

### 2️⃣ Kong Mesh MESH CA Resource Setup
- The signed intermediate CA is **stored in Kong Mesh** as a **MESH CA resource**.
- This CA is used to **sign workload identity certificates** inside the mesh.

---

### 3️⃣ Global Control Plane Configuration
- Kong Mesh **Global CP** (via Konnect) receives the intermediate CA.
- Pushes the CA and associated identity configuration to each **Zone CP**.

---

### 4️⃣ Zone Control Plane Identity Distribution
- **Zone CPs** in each cluster (e.g., `cluster1-west`, `cluster2-east`) receive the CA.
- Zone CP:
  - Fetches the intermediate CA
  - Issues **service identity certs**
  - Configures **xDS Envoy sidecars** for mTLS enforcement

---

### 5️⃣ Delegated Gateway with Strong Identity
- Deployed **Delegated Gateways** (Envoy with Kuma DPP) in each zone.
- Each gateway:
  - Uses signed identity from Kong Mesh
  - Exposes mesh services **securely**
  - Maintains mTLS and validates client identity

---

## 🔐 PCR Account – Role and Responsibility

| Feature                        | Description |
|-------------------------------|-------------|
| **Certificate Issuance**      | Requests intermediate CA certs from Root CA via Venafi |
| **RAM Integration**           | Uses **Resource Access Manager** to access Venafi across accounts |
| **Centralized CA Access**     | Avoids exposing Root CA to each zone |
| **Identity Trust Chain**      | Establishes mTLS identities anchored to a trusted Root |
| **Automated Rotation**        | Supports automated renewal and rotation of CA certs |

---

## 🧩 Kong Mesh Zone Setup Summary

| Component           | Role                                                                 |
|--------------------|----------------------------------------------------------------------|
| **Konnect (Global CP)** | Pushes mesh and CA config to zones                              |
| **Zone CP (West/East)**| Issues service certs using intermediate CA                       |
| **Delegated Gateway**   | Exposes mesh services with verified identity                     |
| **PCR Account**         | Interface for secure CA requests and renewal from Root CA        |
| **Venafi + HSM**        | Manages Root CA securely with hardware-protected private keys    |

---

## 📎 Notes

- This design enables **zero-trust, identity-driven service communication** across clusters.
- Certificates are **centrally issued and rotated**, ensuring **compliance and observability**.
- Delegated Gateways provide **secure north-south exposure** for internal mesh services.

---
# 📈 Kong Mesh Observability with OpenTelemetry and Dynatrace
![Mesh](../../Images/meshobser.jpeg)

This document describes how observability is implemented in the `AppCI-Mesh` Kong Mesh environment using **OpenTelemetry (Otel) Collectors** and **Dynatrace**. The setup enables centralized monitoring of metrics, logs, and traces across multiple zones (EKS and ECS).

---

## 🗂️ Zones and Deployment Overview

| Zone         | Platform | Key Components                                                   |
|--------------|----------|------------------------------------------------------------------|
| `us-east-1`  | EKS      | Frontend & Microservices with DPP sidecars, Otel Collector, Zone CP |
| `us-east-2`  | ECS      | Frontend & Microservices with DPP sidecars, Otel Collector, Zone CP |

All workloads are connected via a single logical Kong Mesh: `AppCI-Mesh`.

---

## 🔧 Kong Mesh Observability Policies

Kong Mesh's control plane manages three types of observability policies:

- **`MeshMetrics`**: Defines Prometheus-style metrics collection.
- **`MeshAccessLog`**: Specifies access log configurations.
- **`MeshTrace`**: Enables distributed tracing for service-to-service communication.

These policies are pushed to:

- `AppCI-01-Zone-CP` (for us-east-1)
- `AppCI-02-Zone-CP` (for us-east-2)

Zone Control Planes enforce policies on local **Envoy-based DPPs** (Data Plane Proxies).

---

## 🧪 OpenTelemetry Collector Integration

Each zone contains an **OpenTelemetry (Otel) Collector**, which performs the following:

1. **Receives**:
   - Metrics (Prometheus / OTLP)
   - Logs (structured access logs)
   - Traces (from Envoy sidecars)

2. **Processes**:
   - Batching
   - Enrichment (e.g., service tags, environment metadata)

3. **Exports**:
   - Sends data to **Dynatrace** using OTLP HTTP/gRPC or native Dynatrace exporters.

---

## 🔄 Observability Data Flow

### 🔹 Metrics
- Collected from DPPs via OTLP or Prometheus scraping.
- Exported to Dynatrace’s metric ingestion API.

### 🔹 Traces
- Generated by DPPs per the `MeshTrace` policy.
- Sent to Otel Collector and forwarded to Dynatrace.

### 🔹 Logs
- Structured access logs are collected based on `MeshAccessLog` policy.
- Routed to Dynatrace via Otel log exporter or external ingestion gateway.

---

## 🔐 mTLS Across Zones

- All inter-service traffic is protected by **mutual TLS (mTLS)**, enforced by Kong Mesh.
- Cross-zone traffic flows through:
  - **Zone Egress** (origin zone)
  - **Zone Ingress** (destination zone)
- Telemetry data is observed without breaking mTLS security.

---

## 🧠 Zone Details

### `us-east-1` (EKS)
- **Microservices**:
  - Frontend
  - `microservice-01`, `02`, `03`
- **DP Sidecars**:
  - Collect mTLS-based telemetry.
- **Collector**: Exports data to Dynatrace.

### `us-east-2` (ECS)
- **Microservices**:
  - Frontend
  - `microservice-00`, `01`, `02`
- **DP Sidecars**:
  - Adapted for ECS workload pattern.
- **Collector**: Similar flow to EKS zone.

---

## 📊 Unified Observability via Dynatrace

The collected telemetry is aggregated into **UAL Observability (SaaS)** backed by **Dynatrace**, providing:

- Service maps
- Trace waterfall views
- Real-time metrics dashboard
- Alerting and SLA monitoring

---

## 📌 Summary Flow Diagram (Conceptual)

```mermaid
graph LR
  A[Microservices + Envoy DPPs - us-east-1] -->|OTLP| B[Otel Collector - Zone 1]
  C[Microservices + Envoy DPPs - us-east-2] -->|OTLP| D[Otel Collector - Zone 2]
  B --> E[Dynatrace]
  D --> E[Dynatrace]
