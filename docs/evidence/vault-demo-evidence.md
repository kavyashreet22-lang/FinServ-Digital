# FinServ Digital - HashiCorp Vault Demo Evidence

## Environment
- Vault version: 2.2.2
- Deployment: Docker development server
- Storage: In-memory
- Secrets engine: KV version 2

## Implemented
1. Enabled KV v2 at `kv/`.
2. Stored a demo payment API secret at `kv/prod/payments/payment-api`.
3. Created a `payment-api` policy with read-only access.
4. Created a restricted service token with a 1-hour TTL.

## Access Control Tests

| Test | Expected | Observed |
|---|---|---|
| Read payment API secret | Allow | PASS |
| Read account API secret | Deny | PASS (403 permission denied) |

## Security Notes
- The payment API token does not have root privileges.
- The token is restricted to its designated secret path.
- The root token and service token are demo-only credentials.
- Development mode uses in-memory storage and HTTP.
- This setup is for local demonstration only, not production deployment.
- Production deployment requires TLS, persistent storage, Kubernetes authentication, audit logging, and appropriate key management.

## Compliance Note
This demonstrates selected secrets-management and access-control concepts. It does not establish PCI DSS or RBI compliance.
