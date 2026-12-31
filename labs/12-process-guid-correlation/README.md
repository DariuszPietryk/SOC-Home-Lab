# Lab 12 - From an encoded-command alert to process-level correlation

[Home](../../README.md) · [Test procedure](../../docs/build-guide/20-process-correlation.md) · [Rule register](../../docs/rule-register.md)

**Latest recorded work:** 29 December 2026. **Status:** telemetry and manual correlation verified; new Wazuh correlation rules still pending.

## Start with a detection hypothesis

I returned to my encoded PowerShell detector and tested its behaviour rather than immediately adding more rules. The positive test generated `100101` at level 13. Recorded timestamps suggested roughly 400 ms from process creation to alert, assuming the clocks were synchronised. The non-encoded control did not match that detector in the observed test.

The first positive and negative runs used different users and integrity levels. That weakens the comparison. A same-user, same-payload retest was proposed, but its final result is not recorded. The [December follow-up](../01-encoded-powershell-detection/FOLLOW_UP_2026-12-29.md) preserves that distinction.

## Build the telemetry before the correlation rule

My installed Sysmon 15.22 configuration had process events but network monitoring was disabled and no custom filters were loaded. I applied a focused configuration that retained process creation/termination and added PowerShell network connections and file creation.

I generated a harmless temporary file and a TCP connection to the existing lab Velociraptor frontend. Local Sysmon Event 3 and Event 11 appeared with the same ProcessGuid. I then searched the Wazuh manager archive and found Event 1, two Event 11 records and Event 3 for that process instance.

The archive entries had no recorded alert-producing rule ID. This established that collection worked; it did not establish that a correlation detector or indexed alert existed. The current record ends at rule design.

## The process identity lesson

A **ProcessGuid identifies a process instance**, not one event. The same process can generate creation, file, network and termination records. Windows can reuse its numeric PID later. I therefore correlate using the endpoint plus ProcessGuid and a defined time window, retaining event IDs and timestamps for individual records.

I also found that the file/network events belonged to the parent PowerShell session, not the encoded child process from the earlier test. Sharing a parent or nearby timestamp is insufficient to attribute that activity to the child.

## Current detection design

| ID | Idea | State |
|---|---|---|
| `100101` | Encoded PowerShell | Existing detector; positive match verified |
| `100103` | PowerShell file creation in Temp | Provisional; conflicts with an earlier reserved candidate until reconciled |
| `100104` | PowerShell network connection | Proposed; no deployed match verified |
| `100105` | Related file/network behaviour | Proposed; no automated correlation result verified |

The deployed Shuffle selector still names `100101,100102`. New rule IDs will need a deliberate forwarding change after local validation. I have preserved the working detector and its current integration scope.

## How to repeat and continue

The [guide](../../docs/build-guide/20-process-correlation.md) includes a focused Sysmon XML example, harmless controls and a parameterised archive query. Those examples contain no captured domain user, address, process GUID or raw event data.

Next I need to check occupied rule IDs and inheritance, write positive/negative correlation tests, validate the rules locally, then add only the intended detections to Shuffle. DARO's bounded historical tool currently searches alerts; it has not been granted general access to raw archives.
