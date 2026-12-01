# Engineering decisions and lessons learned

[Home](../README.md)

## Build from evidence rather than a status label

My old Windows Server guest could display an update as complete while its installed revision and package state told a different story. A repairable component-store result also remained a problem even when the scan command itself completed. A fresh Proxmox build, followed by installed-build, DISM and SFC checks, gave me a healthier foundation for the domain.

## Keep naming layers distinct

Naming the VM DC01 did not rename Windows. The post-promotion correction needed DC-aware handling plus DNS/DFSR checks. Similarly, `whoami` in an elevated shell identified the administrative process rather than the standard user signed into the desktop.

## Check Linux identity, authentication and the login environment separately

On Ubuntu, `id` resolved the AD user and groups, but I still tested a password login. That login succeeded while warning that the home directory did not exist. Enabling `pam_mkhomedir` and starting another session fixed the environment; it was not a failed domain join. I checked directory creation and ownership rather than repeating enrollment.

I also ran an AD PowerShell command in Bash during the checks. Keeping the Ubuntu and DC commands clearly labelled avoids confusing a missing command with an AD service problem. Domain integration and Wazuh-agent enrollment are separate milestones.

## Diagnose the actual data source

A leftover success-only filter hid failed logons. Later, searching the alert index hid harmless Notepad activity that belonged in archives. I validated local creation, manager receipt, forwarding/indexing and the selected search source separately instead of reinstalling working collection.

The PowerShell retest had a similar issue: I searched for experimental rule `100002` while the actual live matches were under working rule `100101`. I retained the validated detector and cleaned up the duplicate.

## Inspect merged configuration and guest counters

Removing a duplicate address at runtime was not enough when a `.yaml` backup remained active in Netplan's merged configuration. Host-side VM memory percentages also did not automatically prove memory starvation; the Windows available-memory counters gave a more useful view of the guest.

## Verify storage, not just an action wrapper

IRIS errors showed the importance of field types, actual customer records and account/customer permissions. An action success flag or a reachable HTTP service did not establish that the intended alert was created. The API response and the stored IRIS record were separate checkpoints.

## Test the complete execution context

Ollama was slow on the small CPU VM. Individual-action tests and missing retained results complicated the integration, whereas the actual webhook run exposed the response body and downstream behaviour. The configured cleanup dropdown was already None; repeatedly revisiting it was not proof of a cause.

## Treat AI output as untrusted assistance

The small model sometimes chose the expected label while inventing supporting evidence. It also overclassified an incomplete-evidence PowerShell test. Proper parsing, evidence checks, measured performance and an analyst-review path matter more than an attractive prompt or a larger RAM allocation.

The current Python output is deliberately a hardcoded smoke test. I have not yet implemented the real validator or verified its final note in IRIS. That limitation is part of the project result, not something to hide behind a finished workflow canvas.
