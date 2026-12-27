# Vault Least-Privilege Access Evidence

Date: 2026-12-21
Project: FinServ Digital

## Implementation

* Started a local HashiCorp Vault development server.
* Bound Vault to localhost on port 8200.
* Enabled a KV v2 secrets engine at kv/.
* Created a demonstration Payment API secret.
* Created the payment-api-readonly policy.
* Issued a restricted Payment API token with a one-hour TTL.

## Access Policy

The Payment API policy grants read access to:

* kv/data/prod/payments/payment-api
* kv/metadata/prod/payments/payment-api

No write or delete capabilities are granted.

## Security Test Results

|Test|Expected|Observed|
|-|-|-|
|Read payment secret|Allowed|PASS|
|Write payment secret|Denied|PASS - HTTP 403|

## Security Outcome

The restricted token can read the Payment API secret but cannot modify it. This demonstrates least-privilege access control.

## Kubernetes Authentication and Integration

- Enabled Vault Kubernetes authentication.
- Configured the Kubernetes API endpoint and CA certificate.
- Created a dedicated Payment API service account.
- Configured the payment-api Vault role with a one-hour token TTL.
- Successfully authenticated using the Payment API service-account JWT.
- Verified that the Payment API could read its authorized secret.
- Verified that unauthorized write access was denied with HTTP 403.

## Environment Limitations

- Vault was demonstrated using a local development-mode server.
- Development-mode storage is in-memory and is not persistent.
- Production Vault high availability, durable storage, and operational hardening remain future work.
- This implementation is not a PCI DSS or RBI certification.
- No real credentials or Vault tokens are stored in this evidence file.
