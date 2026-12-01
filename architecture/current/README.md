# Current documented architecture

[Home](../../README.md) · [Inventory](../inventory.md) · [Network policy](../network-policy.md)

**Updated: 29 November 2026.** I run the infrastructure on Proxmox and the endpoint/emulation VMs on VMware Fusion. The diagram separates validated test connections from the unfinished AI validation stage.

![Current SOC lab topology](current-topology.svg)

## Host placement

| Host | Workloads |
|---|---|
| Proxmox | DC01, Wazuh, Shuffle with cohosted IRIS, Ollama |
| VMware Fusion / iMac | Windows 11, Ubuntu target, Caldera |

Both Windows 11 and the Ubuntu target are domain members. Ubuntu's Linux identity integration is documented in the [join walkthrough](../../labs/05-active-directory-detections/LINUX_DOMAIN_JOIN.md); a Wazuh agent on that target has not yet been verified.

Ollama is still on Proxmox in the latest integration tests. The planned iMac move is not shown as completed.

## Observed paths

| Path | Recorded validation |
|---|---|
| Windows 11 ↔ DC01 | DNS discovery, domain join and domain-user sign-in |
| Ubuntu target ↔ DC01 | realmd/SSSD domain join; AD-user/group resolution, password authentication and automatic home creation |
| WIN11-SOC / DC01 → Wazuh | Both agents Active; endpoint and authentication telemetry |
| Windows Sysmon → archive pipeline | Manager JSON archives → Filebeat → indexer → Discover |
| Caldera / Linux target | Working agent/session checks and blue-team response ability results |
| Synthetic JSON → Shuffle → IRIS | API creation and visible test alert |
| Shuffle → Ollama | HTTP response to a fixed test prompt; CPU inference took about two minutes in one check |
| Simple Ollama field → IRIS | Model-name value visible in a test note |
| Python test result → IRIS | Mapping configured; final stored note not yet verified |

## Physical network baseline and access

The earlier working physical baseline used the iMac's dedicated lab Ethernet and the mini PC's separate lab Ethernet through switch ports 2/3, both untagged VLAN 122 with PVID 122. Proxmox management uses `vmbr0`; lab VMs use `vmbr1` in the recorded later setup.

SSH jump/tunnel access lets the iMac reach lab interfaces without publishing administration services. Examples contain loopback listeners and placeholders only. Caldera's UI and the Manx WebSocket needed separate forwards during training.

These facts do not establish comprehensive home-LAN isolation or working policy-controlled routing between VLAN 121 and 122. Temporary internet adapters used for downloads must be checked and removed/disconnected after use; the record is not a live adapter audit.

## Next architecture change

The [planned design](../planned-design/README.md) retains controlled segmentation and the AI-host move as future work. The next application milestone is safe handling of actual model output and a verified IRIS note, followed by dynamic Windows-event processing.
