# Network paths, identities and intended restrictions

[Home](../README.md) · [Current architecture](current/README.md) · [Inventory](inventory.md)

**Updated: 31 December 2026.** This maps documented paths and intended permissions. It is not a comprehensive live firewall audit. Actual addresses, domains, MACs, key fingerprints and access material remain private.

| Source | Destination | Purpose / state |
|---|---|---|
| WIN11-SOC / DC01 | Wazuh | Agent telemetry; both monitored in the record |
| Windows / Ubuntu domain members | DC01 | Required DNS, Kerberos and domain services; identity tests passed |
| Wazuh | Shuffle HTTPS webhook | Selected rules `100101,100102`; server-side destination and trusted CA, not an iMac loopback URL |
| Shuffle execution workers | Ingestion guard, HTTPS/9444 | Authenticated create-or-reuse operation; Docker source paths and allowlists were tested |
| Guard | IRIS HTTPS/8443 | Restricted integration identity, original alert creation and exact-source lookup |
| Shuffle / retry worker | AI gateway HTTPS/11435 | Authenticated approved-model triage; separate token from the guard and IRIS |
| AI gateway / Open WebUI | Ollama loopback/11434 | Local inference; direct unrestricted SOC-to-Ollama path superseded |
| DARO read tools | IRIS / Wazuh API/55000 | Dedicated read identities; endpoint and customer/source restrictions |
| DARO historical tool | Indexer through loopback/19200 SSH link | Read role plus document restrictions; chain/hostname validation and leaf pin with a scoped legacy-CA exception |
| WIN11-SOC | Velociraptor lab frontend/8000 | Enrolled forensic client |
| Analyst iMac | Loopback dashboards through SSH | Key-verified jump/tunnel access; Velociraptor GUI stays loopback on its VM |
| Pi / UpSnap | Approved physical hosts | Restricted wake and graceful shutdown; private management access |
| Caldera | Approved test endpoint | Selected, reviewed simulation only |
| Lab workloads | Home, personal storage and management | Deny except deliberate management/update paths; comprehensive verification remains open |

The AI network connection was moved to ER605 port 5 / VLAN 122. The recorded iMac and Proxmox ports are 2 and 3. Shared VLAN membership is not endpoint/server segmentation. Do not publish or assume a fully routed VLAN 121/122 policy based on that working baseline.

The [December SSH example](../configs/ssh/december-access.example) contains placeholders and loopback local listeners. Pin service identities privately; never replace host-key or certificate verification with blanket trust. The Indexer compatibility exception and the unconfirmed wrong-pin test are described in [guide 18](../docs/build-guide/18-daro-investigation.md).
