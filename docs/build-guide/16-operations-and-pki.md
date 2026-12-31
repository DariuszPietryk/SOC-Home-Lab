# 16 - Startup, remote management and private PKI

[Guide index](README.md) · [What I did](../../labs/08-lab-startup-and-pki/README.md)

This follows the sequence I used to improve startup. Apply local values privately. It does not contain my operational launchers, sudoers files or host identities.

## 1. Inventory access before changing it

On the iMac, check which aliases and local listeners already exist. Read SSH configuration locally; it can contain private addresses and usernames. Use the existing aliases rather than creating duplicate forwards.

```bash
for host in proxmox wazuh shuffle iris ollama; do
  ssh -o BatchMode=yes -o ConnectTimeout=5 \
    -o ClearAllForwardings=yes "$host" 'echo SSH_OK'
done
lsof -nP -iTCP -sTCP:LISTEN
```

Compare host fingerprints through an independent console before accepting them. SSH key success and remote sudo permission are different tests. Keep startup permissions limited to the required service/container operations; never place passwords in a launcher.

## 2. Establish the startup order

1. Bring up physical hosts through the existing management path.
2. Start DC01, then Wazuh, then SOAR/IRIS. Verify readiness, not just VM power state.
3. Start the intended VMware guests. Verify the actual `vmrun` paths locally and keep obsolete/recovery copies powered off.
4. Start/check services and the existing Shuffle Swarm tasks without creating a second IRIS Compose project.
5. Establish the intended SSH forwards, test the applications, then open the dashboards.

Read-only checks on Proxmox and SOAR respectively:

```bash
qm list
```

```bash
systemctl is-active docker
sudo docker compose ls -a
sudo docker service ls
```

I used the existing `dfir-iris` project and preserved its volumes. A new Compose project name is not a harmless rename of an existing deployment. Stop and inspect before recreating databases or containers.

## 3. Validate TLS in the actual client

Create a private CA and service certificates in private storage. Match the service's DNS/IP SAN to the name used by the client. Check Basic Constraints, key usage and SKI/AKI extensions as appropriate. Never copy the CA private key to application hosts just to distribute trust.

Use the public CA certificate locally. In Bash:

```bash
read -r -p 'CA certificate path: ' LabCa
read -r -p 'Approved HTTPS URL with matching SAN: ' ServiceUrl
curl --fail --silent --show-error --cacert "$LabCa" \
  --connect-timeout 5 --max-time 15 "$ServiceUrl"
```

A redirect or authentication response can establish an application is listening; it does not prove successful login. Test the Python/container runtime used by the workflow too. I fixed certificate extensions rather than disabling verification for the guard and other renewed services.

The later Indexer integration has a separate, documented compatibility exception with pinning in [guide 18](18-daro-investigation.md). Do not describe every connection as using the same TLS policy.

## 4. Add the remote controller

My recorded setup uses Raspberry Pi 3 B+, Tailscale and UpSnap, with private HTTPS and restricted shutdown keys. Wake-on-LAN for the mini PC and AI host and RustDesk access to the iMac were reported working in the December access update.

For reproduction, verify wake and graceful shutdown separately, preserve SSH host verification, and test the actual target network path. Keep the controller's keys and configuration private. Wake-on-LAN is not evidence that the full VM/application sequence completed.

## 5. Reboot and recovery checks

Record which layer fails: physical host, VM, service, tunnel, certificate or login. Re-run a fresh functional test after restart. Preserve persistent IRIS/guard data before changing service configuration. The recorded remaining gaps include Windows client auto-start, iMac VPN reliability and a complete unattended cold-start test. A working `soc-stop` companion was not established.

References: [OpenSSH client configuration](https://man.openbsd.org/ssh_config), [Proxmox VM management](https://pve.proxmox.com/pve-docs/qm.1.html), [UpSnap](https://github.com/seriousm4x/UpSnap).
