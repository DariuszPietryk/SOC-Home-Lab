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

## Preserve ingestion independently of AI

I changed the sequence so IRIS receives original detection evidence first. The model enriches that existing record. When the AI gateway stopped, the alert, asset and indicators remained available. Recovery updated the same record rather than creating another one.

## Distinguish duplicate identities

The live alert reference uses manager plus event ID. A rule, host, PID or hash can recur and is not an ingestion identity. Separately, process investigation uses host plus ProcessGuid and a time window. I initially investigated file/network events from a parent shell; those did not establish the encoded child made the connection.

## Test permissions outside the prompt

The Indexer returned permitted endpoint documents and hid manager documents even when the query did not supply the endpoint filter. Administration was denied separately. SSH tests rejected a remote command and an unapproved forwarding destination. These controls matter more than telling the model to behave. Write/delete denial and a wrong-pin test still need their own evidence.

## Use the right worker for the right job

The interactive ADK orchestrator delegated to specialists. For automated reports I used deterministic evidence collection and supplied a bounded bundle to the model. IRIS discovery, queue state, evidence collection and report generation have separate roles. A report completing in one demonstration is not proof of correct analysis or outage recovery.

## Be explicit about temporary exceptions

The guard and renewed service certificates needed proper extensions for newer client verification. The legacy Indexer CA still required a scoped strict-format exception with chain/hostname validation and pinning. That compatibility measure needs maintenance and a replacement plan. Signing-key custody and temporary signing copies also need review.

## Change one variable in a detection control

My December encoded/plain tests initially changed the user and integrity level too. The positive match is useful evidence, but the pair is not a controlled benchmark. I documented the limitation and added a same-user/same-payload reproduction aid rather than claiming the missing retest had already passed.
