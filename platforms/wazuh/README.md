# Wazuh SIEM

[Home](../../README.md) · [Rule register](../../docs/rule-register.md)

My Proxmox Wazuh VM collects the Windows endpoint and DC01. I validated built-in failed-login/account-lockout detections, searchable Sysmon archives and the existing custom PowerShell rule. Filebeat forwarding and the chosen data view were checked separately from local collection.

The release family recorded in the agent tests was 4.14.9; a manager check also described a release-candidate build, so patch compatibility should be verified from the actual packages. This portfolio does not assume a matching displayed version guarantees compatibility.

The earlier Linux marker was automatically forwarded to Shuffle. The newer IRIS/Ollama path is still a synthetic-payload integration experiment. Full agent keys, passwords, indexer credentials and raw events remain private.
