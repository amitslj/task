# 🚀 Kong Gateway Architecture

![Mesh](../../Images/gatewayarchitecture.jpeg)


This document explains the end-to-end setup of **Kong Gateway** integrated with **Kong Mesh** across two AWS regions in an **Active-Active** configuration. The setup leverages **Kong Konnect (SaaS)** for centralized management, service mesh policies, API product exposure, and analytics.

---

## 🌍 Regional Overview

| Region       | Status | Stack Details |
|--------------|--------|----------------|
| `us-east-1`  | Active | ECS, Kong Gateway, AppCI services, RDS, Redis |
| `us-east-2`  | Active | ECS, Kong Gateway, AppC42 services, RDS, Redis |

---

## 🧩 Key Components

### 🛠 Kong Konnect (SaaS Control Plane)

- **Modules Included**:
  - Gateway Manager
  - Mesh Manager
  - Dev Portal
  - API Products
  - Analytics

- **Control Planes**:
  - `default`: Default Gateway CP
  - `CP1`, `CP2`: Zone-specific CPs for service segmentation
  - CPs push config to Gateways in both regions

---

### 🚦 Kong Gateway (Data Plane Proxy)

- Deployed in ECS clusters across both regions
- Fronted by **NLB (Network Load Balancer)** in each region
- Proxies traffic from external clients to internal services
- Handles:
  - Authentication
  - Rate Limiting
  - Routing
  - Logging
- Receives configuration from Konnect

---

## 🔁 Traffic Flow (End-to-End)

### 🔹 External to Internal API Flow

1. **External client** makes API call (e.g., Promotions API).
2. Traffic reaches **AWS NLB**.
3. NLB forwards request to the **Kong Gateway (ECS)**.
4. Kong Gateway evaluates and applies:
   - Plugins (Auth, Rate Limiting, etc.)
   - Route mapping
5. Based on route config:
   - Traffic is routed to services in AppCI (us-east-1)
   - Or to services in AppC42 (us-east-2)

---

## 🔐 Security: mTLS

- mTLS enabled between:
  - Kong Gateway ⇄ Internal Mesh Services
  - AppCI ⇄ AppC42 via Ingress/Egress
- Certificates and policies managed by **Konnect Mesh Manager**

---

## 🧱 Supporting Infrastructure

- **Elasticache Redis**: Used for plugin storage (e.g., rate limiting)
- **Amazon RDS**: Backend for services or Kong analytics
- **ECS Tasks**: Host Kong Gateway and microservices with DPPs

---

## 🧑‍💻 Developer Experience

| Feature          | Purpose |
|------------------|---------|
| **Dev Portal**   | Allows developers to discover and use APIs via API Products |
| **Konnect Admins/Observers** | Manage APIs, routes, services, analytics |
| **Analytics Module** | Offers visibility into service usage, errors, latency |

---

## ✅ Active-Active Architecture Benefits

| Feature                   | Benefit |
|---------------------------|---------|
| **High Availability**     | Each region is fully active, no single point of failure |
| **Redundancy**            | Gateways and services are deployed in both zones |
| **Central Management**    | Policies and configs managed through Konnect

---
# 🔐 Konnect and Gateway mTLS Communication with Venafi

![Mesh](../../Images/mtls.jpeg)



This document explains how **mutual TLS (mTLS)** communication is established between the **Kong Konnect Control Plane** and **Kong Gateway Data Plane Proxies** across regions, using certificates issued by **Venafi Root CA** and securely managed via **Harness Pipelines** and **AWS Systems Manager (SSM)**.

---

## 🧩 Key Components Overview

| Component                        | Description |
|----------------------------------|-------------|
| **Kong Konnect (SaaS)**          | SaaS-based control plane for managing Kong Gateway configurations. |
| **Kong Gateway (Data Plane Proxy)** | ECS-deployed proxy that processes API traffic and receives config from Konnect. |
| **Venafi Root CA + On-Prem HSM** | Issues trusted certificates for mTLS. |
| **Harness Pipeline**             | Automates certificate generation and distribution. |
| **AWS SSM**                      | Secure storage of private keys and certificates for ECS services. |
| **AWS ACM**                      | Stores public cert for TLS termination on NLB. |
| **NLB (Network Load Balancer)**  | Frontend interface for client connections to Kong Gateway. |

---

## 🔁 End-to-End mTLS Workflow

### 🔹 Step 1: Certificate Generation (via Harness Pipeline)

1. **Generate Kong clustering private/public key pair**.
2. **Extract signer chain** from **Venafi Root CA**
3. **Push signer chain** to **Kong Konnect Control Plane**.
4. **Push End Entity Certificate** (public cert + private key) to **Kong Gateway ECS tasks** via **SSM**.

