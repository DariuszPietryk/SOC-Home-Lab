# 13 — Sysmon archive visibility

[Guide index](README.md) · [Case study](../../labs/06-sysmon-archive-visibility/README.md)

**Prerequisites:** working Sysmon channel collection, Active Windows agent, suitable disk capacity and private backups of changed configuration. The following describes the implemented sequence; the current runtime setting must still be checked locally.

1. On Windows, generate harmless activity with `Start-Process notepad.exe` and inspect local Sysmon Event 1. Confirm existing channel collection before adding duplicate blocks.
2. In the manager's existing `<global>` block, set `<logall_json>yes</logall_json>` while keeping plaintext logging according to the intended policy. Validate with `sudo /var/ossec/bin/wazuh-analysisd -t`; restart the manager only if successful.
3. Confirm `/var/ossec/logs/archives/archives.json` receives recent events. Local server events establish only local archiving; check a fresh Windows marker privately before claiming endpoint collection. Do not copy the raw lines into the repo.
4. In the existing Wazuh module in `/etc/filebeat/filebeat.yml`, preserve alert forwarding and enable archives:

```yaml
- module: wazuh
  alerts:
    enabled: true
  archives:
    enabled: true
```

5. Validate using `sudo filebeat test config` and `sudo filebeat test output`. Apply/restart Filebeat only after successful checks.
6. Create/select the `wazuh-archives-*` data view with time field `timestamp`, generate fresh Notepad activity, select the relevant time range and query:

```text
agent.name:"WIN11-SOC" AND data.win.eventdata.image:*notepad.exe
```

7. Inspect event IDs and process fields privately. In the recorded test I found two documents for creation/termination. Compare alerts using `wazuh-alerts-*`; don't expect every harmless process to trigger a rule.
8. Monitor archive/index storage, define retention and limit who can access detailed telemetry. Revert diagnostic collection if it is not an intentional ongoing feature; switching it off does not remove already retained files/indices.

Reference: [Wazuh event logging and archives](https://documentation.wazuh.com/current/user-manual/manager/event-logging.html). Exact menus and module layout depend on the installed release.
