# Operations guide
Daily: review critical Falco findings, cluster health, HPA saturation, deployment failures and telemetry pipeline. Weekly: review high/critical CVEs, patch queues, backups and capacity. Monthly: review RBAC, Vault policies, NetworkPolicy changes, platform patching and alert coverage. Quarterly: access recertification, restore/DR test, segmentation validation and incident tabletop. Annually/after significant change: independent penetration test and formal scope/control assessment.

All production changes require peer review, change ticket, automated tests/security scans, service-owner approval and protected deployment environment. Emergency changes require retrospective review.

Capacity: measure baseline peak RPS, concurrency, payload, p95/p99, queue lag and DB connection use. Test 5× peak, node/AZ loss, downstream throttling and recovery. HPA scales pods, not nodes or databases; configure cluster autoscaler and downstream budgets.
