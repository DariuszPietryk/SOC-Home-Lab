# SOC Home Lab | Detection Engineering & AI-assisted Investigation

**Personal portfolio · In progress · Updated 31 December 2026**

I'm building a home SOC to practise detection engineering, investigation and security automation. This repository explains what I built, how I tested it, what failed and what I'm working on next. The latest documented lab results run through **29 December 2026**.

The lab brings together **Active Directory, Sysmon, Wazuh, MITRE Caldera, Shuffle, DFIR-IRIS, Velociraptor and local AI**. I use DARO as the name for my AI-assisted triage and investigation work. My goal is to preserve useful evidence, test detections and help an analyst investigate; findings still need human validation.

![Current lab host and service layout](architecture/current/current-topology.svg)

## What I've been working on

| Work | What I did | Recorded outcome |
|---|---|---|
| [Startup, access and PKI](labs/08-lab-startup-and-pki/README.md) | Improved SSH/service/tunnel startup, desktop launchers, private certificates and Pi-based management | Core passwordless startup and dashboard access worked; complete unattended cold startup still needs verification |
| [Resilient live ingestion](labs/09-resilient-live-ingestion/README.md) | Normalised real Wazuh events, added deterministic IRIS enrichment, an ingestion guard and AI retry worker | Eight concurrent requests created one alert; live HTTPS and AI-outage recovery demonstrated |
| [DARO V2 investigations](labs/10-daro-v2-investigation/README.md) | Built read-only investigation tools, tested ADK specialist agents and added scoped evidence collection, a queue and local reports | A controlled Caldera detection reached a saved investigation report in 90 seconds in one run |
| [Velociraptor DFIR](labs/11-velociraptor-dfir/README.md) | Added VM 140, configured roles, enrolled WIN11-SOC and collected process evidence | Server/client connectivity and first manual collection confirmed; DARO integration remains pending |
| [Process-level detection work](labs/12-process-guid-correlation/README.md) | Retested encoded PowerShell and added focused Sysmon network/file telemetry | Rule `100101` positive match and Events 1/3/11 in Wazuh archives verified; automated correlation rules are the next step |

**Where I am now:** the lab can detect selected activity, create an evidence-rich IRIS alert, add initial AI triage and discover/queue a separate read-only investigation. V2 reports are saved locally. Automated V2 report publication to IRIS, working MCP deep investigation, endpoint containment and AD account remediation are still unfinished.

My latest detection exercise is checking the telemetry needed for related PowerShell process, file and network activity. I verified the events and manually matched the process instance. The proposed correlation rules have not yet been deployed or validated.

[December comparison and evidence review](docs/december-review.md) · [Current status](docs/current-deployment.md) · [Roadmap](docs/roadmap.md)

## Environment

| Host | Current documented workloads | Notes |
|---|---|---|
| Proxmox mini PC - 32 GB RAM | DC01 (100), Wazuh (110), Shuffle/IRIS/guard/retry (120), Velociraptor (140) | Four current VM roles; old Ollama VM 130 removed |
| Intel iMac - VMware Fusion | WIN11-SOC, Ubuntu target and Caldera | Three active VM roles; Fusion upgraded; 40 GB RAM last verified, later capacity not confirmed |
| Dedicated Ubuntu AI host | Ollama, Open WebUI, DARO gateway, ADK work and queued investigations | RTX 4060 Ti 16 GB + RTX 3060 12 GB; dedicated 1 TB model SSD |
| Raspberry Pi 3 Model B+ | Tailscale, UpSnap, wake/shutdown management | Physical management controller |

Both Windows 11 and the Ubuntu target are domain joined. Ubuntu's AD authentication, groups and home creation are verified; its Wazuh-agent deployment remains unverified. IRIS and the guard are services on VM 120, not additional VMs.

[Full inventory](architecture/inventory.md) · [Architecture and data flow](architecture/current/README.md) · [Network paths](architecture/network-policy.md) · [Future design](architecture/planned-design/README.md)

## How to follow the build

I keep actual results in case studies and practical steps in the [build guides](docs/build-guide/README.md). Local values are entered privately. Public examples and tests use synthetic data.

| Stage | What I am learning | Start here |
|---|---|---|
| Infrastructure and access | VM placement, network paths, startup dependencies and TLS | [Operations guide](docs/build-guide/16-operations-and-pki.md) |
| Identity | Windows/Linux domain integration and authentication checks | [Domain setup](docs/build-guide/12-active-directory.md), [Ubuntu walkthrough](labs/05-active-directory-detections/LINUX_DOMAIN_JOIN.md) |
| Detection | Telemetry, rule inheritance, controls and archive-versus-alert visibility | [Current detection guide](docs/build-guide/20-process-correlation.md) |
| Ingestion and resilience | Preserve evidence, prevent duplicates and recover AI enrichment | [Ingestion guide](docs/build-guide/17-resilient-ingestion.md) |
| Investigation | Read-only access, bounded evidence, durable jobs and report review | [Investigation guide](docs/build-guide/18-daro-investigation.md), [demonstration](labs/10-daro-v2-investigation/DEMONSTRATION.md) |
| Forensics | Client trust, permissions and targeted artifact collection | [Velociraptor guide](docs/build-guide/19-velociraptor.md) |

## Earlier foundation

- [Lab 01 - Encoded PowerShell detection](labs/01-encoded-powershell-detection/README.md), with [November](labs/01-encoded-powershell-detection/FOLLOW_UP_2026-11-27.md) and [December](labs/01-encoded-powershell-detection/FOLLOW_UP_2026-12-29.md) follow-ups.
- [Lab 02 - Synthetic Shuffle webhook](labs/02-shuffle-webhook-test/README.md).
- [Lab 03 - Real Linux-event automation](labs/03-live-wazuh-shuffle-automation/README.md).
- [Lab 04 - Caldera response training](labs/04-caldera-response-training/README.md).
- [Lab 05 - Active Directory and identity detections](labs/05-active-directory-detections/README.md).
- [Lab 06 - Searchable Sysmon archives](labs/06-sysmon-archive-visibility/README.md).
- [Lab 07 - November IRIS/Ollama prototype](labs/07-iris-ollama-triage/README.md). Its fixed-output smoke test is retained as a historical stage.

## What I've learned

- A working service, an open tunnel, a trusted TLS connection and a successful login are separate checks.
- The original detection must survive AI downtime. Model enrichment can be retried on the same record.
- A source reference identifies an alert for ingestion; a ProcessGuid identifies a process instance for investigation. They solve different problems.
- Missing alert-search results do not prove that collection failed. I found the required telemetry in manager archives.
- A job marked completed does not establish that its report is accurate or that an incident is resolved.
- AI instructions do not replace endpoint allowlists, API roles, document restrictions or human approval.

[Engineering notes](docs/engineering-notes.md) · [Troubleshooting](docs/troubleshooting.md) · [Rule register](docs/rule-register.md)

## Maintaining the portfolio

I add dated results and update the status, inventory and rule register as the lab changes. The public examples include offline contract/scope tests and harmless reproduction aids; they are not full exports of my running services.

```bash
python3 scripts/check_repo.py
python3 -m unittest discover -s tests -v
```

[Repository workflow](docs/github-setup-and-future-labs.md) · [Changelog](CHANGELOG.md) · [Publication review](docs/publication-review.md)

Only authorised lab systems are in scope. Credentials, private domains/addresses, customer data, raw telemetry, generated service configuration, forensic collections and private reports stay outside the public repository. Screenshots require individual review. [Security policy](SECURITY.md).
