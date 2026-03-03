# OpenID Connect Plugin

The OpenID Connect plugin enables authentication for Kong Gateway services using the OpenID Connect protocol. It supports various OAuth 2.0 flows, allowing you to secure APIs with identity providers such as Azure Entra, Ping, and OAM. Use this plugin when you need to enforce authentication and authorization for your APIs at the gateway level.

---

## Example Configurations

- **ENTRA CCF (Client Credentials Flow)**  
  Use when an application or service needs to authenticate itself to another API without involving a user. Ideal for automated or backend-to-backend service communication where only the service identity matters.

```hcl
{
  name             = "openid-connect"
  enabled          = true
  scope            = "service"
  openid_connect_config = {
    implementation_type = "EntraCcf"
  }
}
```

- **ENTRA PKCE (Authorization Code Flow)**  
  Use when authenticating real end-users via web or mobile applications. The PKCE (Proof Key for Code Exchange) flow ensures secure user login, prevents authorization code interception, and is suitable for public clients that cannot safely store a client secret.

```hcl
{
  name             = "openid-connect"
  enabled          = true
  scope            = "service"
  client_id_arn    = "clientid-arn"
  client_secret_arn = "clientsecret-arn"
  openid_connect_config = {
   implementation_type = "EntraPkce"
   redirect_uri = ["https://<DP_Host>/ROUTE_PATH"]
  }
}
```

- **PING CCF (Client Credentials Flow)**  
  Same use case as Entra CCF but for organizations using Ping as the identity provider. Enables secure machine-to-machine authentication.

```hcl
{
  name             = "openid-connect"
  enabled          = true
  scope            = "service"
  openid_connect_config = {
    implementation_type = "PingCcf"
    redirect_uri = "https://<DP_HOST>/serviceName"
  }
}
```

- **PING PKCE (Authorization Code Flow)**  
  Same use case as Entra PKCE but for Ping. Use for end-user authentication via client apps with enhanced security for public clients.

```hcl
{
  name             = "openid-connect"
  enabled          = true
  scope            = "service"
  client_id_arn    = "clientid-arn"
  client_secret_arn = "clientsecret-arn"
  openid_connect_config = {
   implementation_type = "PingPkce"
   redirect_uri = ["https://<DP_Host>/ROUTE_PATH"]
  }
}
```

---

## Configuration Parameters

| Parameter                | Required | Description |
|--------------------------|----------|-------------|
| `implementation_type`    | Yes      | See docs for allowed values |
| `issuer`                 | No       | Issuer URL |
| `issuers_allowed`        | No       | List of allowed issuers |
| `cache_tokens_salt`      | Yes      | Salt for token caching |
| `auth_methods`           | Yes      | Authentication methods |
| `bearer_token_param_type`| No       | Where to look for bearer token |
| `scopes`                 | No       | OAuth 2.0 scopes |
| `redirect_uri`           | No       | URI to redirect after authentication |
| `login_redirect_uri`     | No       | URI to redirect after login completion |
| `extra_jwks_uris`        | No       | Additional JWK Sets URIs |
| `ssl_verify`             | No       | Verify SSL certificates |
| `verify_signature`       | No       | Verify token signatures |
| `session_secret`         | No       | Secret for session cookie encryption |
| `session_cookie_name`    | No       | Name of the session cookie |
| `session_cookie_secure`  | No       | Secure flag on session cookie |
| `upstream_claim_names`   | No       | Adds upstream header claims and names |

---

## Upstream Header Claims

The `upstream_claim_names` parameter allows you to extract JWT claims from the authenticated token and forward them as HTTP headers to your upstream services.

**How it works:**

When you specify `upstream_claim_names` in your configuration, the module automatically:
1. Extracts the specified claims from the JWT token (only top-level claims are supported)
2. Converts them into Kong's `upstream_headers_claims` configuration
3. Generates corresponding header names in the format `x-kong-claims-{claim}` via `upstream_headers_names`

**Example:**
```hcl
openid_connect_config = {
  implementation_type    = "EntraCcf"
  upstream_claim_names   = ["sub", "email", "roles"]
}
```

This configuration will forward the following headers to your upstream service:
- `x-kong-claims-sub`: Contains the value of the `sub` claim
- `x-kong-claims-email`: Contains the value of the `email` claim
- `x-kong-claims-roles`: Contains the value of the `roles` claim

**Note:** Only top-level JWT claims are supported. Nested claims cannot be extracted using this feature.

---

## OpenID Connect Plugin entra Parameter

The `entra` parameter allows you to select the Entra environment for authentication, ensuring consistent environment settings and simplifying management across deployments.


**Example:**
```hcl
common = {
  env    = "dev"
  domain = "OperationsTechnology"
  app_ci = "DXO"
  region = "us-east-1"
  entra  = "global-test" # or "global"
}
```

### entra Parameter Usage
- Allowed values: `global-test` or `global`
- Default: If not provided, defaults to `global`
- Validation: Any other value will cause the configuration to fail

## Configuration Parameters

| Parameter                | Required | Description |
|--------------------------|----------|-------------|
| `entra`                  | Yes      | See entra Parameter Usage



---

[Back to Plugins Overview](kong-plugins-overview.md)
