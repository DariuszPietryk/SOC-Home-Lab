# Hardware, VMs and service inventory

[Home](../README.md) · [Topology](current/README.md)

**Updated: 29 November 2026.** I now have seven documented VM roles across two hosts. Allocations below are last recorded values, not measurements of current consumption.

## Physical hosts

| Host / equipment | Role | Recorded state |
|---|---|---|
| BOSGAME mini PC / Proxmox | Infrastructure and automation | 32 GB RAM installed, two 16 GB modules; replaces the earlier 16 GB inventory |
| Intel iMac, 2019, six-core i5 | VMware endpoints and Caldera | 40 GB RAM last verified; 64 GB upgrade ordered but not confirmed installed |
| Managed TP-Link switch and dedicated adapters | Physical lab path between the hosts | Shared VLAN 122 baseline worked; exact live addressing and device identifiers omitted |
| ER605 | Intended routing and lab policy | Configuration/troubleshooting documented; complete routed segmentation not established here |
| Personal router / NAS | Outside emulation scope | Not attack targets; private management/storage details excluded |

## Proxmox VMs

| VM | Guest / services | Last recorded allocation | Status in this record |
|---|---|---|---|
| 100 — DC01 | Windows Server 2025; AD DS, DNS, Wazuh agent | 2 vCPU; 6144 MiB RAM; 80 GiB disk | Rebuilt directly on Proxmox; domain and monitoring tests passed |
| 110 — Wazuh SIEM | Ubuntu; manager, indexer, dashboard, Filebeat | 3 vCPU; 8192 MiB RAM | Windows endpoint/DC alerts and archive indexing validated |
| 120 — Shuffle SOAR | Ubuntu; Shuffle and separate DFIR-IRIS 2.4.29 Compose project | 2 vCPU recorded earlier; last allocation shown 7008 MiB | Both stacks ran together in the recorded check; 7168 MiB was the target, not the exact later displayed value |
| 130 — Ollama AI | Ubuntu; Ollama, Qwen3 trials, custom `soc-l1-analyst` | 2 vCPU; 4096 MiB RAM; 40 GiB disk | Used for the later Shuffle API tests; relocation remains planned |

IRIS is an application stack on VM 120. It is not an additional VM. CPU/model inference and combined service memory remain constraints; a host's high displayed VM memory use alone does not establish guest memory pressure.

## VMware Fusion VMs on the iMac

| VM | Purpose | Latest documented status |
|---|---|---|
| Windows 11 / WIN11-SOC | Domain-joined endpoint; Sysmon and Wazuh | Domain sign-in, rename/OU placement and event visibility validated |
| Ubuntu target / UBUNTUTARGET | Domain-joined Linux member and emulation/response target | realmd/SSSD join, AD-user authentication/group resolution, Servers OU placement and automatic home creation validated; lab SSH worked |
| MITRE Caldera | Training, emulation and response exercises | Agent/session work and blue response ability results recorded |

Ubuntu's domain integration is complete in the recorded tests; its Wazuh-agent enrollment and Linux security-event collection remain unverified. The [Ubuntu join walkthrough](../labs/05-active-directory-detections/LINUX_DOMAIN_JOIN.md) explains my setup and checks. Open WebUI was proposed; a completed deployment is not recorded. CyberChef was discussed and remains planned.

## Replaced and planned systems

The problematic Windows Server guest on VMware was superseded by a fresh Proxmox build; it was not successfully migrated as the final DC. Deletion of the old guest is not confirmed and it is not counted as an active role.

A VMware Ollama guest and 64 GB iMac configuration remain planned. Purchasing RAM and discussing allocation do not establish installation or migration.
