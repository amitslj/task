---
title: Kong Gateway Observability
---

# Kong Gateway Observability

Monitor and analyze Kong Gateway performance, health, and traffic using Dynatrace dashboards for both lower and higher environments.

---

## Kong Gateway Observability Architecture - ECS + Kong + Dynatrace
![Kong Gateway Observability Architecture (ECS)](../Images/7f2978a7-810c-4ad3-ae6b-63857230c4a2.png)

## Kong Gateway Observability Architecture - EKS + Kong + Dynatrace
![Kong Gateway Observability Architecture (EKS)](../Images/a25cedd4-5f70-479f-8f83-4e41377a30d1.png)

<div style="display: flex; gap: 2rem; flex-wrap: wrap;">
  <div style="flex: 1; min-width: 300px; background: #f5f7fa; border-radius: 12px; box-shadow: 0 2px 8px #e0e0e0; padding: 1.5rem; margin-bottom: 2rem;">
    <h2 style="color: #2a5bd7;">Lower Environment Dashboard</h2>
    <a href="https://nic55601.apps.dynatrace.com/ui/apps/dynatrace.dashboards/dashboard/c5b5277e-b43c-4b6f-b19f-b8e4c0c29d37#vfilter_Gateway=ewh&vfilter_ServiceAppCI=3420b2ac-f1cf-4b24-b62d-61ba1ba8ed05*&vfilter_Env=3420b2ac-f1cf-4b24-b62d-61ba1ba8ed05*&vfilter_Region=3420b2ac-f1cf-4b24-b62d-61ba1ba8ed05*&from=now%28%29-30m&to=now%28%29" target="_blank" style="display: inline-block; background: #2a5bd7; color: #fff; padding: 0.75rem 1.5rem; border-radius: 8px; font-size: 1.1rem; text-decoration: none; margin-top: 1rem;">View Lower Env Dashboard</a>
    <p style="margin-top: 1rem; color: #555;">Monitor gateway metrics, traces, logs, and http requests for DEV, QA & STG.</p>
  </div>

  <div style="flex: 1; min-width: 300px; background: #f5f7fa; border-radius: 12px; box-shadow: 0 2px 8px #e0e0e0; padding: 1.5rem; margin-bottom: 2rem;">
    <h2 style="color: #2a5bd7;">Higher Environment Dashboard</h2>
    <a href="https://ual.apps.dynatrace.com/ui/apps/dynatrace.dashboards/dashboard/f4b2e951-3bf8-4d1f-be3b-763796a4f645#vfilter_Gateway=etm&vfilter_ServiceAppCI=3420b2ac-f1cf-4b24-b62d-61ba1ba8ed05*&vfilter_Env=3420b2ac-f1cf-4b24-b62d-61ba1ba8ed05*&vfilter_Region=3420b2ac-f1cf-4b24-b62d-61ba1ba8ed05*&from=now%28%29-2h&to=now%28%29" target="_blank" style="display: inline-block; background: #2a5bd7; color: #fff; padding: 0.75rem 1.5rem; border-radius: 8px; font-size: 1.1rem; text-decoration: none; margin-top: 1rem;">View Higher Env Dashboard</a>
    <p style="margin-top: 1rem; color: #555;">Monitor gateway metrics, traces, logs, and http requests for production environments.</p>
  </div>
</div>

---

## Example: Where to Find Key Observability Data

