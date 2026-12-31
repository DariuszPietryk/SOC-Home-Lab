# Lab 08 - Making the lab easier to start and access

[Home](../../README.md) · [Reproduction guide](../../docs/build-guide/16-operations-and-pki.md) · [Current inventory](../../architecture/inventory.md)

**Recorded work:** December 2026. **Status:** core startup and remote management working; fully unattended cold startup still needs verification.

## What I wanted to improve

Starting services was only part of getting the lab ready. I also needed the right VMs, SSH tunnels and web listeners. A working container could still leave its dashboard unreachable from the iMac. I built up the startup process around those separate checks.

## What I changed

- Fixed the IRIS Compose project mismatch. Its existing project was `dfir-iris`; starting it under another project name attempted to create conflicting containers. I preserved the database and volumes.
- Restored the existing SSH forwards, then incorporated tunnel and application checks into `soc-start`.
- Verified key-based SSH to Proxmox, Wazuh, SOAR/IRIS and the dedicated AI host. I used non-interactive SSH and restricted startup permissions instead of putting passwords in the launcher.
- Added desktop launchers, browser opening, Proxmox boot order and VMware `vmrun` startup work. DC01 comes before the Windows domain client.
- Added a private lab CA and certificates for Wazuh and IRIS. Later work extended CA trust to Shuffle, the AI gateway, the ingestion guard and the Wazuh API.
- Added a Raspberry Pi 3 Model B+ with Tailscale and UpSnap for Wake-on-LAN and restricted graceful shutdown of the Proxmox and AI hosts. RustDesk access to the iMac was tested.

The Pi is a physical management device. IRIS and the ingestion guard share the SOAR VM. Neither is another VM.

## Problems I worked through

| Problem | What I learned / changed |
|---|---|
| Services running, dashboards unavailable | Checked local SSH listeners before restarting working applications |
| IRIS container-name conflict | Reused the existing Compose project and preserved persistent data |
| Repeated password prompts | Tested SSH keys separately from the remote user's sudo permissions |
| A loopback URL opened in a different browser environment | The browser must run on the machine where the tunnel listens |
| Caldera startup failed | Investigated its Python environment and service before validating automatic startup |
| Caldera became inaccessible after a management-adapter change | Restored the intended access path; the later record shows this adapter was still needed by startup |
| Certificate checks passed in one client but failed in another | Reissued service certificates with the required extensions and tested the actual client runtime |

## Recorded results and limits

The records confirm working core passwordless service startup, dashboard opening, key-based SSH, trusted Wazuh/IRIS access, Caldera service work, Pi Wake-on-LAN and graceful shutdown. The December remote-access summary also records a failed iMac power-restoration test, intermittent iMac VPN connectivity and Windows 11 startup requiring intervention.

I have not marked a complete remote cold-start demonstration as finished. A standalone `soc-stop` command was specifically absent in the record. Browser session persistence is application-dependent; the launcher does not implement SSO.

## How to repeat the work

The [operations guide](../../docs/build-guide/16-operations-and-pki.md) explains the dependency order, separate SSH/service/tunnel checks, CA verification and recovery points. It uses local aliases and placeholders. My host keys, MAC addresses, private certificates, passwords and complete operational startup scripts are kept outside the public repository.
