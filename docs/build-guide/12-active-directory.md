# 12 — Windows Server recovery and Windows/Linux domain setup

[Guide index](README.md) · [Case study](../../labs/05-active-directory-detections/README.md)

This is a reproduction/reference sequence. The case study records the successful rebuild and domain tests; no live changes are made by reading this page.

## Health gate

On a server with repeated update failures, compare the installed revision, packages and health checks rather than trusting a download/completion label:

```powershell
Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion' |
    Select-Object CurrentBuild, UBR
Get-WindowsPackage -Online | Select-Object PackageName, PackageState
DISM /Online /Cleanup-Image /ScanHealth
sfc /scannow
```

Keep logs private. A successful scan exit is not the same as a healthy result. In my original guest, repairable corruption persisted despite repair attempts. I built a fresh VM directly on Proxmox; the old disk was not used as the final DC migration.

## Fresh VM and preparation

1. Preserve necessary data/backups before replacing a guest. Create the new Server 2025 VM on the intended storage. My initial allocation was 2 vCPU, 4 GiB RAM and an 80 GiB SCSI disk; RAM was later 6 GiB.
2. Attach official Windows media and matching VirtIO drivers. If setup cannot see the SCSI disk, use Load Driver and the compatible storage driver, then install Desktop Experience.
3. Verify guest date/time, apply updates during a controlled access window, check installed revision and clean DISM/SFC results, then install/verify required guest tooling. Don't interrupt an active update merely because a progress counter is slow.
4. Set the guest hostname before promotion. A hypervisor display name does not rename Windows. Set a deliberate static lab address and DNS configuration; don't publish the live values.
5. Remove/disconnect temporary download networking and validate the remaining management/lab path. Recheck current adapters rather than inferring isolation from an old step.

## AD DS and verification

In an elevated PowerShell session on the intended new DC:

```powershell
Install-WindowsFeature AD-Domain-Services -IncludeManagementTools
```

Use the Server Manager promotion wizard to create the lab forest with DNS and Global Catalog as intended. Supply the private forest name and DSRM password locally, review prerequisite results, then complete the planned restart. Role installation alone is not promotion.

Verify without publishing the output:

```powershell
Get-ADDomain
Get-ADForest
Get-Service NTDS,DNS,DFSR,Netlogon
net share
dcdiag /test:Advertising /test:SysVolCheck /test:NetLogons
```

My post-promotion rename required a DC-specific supported method and DNS/DFSR rechecks. For a new reproduction, name the guest correctly first; do not paste a historical rename command with someone else's FQDNs. A post-change snapshot is not a pre-change rollback or a substitute for an AD-aware backup.

## Windows client and monitoring

Configure the Windows test client to use the DC for DNS. Verify the forest name and LDAP SRV discovery, appropriate time synchronisation and a recovery point, then perform a credential-prompted join:

```powershell
$LabDomain = Read-Host 'Private lab DNS domain'
Add-Computer -DomainName $LabDomain -Credential (Get-Credential) -Restart
```

After the planned restart, verify membership and normal-user identity in a non-elevated shell. Test an elevated shell separately. Onboard the DC to Wazuh using a compatible, verified installer and the manager's private address; confirm its service and manager-side Active status. My installer was transferred via a temporary ISO rather than giving the final DC general internet access.

Follow the [identity-test runbook](../../labs/05-active-directory-detections/REPRODUCTION.md) for controlled failures/lockout and cleanup.

## Ubuntu domain member

I also joined the VMware Ubuntu target using realmd/SSSD, moved its computer object into the Servers OU and tested a normal AD account. Identity/group lookup and password authentication worked. The first login revealed a missing home directory; enabling `pam_mkhomedir` and logging in again confirmed home creation and correct ownership.

The [Ubuntu domain-join walkthrough](../../labs/05-active-directory-detections/LINUX_DOMAIN_JOIN.md) includes DNS/time prerequisites, installation, discovery/join commands, DC-side OU placement and separate identity/login/home checks. Its domain integration is a completed milestone in my lab. Enrolling that target in Wazuh and verifying Linux security telemetry remain separate work.

Reference: [Microsoft AD DS installation](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/install-active-directory-domain-services--level-100-).
