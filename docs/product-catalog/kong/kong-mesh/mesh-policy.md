# Mesh Policies

Welcome to the **Kong Mesh Policies** overview!
In Kong Mesh, a **mesh policy** defines rules and configurations that apply across the mesh. Policies help you:  

- Control traffic between workloads  
- Enforce security  
- Enable observability (logs, metrics, traces)  
- Ensure reliability through health checks  

---

## Two Types of Mesh Policies  

There are **two types of mesh policies** that you should know:  

1. **Mandatory Policies**  
    - Automatically applied to all meshes  
    - Ensure consistency, security, and observability  
    - Provide a baseline that every workload follows  
2. **Custom (User-Generated) Policies**  
    - Optional policies added by you via the **Apply Mesh Policy** step in the pipeline  
    - Extend or override behavior for your own services  
    - Do **not** replace the mandatory baseline  

> **Pro Tip:** Think of mandatory policies as the “rules of the road” for your mesh, while custom policies are the “personal touches” you can add.
<div style="background-color:#fff8c6; padding:15px; border-radius:5px;">
  By running our single-click pipeline, all mandatory policies below are applied automatically.
</div>
<br>

---

# Mandatory Mesh Policies

## 1. MeshAccessLog (Outbound Traffic)

**Purpose:** Captures all outgoing traffic logs from workloads.

**Deployed Configuration:**
<div style="background-color:#e6f7ff; padding:15px; border-radius:5px; overflow-x:auto;">
<pre>
type: MeshAccessLog
name: all-outgoing-traffic
mesh: default
spec:
  to:
    - targetRef:
        kind: Mesh
      default:
        backends:
          - type: File
            file:
              path: "/dev/stdout"
              format:
                type: Plain
                plain: "[%START_TIME%] %KUMA_SOURCE_SERVICE% => %KUMA_DESTINATION_SERVICE% %DURATION%ms"
</pre>
</div>

## 2. MeshAccessLog (Inbound Traffic)

**Purpose:** This policy captures all incoming traffic to workloads in the mesh. Logs are formatted in JSON to make it easier to parse and analyze for observability, monitoring, or troubleshooting.

**Deployed Configuration:**
<div style="background-color:#e6f7ff; padding:15px; border-radius:5px; overflow-x:auto;">
<pre>
type: MeshAccessLog
name: all-incoming-traffic
mesh: default
spec:
  rules:
    - default:
        backends:
          - type: File
            file:
              path: "/dev/stdout"
              format:
                type: Json
                json:
                  - key: "start_time"
                    value: "%START_TIME%"
                  - key: "kuma_source_service"
                    value: "%KUMA_SOURCE_SERVICE%"
                  - key: "kuma_destination_service"
                    value: "%KUMA_DESTINATION_SERVICE%"
                  - key: "response_code"
                    value: "%RESPONSE_CODE%"
                  - key: "duration_ms"
                    value: "%DURATION%"
</pre>
</div>

## 3. MeshHealthCheck

**Purpose:** Ensures workloads are healthy before receiving traffic. Periodically checks the health endpoints of services and prevents traffic from being sent to unhealthy workloads.

**Deployed Configuration:**
<div style="background-color:#e6f7ff; padding:15px; border-radius:5px; overflow-x:auto;">
<pre>
type: MeshHealthCheck
name: web-to-backend-check
mesh: default
spec:
  targetRef:
    kind: Dataplane
    labels:
      app: web
  to:
    - targetRef:
        kind: MeshService
        name: backend
      default:
        interval: 10s
        timeout: 2s
        unhealthyThreshold: 3
        healthyThreshold: 1
        http:
          path: "/health"
          expectedStatuses: [200, 201]
</pre>
</div>

## 4. MeshMetric

**Purpose:** Collects metrics from workloads and sidecars, sending them to OpenTelemetry for centralized monitoring.

**Deployed Configuration:**
<div style="background-color:#e6f7ff; padding:15px; border-radius:5px; overflow-x:auto;">
<pre>
type: MeshMetric
name: otel-metrics
mesh: default
spec:
  default:
    sidecar:
      includeUnused: false
      profiles:
        appendProfiles:
          - name: Basic
    applications:
      - name: backend
        path: /metrics
        port: 8080
    backends:
      - type: OpenTelemetry
        openTelemetry:
          endpoint: otel-collector.observability.svc:4317
          refreshInterval: 60s
</pre>
</div>
---

## 5. MeshTrace

**Purpose:** Enables distributed tracing for end-to-end request visibility across services.

**Deployed Configuration:**
<div style="background-color:#e6f7ff; padding:15px; border-radius:5px; overflow-x:auto;">
<pre>
type: MeshTrace
name: default
mesh: default
spec:
  default:
    tags:
      - name: team
        literal: core
      - name: env
        header:
          name: x-env
          default: prod
      - name: version
        header:
          name: x-version
      - name: b3-traceid
        header:
          name: x-b3-traceid
      - name: b3-parent-span-id
        header:
          name: x-b3-parent-span-id
    sampling:
      overall: 80
      random: 60
      client: 40
    backends:
      - type: OpenTelemetry
        openTelemetry:
          endpoint: otel-collector.com:4317
</pre>
</div>
---

## 6. MeshTrafficPermission (Allow All)

**Purpose:** Allows all workloads in the mesh to communicate with each other.

**Deployed Configuration:**
<div style="background-color:#e6f7ff; padding:15px; border-radius:5px; overflow-x:auto;">
<pre>
type: MeshTrafficPermission
name: allow-all
mesh: operationstechnology-dxo-mesh
spec:
  targetRef:
    kind: Mesh
  from:
    - targetRef:
        kind: Mesh
      default:
        action: Allow
</pre>
</div>
---

## 7. MeshTrafficPermission (Frontend → Backend)

**Purpose:** Restricts traffic so only the `frontend` service can communicate with `backend`.

**Deployed Configuration:**
<div style="background-color:#e6f7ff; padding:15px; border-radius:5px; overflow-x:auto;">
<pre>
type: MeshTrafficPermission
name: frontend-to-backend
mesh: default
spec:
  targetRef:
    kind: MeshService
    name: backend
  from:
    - targetRef:
        kind: MeshService
        name: frontend
      default:
        action: ALLOW
        tags:
          team: payments
          env: prod
</pre>
</div>
