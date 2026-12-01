# Progress update — 29 November 2026

[Home](../README.md)

Since my previous portfolio snapshot, I have added a working domain environment, validated identity detections, made ordinary Sysmon activity searchable and built out the investigation-tooling side of the lab.

I joined both Windows 11 and Ubuntu to the directory. On Ubuntu I used realmd/SSSD, verified domain-user authentication and groups, moved the computer object into the Servers OU, and fixed the missing home directory by enabling PAM automatic creation. The [Ubuntu walkthrough](../labs/05-active-directory-detections/LINUX_DOMAIN_JOIN.md) explains those steps. Ubuntu monitoring is my next Linux milestone; its domain membership is already validated.

The strongest new results are the account-lockout detection, the Caldera response ability record, the healthy Server rebuild and an IRIS alert created through Shuffle. The most useful unfinished work is the AI evidence-validation problem: a response can be valid JSON and still invent evidence or choose an unsupported verdict.

I have therefore kept the current boundary explicit. The latest Python action is hardcoded test output; the final IRIS note after its new mapping is unverified. Dynamic current-alert evidence, independent validation, severity mapping, deduplication and failure-path testing are the next engineering steps.

The host inventory distinguishes installed memory from ordered upgrades and a running Proxmox AI VM from its proposed VMware replacement. Public evidence is selective; sensitive logs, private addresses, directory identifiers and access material remain outside the repo.
