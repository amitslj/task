# Kong Konnect AWS Vault Integration

## Overview

Kong Konnect supports integrating with **AWS Secrets Manager** via a *Vault* to securely retrieve sensitive configuration such as API keys, credentials, and certificates at runtime. This allows secrets to remain **outside of Kong configuration**, reducing exposure and improving security posture. Konnect vaults backed by AWS Secrets Manager are automatically created for you as part of our Konnect onboarding process within the 1-click pipeline. 

In our environment, Kong Konnect Gateways (data planes) authenticate to AWS using **IAM Roles**, not static AWS credentials. Because of this, access to secrets is controlled entirely through IAM policies attached to those roles.

## How the AWS Vault Works in Kong Konnect

1. **Kong Konnect Control Plane**
   - Is configured with an AWS Vault.
   - References secrets using a logical vault URI (for example: `vault://aws/...`).

2. **Kong Gateway Data Plane**
   - Runs in AWS and assumes an IAM role.
   - Uses AWS SDK credential resolution (IAM role → STS).
   - Fetches secrets directly from AWS Secrets Manager at runtime.

3. **AWS Secrets Manager**
   - Stores secrets securely.
   - Enforces access control via IAM policies.

Kong never stores secret values—only references to them. Secrets are never exposed to the Konnect SaaS platform directly rather they are retrieved and used by the dataplane containers within our environment. 

## IAM Role-Based Access Model

Our gateway data planes run using **dedicated IAM roles**. These roles have **strictly scoped permissions** to AWS Secrets Manager.

### Key Design Principle

> Gateways may only read secrets explicitly intended for Kong Gateway Dataplanes

To enforce this, IAM policies restrict access to secrets by **name prefix**.

## Required Secret Naming Convention

All secrets intended for use by Kong Konnect **must** be named with the following prefix:

```
konnectvault/*
```

### Examples

**Valid secret names**

```
konnectvault/db-password
konnectvault/oauth/client-secret
konnectvault/tls/private-key
```

**Invalid secret names**

```
db-password
kong/db-password
vault/db-password
```

## Why the Prefix Is Required

The IAM policy attached to the Kong Gateway data plane role only allows access to secrets that match this naming pattern. Due to WIZ policies we cannot allow access to all secret resources in a particular account and therefore we limit access to secrets created for Kong Konnect vault access only. This ensures security compliance while also allowing us to easily identify the secrets in a particular account that are used by your Kong gateway environment. 

### Example IAM Policy Snippet

```json
{
  "Effect": "Allow",
  "Action": [
    "secretsmanager:GetSecretValue",
    "secretsmanager:DescribeSecret"
  ],
  "Resource": "arn:aws:secretsmanager:*:*:secret:konnectvault/*"
}
```

This ensures:

* Kong gateways cannot read unrelated secrets
* Other applications’ secrets remain inaccessible
* Accidental or malicious access is prevented
* Auditing and governance are simplified

If a secret does **not** use the `konnectvault/*` prefix, Kong will receive an **AccessDenied** error when attempting to retrieve it. This will be visible in the logs for your gateway dataplane.

## Referencing Secrets in Kong

When configuring Kong entities (such as services or plugins), secrets are referenced via the AWS Vault.

Example:

```
vault://operationstechnology-dxo-dev-aws-vault/konnectvault/backend-token/token_value
```

## Vault Reference Breakdown

Each part of this reference has a specific meaning.

### `vault://`

- Indicates that the value is a **vault reference**, not a literal secret.
- Tells Kong to resolve the value at runtime using a configured vault provider.
- Prevents the secret value from being stored in Kong Konnect configuration or logs.

### `operationstechnology-dxo-dev-aws-vault`

- The **name of the AWS Vault** as configured in Kong Konnect.
- This vault defines:
  - Which vault provider is used (AWS Secrets Manager)
  - The AWS region
  - Authentication method (IAM role)
- Must exactly match the vault name configured in Konnect which will be %domain%-%gateway-appci%-%environment%-aws-vault

### `konnectvault/backend-token`

- The **name of the secret** in AWS Secrets Manager.
- Must follow the required naming convention:

```
konnectvault/*
```
- This prefix is required because the Kong Gateway IAM role is restricted to secrets matching this pattern due to security requirements. 

### `token_value`

- The **key within the secret** being retrieved.
- Required when the secret value is stored as a **JSON object**.
- Allows a single secret to contain multiple related values.

#### Example Secret Value in AWS Secrets Manager

```json
{
"token_value": "abc123xyz",
"expires_at": "2025-01-01"
}
```

## Common Failure Modes

| Symptom                     | Likely Cause                                 |
| --------------------------- | -------------------------------------------- |
| `AccessDeniedException`     | Secret name missing `konnectvault/*` prefix  |
| `ResourceNotFoundException` | Secret does not exist in AWS Secrets Manager |
| Plugin fails at runtime     | Gateway IAM role lacks required permissions  |

## Summary

* Kong Konnect integrates with **AWS Secrets Manager** using an AWS Vault
* Gateways authenticate using **IAM roles**, not static credentials
* IAM policies restrict access to secrets by **name prefix**.
* **All Kong secrets must be named `konnectvault/*`**
