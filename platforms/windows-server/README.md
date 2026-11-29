# Windows Server — DC01

[Home](../../README.md) · [Case study](../../labs/05-active-directory-detections/README.md) · [Setup reference](../../docs/build-guide/12-active-directory.md)

I replaced the unhealthy VMware Server guest with a fresh Windows Server 2025 installation directly on Proxmox VM 100. After clean health checks I configured AD DS/DNS, corrected the DC hostname, verified domain services and joined the Windows 11 endpoint.

DC01 now has a validated Wazuh agent and recorded failed-authentication/account-lockout detection tests. This supersedes the earlier status that described AD as unconfigured. The old VM was not the final successful migration, and its deletion is not confirmed.

Private domain names, credentials, SIDs and directory exports are not published. Wider GPO/audit scenarios and recovery testing remain ongoing work.
