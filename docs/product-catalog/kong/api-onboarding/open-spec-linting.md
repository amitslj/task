# OpenAPI Spec Linting in Kong Gateway Pipeline

Automated linting for OpenAPI specs ensures quality before deployment. Integrated with Terraform and Inso CLI.

## Workflow
- Extract `oas_file_name` and `publish_to_portal` from tfvars.
- If `publish_to_portal=true` and spec file exists, run linting.
- Use Inso CLI (`/usr/local/bin/inso`) to lint the spec.
- Output is written to a `.txt` file and uploaded to S3.

## S3 Bucket Details
- Bucket name: `{svc_app_ci}-{environment}-kongspeclinting-{region}-{account_id}`
- S3 key: `{svc_app_ci}-{file_name}-{build_id}-error.txt`

## Best Practices
- Always lint specs before publishing.
- Use S3 for traceability and audit.
- Follow naming conventions for buckets and keys.
