# Current deployment and validation status

[Home](../README.md) · [Inventory](../architecture/inventory.md) · [December comparison](december-review.md)

**Updated: 31 December 2026. Latest recorded results: 29 December.** These are dated lab observations, not live service checks made during this repository update.

| Area | What I have validated in the records | Still open |
|---|---|---|
| Identity | Proxmox DC, AD DS/DNS; Windows and Ubuntu joins; Ubuntu AD login/groups/home creation | Broader policy/recovery tests; Ubuntu Wazuh enrolment |
| Operations | Core passwordless SSH/service startup, dashboard opening, private certificates; Pi wake/shutdown and RustDesk reported working | Complete unattended cold start, Windows auto-start, iMac VPN reliability; standalone `soc-stop` not established |
| AI hardware | Dedicated Ubuntu host, dual GPUs, VRAM tests and 1 TB model-storage migration | Longer stability/performance measurement; CPU/system RAM not recorded |
| Ingestion | Actual Wazuh inputs including `all_fields`; original evidence retained; live HTTPS; native assets/observables and independent severity | Broader schema/enum edge cases, optional-enrichment failure handling and delivery outages |
| Guard | Persistent duplicate state; eight concurrent requests created one alert; restart/full-startup checks | Broader crash/timeout and reconciliation coverage; no exactly-once guarantee |
| AI recovery | Existing pending alert recovered; bounded scheduled retry enabled/tested | Atomic analyst-update protection is limited by the IRIS API |
| V1 triage | Gateway model restriction, structured output and stored AI assessment | Unsupported evidence/ATT&CK conclusions still require review |
| Interactive V2 | ADK triage, endpoint and correlation agents; orchestrator made actual tool calls | MCP deep investigation not operational |
| Evidence access | Restricted IRIS/Wazuh identities, Indexer document filtering; denied administration and SSH misuse tests | Write/delete denial and wrong certificate-pin test not independently confirmed |
| Automated V2 | Validated scope, durable SQLite jobs, discovery/worker timers and saved evidence/report; one 90-second demonstration | Automatic report publication, completed IRIS case escalation, backlog/real-IRIS-outage tests |
| Velociraptor | VM 140, WIN11-SOC enrolment, manual process collection | DARO/MCP tools, quarantine/release and DC forensic deployment |
| Detection | `100101` positive retest; focused Sysmon 1/3/11 telemetry and archive receipt | Fully controlled same-user negative retest; proposed correlation rules not deployed |
| Response | Earlier Caldera blue-team training | Integrated endpoint containment, AD account actions and approval/recovery workflow not implemented |

## Important distinctions

- The November `TEST_ONLY` Python action is a retained historical prototype, not the current live triage flow.
- IRIS stores the original alert before AI analysis. V2 investigation output is currently stored locally.
- Interactive ADK delegation and the automated deterministic-collection/report path are different implementations.
- The Indexer client has a scoped legacy-CA compatibility exception with pinning; do not describe all TLS paths as identical or fully strict.
- The newest file/network events are in Wazuh archives without a recorded alert-producing rule. Collection is verified; automated correlation is not.
- The recorded forwarding selector is `100101,100102`, not every Wazuh alert.

## Scope of this update

I compared the November GitHub tree with the later project records. No live VM, rule, application database, network policy or secret was changed as part of this documentation branch. The local validation checks public files and reference examples; it does not rerun the recorded infrastructure tests.