---

### 🔹 Step 2: mTLS Communication Flows

#### (1) **Konnect ➝ Gateway (Data Plane)**

- Konnect (`konnect.dev.esd.aws.ual.com`) uses **TLS + End Entity Cert** for secure connection to the ECS Kong Gateway.
- Gateway loads certs from **SSM** to complete the mTLS handshake.

#### (2) **Gateway ➝ NLB (TLS Termination)**

- Kong Gateway uses **Venafi-signed certs** to authenticate with the **NLB**.
- Certs are stored and deployed through **AWS ACM**.
- Ensures trusted TLS exposure to external clients.

---

## 🌍 Regional Setup

### 🇺🇸 us-east-1

- ECS deployment of Kong Gateway
- NLB frontend
- SSM for cert management
- Konnect Control Plane communication

### 🇺🇸 us-east-2

- Mirrored setup of us-east-1
- Ensures high availability and regional redundancy

---

## 🧬 Certificate Trust Chain

>Venafi Root CA (On-Prem HSM)
↓
Intermediate Signer Chain
↓
Konnect Control Plane (trusts signer)
↓
ECS Kong Gateway (mTLS cert from SSM)
↓
NLB (public cert from ACM)


---

## 🔐 Security Features

| Feature                        | Purpose |
|-------------------------------|---------|
| **mTLS Across All Hops**      | Secures all communication (Konnect ⇄ Gateway ⇄ NLB). |
| **Venafi CA Integration**     | Provides trusted, enterprise-grade certificate issuance. |
| **SSM Parameter Store**       | Secure key/cert storage for ECS services. |
| **Harness CI/CD**             | Fully automated pipeline for cert lifecycle management. |
| **Root Key**                  | Root CA key stored in secure . |

---

## 📝 Notes

- End Entity Certs are **delivered via Harness** and stored securely in **SSM Parameter Store**.
- Certificates used for mTLS are **rotated** through the same pipeline as needed.
- All traffic between control and data planes is encrypted and authenticated using mTLS.

---

## 📎 Domain References

- `konnect.<env>.<appci>.aws.ual.com` → Used for Konnect to Data Plane mTLS
- `gateway.<env>.<appci>.aws.ual.com` → Used for NLB + Gateway TLS termination

---
# 📈 Kong Gateway Observability with OpenTelemetry and Dynatrace
![Mesh](../../Images/gatewaymonitor.jpeg)

This document describes how observability is implemented for Kong Gateway using **OpenTelemetry (OTEL)**, **Fluent Bit**, and **Dynatrace** in both **AWS ECS** and **on-prem Kubernetes** environments, as managed through **Kong Konnect**.

---

## 🧩 Key Components Overview

| Component              | Purpose |
|------------------------|---------|
| **Kong Konnect (SaaS)** | Central control plane for API, Mesh, and Gateway management |
| **Dynatrace**          | SaaS observability platform receiving logs, traces, and metrics |
| **OTEL Collector**     | Collects and exports telemetry (traces, metrics) |
| **Fluent Bit**         | Collects and ships logs |
| **Kong Gateway**       | Data Plane proxy emitting telemetry |
| **UAL (Unified App Logging)** | Observability SaaS platform for enterprise use cases |

---

## 🗂️ Architecture Overview

### 👨‍💻 Konnect SaaS

Konnect components include:
- **API Products**
- **Analytics**
- **Dev Portal**
- **Gateway Manager**
- **Mesh Manager**

### 📥 Audit Logs Flow

- **Konnect Audit Logs** → Sent to **UAL Observability (Dynatrace SaaS)** for governance and traceability.

---

## 🧪 Telemetry Collection Flow

### 🟩 AWS Cloud (ECS) Deployment

1. **Kong Gateway (ECS Task)** is deployed in a **VPC (Domain Gateway)**.
2. It runs with **sidecar containers**:
   - **OTEL Collector**: Captures traces, metrics, and request-response metrics.
   - **Fluent Bit**: Captures application/system logs.
3. These sidecars export:
   - Traces, API metrics, and request logs → Dynatrace
   - Logs and metrics → UAL Observability (Dynatrace SaaS)

### 🟦 On-Prem (K8s Cluster)

1. **Kong Gateway runs as a Pod**, with the following **containers**:
   - `kong` – the main proxy container
   - `OTC` – OpenTelemetry Collector
   - `fluentbit` – for logging
2. The containers export telemetry:
   - Traces, metrics, and logs to Dynatrace via UAL Observability integration

---