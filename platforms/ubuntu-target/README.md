# Ubuntu target — domain member and Linux lab endpoint

[Home](../../README.md) · [VM inventory](../../architecture/inventory.md) · [Domain-join walkthrough](../../labs/05-active-directory-detections/LINUX_DOMAIN_JOIN.md)

I use this VMware Fusion guest as a Linux target for authorised training and as a member of my Active Directory lab. It is separate from the Ubuntu service VMs that host Wazuh, Shuffle/IRIS and Ollama on Proxmox.

I joined it with realmd/SSSD, checked domain-user/group resolution and password authentication, and placed its computer object in the Servers OU. The first login revealed a missing home directory. After enabling PAM automatic home creation, I verified a fresh login, the created directory and its ownership.

The [walkthrough](../../labs/05-active-directory-detections/LINUX_DOMAIN_JOIN.md) explains my approach and gives the commands to reproduce it. SSH access through the lab management path also worked. Caldera training is documented in [Lab 04](../../labs/04-caldera-response-training/README.md).

My next monitoring step is to enroll this target in Wazuh and verify fresh Linux authentication/security events. A working domain login is already confirmed; Wazuh collection from this particular target is not yet verified.
