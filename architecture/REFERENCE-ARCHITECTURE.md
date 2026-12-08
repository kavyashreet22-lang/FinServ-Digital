# Reference architecture
Internet/partners → DDoS/WAF → API gateway/ingress (`platform`) → domain services (`payments`, `accounts`, `risk`) → private databases, tokenization and messaging. Vault supplies runtime secrets; telemetry flows to a restricted observability plane.

| Namespace | Purpose | Sensitivity |
|---|---|---|
| payments | payment orchestration/authorization/settlement | highest; CDE scope must be determined |
| accounts | customer/account lifecycle | confidential personal data |
| risk | fraud/risk/AML decisions | confidential regulated data |
| platform | ingress, Vault integration, telemetry/controllers | privileged shared plane |

Namespace isolation is not by itself PCI segmentation. Validate actual packet paths and segmentation tests. Build an approved dependency matrix for all 20 services before allowing east-west traffic.

Availability: at least three AZs where supported; topology spread, PDBs and probes; HPA for pods plus cluster autoscaler for nodes; explicit DB connection budgets and queue-based scaling. Test 5× measured baseline and AZ/node failures.
