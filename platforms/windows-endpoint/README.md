# Windows 11 endpoint

[Home](../../README.md) · [Domain/detection case study](../../labs/05-active-directory-detections/README.md)

My VMware Windows 11 endpoint is domain joined, renamed WIN11-SOC and placed in the lab Workstations OU. It retains its Wazuh/Sysmon collection. I verified normal domain-user sign-in, searchable process telemetry and the existing PowerShell custom detection.

The original positive detector test and later retest remain distinct from unexecuted negative-test coverage. Automatic forwarding of a new Windows event through the latest AI/IRIS flow has not yet been validated.
