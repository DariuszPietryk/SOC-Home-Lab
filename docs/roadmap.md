# Roadmap

[Home](../README.md)

## Completed, dated milestones

- [x] Original PowerShell child-rule positive test, synthetic Shuffle workflow and earlier real Linux-event forwarding.
- [x] Caldera agent/transport training and a blue-team response exercise with successful response ability results.
- [x] Fresh Windows Server build directly on Proxmox; AD DS/DNS and Windows domain join.
- [x] Ubuntu realmd/SSSD domain join; Servers OU, AD-user authentication/groups and automatic home-directory creation verified.
- [x] DC01 Wazuh enrollment and controlled failed-login/account-lockout detection tests.
- [x] Ordinary Sysmon Event 1/5 searchable through JSON archives and Filebeat.
- [x] Existing encoded PowerShell rule `100101` retest and duplicate experimental-rule cleanup.
- [x] IRIS on the Shuffle VM; stored synthetic alert; basic Ollama API call and simple model-name mapping.
- [x] Hardcoded Python action smoke test, explicitly `TEST_ONLY`.

## Current priority — finish the evidence path

- [ ] Verify the Python-generated test note is actually stored in IRIS after the latest mapping.
- [ ] Replace the hardcoded model prompt and synthetic Python output with real data processing.
- [ ] Parse and validate model JSON, field types, allowed verdicts and supporting evidence independently.
- [ ] Test malformed/contradictory/unsupported responses and API/timeouts with human-review fallback.
- [ ] Serialize validated notes safely, map severity correctly and prevent duplicate records.
- [ ] Test automatic forwarding of a new Windows detection into the updated workflow.

## Next lab iterations

- [ ] Run/record the original PowerShell negative test and broader false-positive cases.
- [ ] Correlate the specific Caldera response exercise with Wazuh telemetry/detections.
- [ ] Enroll the already domain-joined Ubuntu target in Wazuh and verify fresh Linux authentication/security events.
- [ ] Record the active Ollama base model and custom-model metadata before the next benchmark.
- [ ] Define archive retention and monitor storage/index growth.
- [ ] Revalidate temporary adapter removal and intended home/management deny paths.
- [ ] Complete and test controlled routing between intended lab zones.
- [ ] Verify iMac RAM installation before any Ollama VMware move; rebenchmark/test after migration.
- [ ] Add deterministic PowerShell decoding; CyberChef integration remains proposed.

A production-ready autonomous AI analyst, automated closure and an installed 64 GB iMac/VMware AI guest are not completed milestones. The working goal is a reliable, explainable, analyst-reviewed lab workflow.
