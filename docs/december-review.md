# December 2026 - What changed since the published portfolio

[Home](../README.md) · [Status](current-deployment.md) · [Publication review](publication-review.md)

**Review date:** 31 December 2026. **Baseline:** published November portfolio at `cf80fc18fb3403028c00288d61da2b43b46cd61a`. The existing repository files and reviewed images were recovered and checked against their Git blob hashes before editing.

## Comparison

| Area | Published baseline | December record / documentation update |
|---|---|---|
| AI placement | Small CPU Ollama VM 130; VMware move proposed | Physical Ubuntu GPU host; old VM removed; Open WebUI active |
| Hardware | Two principal lab hosts | Dedicated dual-GPU AI host, 1 TB model SSD and Pi management added |
| Access | Manual SSH paths and emerging startup work | Core key-based startup/tunnels, desktop launchers, private PKI and Pi wake/shutdown |
| SOAR input | Synthetic IRIS/Ollama prototype | Live selected Wazuh alerts, `all_fields` support and preserved source identities |
| Alert enrichment | Fixed output; unfinished model-note transfer | Native IRIS assets/observables and evidence independent of AI |
| Duplicate handling | Planned | Guard with persistent SQLite state, concurrent and restart tests |
| AI outages | Planned failure path | Original alert retained; scheduled enrichment recovery of the same record |
| Investigation | Model prompt experiment | Restricted readers, ADK specialist tests, deterministic scoped collection and queued local reports |
| Forensics | Planned | Velociraptor VM 140, WIN11-SOC client and process collection |
| Detection | Encoded PowerShell positive tests and ordinary archives | New positive/control exercise, PowerShell file/network telemetry and manual ProcessGuid investigation |
| Response | Training result | Integrated containment/account response still pending |

## Review basis and evidence limits

I used the supplied later Part 3 and Part 4 conversation exports. Proposals were checked against later results rather than treated as completed installations. The source documents contain sensitive screenshots and operational configuration, so they are not public repository files.

| Source section | Material checked |
|---|---|
| Part 3, pp. 794-845 | Physical AI host, network troubleshooting and installed model profiles |
| Part 4, pp. 1-209 | Startup, SSH, CA work, boot dependencies and the dated Pi/remote-access summary |
| Part 4, pp. 288-464 | Gateway restrictions, actual event normalisation, offline enrichment, severity and native objects |
| Part 4, pp. 472-581 | Sequential/concurrent duplicate handling, guard persistence and reboot checks |
| Part 4, pp. 596-663 | Live `all_fields` cutover, AI recovery and verified HTTPS marker test |
| Part 4, pp. 663-725 | Second GPU, SSD migration, model tests and ADK tool-call checks |
| Part 4, pp. 730-927 | Read identities, specialist tools, Indexer restrictions, SSH denials and TLS exception |
| Part 4, pp. 938-1063 | Scope correction, persistent jobs, timers and the controlled report demonstration |
| Part 4, pp. 1074-1175 | Proxmox storage recovery, VM 130 retirement, Velociraptor install/enrolment/collection |
| Part 4, pp. 1188-1242 | Fusion upgrade, management-adapter issue, detector controls and latest telemetry/correlation boundary |

Selected milestone pages were visually inspected alongside extracted text, including the dual-GPU view, forensic collection and the final manager-archive timeline. The public examples are new, sanitised references derived from those procedures. They are labelled separately from historical lab execution and are tested locally where possible.

This review did not access running VMs. It did not establish the AI host's CPU/RAM, a completed iMac RAM upgrade, working MCP, automated V2 report write-back, completed case escalation or containment. The wrong-pin negative test and fully controlled same-user detector control remain unverified. Actual deployment source files for the running guard, retry worker, queue and agent project were not present as standalone files; no fabricated full deployment export is published.

## Release and validation record

The update is organised into infrastructure/access, ingestion/investigation, detection/forensics and portfolio/publication commits on `lab-update-december-2026`. The pull request targets `main` for review. Existing detectors, earlier harmless tests and reviewed image bytes are preserved.

Validation covers relative links, XML/JSON syntax, registered image hashes, sensitive-text/file checks, offline normalisation/scope tests and ignored-file examples. Shell examples receive syntax checks where appropriate. Windows scripts, live APIs and deployed services require their separate lab tests.

## Local validation results

| Check | Result |
|---|---|
| Published baseline recovery | All 101 original files matched their Git blob hashes before editing |
| Final proposed tree | 123 files; 53 changed/added paths, including 22 new files; no original file removed |
| Existing working examples | All 9 original detection/script/config examples preserved byte-for-byte |
| Public contract/scope examples | 12 offline tests passed, including malformed input and negative scope cases |
| Documentation syntax | 23 Bash blocks and 7 PowerShell examples parsed without execution; SSH example parsed without connecting |
| Links/data formats | Relative links and XML/JSON checks passed |
| Diagram | Updated host/service SVG rendered and visually inspected |
| Images | All 14 registered raster images unchanged; no new screenshot published |
| Ignore rules | 17 sensitive/unnecessary path cases excluded; 4 public example paths retained |
| Scanner negative checks | 4 synthetic prohibited-file/header/URL/state fixtures rejected |
| Sensitive text | No configured-pattern or source-specific private-identifier matches in the proposed public files |

These checks validate the proposed repository and its reference examples. They do not execute the PowerShell tests on Windows, query the live SOC, prove every possible secret is absent or scan all historical Git objects.
