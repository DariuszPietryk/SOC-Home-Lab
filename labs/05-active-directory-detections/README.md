# Lab 05 — Building Active Directory and validating identity detections

[Home](../../README.md) · [Domain setup](../../docs/build-guide/12-active-directory.md) · [Test procedure](REPRODUCTION.md)

**Detection tests:** 27 November 2026. **Platform:** Windows Server 2025 on Proxmox, Windows 11 on VMware Fusion, Wazuh.

## Objective

I wanted a working domain environment that generated useful authentication telemetry, then to prove that failed sign-ins and account lockouts reached the SIEM.

## From an unhealthy guest to a clean DC

The earlier VMware Server installation had repeated update/restart problems and a repairable component store. Repair attempts did not establish a healthy result, and an update UI completion message did not match the installed revision/package state. I built a fresh Server 2025 VM directly on Proxmox instead of treating the old guest as a successful migration.

During setup I loaded the VirtIO SCSI driver, corrected the guest clock after a download problem and verified the actual installed build. The download improving after the clock change was useful evidence, but it did not prove that time was the sole cause of all earlier failures.

![Installed build and clean DISM scan](evidence/windows-build-and-dism.png)

The recorded build was `26100.33822`; that is a lab observation, not a claim about the latest vendor release.

![Clean Windows system-file check](evidence/windows-sfc.png)

## Directory and endpoint setup

I installed AD DS/DNS, promoted the server, checked SYSVOL/NETLOGON and relevant services, and corrected the guest hostname to DC01. The Proxmox display name had not automatically renamed Windows. After the DC rename, I investigated DFSR events and the directory-object location rather than deleting objects or clearing logs; later configuration-contact events indicated recovery.

I created lab OUs, groups and test users, configured Windows 11 to use the lab DNS service, verified domain discovery, and joined it to the domain. A normal-user sign-in confirmed authentication. An elevated shell reported the administrator identity, which was a useful reminder that `whoami` identifies that process rather than necessarily the desktop session. I then renamed/moved the workstation object and onboarded DC01 to Wazuh.

The DC agent installer was transferred through an ISO after resolving macOS file-access permissions. That avoided leaving the DC's temporary download adapter connected. The domain name, user principals and credentials remain private.

## Identity detection results

I first used a controlled failed logon, then a dedicated disposable lockout account. The lab policy recorded a threshold of five and a ten-minute duration. I did not test against the administrator account.

| Test | Local Windows event | Wazuh result |
|---|---|---|
| Wrong password on a lab account | Security `4625` | Built-in rule `60122`, level 5 |
| Dedicated account locked after controlled failures | Security `4740`; locked state checked | Built-in rule `60115`, level 9 |

![Wazuh authentication failures and account-lockout alert](evidence/wazuh-authentication-alerts.jpg)

The screenshot shows the matching Wazuh rules and levels; the underlying Event 4740 was verified separately. Its detailed SID/FQDN capture stays private. These are **built-in detections I tested**, not custom rules I authored.

## Troubleshooting and lessons

A remaining Authentication success filter initially hid the failed logons. Removing the conflicting filter and checking the event-specific query established the result. I also learned to distinguish guest memory counters from the host's displayed allocation usage; the later guest check had substantial available memory despite a high host-side percentage.

## Current boundary

WIN11-SOC and DC01 were Active in Wazuh. Ubuntu SSH/connectivity worked, but its AD join and Wazuh deployment are not yet verified. Broader GPO coverage, recovery testing and the remaining identity scenarios are future work.
