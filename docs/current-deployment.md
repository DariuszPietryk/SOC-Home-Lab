# Current deployment and validation status

[Home](../README.md) · [Inventory](../architecture/inventory.md)

**Updated: 29 November 2026.** These are dated observations from my lab work, not a live service-health dashboard.

| Area | What I have validated | Still open |
|---|---|---|
| Windows Server | Fresh Server 2025 installation on Proxmox VM 100; installed build/UBR and clean DISM/SFC checks | Ongoing maintenance and backup/recovery testing |
| Active Directory | AD DS/DNS, DC hostname, SYSVOL/NETLOGON; Windows and Ubuntu domain joins; ordinary-user authentication | Further GPO/audit exercises and a broader health baseline |
| Ubuntu identity | realmd/SSSD join, AD user/group lookup, password login, Servers OU placement and PAM home-directory creation/ownership | Wazuh agent enrollment and Linux security telemetry not yet verified |
| Windows monitoring | WIN11-SOC and DC01 both Active in Wazuh; DC authentication detections | Broader Windows audit coverage and correlated investigation exercises |
| Sysmon | Windows Event 1/5 searchable in `wazuh-archives-*`; rule `100101` alerts searchable in `wazuh-alerts-*` | Retention/storage policy and negative testing |
| Caldera | Linux agent/session work and the blue response exercise; successful response ability rows | A correlated Caldera → Wazuh detection/investigation case study |
| Shuffle + IRIS | Both applications running on VM 120 in the recorded check; synthetic alert stored through the IRIS API | Dynamic Windows alert forwarding to this new workflow and deduplication |
| Ollama | VM 130, small Qwen3 experiments and custom `soc-l1-analyst`; HTTP call from Shuffle returns a response | Active base-model metadata, evidence accuracy, performance and host migration |
| AI → IRIS | Simple model-name value stored; static note works | Full model-assessment serialization/validation remains unfinished |
| Latest Python action | Structured hardcoded `TEST_ONLY` result returned; `iris_note` variable selected | A full run proving the new Python note was stored in IRIS, then real model-output validation |

## Last confirmed workflow position

1. A synthetic Wazuh-shaped payload reaches the webhook.
2. The HTTP action calls Ollama using a fixed alert prompt.
3. Shuffle Tools returns hardcoded test data, including `auto_close_allowed: false`.
4. IRIS is configured to read that action's `message.iris_note`.
5. The final saved IRIS note after this mapping is the next verification step, not a completed result.

A previous webhook run completed the HTTP and IRIS API calls. Adding raw model JSON to the note caused HTTP 400; a plain note and later a simple dynamic model-name note worked. Proper JSON-safe transfer of a validated assessment remains open.

## Infrastructure boundaries

The mini PC has 32 GB installed. The iMac's last verified capacity is 40 GB; a 64 GB upgrade was ordered, not confirmed installed. Ollama still ran on Proxmox in the later integration tests despite the proposed move.

The local working network and SSH management paths are documented without operational addresses. A complete routed VLAN 121/122 policy and a comprehensive home-network deny test are not claimed. Temporary installation adapters were used during setup; their current state needs explicit revalidation.
