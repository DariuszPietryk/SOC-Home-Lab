# Reproduce the controlled identity tests

[Case study](README.md)

These procedures apply only to an authorised disposable lab account. They describe reproduction, not additional tests already performed. Use the domain's actual private values locally.

1. Verify the DC agent is Active and Security events are collected. Note the test window and current policy before making any change.
2. Inspect policy from an elevated DC PowerShell session:

```powershell
Get-ADDefaultDomainPasswordPolicy |
    Select-Object LockoutThreshold, LockoutDuration, LockoutObservationWindow
```

3. Prepare a dedicated nonprivileged test account with a valid password supplied interactively. Verify it is enabled and initially unlocked. Keep its identity private; never use a real employee or administrator account.
4. On the intended Windows test machine, run one controlled bad-password attempt:

```powershell
$LabNetBIOS = Read-Host 'Lab domain NetBIOS name'
$TestAccount = Read-Host 'Disposable test account'
runas "/user:$LabNetBIOS\$TestAccount" cmd
```

5. Enter an intentionally wrong password only at the prompt. Verify Security Event 4625 locally, then query Wazuh for the same test window and DC agent:

```text
data.win.system.eventID:"4625"
```

6. For a lockout test, establish the approved attempt limit from the actual policy first. Repeat only enough controlled attempts to reach that limit, then inspect the account state and local Security Event 4740. The recorded lab used five; that is not a universal safe count or a recommendation to change a production policy.
7. In Wazuh query `data.win.system.eventID:"4740"`, inspect the event fields privately and correlate the test account/time with rule 60115. The built-in rule IDs/levels above are observed lab results and may differ after rule/version changes.
8. Unlock/reset only the disposable test account as appropriate, restore any intentional lab-policy change, and record cleanup. Do not distribute raw event exports: they include SIDs, account identifiers and network details.

A failed login, local lockout and indexed alert establish different stages. Each needs its own check. Negative/benign comparison tests should also be recorded before claiming broader detection coverage.
