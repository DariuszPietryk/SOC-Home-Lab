# Planned architecture and next milestones

[Home](../../README.md) · [Current architecture](../current/README.md)

**Updated: 31 December 2026.** The November VMware AI proposal was superseded by a dedicated physical GPU host. Live guarded ingestion and queued investigations are now documented as working. The remaining work is about evidence quality, controlled response and reliable operation.

| Next change | Intended benefit | Completion condition |
|---|---|---|
| ProcessGuid-based Wazuh correlation | Combine validated process/file/network activity | Reconciled rule IDs, positive/negative tests, live rule matches and deliberate forwarding changes |
| V2 report publishing | Put reviewed investigation output beside the IRIS alert/case | Separate controlled writer, safe updates and verified stored report |
| MCP and Velociraptor integration | Retrieve deeper endpoint evidence | Working protocol/tools, restricted identity, bounded collection and audited results |
| Human-approved response | Test containment and AD test-account actions | Explicit approval/target checks, execution audit, success verification and rollback |
| Better risk context | Address underweighted privilege, time and asset context | Defined baseline/timezone plus measured evaluation of supported findings |
| Outage/backlog recovery | Preserve alerts/jobs through delivery and service outages | Tested Shuffle/IRIS outages, reconciliation limits, lease/crash boundaries and alerting |
| Compliant Indexer PKI | Remove the legacy strict-format compatibility exception | Trusted replacement CA/certificates, approved pin transition and negative tests |
| Dedicated analysis range | Keep future autonomous testing away from the iMac and management | Independently enforced allow/deny paths, no host/shared-service access and reviewed recovery |
| Full remote cold startup | Repeatable remote demonstration readiness | Verified iMac VPN/wake, Windows startup and full dependency checks after shutdown |

CyberChef, Strix, Nuclei, garak and an internet-simulation sandbox were discussed but are not installed milestones in the reviewed record. A screenshot or planned diagram is not deployment evidence.

No model verdict alone authorises closure or response. DC01 and real administrative accounts are protected from containment tests. Dedicated test identities and a verified recovery path are prerequisites for the future response work.
