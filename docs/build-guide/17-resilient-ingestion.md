# 17 - Normalisation, guarded ingestion and AI recovery

[Guide index](README.md) · [Case study](../../labs/09-resilient-live-ingestion/README.md)

I built this alongside the earlier replay workflow, then cut over the selected live detections after testing. Credentials, customer IDs and operational workflow exports stay private. The exact deployed guard/retry source files are not included in the available project files; this guide documents the implementation and verification sequence rather than pretending to export those services.

## 1. Keep a working baseline

Duplicate the existing workflow for replay testing. Preserve its private configuration separately. Record the current Wazuh integration selector without copying hook URLs or tokens into documentation. Do not stop a working webhook until the replacement has been tested.

## 2. Normalise evidence before requesting AI

Accept a raw Wazuh object, a JSON string or the live `all_fields` envelope. When wrapped, parse the inner event and compare the IDs. Reject missing or mismatched identities. Preserve the original timestamp, rule, endpoint and source content.

Run the public offline contract checks from the repository root:

```bash
python3 -m unittest discover -s tests -v
```

The [contract example](../../labs/09-resilient-live-ingestion/examples/event_contract.py) demonstrates these boundaries using synthetic data. It makes no network requests and is not the deployed normaliser.

## 3. Create an evidence-rich IRIS alert independently of AI

Resolve destination/customer permissions and enum IDs against the local IRIS API. Extract actual endpoint, process, path and hash evidence; add native assets/observables only when their types are known. Tag observed indicators as unverified. A hash value is not a reputation lookup.

My recorded severity policy retains detection priority independently of the model:

| Valid Wazuh level | Initial IRIS label |
|---|---|
| 0-3 | Informational |
| 4-7 | Low |
| 8-10 | Medium |
| 11-13 | High |
| 14-15 | Critical |

The deployed prototype condition included 16 at the upper end; Wazuh's documented scale ends at 15. Invalid-level behaviour needs an explicit boundary test before further reuse. Local IRIS numeric IDs are not a portable mapping.

## 4. Test the guard and workflow conditions

The guard owns creation and persistent duplicate state. A stable live reference uses manager plus Wazuh event ID, not just a hostname, rule ID, hash or process GUID. Those can legitimately recur across different alerts.

| Guard result | Recorded workflow handling |
|---|---|
| 201 / created | Continue with AI enrichment of the new IRIS alert |
| 200 / duplicate | Return the existing alert ID; skip repeated creation/triage |
| 503 / retry or lookup failure | Stop downstream processing and investigate; do not silently discard the original event |
| Authentication or normalisation failure | Stop the path and fix the input/configuration |

Require the expected HTTP status and parsed decision. A Shuffle action wrapper reporting success can still contain an HTTP failure. Test new input, identical replay, eight simultaneous submissions, service restart and full shutdown/startup. The recorded concurrency result was one creation and seven duplicates; crash-boundary and delivery-outage coverage remains incomplete.

## 5. Add AI enrichment and an offline path

Use the authenticated gateway, verified TLS and the approved SOC model. Update the guard's returned IRIS alert ID. Preserve original severity/evidence. Deliberately stop the gateway during an agreed test window: IRIS should still retain the original alert, asset/indicators and a manual-review note. Restore it after the test.

Keep the three identities distinct: ingestion-guard token, AI-gateway token and IRIS API key. Store them in private integration credentials/systemd credentials; never in a public command, URL or sample export.

## 6. Enable bounded recovery and cut over

The recorded worker finds eligible `ai-pending` live alerts, waits five minutes, skips assigned or modified records and updates the existing alert. Its timer runs about every five minutes with a three-job cap. Test dry-run, one explicit recovery, scheduled recovery and analyst-edit protection. IRIS update races remain a limitation.

Switch the intended Wazuh integration to the replacement webhook while preserving its secret ID and rule filter. Install CA trust in the Wazuh runtime, validate configuration, then generate one harmless marker:

```bash
logger -t soclab03 "SOC_LAB_03_TEST DECEMBER_PIPELINE_CHECK"
```

Verify the same live event through Wazuh, Shuffle, guard and IRIS. Roll back to the saved working integration if the new path fails. The later [Windows demonstration](../../labs/10-daro-v2-investigation/DEMONSTRATION.md) adds an actual endpoint detection. General alert recovery during Shuffle/IRIS outages is still open.
