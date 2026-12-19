# FinServ Digital — Hardened Kubernetes Platform
Reference implementation scaffold for 20 microservices, 2.4M active users, 180K daily transactions and a 5× peak-traffic design target.

**Compliance disclaimer:** This is not a certification or proof of PCI DSS Level 1 / RBI compliance. Actual compliance requires a scoped environment, operational evidence, testing, legal applicability review and independent assessment (including QSA assessment where applicable).

## Technology Stack

- **Container orchestration:** Kubernetes, Minikube
- **Network security:** Calico CNI, Kubernetes NetworkPolicies
- **Access control:** Kubernetes RBAC
- **Secrets management:** HashiCorp Vault (local development demo)
- **Runtime security:** Falco detection rules (runtime deployment pending)
- **CI/CD and scanning:** GitHub Actions workflow, Trivy vulnerability scanning and SBOM generation (successful pipeline validation pending)
- **Policy enforcement:** Kyverno (policy configured; FinServ workload validation pending)
- **Metrics and dashboards:** Prometheus, Grafana (configuration prepared)
- **Log management:** Grafana Loki, Grafana Alloy (configuration prepared)
- **Distributed tracing:** OpenTelemetry Collector, Grafana Tempo (configuration prepared)
- **Autoscaling:** Kubernetes HPA (manifest prepared; runtime testing pending)

**Implementation status:** Some components are configured or tested locally, while others remain deployment and validation work. Image signing with Cosign and identity-provider integration are planned enhancements, not completed features.

## Contents
- `architecture/`: topology and assumptions
- `kubernetes/`: namespaces, default-deny policies, RBAC, secure workload, HPA, Kyverno
- `vault/`: Kubernetes auth and least-privilege policy templates
- `falco/`: runtime detection rules
- `observability/`: telemetry configuration
- `.github/workflows/`: secure build/scan/SBOM pipeline template
- `compliance/`: PCI/RBI indicative crosswalk and evidence register
- `runbooks/`: incident response
- `docs/`: onboarding, operations, decisions and gaps

## Deploy safely
1. Use a disposable cluster first; configure a NetworkPolicy-enforcing CNI (e.g. Cilium or Calico).
2. Review and apply namespace and policy manifests.
3. Install Vault HA with TLS, KMS/HSM auto-unseal, audit devices and tested backup/restore. Configure Kubernetes auth per workload.
4. Install Falco and tune rules to your workloads.
5. Install Prometheus/Grafana/Loki/OpenTelemetry from maintained, pinned upstream charts/operators.
6. Replace sample images, labels, ports, endpoints, registry identity and all placeholders.
7. Test segmentation, RBAC, signing verification, restore, DR and 5× load before production.

## Production gates
Private control plane/nodes; hardened supported OS; etcd/disk/backup encryption; CDE scope and segmentation validation; mTLS where required; secrets rotation; immutable image digests and admission signature verification; multi-AZ capacity; PDBs/topology spread; audit retention; 24×7 incident escalation; independent penetration testing.

Daily volume does not establish peak RPS or capacity. Define baseline peak, 5× target, concurrency, latency SLOs, burst duration, queue depth and database limits. HPA alone does not scale nodes or databases.
