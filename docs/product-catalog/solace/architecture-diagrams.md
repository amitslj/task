# Solace Broker Architecture & Disaster Recovery Design Pattern

This **design pattern** outlines the architecture and deployment strategy for Solace message brokers within our environment, including **high availability**, scalability, and **disaster recovery (DR)** considerations. It serves as a reference for infrastructure design, operational practices, and resilience planning to ensure reliable message delivery and minimal downtime.

> ⚠️ Note: We no longer use Datadog. This architecture will be updated to Dynatrace soon.

## 1. Broker Architecture Diagram

**Description:** Shows the primary broker setup, including clustering, node types, and connectivity patterns.

![Broker Architecture Diagram](../../solace/Images/Screenshot 2025-10-02 at 1.28.53 PM.png)

---

## 2. Disaster Recovery (DR) Diagram

**Description:** Illustrates the DR setup, including failover mechanisms, replication, and recovery procedures to maintain business continuity.

![Disaster Recovery Diagram](../../solace/Images/Screenshot 2025-10-02 at 2.04.20 PM.png)

---

---
