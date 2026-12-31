# Remote management and startup

[Home](../../README.md) · [Case study](../../labs/08-lab-startup-and-pki/README.md) · [Guide](../../docs/build-guide/16-operations-and-pki.md)

My December setup adds Raspberry Pi 3 B+, Tailscale and UpSnap for private management. The record reports successful Wake-on-LAN and restricted graceful shutdown for Proxmox and the AI host, plus RustDesk access to the iMac.

The iMac launchers build on `soc-start`, key-based SSH, service readiness, tunnels and dashboard opening. Startup order accounts for DC01 before the Windows domain client. A complete unattended cold-start demonstration remains unverified; iMac VPN reliability and Windows auto-start need more work.

I do not publish actual wake MACs, tailnet addresses, remote-control IDs, shutdown keys or full controller configuration. A standalone `soc-stop` command was not established in the reviewed record.
