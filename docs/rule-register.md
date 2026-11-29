# Wazuh rule register

[Home](../README.md)

| ID | Kind / purpose | Latest recorded state |
|---|---|---|
| `100101` | Custom encoded PowerShell child rule of `92057` | Original positive test plus later five-alert retest; retained |
| `100102` | Custom Linux journal marker for earlier Shuffle test | Historical real-event integration validated |
| `100103` | Previously reserved Application Event 101 candidate | Not deployed/validated here; keep reserved until reconciled locally |
| `100001` | Pre-existing local rule noted during cleanup | Preserved; exact content not exported or reclassified in this update |
| `100002` | Experimental duplicate PowerShell rule | Removed from active XML after test/backup; do not ship as a validated detector |
| `60122` | Built-in Windows authentication failure | Event 4625 test validated, level 5 in this lab |
| `60115` | Built-in account lockout | Event 4740 test validated, level 9 in this lab |

Built-in IDs are not custom work. Reserve/check new IDs against all deployed private rule files, not just this table. Negative-test execution for the original detector remains undocumented.
