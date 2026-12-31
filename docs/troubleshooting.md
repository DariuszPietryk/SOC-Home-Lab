# Troubleshooting index

[Home](../README.md)

| Problem I encountered | Finding / next check | Detail |
|---|---|---|
| Server update UI and running revision disagree | Inspect actual build/UBR, package state and health; don't equate command success with clean health | [Windows case study](../labs/05-active-directory-detections/README.md) |
| Disk absent in Server setup | Compatible VirtIO SCSI driver was needed | [AD setup reference](build-guide/12-active-directory.md) |
| Hypervisor name differs from guest/DC name | Naming layers are independent; verify after promotion/rename | [AD case study](../labs/05-active-directory-detections/README.md) |
| Failed-login query shows no results | A success-only filter can exclude failures | [Identity tests](../labs/05-active-directory-detections/REPRODUCTION.md) |
| Notepad absent from alerts | Check local event, manager archive, Filebeat archives and correct data view | [Archive case study](../labs/06-sysmon-archive-visibility/README.md) |
| Experimental PowerShell rule has no live alerts | Actual matches were under existing rule `100101` | [Detection follow-up](../labs/01-encoded-powershell-detection/FOLLOW_UP_2026-11-27.md) |
| Duplicate address returns | Check merged Netplan and backup files still ending in `.yaml` | [Engineering notes](engineering-notes.md) |
| IRIS HTTP 400 | Inspect field types, timestamp, foreign-key reference and customer permissions; don't guess IDs | [Workflow case study](../labs/07-iris-ollama-triage/README.md) |
| Ollama request slow / cancelled | Check actual service log and units of HTTP timeout; distinguish service completion from client result | [Workflow checkpoints](build-guide/15-iris-ollama-workflow.md) |
| UI loads, Manx shell does not | UI and WebSocket service required separate forwards in the training setup | [Caldera access](build-guide/14-caldera-and-tunnels.md) |
| AI JSON breaks IRIS note | Plain/simple value worked; proper serialization and independent validation remain open | [Current stopping point](current-deployment.md) |

Raw logs, full configs, Docker environments and detailed identity events can contain secrets or operational identifiers. They are inspected locally and are not public troubleshooting attachments.

## December additions

| Symptom | Finding / next check |
|---|---|
| IRIS Compose name conflict | Reuse the existing project; inspect containers/volumes before recreating anything |
| Services running but dashboards unavailable | Check the iMac's local SSH listeners and actual forwarded ports |
| Startup works on a second attempt | Check dependencies/readiness and preserve the first failing stage; cold-start reliability is still open |
| AI model visible in WebUI but missing expected knowledge in API output | Workspace knowledge and direct Ollama requests are different paths |
| Shuffle reports success with HTTP 401 | Validate the actual HTTP status and parsed result, not only the wrapper |
| Live input fails after replay worked | Inspect the live `all_fields` envelope and compare inner/outer IDs |
| Native IRIS objects appear absent | Creation uses `alert_assets`/`alert_iocs`; inspect actual returned `assets`/`iocs` fields |
| Concurrent replays create records | Sequential lookup alone has a race; test the guard's persistent path and returned existing ID |
| Guard request hangs from a worker | Check Docker execution network, source allowlist and certificate validation in that runtime |
| New Python TLS client rejects the certificate | Inspect certificate/CA extensions; repair service PKI and document any tightly scoped compatibility exception |
| ADK command is missing | Activate the intended virtual environment before reinstalling software |
| Historical API data seems incomplete | Compare total matches, returned count, truncation, time scope and document references |
| New forensic host triggers an SSH key warning | Verify the new host identity at its console before replacing the old known-host entry |
| Velociraptor login succeeds but no organisation is accessible | Repair the intended account's organisation/role permissions |
| Velociraptor client connects to itself | Check the private client `server_urls`; `localhost` is relative to that endpoint |
| Sysmon file/network events absent | Inspect active configuration and generate a fresh benign event |
| Sysmon events present but alert search empty | Check the manager archive; collection can work without an alert-producing rule |

No raw troubleshooting logs, operational configuration or credentials are included here.
