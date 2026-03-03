---
title: Introduction to Kong Mesh
tags:
  - Kong
  - API Management
  - Mesh
  - Architecture
---

<p align="center">
  <img src="../../Images/meshlogo.png" alt="Kong Banner" style="width: 80%; border-radius: 8px; margin-bottom: 1rem;" />
</p>

---

**Kong Mesh** enhances service connectivity for ECS-based applications by delivering secure, reliable, and observable networking — without requiring changes to your application code.

It solves for:<br>
- ✅ Network reliability<br>
- 🔒 Identity-based security<br>
- 📈 Built-in observability (Dynatrace integration)<br>

---

## 💡 Why Use Kong Mesh?

- **Reliability:** Ensures seamless service-to-service communication.
- **Security:** Implements mutual TLS (mTLS) and identity-based access control.
- **Observability:** Integrates with **Dynatrace** for tracing, logging, and metrics.

---

## 🛠️ ECS Deployment Architecture

- **Data Planes:**  
  Run on ECS clusters across multiple AZs in `us-east-1` and `us-east-2` for high availability.
  
- **Control Plane:**  
  Managed via **Konnect**.

- **Infrastructure Automation:**  
  Powered by **Harness** with `decK` for Kong configuration.

- **Traffic Flow:**  
  - **External:** Akamai → F5 → Kong  
  - **Internal:** F5 → Kong

---

## 🌐 Kong Mesh Modes

| Mode            | Description                                                                 |
|-----------------|-----------------------------------------------------------------------------|
| **Kubernetes**  | Uses Kubernetes API as the data store.                                      |
| **Universal**   | Designed for ECS and other platforms. Uses **PostgreSQL** + Kong Mesh API.  |

---

# 🌍 Kong Mesh Universal Mode (ECS)

In **Universal Mode**, Kong Mesh stores state in a **PostgreSQL** database instead of Kubernetes. This makes it ideal for ECS deployments.

![Mesh Intro](../../Images/meshintro.jpeg)

## 🧱 Key Components

- **PostgreSQL Backend:**  
  Stores mesh configuration and state. A managed DB is recommended.

- **TLS Security:**  
  TLS with `verifyFull` ensures full encryption and certificate verification.

---

## 🎯 Benefits of Universal Mode

- ✔ Runs on **any infrastructure** (ECS, VMs, etc.)
- ✔ Centralized policy management via Kong Mesh API
- ✔ Enhanced **security** and **scalability**

---

# 🧩 Core Components of Kong Mesh on ECS

## 🧠 Control Plane (CP)
- Manages mesh configuration, routing, and policies.

## 🛰️ Zone Control Plane (ZCP)
- Registers ECS services into the mesh.
- Distributes policies to data planes.
- Runs as ECS service with PostgreSQL backend.

## 🌐 Global Control Plane (GCP)
- Optional in multi-zone setups.
- Controls multiple Zone CPs for centralized policy distribution.

---

## 🚀 ECS-Specific Deployment Notes

- Uses **AWS Secrets Manager** for certificate handling.
- Works with:
  - **Ingress Gateway**
  - **Egress Gateway**
  - **Data Plane Proxy (DPP)**

---

## 📦 Data Plane (DP)

- Enforces mesh policies at runtime.
- Handles inter-service communication securely.

## 🔗 Data Plane Proxy (DPP)

- Sidecar container in ECS task.
- Applies routing, mTLS, and access control policies.

---

## 🛡️ Delegated Gateway

- Routes **external ingress** and **egress** traffic.
- Extends traffic control boundaries beyond the mesh.

---

## 🔀 Traffic Handling Gateways

### 🚪 Ingress Gateway
- Accepts external traffic.
- Exposes internal services safely.

### 🧭 Egress Gateway
- Routes outbound traffic.
- Applies outbound security policies.

---

# 🧰 Kong Mesh Policies

## 📖 What is a Policy?

A **policy** defines behavior for proxies in the mesh — from routing and security to observability.

### 🧬 Policy Structure

- **Metadata:** name, type, mesh
- **Spec:** defines targets, actions, conditions

### 🎯 Types of Policies

| Type                | Description                          |
|---------------------|--------------------------------------|
| **Inbound**         | For incoming traffic                 |
| **Outbound**        | For outgoing traffic                 |
| **Non-Directional** | For general behavior (e.g., logging) |

---

## 🎯 Targeting with `targetRef`

Use `targetRef` to scope policy targets:

- `Mesh`: All proxies
- `MeshSubset`: Tagged proxies
- `MeshService`: Specific service
- `MeshGateway`: Named gateways

---

