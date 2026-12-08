# Indicative PCI DSS 4.0.1 / RBI crosswalk
This is not a compliance determination. Confirm PCI scope, payment role and CDE boundaries with a QSA. Confirm RBI applicability against FinServ Digital's legal entity and regulated-entity category with compliance counsel.

| Control domain | Platform measures | PCI DSS 4.0.1 family (indicative) | RBI topic (indicative) | Evidence |
|---|---|---|---|---|
| Network segmentation | CNI-enforced default-deny policies, firewalls, tested CDE boundary | 1 | Network management/security | diagrams, rules, segmentation tests |
| Secure configuration | restricted Pod Security, Kyverno, hardened nodes | 2 | Secure configuration | baseline/drift reports |
| Data protection | encryption, tokenization, KMS/HSM key lifecycle | 3, 4 | data protection/cryptography | key inventory, rotation, TLS tests |
| Vulnerability management | Trivy, patch SLAs, penetration tests | 5, 6, 11 | application lifecycle, patch/vulnerability management | scans, tickets, retests |
| Access control | IdP groups, least-privilege RBAC, MFA, JIT | 7, 8 | user access control/management | access reviews, RBAC exports |
| Logging | audit logs, Falco, Prometheus/Loki/SIEM | 10 | audit logging and monitoring | retention config, alert tests |
| Incident response | playbook, evidence handling, exercises | 12 | incident response/recovery | exercise reports, incident records |
| Third parties/resilience | supplier reviews, DR, backup restore tests | 12 | outsourcing risk, BCP/DR | due diligence, DR tests |

PCI DSS families: 1 network security controls; 2 secure configurations; 3 stored account data; 4 transmission cryptography; 5 malware protection; 6 secure systems/software; 7 need-to-know access; 8 identification/authentication; 9 physical access; 10 logging/monitoring; 11 security testing; 12 organizational security program.

Kubernetes cannot satisfy physical security, governance, personnel, vendor, payment application and all data lifecycle controls by itself. Evidence must come from the real environment. RBI Master Direction on IT Governance, Risk, Controls and Assurance Practices (2023) applies to specified regulated entity classes; other RBI directions may apply depending on the business model.
