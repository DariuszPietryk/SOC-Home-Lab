# Repeating the Caldera-to-investigation demonstration

[Lab 10](README.md) · [Investigation guide](../../docs/build-guide/18-daro-investigation.md)

This describes the controlled demonstration I recorded on 27 December. Repeating it requires a healthy lab and explicit permission for the chosen test endpoint. It does not execute containment or change AD accounts.

## Before the test

1. Confirm DC01, Wazuh, SOAR/IRIS and the AI host are ready. Verify the actual model and available GPU capacity.
2. Confirm WIN11-SOC is checking in to both Wazuh and Caldera. The chosen Caldera group must contain only that authorised target.
3. Inspect the deployed rule `100101` and the Wazuh-to-Shuffle integration selector. Use manual ability approval.
4. Check the discovery and investigator timers. Record any existing jobs so a new job can be distinguished from previous reports.
5. Keep original event times and host identity. Confirm clock synchronisation before calculating latency.

## Generate one harmless detection

Use the existing [benign encoded PowerShell test](../01-encoded-powershell-detection/tests/encoded_powershell_positive.ps1) as the type of controlled activity. In the recorded Caldera run the ability printed a test marker. Review the exact command before approving it. A broad adversary profile is unnecessary for this demonstration.

## Trace the result

| Checkpoint | What to verify |
|---|---|
| Endpoint | The intended process ran; Sysmon recorded its actual command and identity |
| Wazuh | Rule `100101`, expected level and correct endpoint; preserve the event ID |
| Shuffle/guard | A new source reference created one IRIS alert |
| IRIS | Original evidence retained; actual alert ID recorded |
| Discovery | Only an in-scope alert after the configured demonstration baseline was enqueued |
| Queue/worker | Job claimed, attempt count recorded, report saved and lease released |
| Review | Findings checked against the evidence bundle; missing/partial evidence disclosed |

Read-only checks on the AI host:

```bash
systemctl list-timers daro-discovery.timer daro-investigator.timer --all
systemctl status daro-indexer-tunnel --no-pager
```

From the deployed private project directory and its virtual environment:

```bash
python daro_queue.py list
```

Review logs locally; they can contain operational identifiers and are not public evidence. The public repository does not include that private deployment's queue or reports.

## Recorded outcome

| Measurement | One recorded run |
|---|---|
| Wazuh detection | 18:41:42 UTC |
| IRIS alert created | 18:41:59 UTC |
| Discovered / queued | 18:42:04 UTC |
| Worker claimed job | 18:42:31 UTC |
| Local report completed | 18:43:12 UTC |
| Worker execution | 42.3 seconds |
| Duplicate investigation jobs | None observed |

The timeline supports approximately 90 seconds from detection to report. It does not prove a continuous performance guarantee. Manual IRIS case escalation was proposed after review; completion is not documented. Do not mark the alert resolved simply because the queue job is completed.
