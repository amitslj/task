# Circuit Breaker in Kong Gateway

In Kong Gateway, circuit breakers are not implemented as a plugin. Instead, they are configured through **upstream targets** using health checks to monitor and manage the availability of upstream services.

### How Circuit Breakers Work in Kong
Circuit breakers in Kong are designed to enhance system reliability by detecting and handling unhealthy upstream services. They operate by monitoring the health of upstream targets through active or passive health checks. If a target is deemed unhealthy (e.g., due to repeated failures or timeouts), Kong's circuit breaker mechanism temporarily marks it as down, preventing requests from being routed to it until it recovers. This behavior is controlled via the health check settings in the upstream configuration.

Key aspects of circuit breakers in Kong:
- **Health Checks**: Kong periodically checks the health of upstream targets. If a target fails a defined number of health checks, it is marked as unhealthy, effectively "tripping" the circuit breaker.
- **Upstream Targets**: Circuit breaker functionality is tied to the upstream configuration, where health check parameters (e.g., thresholds, intervals, and timeouts) are defined for each target.
- **Automatic Recovery**: Once the upstream target passes health checks again, it is marked healthy and can resume receiving traffic.

This approach ensures that Kong intelligently routes traffic away from failing services, improving overall system resilience.

### Configuration
Circuit breaker settings are configured as part of the upstream target's health check settings. You can define parameters such as the number of failures required to mark a target as unhealthy, the interval between health checks, and the timeout for recovery.

For detailed instructions on configuring circuit breakers using health checks, see the [Kong Gateway Upstream Configuration Guide](https://platform.ual.com/product-catalog/kong/api-onboarding/gateway-service-config/#step-5-configure-circuit-breakers-using-healthchecks).

You can also find additional detail in the Kong Documention [Here](https://developer.konghq.com/gateway/traffic-control/health-checks-circuit-breakers/)

---

[Back to Plugins Overview](kong-plugins-overview.md)