# Transparent Proxy Support on ECS

> **Audience**: ECS application teams and platform engineers  
> **Purpose**: Use this guide when enabling Transparent Proxy support for Kong Mesh stacks on ECS.

Unlike Kubernetes, ECS doesn't provide native service discovery capabilities. This means services in ECS typically require hardcoded addresses or complex service discovery mechanisms. Transparent proxy in Kong Mesh solves this challenge by providing DNS-based service discovery for ECS, similar to how Kubernetes handles service distribution.

## Key Benefits

- **Native ECS Service Discovery**: Automatically resolves service names to their correct endpoints, eliminating the need for hardcoded addresses
- **Zero Code Changes**: Services can communicate using their original service names without any modifications
- **Operational Efficiency**: Reduces operational overhead by eliminating manual service address management
- **Production Ready**: Makes mesh adoption on ECS viable for production workloads
- **Agile-Friendly**: Supports rapid service deployments and updates without requiring address reconfiguration

For technical background, refer to:

- [Kong Mesh: Transparent Proxying Overview](https://docs.konghq.com/mesh/latest/networking/transparent-proxying/)
- [ECS Installation with Kong Mesh](https://docs.konghq.com/mesh/latest/installation/ecs) 

---

## Why This Matters

Transparent proxy solves a critical challenge in ECS environments: managing service-to-service communication in a dynamic, microservices architecture. Without transparent proxy, teams would need to:

- Hardcode service addresses (impractical with 100+ services)
- Manually update service addresses with each deployment
- Maintain complex service discovery mechanisms
- Handle operational overhead of address management

This is why transparent proxy will soon become a **required prerequisite** for all mesh stacks deployed on ECS. However, to maintain backward compatibility for existing environments, we've gated this feature behind a toggle **for now**.

Eventually, this toggle will be removed and transparent proxy will be **enabled by default** in all ECS mesh deployments.

---


## Pre-requisites

- A Route53 **Private Hosted Zone** must be requested for transparent proxy (see [5.5 Transparent Proxy and Route53 Private Hosted Zone](./pre-requisite.md#55-transparent-proxy-and-route53-private-hosted-zone) for naming conventions and request steps)

- Kong Mesh stack is being deployed to ECS **(this does not apply to Kubernetes-based deployments)**

- A **Venafi mTLS certificate** must include the following SANs for each mesh zone:

    **Format:**
    ```
    konnect-<MeshName>.<env>.<appci>.aws.ual.com
    us-east-1.konnect-<MeshName>.<env>.<appci>.aws.ual.com
    us-east-2.konnect-<MeshName>.<env>.<appci>.aws.ual.com
    ```

    **Example** (for `mesh01`, env `dev`, appci `dxo`):
    ```
    konnect-mesh01.dev.dxo.aws.ual.com
    us-east-1.konnect-mesh01.dev-ma.dxo.aws.ual.com
    us-east-2.konnect-mesh01.dev-ma.dxo.aws.ual.com
    ```

    > The `MeshName` value comes from the `name` field in the `mesh` block of your `kong.auto.tfvars`. See the [ECS configuration examples](./examples/ecs-autotfvars-examples.md#5-deploying-mesh-components-with-transparent-proxy-enabled) for reference.

    !!! note "Certificate Request"
        For full Venafi certificate request instructions, see [3.0 Create mTLS Certificate for Kong Gateway](./pre-requisite.md#30-create-mtls-certificate-for-kong-gateway).

---

## Step-by-Step Instructions

!!! note "Configuration Examples"
    For ready-to-use `kong.auto.tfvars` and `pipeline_input.json` examples (Single Zone & Multi-Zone), see [5. Deploying Mesh Components with Transparent Proxy Enabled](./examples/ecs-autotfvars-examples.md#5-deploying-mesh-components-with-transparent-proxy-enabled).

## Quick Comparison

| What                 | Single Zone                              | Multi-Zone                                |
|---------------------|------------------------------------------|-------------------------------------------|
| **Hosted Zone Format** | `<domain>-<appci>-<env>-mesh-phz.svc.mesh.local` | `<domain>-<appci>-<env>-mesh-phz.svc.mesh.local` |
| **Mesh Name (`name` field)** | `kong-mesh` (default) | Unique: `mesh01`, `mesh02` |
| **Example Hosted Zone** | `operationstechnology-eii-dev-mesh-phz.svc.mesh.local` | `operationstechnology-dxo-dev-mesh-phz.svc.mesh.local` |
| **Multi-Zone Flag** | Not needed | `enable_multizone_support = true` |
| **Database** | Standard | Unique `db_name` (same region) OR separate RDS (cross-region) |
| **Load Balancer** | Default | Unique: `m01`, `m02` (max 3 chars) |
| **ECS Cluster** | Default (`kong-mesh`) | Should match `name`: `mesh01`, `mesh02` |

## Summary

### Key Steps

1. **Update Configuration Files:**
   - `pipeline_input.json`: Add `"enable_mesh_transparent_proxy": true`
   - `kong.auto.tfvars`: Add `enable_mesh_transparent_proxy = true` in the `mesh` block

2. **Multi-Zone Configuration (if needed):**
   - Set `enable_multizone_support = true`
   - Use unique `name` for each zone (e.g., `mesh01`, `mesh02`)
   - Configure unique database names and load balancer names

### Important Notes

- **Toggle:** `enable_mesh_transparent_proxy = true` (temporary, will be default in future)
- **Implementation:** Fully automated by Terraform - no manual steps required
- **Multi-Zone:** Each zone requires its own Route53 Private Hosted Zone
- **Database:** Multi-zone requires unique `db_name` (same region) or separate RDS instances (cross-region)

---

## Need Help?

- [FAQ Section](../../kong/faq-issues.md) - Common questions
- [Troubleshooting Guide](../../kong/troubleshooting-guide.md) - Detailed debugging
- Platform Team on Teams

_Last updated: June 15, 2025_