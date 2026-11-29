# Intended network paths and management access

[Home](../README.md) · [Current architecture](current/README.md)

Actual addresses, domain names, device MACs and access credentials remain private. Public commands use symbolic placeholders. This is the intended permission set; it is not proof that every current rule was audited.

| Source | Destination | Intended purpose |
|---|---|---|
| Windows endpoint / DC / future Linux agent | Wazuh | Agent telemetry TCP 1514; enrollment TCP 1515 only as needed |
| Approved Windows client | DC01 | DNS, Kerberos and domain services required for joining/authentication; validate the full AD service set |
| Wazuh | Shuffle webhook | Actual private backend endpoint; a client loopback tunnel URL is not a server address |
| Shuffle | IRIS | Authenticated lab HTTPS API; customer-scoped integration permissions |
| Shuffle | Ollama | Lab API TCP 11434; restrict to the intended source rather than exposing it publicly |
| Authorised analyst | Lab services | SSH jump/tunnels with loopback-bound local listeners |
| Caldera | Authorised training target | Selected agent contact and exercise channels only |
| Lab workloads | Home / personal storage | Deny by policy except deliberate management/update paths; verify explicitly |

Proxmox `vmbr0` is the management path; `vmbr1` carries the lab. Shared VLAN connectivity is not a routing/security-boundary test. IPv6 and temporary adapters need the same review as IPv4.

The [SSH example](../configs/ssh/lab-tunnels.example) documents the two-forward Caldera/Manx pattern and a jump-host pattern. It contains no private endpoints, key material or live account names.
