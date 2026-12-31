# Hardware, VMs and service inventory

[Home](../README.md) · [Topology](current/README.md)

**Updated: 31 December 2026. Recorded environment through 29 December.** This is a documented inventory, not a live resource or availability audit. There are seven current VM roles, a dedicated physical AI host and a physical management Pi.

## Physical hosts

| Host | Role | Latest documented state |
|---|---|---|
| BOSGAME mini PC / Proxmox | Infrastructure, SIEM, SOAR and DFIR | Ryzen 5 3550H, 4 cores/8 threads; 32 GB RAM; 512 GB-class NVMe |
| Intel iMac, 2019, six-core i5 | Analyst workstation and VMware guests | 40 GB RAM last verified; the ordered 64 GB upgrade is still not confirmed installed |
| Dedicated Ubuntu DARO-AI | Local inference and investigations | RTX 4060 Ti 16 GB + RTX 3060 12 GB; 1000 W PSU reported; 512 GB system NVMe and 1 TB Crucial MX500 data SSD |
| Raspberry Pi 3 Model B+ | Remote management | Tailscale, UpSnap, private HTTPS and restricted wake/shutdown configuration reported working |
| TP-Link ER605 and dedicated Ethernet adapters | Physical lab connectivity | iMac port 2, Proxmox port 3 and AI host port 5 on the recorded VLAN 122 baseline; port 4 management |
| Personal router / NAS | Outside emulation scope | Private management/storage details omitted; not attack targets |

The AI host's CPU and system RAM were not captured in the reviewed records. Combined GPU capacity does not form one physically unified memory pool. I have not invented the missing specifications.

## Proxmox VMs

| ID / VM | Guest and services | Last documented allocation | Recorded status |
|---|---|---|---|
| 100 - DC01 | Windows Server 2025, AD DS/DNS, Wazuh agent | 2 vCPU; 5 GB reported in the later inventory; 80 GB disk | Windows/Linux domain integration and Windows identity tests working; earlier allocation was 6144 MiB |
| 110 - Wazuh SIEM | Ubuntu, manager/indexer/dashboard/Filebeat | 3 vCPU; 8 GB RAM; 120 GB disk in the later inventory | Windows/DC monitoring, archives and selected live forwarding verified; API record reports 4.14.9 rc2 |
| 120 - SOAR | Ubuntu, Shuffle, IRIS 2.4.29, ingestion guard, AI retry | 2 vCPU; 7008 MiB RAM last shown; 80 GB disk | Guarded ingestion, duplicate checks, AI-independent enrichment and scheduled retry demonstrated |
| 140 - Velociraptor DFIR | Ubuntu, Velociraptor 0.77.6 | 2 vCPU; 4096 MiB RAM; 40 GiB disk provisioned | Server running, WIN11-SOC enrolled and manual process collection completed |

Allocations mix the units used in the original records; they are not measurements of current consumption. IRIS, the guard and retry worker share VM 120. Velociraptor's initially smaller root filesystem was expanded into free guest LVM space.

## VMware Fusion VMs

| VM | Role | Latest documented result |
|---|---|---|
| WIN11-SOC | Domain-joined Windows 11, Sysmon, Wazuh, Caldera test target and Velociraptor client | Detection and full investigation demonstration; forensic enrolment; focused network/file telemetry verified |
| UBUNTUTARGET | Domain-joined Linux member and training target | realmd/SSSD, AD user/groups, login and home creation verified; Wazuh enrolment still unverified |
| MITRE Caldera | Authorised emulation and training | Earlier blue response exercise and December harmless Windows ability; VMware-hosted throughout |

Fusion was reported upgraded to Professional 26H2, build 25993742, with VM registrations retained. That is a recorded version, not a statement about the latest available release. Caldera's management and dedicated lab adapters need continued review; the later startup fix required management connectivity. Complete isolation is not established by this inventory.

## AI host services

| Service | Purpose / observed state |
|---|---|
| Ollama | Local backend; later restricted to loopback; model data moved to `/srv/daro-ai/models` on the ext4 SSD |
| Open WebUI | Interactive local models and knowledge; confirmed deployed in December |
| DARO gateway | Authenticated HTTPS access to the approved V1 SOC model |
| DARO V1 | `daro-soc:latest`, recorded Foundation-Sec 8B profile, used by initial live triage |
| DARO V2 | Recorded `qwen3.6:27b`; interactive ADK specialists and automated bounded report generation |
| Discovery / queue / investigator | Read-only IRIS discovery, persistent SQLite jobs and local evidence/report files |
| Indexer link | Dedicated restricted SSH forwarding service for historical evidence retrieval |

General assistant, teaching and development model profiles were also tested. They do not establish additional security permissions or separate physical agents. Private knowledge sources and model configuration exports are excluded.

## Retired and planned

Old Proxmox Ollama VM 130 was removed after the physical AI host took over. The earlier proposed VMware AI move was superseded. Old VMware server/service/recovery copies are not counted as current roles and should remain off unless deliberately restored.

MCP deep investigation, automated report write-back, account remediation, endpoint containment and an isolated analysis sandbox remain future work. CyberChef, Strix, Nuclei and garak were discussed; installation is not recorded. Do not list them as deployed tools.
