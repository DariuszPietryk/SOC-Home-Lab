# SOC Home Lab | Detection Engineering & Security Automation

**Personal portfolio · In progress · Updated 29 November 2026**

I'm building a home SOC to develop my skills in detection engineering, Windows and Linux administration, security automation and investigation workflows. This repository explains what I built, how I tested it, what went wrong and what I'm working on next.

My lab now includes **Active Directory, Wazuh, Sysmon, MITRE Caldera, Shuffle SOAR, DFIR-IRIS and Ollama**. The latest work connects identity monitoring and endpoint telemetry with investigation tooling, while keeping the AI triage experiment separate from verified detection results.

![Current lab architecture](architecture/current/current-topology.svg)

## Latest progress

| Work | What I did | Recorded outcome |
|---|---|---|
| [Caldera response training](labs/04-caldera-response-training/README.md) | Ran an authorised blue-team response exercise against a Linux target | Successful discovery/response ability rows on 22 Nov; Netcat terminated; certificate completion reported |
| [Active Directory and identity detections](labs/05-active-directory-detections/README.md) | Rebuilt Windows Server on Proxmox, configured AD DS/DNS, joined Windows 11 and Ubuntu, and onboarded DC01 to Wazuh | Failed logon `4625` → rule `60122`, level 5; lockout `4740` → rule `60115`, level 9; detection tests on 27 Nov |
| [Searchable Sysmon telemetry](labs/06-sysmon-archive-visibility/README.md) | Enabled JSON archives, Filebeat archive forwarding and the archive data view | Notepad process creation/termination searchable without requiring a security alert; 27 Nov |
| [PowerShell detection follow-up](labs/01-encoded-powershell-detection/FOLLOW_UP_2026-11-27.md) | Repeated the benign encoded-command test and checked the actual matching rule | Five level-13 alerts under existing rule `100101`; duplicate experimental rule removed |
| [SOAR, IRIS and local AI](labs/07-iris-ollama-triage/README.md) | Added IRIS to the Shuffle VM, deployed Ollama and tested API/data mappings | Synthetic alerts created in IRIS; model-name mapping works; Python action returns a hardcoded `TEST_ONLY` result |

**Where I am now:** the four-node flow is wired as **Webhook → Ollama HTTP call → Shuffle Tools Python → IRIS**. The latest Python step is a smoke test, not a working model-output validator. Its note mapping is configured, but the final IRIS write after that change is not yet verified. Automatic closure remains outside the implemented workflow.

## Earlier foundation

- [Lab 01 — Encoded PowerShell detection](labs/01-encoded-powershell-detection/README.md): custom Wazuh rule and harmless positive test, originally validated 3 Nov.
- [Lab 02 — Synthetic Shuffle webhook](labs/02-shuffle-webhook-test/README.md): workflow execution and offline Docker troubleshooting, 7 Nov.
- [Lab 03 — Live Linux-event automation](labs/03-live-wazuh-shuffle-automation/README.md): real journal event automatically forwarded from Wazuh to Shuffle, 9 Nov.

The newer IRIS/Ollama tests use manually submitted, Wazuh-shaped JSON and a fixed model prompt. They do not yet establish automatic processing of new Windows detections through the complete AI/IRIS workflow.

## Environment

| Host | VMs / services | Latest documented position |
|---|---|---|
| Proxmox mini PC — 32 GB physical RAM | DC01 (100), Wazuh (110), Shuffle + IRIS (120), Ollama (130) | Four VM roles; IRIS shares VM 120 rather than being another VM |
| Intel iMac — VMware Fusion; 40 GB RAM last verified | Domain-joined Windows 11 and Ubuntu target; Caldera | Three existing VMware lab VMs |
| Planned AI relocation | Ollama to a VMware guest after an iMac RAM upgrade | Migration and 64 GB installation not yet verified |

[Full VM inventory](architecture/inventory.md) · [Current architecture](architecture/current/README.md) · [Future design](architecture/planned-design/README.md)

## What I've learned

- A VM name does not set the Windows guest hostname; domain-controller naming and DNS need their own validation.
- On Ubuntu, identity lookup, password authentication and automatic home-directory creation required separate checks. The realmd/SSSD join worked; enabling PAM home creation completed the login setup.
- An update screen saying complete is weaker evidence than the installed build, servicing state and a clean health check.
- Missing results can be caused by a conflicting search filter or the wrong index, rather than failed collection.
- An HTTP action reporting success is different from an API accepting a valid alert and storing the intended note.
- A correct AI verdict can still contain invented evidence. Valid JSON and HTTP 200 do not establish reliable triage.

[Engineering notes](docs/engineering-notes.md) · [Troubleshooting](docs/troubleshooting.md)

## How I am building the lab

I am building this in stages so I can explain and verify each part before connecting it to the next. The case studies describe what happened in my lab; the linked guides give the steps to reproduce it with private local values.

| Stage | What I am doing and why | How to follow the work |
|---|---|---|
| Infrastructure | Running service VMs on Proxmox and endpoints/emulation on VMware, with deliberate lab access paths | [Preparation and build sequence](docs/build-guide/README.md), [network baseline](docs/build-guide/02-networking.md) |
| Identity | Using one lab directory for Windows and Linux accounts, then checking authentication and group membership | [AD DS and Windows join](docs/build-guide/12-active-directory.md), [Ubuntu realmd/SSSD join](labs/05-active-directory-detections/LINUX_DOMAIN_JOIN.md) |
| Detection | Collecting Windows/DC events, testing failed logons and lockouts, and making normal Sysmon activity searchable | [Identity test procedure](labs/05-active-directory-detections/REPRODUCTION.md), [archive indexing](docs/build-guide/13-archive-indexing.md) |
| Response training | Practising controlled Caldera discovery and response on a disposable Linux target | [Training and access runbook](docs/build-guide/14-caldera-and-tunnels.md) |
| Investigation workflow | Passing synthetic alerts through Shuffle, testing local model assistance and recording test findings in IRIS | [Workflow setup and verification](docs/build-guide/15-iris-ollama-workflow.md) |

## Reproduction and ongoing work

The [build-guide index](docs/build-guide/README.md) links the installation and verification procedures. Case studies record my actual results; reproduction steps and future safeguards are labelled separately.

My immediate priorities are verifying the Python note in IRIS, replacing the fixed AI prompt with actual event fields, implementing independent JSON/evidence validation, testing failure paths and mapping Wazuh severity correctly into IRIS. CyberChef/deterministic decoding and the AI-host move remain planned.

[Current status](docs/current-deployment.md) · [Roadmap](docs/roadmap.md) · [Rule register](docs/rule-register.md) · [Changelog](CHANGELOG.md)

Only authorised lab systems are in scope. Public examples use placeholders, and selected screenshots are reviewed before publication. Credentials, operational addresses, raw logs, private domain details and full configurations remain private. [Evidence and security policy](SECURITY.md).
