# Wazuh rule register

[Home](../README.md)

| ID | Kind / purpose | Latest recorded state |
|---|---|---|
| `100101` | Custom encoded PowerShell child rule of `92057` | Original positive test, November retest and 29 December positive match at level 13; retained |
| `100102` | Custom Linux journal marker for earlier Shuffle test | Earlier and December live Linux-marker tests; currently selected with 100101 for Shuffle forwarding |
| `100103` | Earlier Application Event 101 reservation; later PowerShell file candidate | Conflicting reservation/proposal; reconcile before assigning or deploying |
| `100104` | Proposed PowerShell network candidate | Not deployed or validated |
| `100105` | Proposed process/file/network correlation | Not deployed or validated |
| `100001` | Pre-existing local rule noted during cleanup | Preserved; exact content not exported or reclassified in this update |
| `100002` | Experimental duplicate PowerShell rule | Removed from active XML after test/backup; do not ship as a validated detector |
| `60122` | Built-in Windows authentication failure | Event 4625 test validated, level 5 in this lab |
| `60115` | Built-in account lockout | Event 4740 test validated, level 9 in this lab |

Built-in IDs are not custom work. Reserve/check new IDs against all deployed private rule files, not just this table. A December non-encoded control was observed, but it used a different identity/integrity from the positive test. The proposed same-user controlled retest remains unverified. New IDs are not included in the existing `100101,100102` forwarding selector.
