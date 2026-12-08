# Decisions required before production
- Cloud/provider, region, managed Kubernetes service and private control-plane topology.
- Legal entity type and exact RBI directions applicable.
- PCI role, card-data flows, CDE scope and QSA-approved segmentation.
- Actual inventory/dependencies/ports/data classification for all 20 microservices.
- Baseline peak RPS, 5× target duration, latency SLOs, DB capacity and queue limits.
- RTO/RPO, DR topology, immutable backups and restore objectives.
- Enterprise IdP, MFA, PAM, SIEM, ticketing and on-call integrations.
- KMS/HSM, Vault HA/storage/auto-unseal, key custody and audit retention.
- Registry, OIDC identity, signing/provenance and admission policy.
- Data residency, privacy, retention, tokenization and encryption requirements.

The RBAC and NetworkPolicy samples are intentionally partial. Extend roles for every engineering persona and namespace. Network policies must reflect the approved 20-service dependency matrix. CI registry authentication, image push, signing and deploy require provider-specific OIDC integration.
