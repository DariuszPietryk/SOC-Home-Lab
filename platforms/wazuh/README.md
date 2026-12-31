# Wazuh SIEM

[Home](../../README.md) · [Rule register](../../docs/rule-register.md) · [Live ingestion](../../labs/09-resilient-live-ingestion/README.md)

My Proxmox VM 110 monitors WIN11-SOC and DC01. I validated Windows identity detections, searchable Sysmon archives and the existing encoded PowerShell rule. December work added verified HTTPS forwarding of selected detections, live payload handling and the controlled endpoint-to-investigation demonstration.

The current recorded forwarding selector contains `100101,100102`. It does not forward every alert, and proposed correlation rules need a deliberate change after testing. Ubuntu target enrolment remains unverified. The later manager API check reports 4.14.9 rc2; endpoint tests report 4.14.9. Verify actual installed package compatibility locally.

Dedicated DARO identities have restricted API/Indexer reads. Historical tools disclose result limits and missing evidence. The legacy Indexer CA uses a documented client-specific compatibility policy with pinning; compliant replacement and the missing wrong-pin test remain open.

The latest process/file/network events were found in manager JSON archives without a recorded alert-producing rule. Collection is verified; the new correlation detector is not. Full configuration, hook IDs, raw telemetry and credentials stay private.
