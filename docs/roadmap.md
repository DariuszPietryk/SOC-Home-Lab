# Roadmap

[Home](../README.md) · [Current status](current-deployment.md)

## Completed recorded milestones

- [x] Proxmox/VMware foundation, original encoded PowerShell detector and earlier real Linux-event forwarding.
- [x] Fresh DC build; Windows and Ubuntu domain integration; Windows failed-login/lockout tests.
- [x] Caldera training and later controlled Windows endpoint detection exercise.
- [x] Sysmon archive visibility, with later PowerShell file/network telemetry verified in the manager archive.
- [x] Dedicated physical AI host, Open WebUI, dual-GPU tests and dedicated model SSD; old Proxmox Ollama VM retired.
- [x] Core startup/tunnel improvements, private PKI and reported Pi-based wake/shutdown management.
- [x] Evidence-first IRIS ingestion, deterministic severity and native assets/observables even with AI offline.
- [x] Persistent ingestion guard, concurrent duplicate test, live HTTPS and bounded AI enrichment recovery.
- [x] Restricted evidence readers, interactive ADK specialist/orchestrator tests and historical authentication pivots.
- [x] Scoped investigation plan, durable queue, discovery/worker timers and local report demonstration.
- [x] Velociraptor server, Windows client and first manual process collection.

## Current detection work

- [ ] Reconcile occupied/reserved IDs before adopting proposed `100103`-`100105` detectors.
- [ ] Complete the same-user, same-payload encoded/plain control retest.
- [ ] Build/test process/file/network correlation using endpoint, ProcessGuid and bounded time.
- [ ] Test cross-host/PID reuse, event order, timeouts and benign lookalikes.
- [ ] Validate alert levels and explicitly add approved new rules to the current forwarding selector.

## Investigation and response

- [ ] Fix MCP deep investigation and add narrowly scoped Velociraptor evidence tools.
- [ ] Add evidence-backed privilege, asset and time-of-week context; define working-hours baseline/timezone.
- [ ] Evaluate unsupported MITRE mappings, fabricated evidence and missing-data behaviour.
- [ ] Publish V2 reports to IRIS through a separately controlled writer; verify actual stored output.
- [ ] Complete a documented case-escalation demonstration.
- [ ] Implement human-approved test-account containment and restore with target validation/audit.
- [ ] Implement endpoint isolation/release and verify telemetry plus recovery.

## Reliability, access and storage

- [ ] Test actual Shuffle/IRIS delivery outages and discovery/backlog recovery.
- [ ] Test queue lease expiry, crash boundaries, retry exhaustion and orphaned reports.
- [ ] Improve protection against concurrent analyst changes in the AI retry path.
- [ ] Validate severity boundaries; the earlier prototype accepted 16 although Wazuh's scale ends at 15.
- [ ] Replace the legacy Indexer CA compatibility exception; confirm wrong-pin rejection.
- [ ] Independently verify Indexer write/delete denial using a safe test plan.
- [ ] Review signing-key custody and temporary signing copies used during certificate repair.
- [ ] Test complete remote cold start, iMac VPN reliability and Windows automatic startup.
- [ ] Review Caldera management access, temporary adapters, IPv6 and intended deny paths.
- [ ] Verify Ubuntu Wazuh enrolment and Linux authentication telemetry.
- [ ] Monitor archives, queue/report retention and Proxmox root-versus-VM storage.

## Later ideas

An isolated analysis range, deterministic decoding service/CyberChef, lightweight vulnerability scanning, Strix and garak remain proposals. Introduce them only with defined scope and measurable tests. A full command suite, central SSO and a 64 GB iMac configuration are not completed milestones.
