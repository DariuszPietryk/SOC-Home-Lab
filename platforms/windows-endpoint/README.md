# Windows 11 endpoint

[Home](../../README.md) · [Identity case](../../labs/05-active-directory-detections/README.md) · [December demonstration](../../labs/10-daro-v2-investigation/DEMONSTRATION.md)

My VMware Windows 11 endpoint is domain joined, named WIN11-SOC and placed in the Workstations OU. It runs Sysmon, Wazuh and the enrolled Velociraptor client, and is the authorised Windows target for the controlled Caldera exercise.

The December demonstration followed a new endpoint detection through Wazuh, Shuffle, IRIS and a saved local V2 report. A later rule `100101` positive control matched at level 13. The initial negative test used a different identity/integrity, so the proposed same-user controlled retest remains unverified.

I added focused PowerShell file/network telemetry and verified local Sysmon and manager-archive events for the same process instance. [Lab 12](../../labs/12-process-guid-correlation/README.md) records the manual correlation and pending Wazuh rules. Velociraptor process collection worked; automated containment and DARO forensic integration are still pending.
