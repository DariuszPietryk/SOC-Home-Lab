# Planned architecture and integration milestones

[Home](../../README.md) · [Current topology](../current/README.md)

My next design work improves separation, resource headroom and the reliability of the triage path.

| Change | Intended benefit | Completion condition |
|---|---|---|
| Controlled endpoint/server routing | Explicit service permissions across lab zones | Tested allow/deny rules and retained management access |
| Move Ollama to VMware | Reduce pressure on the Proxmox host | Verified iMac capacity, deployed guest, transferred model configuration and successful Shuffle API retest |
| Deterministic evidence decoding | Inspect actual encoded PowerShell text | Base64/UTF-16LE decoding test without executing decoded content |
| Model-output validator | Reject malformed, contradictory or unsupported assessments | Tested parsing, schema/value/evidence checks and human-review failure path |
| Dynamic Wazuh → IRIS flow | Link actual detections to investigation records | New benign endpoint test correlated through all stages, with meaningful severity and deduplication |

The iMac's 64 GB upgrade and VMware AI deployment are not verified. CyberChef/Open WebUI and a dedicated GPU machine are not part of the deployed inventory. A browser CyberChef image is not assumed to provide a generic decoding REST API.

The latest Python node is a hardcoded smoke test. The safeguards above are planned behaviour, not currently implemented capabilities. No model verdict alone authorises closure or endpoint action.