<div style="display: flex; flex-wrap: wrap; gap: 2rem; margin-bottom: 2rem;">
  <div style="flex: 1; min-width: 260px; background: #f8fafc; border-radius: 14px; box-shadow: 0 2px 8px #e0e0e0; padding: 1.5rem; text-align: center;">
    <img src="https://cdn.jsdelivr.net/gh/twitter/twemoji@14.0.2/assets/svg/1f50e.svg" alt="Traces" style="display:block;margin:0 auto 0.5em;width:48px;height:48px;"/>
    <h3 style="color:#2a5bd7;">Distributed Traces</h3>
    <a href="https://ualpre.apps.dynatrace.com/ui/apps/dynatrace.classic.distributed.traces/ui/diagnostictools/purepaths?gtf=-2h&gf=all&datasource=INGEST_SPANS" target="_blank" style="display:inline-block;margin-top:0.5em;padding:0.5em 1em;background:#0078d4;color:#fff;border-radius:6px;text-decoration:none;font-weight:600;">View Traces</a>
  </div>
  <div style="flex: 1; min-width: 260px; background: #f8fafc; border-radius: 14px; box-shadow: 0 2px 8px #e0e0e0; padding: 1.5rem; text-align: center;">
    <img src="https://cdn.jsdelivr.net/gh/twitter/twemoji@14.0.2/assets/svg/1f4dd.svg" alt="Logs" style="display:block;margin:0 auto 0.5em;width:48px;height:48px;"/>
    <h3 style="color:#2a5bd7;">Logs</h3>
    <a href="https://ualpre.apps.dynatrace.com/ui/apps/dynatrace.classic.logs.events/ui/logs-events?gtf=-2h&gf=all&sortDirection=desc&visibleColumns=timestamp&visibleColumns=status&visibleColumns=content&visibleColumns=loglevel&advancedQueryMode=true&visualizationType=table&isDefaultQuery=true#ZmV0Y2glMjBsb2dzJTBBJTJGJTJGJTdDJTIwZmlsdGVyJTIwZHQuYXV0aC5vcmlnaW4lMjAlM0QlM0QlMjAlMjJkdDBjMDEuNUtTQjZON0ZMTzY3UlBUTFJIWUJIS0VMJTIyJTBBJTdDJTIwZmlsdGVyJTIwY29udGFpbmVyX25hbWUlMjAlM0QlM0QlMjAlMjJleWEta29uZy1nYXRld2F5LWRldiUyMiUwQSUyRiUyRiU3QyUyMGZpbHRlciUyMGs4cy5jbHVzdGVyLm5hbWUlMjAlM0QlM0QlMjAlMjJ1YWwtZXdoLXVzZTEtc3RnLWtvbmctZHQlMjIlMEElMkYlMkYlN0MlMjBmaWx0ZXIlMjBrOHMubmFtZXNwYWNlLm5hbWUlMjAlM0QlM0QlMjAlMjJrb25nLWd3JTIyJTBBJTJGJTJGJTdDJTIwZmlsdGVyJTIwc2VydmljZS5uYW1lJTIwJTNEJTNEJTIwJTIyZXdoLWtvbmctZ2F0ZXdheS1zdGclMjIlMEElMkYlMkYlN0MlMjBmaWx0ZXIlMjBrOHMud29ya2xvYWQubmFtZSUyMCUzRCUzRCUyMCUyMmdhdGV3YXktZGF0YXBsYW5lLWtvbmclMjIlMEElMkYlMkYlN0MlMjBmaWx0ZXIlMjBsb2dsZXZlbCUyMCUzRCUzRCUyMCUyMkVSUk9SJTIyJTBBJTJGJTJGJTdDJTIwZmlsdGVyT1VUJTIwbG9nbGV2ZWwlMjAlM0QlM0QlMjAlMjJERUJVRyUyMiUyMG9yJTIwbG9nbGV2ZWwlMjAlM0QlM0QlMjAlMjJUUkFDRSUyMiUwQSUyRiUyRiU3QyUyMGZpbHRlciUyMGlzTm90TnVsbCh0cmFjZV9pZCklMEElMkYlMkYlN0MlMjBmaWx0ZXIlMjBtYXRjaGVzUGhyYXNlKGNvbnRlbnQlMkMlMjAlMjJzYWx0JTIyKSUwQSUyRiUyRiU3QyUyMGZpbHRlciUyMG1hdGNoZXNQaHJhc2UoY29udGVudCUyQyUyMCUyMnNwYW4lMjIpJTBBJTJGJTJGJTdDJTIwZmlsdGVyJTIwbWF0Y2hlc1BocmFzZShjb250ZW50JTJDJTIwJTIyZXdoLWtvbmctZ2F0ZXdheS1xYSUyMiklMjAlMEElMkYlMkYlN0MlMjBmaWx0ZXIlMjBtYXRjaGVzUGhyYXNlKGNvbnRlbnQlMkMlMjAlMjJodHRwLWxvZyUyMHBsdWdpbiUyMiklMEElMkYlMkYlN0MlMjBmaWx0ZXIlMjBtYXRjaGVzUGhyYXNlKGNvbnRlbnQlMkMlMjAlMjJlaWktaHR0cC1sb2ctZ2xvYmFsLXBsdWdpbiUyMiklMEElMkYlMkYlN0MlMjBmaWx0ZXIlMjBtYXRjaGVzUGhyYXNlKGNvbnRlbnQlMkMlMjAlMjJyZXF1ZXN0LWlkJTIyKSUyMCUwQSUyRiUyRiU3QyUyIGZpbHRlciUyMGlzTnVsbChjb250YWluZXJfbmFtZSklMEElN0MlMjBzb3J0JTIwdGltZXN0YW1wJTIwZGVzYw==" target="_blank" style="display:inline-block;margin-top:0.5em;padding:0.5em 1em;background:#0078d4;color:#fff;border-radius:6px;text-decoration:none;font-weight:600;">View Logs</a>
  </div>
  <div style="flex: 1; min-width: 260px; background: #f8fafc; border-radius: 14px; box-shadow: 0 2px 8px #e0e0e0; padding: 1.5rem; text-align: center;">
    <img src="https://img.icons8.com/color/48/000000/services.png" alt="Services" style="display:block;margin:0 auto 0.5em;"/>
    <h3 style="color:#2a5bd7;">Services</h3>
    <a href="https://ualpre.apps.dynatrace.com/ui/apps/dynatrace.classic.services/ui/services?gtf=-2h&gf=all&sorting=name%3Basc&filter=NON_DATABASE_SERVICE-NAME%3Dexe-kong-gateway" target="_blank" style="display:inline-block;margin-top:0.5em;padding:0.5em 1em;background:#0078d4;color:#fff;border-radius:6px;text-decoration:none;font-weight:600;">View Services</a>
  </div>
  <div style="flex: 1; min-width: 260px; background: #f8fafc; border-radius: 14px; box-shadow: 0 2px 8px #e0e0e0; padding: 1.5rem; text-align: center;">
    <img src="https://img.icons8.com/color/48/000000/combo-chart.png" alt="Metrics" style="display:block;margin:0 auto 0.5em;"/>
    <h3 style="color:#2a5bd7;">Kong Metrics</h3>
    <a href="https://ualpre.apps.dynatrace.com/ui/apps/dynatrace.classic.metrics/ui/metrics?gtf=-2h&gf=all&filters=text%3Dkong" target="_blank" style="display:inline-block;margin-top:0.5em;padding:0.5em 1em;background:#0078d4;color:#fff;border-radius:6px;text-decoration:none;font-weight:600;">Browse Metrics</a>
  </div>
  <div style="flex: 1; min-width: 260px; background: #f8fafc; border-radius: 14px; box-shadow: 0 2px 8px #e0e0e0; padding: 1.5rem; text-align: center;">
    <img src="https://img.icons8.com/color/48/000000/kubernetes.png" alt="EKS" style="display:block;margin:0 auto 0.5em;"/>
    <h3 style="color:#2a5bd7;">EKS</h3>
    <a href="https://ualpre.apps.dynatrace.com/ui/apps/dynatrace.classic.kubernetes/ui/entity/list/KUBERNETES_CLUSTER?gtf=-2h&gf=all&sessionId=1ah1GcuIcz-2-KEA" target="_blank" style="display:inline-block;margin-top:0.5em;padding:0.5em 1em;background:#0078d4;color:#fff;border-radius:6px;text-decoration:none;font-weight:600;">View EKS Cluster</a>
    <br>
    <a href="https://ualpre.apps.dynatrace.com/ui/document/v0/#share=2199784c-43c5-4464-8698-7d1c06889580" target="_blank" style="display:inline-block;margin-top:0.5em;padding:0.5em 1em;background:#00bfae;color:#fff;border-radius:6px;text-decoration:none;font-weight:600;">EKS Notebook</a>
  </div>
  <div style="flex: 1; min-width: 260px; background: #f8fafc; border-radius: 14px; box-shadow: 0 2px 8px #e0e0e0; padding: 1.5rem; text-align: center;">
    <img src="https://cdn.jsdelivr.net/gh/twitter/twemoji@14.0.2/assets/svg/1f6e2.svg" alt="ECS" style="display:block;margin:0 auto 0.5em;width:48px;height:48px;"/>
    <h3 style="color:#2a5bd7;">ECS Notebook</h3>
    <a href="https://ualpre.apps.dynatrace.com/ui/document/v0/#share=d1fed2f6-5cfc-4e87-8acc-57fa4c4e3dc6" target="_blank" style="display:inline-block;margin-top:0.5em;padding:0.5em 1em;background:#00bfae;color:#fff;border-radius:6px;text-decoration:none;font-weight:600;">Open ECS Notebook</a>
  </div>
</div>

---

## More Dynatrace Query Examples

For additional Dynatrace query examples and completeness validation logs, visit the following resource:

- [Kong Observability Validation Log](https://united-dt.atlassian.net/wiki/spaces/KE/pages/1985085620/Kong+Observability+Completeness+Validation+Log)

This page contains sample queries, troubleshooting tips, and validation steps to help you explore and validate Kong Gateway observability data in Dynatrace.
