# Kong Certificates & SNI Configuration

Configure certificates and Server Name Indication (SNI) mappings for secure connections.

## Example
```hcl
certificates = {
  "httpbin-cert" = {
    cert_secret_arn = "arn:aws:secretsmanager:us-east-1:123456789012:secret:httpbin-cert-abc123"
    key_secret_arn  = "arn:aws:secretsmanager:us-east-1:123456789012:secret:httpbin-key-def456"
  }
}

snis = [
  {
    name             = "httpbin.example.com"
    certificate_name = "httpbin-cert"
  }
]
```

## Certificate Configuration
- `cert_secret_arn`: ARN for certificate in AWS Secrets Manager.
- `key_secret_arn`: ARN for private key in AWS Secrets Manager.

## SNI Configuration
- `name`: Hostname for SNI-based routing.
- `certificate_name`: Reference to the certificate above.

## Best Practices
- Store secrets securely in AWS Secrets Manager.
- Use SNI for multi-domain SSL/TLS.
