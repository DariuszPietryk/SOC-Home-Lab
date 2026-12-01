# Reproduction guides

[Home](../../README.md)

My case studies describe actual test results. These guides explain reproduction and distinguish unfinished integration steps from validated behaviour. All operational values require private local substitution.

| Step | Guide | Purpose |
|---|---|---|
| 00 | [Preparation](00-preparation.md) | Equipment and scope |
| 01 | [Proxmox](01-proxmox.md) | Host and guest foundation |
| 02 | [Networking](02-networking.md) | Switch/access/bridge baseline |
| 03 | [VMware](03-vmware.md) | Windows lab connection |
| 04 | [Wazuh](04-wazuh.md) | Monitoring service setup |
| 05 | [Windows telemetry](05-windows-telemetry.md) | Sysmon and agent |
| 06 | [Collection checks](06-event-collection.md) | Event stages |
| 07 | [PowerShell detection](07-detection.md) | Original custom-rule exercise |
| 08 | [Shuffle](08-shuffle.md) | Webhook setup |
| 09 | [Live Linux automation](09-live-automation.md) | Earlier real-event integration |
| 10 | [Caldera platform](10-caldera.md) | Initial UI/platform setup |
| 11 | [Validation](11-validation.md) | Maintenance checkpoints |
| 12 | [AD DS and Windows/Linux joins](12-active-directory.md) | Server rebuild, Windows join, [Ubuntu realmd/SSSD walkthrough](../../labs/05-active-directory-detections/LINUX_DOMAIN_JOIN.md) and identity tests |
| 13 | [Archive indexing](13-archive-indexing.md) | Search benign Sysmon events |
| 14 | [Caldera and SSH access](14-caldera-and-tunnels.md) | Training and transport checkpoints |
| 15 | [IRIS/Ollama workflow](15-iris-ollama-workflow.md) | Latest synthetic workflow and unfinished validation stage |

Steps 00–11 document the earlier baseline. The newer case studies and dated status pages supersede older inventory/completion statements, while preserving those exercise results.
