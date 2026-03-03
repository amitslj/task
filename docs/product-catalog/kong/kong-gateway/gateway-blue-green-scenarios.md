# Kong Gateway Blue/Green Change Rollout Scenarios

This document provides a comprehensive guide to blue/green rollout strategies for Kong Gateway, including configuration changes, backend migrations, and multi-region upgrades. Each scenario is designed to minimize risk, enable safe rollback, and ensure zero/minimal downtime for consumers.

---

## Scenario 1: Blue/Green for Kong Config Changes (No Backend Change)

Kong allows multiple routes per service. When only Kong configuration (plugins, auth, policies) changes, you can reuse the same service and create parallel routes for different versions or testing paths.

![Blue/Green Config Change](../../Images/bluegreen-scenarios-config-change-diagram.png)


### High-Level Steps

1. **Introduce New Route (v2 Config)**
   - Create a parallel route (e.g., `green.gateway.aws.com/api`) on the same Kong service as v1.
   - Apply updated Kong plugins/config to the v2 route.
   - Keep the original route (`gateway.aws.com/api`) unchanged for production traffic.
2. **Validate New Route**
   - Run end-to-end tests on the green route.
   - Validate functional behavior, security, and performance under controlled test load.
3. **Promote Route to Production**
   - After successful testing, re-map the primary hostname to the v2 route.
   - Consumers continue using the same production hostname but now get the v2 config.
4. **Decommission Old Route**
   - Retire the v1 route once stability is confirmed.
   - Maintain the dual-route pattern for future controlled rollouts.

### Advantages
- Backend stability: Only Kong routing/policies change, backend untouched.
- Clean separation: Each config version is isolated at the route level.
- Minimal duplication: Single service object, backend settings are reused.
- Quick rollback: Re-map hostname back to v1 route if issues arise.
- Predictable pattern: Standard method for rolling out Kong config changes.

### Disadvantages
- Config lifecycle overhead: Teams must manage multiple routes during rollout.
- Testing gap: Green route won’t experience real prod traffic unless explicitly routed/shadowed.

> **Use this model when only Kong configuration changes, not the backend. Provides safe test isolation at the route level while keeping services DRY and backend-aligned.**

---

## Scenario 2: Blue/Green for API (Backend Change, Kong Canary Release)

When backend endpoints change but Kong config remains stable, use Kong's canary release strategy to split traffic between old and new backends.

![Canary Release Diagram](../../Images/bluegreen-scenarios-canary-release-diagram.png)

### High-Level Steps

1. **Prepare New Backend Target(s)**
   - Add new backend endpoint(s) to the existing Kong service (via upstream/target definition).
   - Keep the current backend endpoint active for production traffic.
2. **Introduce Traffic Splitting**
   - Use weighted targets or canary strategy to send a small % of traffic to the new backend.
   - Gradually increase allocation to the new backend as validation progresses.
3. **Validate New Backend**
   - Monitor error rates, latency, and business metrics on the new backend.
   - Run focused functional tests against the canary traffic.
4. **Promote New Backend**
   - Shift 100% of traffic to the new backend once stability is proven.
   - Remove the old backend endpoint from the upstream target list.

### Advantages
- Transparent to consumers: No changes to client hostnames, paths, or tokens.
- Gradual risk management: Canary rollout allows safe validation with real production traffic.
- Quick rollback: Instantly shift traffic back to the old backend if issues arise.
- Operational efficiency: No need for duplicate routes or services in Kong.

### Disadvantages
- Monitoring dependency: Requires strong observability to quickly detect regressions.
- Partial traffic coverage: Canary may not expose all edge cases until full traffic is shifted.
- Cutover complexity: Requires careful coordination when adjusting traffic weights.

> **Use this approach when backends change but Kong config remains stable. Ensures consumers are agnostic to backend shifts while enabling controlled, observable migration.**

---

## Scenario 3: Kong Gateway (Dataplane) Upgrade – Multi-Region (Konnect CP)

For multi-region Kong Gateway upgrades, use a region-drain and cutover strategy to ensure zero downtime and safe rollback.

### Assumptions
- Konnect CP is central; config syncs to both dataplanes.
- Two AWS regions, each with its own dataplane cluster behind an NLB.
- Global traffic distribution via Route 53, Global Accelerator, or other DNS-based LB.
- Region isolation is possible (all traffic can be directed to the other region).

### Step-by-Step Process

1. **Pre-Checks**
   - Confirm both regions are healthy (dataplane pods/instances, NLB targets, Kong /status/ready endpoint).
   - Verify current Kong DP version and target upgrade version compatibility.
   - Check Konnect CP compatibility matrix.
2. **Drain Traffic from Target Region**
   - Update Route 53/Global Accelerator weights to set 0% for the region to be upgraded.
   - Validate no new requests arrive in the upgrade region.
3. **Upgrade Kong DP in Drained Region**
   - Perform rolling upgrade (Helm chart/AMI).
   - Drain and restart DP pods one by one.
   - Verify each pod rejoins CP successfully.
   - Validate kong version, healthcheck endpoints, and config sync.
4. **Regional Testing**
   - Send test traffic directly to the upgraded region’s NLB.
   - Validate routes, plugins, upstream connectivity, healthchecks, logs, metrics, and tracing.
   - Run regression suite for critical APIs.
5. **Cut Traffic Back**
   - Gradually re-enable traffic to the upgraded region.
   - Observe error rate, latency, and request volume.
   - If stable, move to 100%.
   - Monitor dashboards for 30–60 minutes.
6. **Upgrade Other Region**
   - Repeat steps for the second region.
   - At the end, both regions are on the new Kong DP version.
7. **Post-Upgrade Checks**
   - Confirm both regions serving production traffic evenly.
   - Verify all DPs show new version, no config drift, and Konnect CP syncs cleanly.

### Rollback Strategy
- If issues are detected during testing in the upgraded region, keep traffic at 0% and roll back Kong DP to the last known good version.
- If issues appear after cutting prod traffic back, shift all traffic back to the healthy region and investigate/rollback the upgraded region.

### Key Benefits
- Zero-downtime: Always one region live.
- Safe testing: Upgraded region validated before prod traffic is cut over.
- Fast rollback: Traffic instantly shifted to a healthy region.

---

## Comparison of Migration Strategies

| Aspect                | Scenario 1: Kong Config Change | Scenario 2: Backend Change |
|-----------------------|--------------------------------|---------------------------|
| What changes          | New Kong route config           | New backend endpoint(s)   |
| Consumer impact       | None (same hostname/path)       | None (transparent backend swap) |
| Isolation method      | Parallel routes on same service | Canary traffic split      |
| Validation            | Test against green route        | Test with partial real traffic |
| Promotion             | Swap primary hostname to new route | Gradually increase traffic weight |
| Rollback              | Re-map hostname to v1 route     | Shift traffic back to old backend |
| Advantages            | Clean isolation, safe rollback, no client changes | Transparent, real traffic validation, no duplicate route mgmt |
| Disadvantages         | Route duplication, green route doesn’t see real traffic | Needs strong monitoring, canary may miss edge cases |

---

## Executive Summary

- Use **Scenario 1** for gateway layer changes (plugins, auth, policies) with stable backend.
- Use **Scenario 2** for backend changes with stable Kong config.
- Both approaches allow parallel run, safe rollback, and minimal consumer disruption.
- Use **Scenario 3** for multi-region Kong Gateway upgrades with zero downtime and safe rollback.
