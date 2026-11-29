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
