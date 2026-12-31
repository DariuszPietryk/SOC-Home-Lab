# Current documented architecture

[Home](../../README.md) · [Inventory](../inventory.md) · [Network paths](../network-policy.md)

**Updated: 31 December 2026; latest recorded results: 29 December.** I keep infrastructure on Proxmox, endpoints/emulation on VMware, AI work on a dedicated Ubuntu host and wake/shutdown management on a Raspberry Pi.

![Host and service placement](current-topology.svg)

## Service placement

| Host | Current workloads |
|---|---|
| Proxmox | DC01 (100), Wazuh (110), SOAR/IRIS/guard/retry (120), Velociraptor (140) |
| iMac / VMware Fusion | WIN11-SOC, Ubuntu target and Caldera |
| DARO-AI | Ollama, Open WebUI, authenticated gateway, ADK work, discovery/queue/investigation services |
| Raspberry Pi 3 B+ | Tailscale, UpSnap and restricted management operations |

Ollama is no longer a Proxmox/VMware guest in the current record. VM 130 was retired. Both Windows 11 and Ubuntu are AD members. Ubuntu's Wazuh collection is still unverified.

## Detection, triage and investigation

```mermaid
flowchart TD
  E["Windows / DC events"] --> W["Wazuh rules and archives"]
  L["Linux marker test"] --> W
  W -->|"Selected rules; verified HTTPS"| S["Shuffle normalisation"]
  S --> G["Ingestion guard and duplicate state"]
  G --> I["IRIS original alert and observables"]
  I --> V1["V1 gateway triage"]
  V1 -->|"Update same alert"| I
  I --> R["AI-pending recovery worker"]
  R --> V1
  I -->|"Read-only discovery"| Q["Durable investigation queue"]
  Q --> B["Scoped Python evidence collection"]
  W -->|"Restricted APIs / historical alerts"| B
  B --> V2["V2 structured model report"]
  V2 --> F["Local evidence bundle and report"]
  F --> H["Analyst review"]
```

The automated V2 path collects evidence deterministically before asking the model for a report. Separately, an interactive ADK orchestrator was tested with triage, endpoint and correlation tools. Neither path establishes operational MCP integration or automatic response.

## Verified paths and boundaries

| Path | Recorded result |
|---|---|
| Windows / Ubuntu ↔ DC01 | Domain integration and normal-user authentication verified |
| WIN11-SOC / DC01 → Wazuh | Active agents and selected event/detection tests |
| Wazuh → Shuffle → guard → IRIS | Live selected alerts; duplicate and restart tests; original evidence preserved |
| IRIS pending alert → recovery → gateway | Existing alert recovered after an AI outage |
| AI host → IRIS / Wazuh API | Separate restricted read identities and TLS checks |
| AI host → Indexer | Dedicated forwarding-only SSH identity, document restrictions, bounded search and pinned TLS compatibility policy |
| WIN11-SOC → Velociraptor | Enrolment and manual process collection |
| Analyst → dashboards | Loopback SSH forwards, private service trust and application login |
| Pi → physical hosts | Reported Wake-on-LAN and restricted graceful shutdown; complete cold-start chain unverified |

## Network and access caveats

The recorded working physical baseline places iMac, Proxmox and AI lab adapters on VLAN 122. Proxmox management uses `vmbr0`; service guests use `vmbr1`. The AI host has a separate connected interface for updates. No default lab-interface route and a successful ping do not prove full isolation or absence of forwarding.

Caldera retained a management path needed by startup after a later adapter test. The dedicated bridge still shares the physical lab environment with the iMac's adapter. IPv6, temporary adapters, Docker forwarding and home/management deny paths need explicit tests before broader emulation. The [future design](../planned-design/README.md) keeps the analysis range and response controls clearly pending.
