# Kong Gateway Autoscaling Configuration

This document explains the new autoscaler configuration block for Kong Gateway ECS services in this module: how it works, defaults, and how to fine‑tune scaling behavior with overrides.

## Overview

Autoscaling is controlled via the `deploy_kong.gateway.autoscaling` object. The terraform module merges your auto.tfvar overrides with environment‑aware defaults and applies sensible behavior:

- In stg/prod, autoscaling is enabled by default with higher capacities.
- In non‑prod, autoscaling defaults are smaller.
- If you provide custom `autoscaling_policies`, they are used as‑is. Otherwise, the module injects a CPU target‑tracking policy by default.

Merging is shallow: your keys override defaults. Missing keys inherit defaults.

## Key defaults

These effective defaults are set inside our module and can be overridden via your auto.tfvar template:

- `enable_autoscaling`: true 
- `desired_count`: 3 in stg/prod; 1 otherwise
- `autoscaling_min_capacity`: 3 in stg/prod; 1 otherwise
- `autoscaling_max_capacity`: 20 in stg/prod; 10 otherwise
- `autoscaling_policies`:
  - If you don’t provide policies a default CPU TargetTracking policy is injected:
    - Metric: `ECSServiceAverageCPUUtilization`
    - Target value: 70
    - Scale‑in cooldown: 300s
    - Scale‑out cooldown: 60s
    - Disable scale‑in: false

## Inputs (override object)

Provide overrides via `deploy_kong.gateway.autoscaling`:

- `enable_autoscaling` (bool)
- `desired_count` (number)
- `autoscaling_min_capacity` (number)
- `autoscaling_max_capacity` (number)
- `autoscaling_policies` (list(object)) — see schema below
- `task_memory` (number) — ECS Task memory in MiB (default 8192)
- `task_cpu` (number) — ECS Task CPU units (default 4096)

Any omitted keys fall back to defaults.

## Policy schema

Each entry in `autoscaling_policies` should follow the module’s expected shape. The default uses TargetTracking with a predefined CPU metric.

Example of a CPU target tracking policy (the module’s default):

```hcl
autoscaling_policies = {
        cpu_target_tracking = {
          policy_type = "TargetTrackingScaling"
          target_tracking_scaling_policy_configuration = {
            predefined_metric_specification = {
              predefined_metric_type = "ECSServiceAverageCPUUtilization"
            }
            target_value       = 55.0
            scale_in_cooldown  = 300
            scale_out_cooldown = 300
          }
        }
      }
```

## Usage examples

### Minimal (accept environment defaults)

```hcl
deploy_kong = {
  common = {
    env    = "stg"
    region = "us-east-1"
    # ...
  }
  gateway = {
    create = true
  }
}
```

Result: autoscaling enabled, desired/min/max capacities set by env, default CPU policy injected.

### Override capacities and target value

```hcl
    autoscaling = {
      enable_autoscaling = true
      desired_count = 1
      autoscaling_min_capacity = 1
      autoscaling_max_capacity = 10
      autoscaling_policies = {
        cpu_target_tracking = {
          policy_type = "TargetTrackingScaling"
          target_tracking_scaling_policy_configuration = {
            predefined_metric_specification = {
              predefined_metric_type = "ECSServiceAverageCPUUtilization"
            }
            target_value       = 55.0
            scale_in_cooldown  = 300
            scale_out_cooldown = 300
          }
        }
      }
    }
```

### Tune ECS task resources

```hcl
gateway_service_config = {
  task_memory = 16384 # 16 GiB
  task_cpu    = 8192  # 8 vCPU equivalent on Fargate
}
```

## Recommendations

- Always set `enable_autoscaling`, `desired_count`, `min_capacity`, and `max_capacity` explicitly for critical environments to avoid surprises.
- Prefer TargetTracking policies for stable behavior; CPU is the simplest starting point.
- Start with target_value ~60–70, then adjust based on observed service performance.
- Keep cooldowns conservative (e.g., 300s scale‑in) to avoid thrashing.

## Troubleshooting

- No scaling occurs — verify `enable_autoscaling = true` and that at least one valid policy is present (or the default injected by env).
