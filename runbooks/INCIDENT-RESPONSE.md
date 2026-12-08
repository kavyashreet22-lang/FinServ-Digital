# Incident response playbook
## Severity
SEV-1: CDE compromise/data exposure, privileged credential compromise, cluster compromise or material outage. SEV-2: active exploit, critical workload compromise, Vault outage or sustained payment degradation. SEV-3: contained suspicious activity. SEV-4: informational drift.

## Roles
Incident Commander, Security Lead, Platform Lead, Application Owner, Compliance/Legal, Communications Lead and Evidence Custodian.

## First 15 minutes
1. Declare severity; page IC/SOC; open incident record and record UTC timestamps.
2. Preserve Kubernetes/cloud audit logs, Vault audit logs, Falco events, CI provenance and network telemetry.
3. Identify namespaces, workloads, identities, image digests, nodes and affected data flows.
4. Avoid deleting pods/nodes before evidence capture unless containment requires it.
5. Compliance/Legal assesses PCI, RBI, contractual and privacy notification duties.

## Containment
Revoke compromised IdP sessions; rotate affected Vault leases/credentials; quarantine image digests; block compromised CI identities; isolate affected workloads with reviewed network controls. Do not disable audit logging or destroy evidence.

## Eradication/recovery
Rebuild from trusted signed images and reviewed IaC; rotate keys/certs/credentials; restore from verified backups; reconcile payment ledger/transaction integrity; resume traffic gradually with heightened monitoring and business approval.

## Closure
Complete timeline/root cause, evidence chain of custody, notification assessment, corrective actions and lessons learned. Tabletop scenarios: leaked CI token, lateral movement from payments, Vault sealed/audit sink outage, critical image CVE during peak, region/AZ failure.
