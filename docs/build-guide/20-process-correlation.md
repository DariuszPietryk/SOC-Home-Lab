# 20 - Validate PowerShell telemetry before writing correlation rules

[Guide index](README.md) · [Case study](../../labs/12-process-guid-correlation/README.md) · [December detector follow-up](../../labs/01-encoded-powershell-detection/FOLLOW_UP_2026-12-29.md)

## 1. Preserve the working detector and forwarding scope

Inspect the deployed custom rules and integration filters privately. The recorded selector contains `100101,100102`; a new correlation rule will not automatically reach Shuffle. Check all occupied custom IDs before selecting a new one. `100103` already had an earlier reservation.

Use the [control script](../../labs/12-process-guid-correlation/tests/powershell-control.ps1) for the next controlled retest. Run both variants under the same account, privilege level and payload, changing only encoded versus plain invocation:

```powershell
.\powershell-control.ps1
.\powershell-control.ps1 -Encoded
```

The script only prints a lab marker. Inspect the actual process and Sysmon record before interpreting the detector. This new public script has not been executed against the live lab during this repository update.

## 2. Check the installed Sysmon configuration

On WIN11-SOC, use the actual installed executable path:

```powershell
& 'C:\Windows\Sysmon64.exe' -c
& 'C:\Windows\Sysmon64.exe' -s
```

The recorded version was 15.22. The [focused XML](../../labs/12-process-guid-correlation/configs/sysmon-powershell.xml) uses the recorded schema 4.82. Check compatibility locally before applying it. Review or merge with any existing required filters and keep a rollback copy; an update replaces the active configuration.

On an authorised disposable lab endpoint, after that review:

```powershell
& 'C:\Windows\Sysmon64.exe' -c .\sysmon-powershell.xml
```

The example retains process creation/termination and includes file/network events for PowerShell. It is a focused lab configuration, not comprehensive endpoint coverage.

## 3. Generate benign activity

From the same intended PowerShell session, create a harmless temporary file and test the existing lab frontend:

```powershell
$Frontend = Read-Host 'Approved lab Velociraptor frontend address'
$TestFile = Join-Path $env:TEMP ('SOC_DE002_' + [guid]::NewGuid().ToString('N') + '.txt')
Set-Content -LiteralPath $TestFile -Value 'SOC lab telemetry test'
Test-NetConnection -ComputerName $Frontend -Port 8000
```

Keep the generated filename locally for cleanup with `Remove-Item -LiteralPath $TestFile` after the evidence checks. A successful connection alone is not a Sysmon test result.

## 4. Verify local events and process identity

```powershell
Get-WinEvent -FilterHashtable @{
    LogName = 'Microsoft-Windows-Sysmon/Operational'
    Id = 1,3,11
    StartTime = (Get-Date).AddMinutes(-10)
} | Select-Object -First 20 TimeCreated,Id,Message | Format-List
```

Check the endpoint and ProcessGuid, not just the PID or a shared parent. The network/file records in my test belonged to the parent shell; I did not attribute them to its encoded child process. Individual events still need their own event ID/timestamp/record identity.

## 5. Follow the event into Wazuh

If the alert search is empty, check the manager archive before changing rules or reinstalling the agent. On Wazuh, enter local identifiers privately:

```bash
read -r -p 'Local Wazuh agent ID: ' LabAgent
read -r -p 'ProcessGuid from the local event: ' LabGuid
sudo jq -c --arg agent "$LabAgent" --arg guid "$LabGuid" '
  select(.agent.id == $agent and .data.win.eventdata.processGuid == $guid) |
  {timestamp, eventID: .data.win.system.eventID,
   ruleID: .rule.id, level: .rule.level}
' /var/ossec/logs/archives/archives.json
```

My archive showed Event 1, two Event 11 records and Event 3 with no recorded alert-producing rule. Collection worked. An automated Wazuh correlation result remained unverified.

## 6. Design and validate the next detector

Inspect the installed Sysmon parent groups, reconcile candidate IDs and create local logtest fixtures. Test same-host/same-process matches, different processes with the same PID, different hosts, wrong event order, expired windows and benign lookalikes. Check alert thresholds and the intended forwarding selector before a controlled live retest.

The proposed `100103`/`100104`/`100105` detectors are not shipped here as deployed rules. Granting DARO unrestricted archive access is not a prerequisite for developing them. Keep response approval and analyst review outside the model's authority.

Reference: [Microsoft Sysmon configuration and event fields](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon).
