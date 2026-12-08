# Developer onboarding
1. Request manager/service-owner approval and corporate SSO + MFA access.
2. Receive namespace-scoped IdP group; production access is time-bound/JIT; no shared admin accounts.
3. Review service ownership, threat model, data classification and approved dependency matrix.
4. Run tests, lint, dependency and secret scans locally; never commit credentials or customer/payment data.
5. Build non-root container with read-only root filesystem; define requests/limits and probes.
6. PR pipeline scans source/image, generates SBOM; protected main pipeline pushes immutable digest and signs it using OIDC-backed identity.
7. Admission verifies image signature/provenance; deployment uses protected environment approval.
8. Retrieve runtime secrets from Vault using workload identity and short-lived leases.
9. Emit structured logs and RED metrics; never log PAN/SAD/CVV/PIN, bearer tokens or raw identifiers.
10. Document network dependencies and request NetworkPolicy changes through reviewed code.
Production checklist: owner/classification; threat model; scans passed; SBOM retained; signed digest; Vault policy; network flows tested; HPA load-tested; alerts/rollback verified.
