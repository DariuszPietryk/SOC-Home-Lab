# Lab 06 — Making ordinary Sysmon events searchable

[Home](../../README.md) · [Archive procedure](../../docs/build-guide/13-archive-indexing.md)

**Validated:** 27 November 2026. **Focus:** collection, archive forwarding and search validation.

## Problem

Sysmon was running, the Windows agent already collected its Operational channel, and Wazuh displayed other Sysmon-based alerts. Launching Notepad produced a local Event 1, but the normal alert search did not show that process. I investigated the data path instead of reinstalling the agent or forcing every benign process to become a security alert.

## What I changed

1. I verified local Sysmon process creation/termination and the existing agent configuration.
2. I found raw JSON archiving disabled, enabled `logall_json`, validated the manager and restarted it.
3. I checked the archive file. The first examples were local server events, so they did not yet prove Windows collection.
4. I enabled Filebeat's archive forwarding while preserving alerts, validated connectivity/configuration and applied it.
5. I created/selected the `wazuh-archives-*` view with `timestamp` as the time field.
6. I generated fresh Notepad activity and searched the correct source rather than `wazuh-alerts-*`.

## Recorded result

The archive search returned **two Notepad-related documents**, corresponding to process creation and termination. The recorded path was:

**Windows → Sysmon → Wazuh agent → manager JSON archive → Filebeat → indexer → Discover.**

The detailed search screenshot includes operational addresses and process identifiers, so it remains private. No illustrative replacement is presented as captured evidence.

## What I learned

Collection, archiving, indexing and alerting are separate stages. Enabling a manager archive alone does not create a searchable data view, and a missing benign process in the alert index does not establish collection failure. A new event generated after configuration changes is a better pipeline test than expecting an old event to appear retroactively.

## Operational follow-up

Raw archiving is now a deliberate detection-engineering feature in the last validated setup, rather than just the earlier temporary diagnostic toggle. Its current runtime setting has not been rechecked here. Retention, disk monitoring and appropriate index lifecycle policy remain necessary; enabling archives does not justify publishing their contents.

[PowerShell alert follow-up](../01-encoded-powershell-detection/FOLLOW_UP_2026-11-27.md) records the subsequent rule/index investigation.

## December continuation

[Lab 12](../12-process-guid-correlation/README.md) records a later manager-archive check with PowerShell Events 1/3/11 and explains why those records did not yet prove an alert-producing correlation rule. The November result above retains its original date and scope.
