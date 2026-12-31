# Lab 09 - Live alert ingestion that survives AI downtime

[Home](../../README.md) · [Reproduction and test matrix](../../docs/build-guide/17-resilient-ingestion.md) · [Offline contract example](examples/event_contract.py)

**Recorded milestone:** 22 December 2026. **Status:** live guarded ingestion, deterministic enrichment, duplicate handling and AI recovery demonstrated in the lab.

## Why I changed the workflow

The November workflow used synthetic input and a fixed Python result. In December I moved to actual Wazuh alerts. I wanted IRIS to retain the original detection even when the AI host was offline, and I wanted retries to reuse the existing alert instead of making more records.

## What I built and tested

I first normalised replayed Wazuh evidence and created the IRIS alert before requesting AI triage. The original timestamp, source reference, host/process details and raw evidence were preserved. I then added native IRIS assets and observed, unverified indicators. Both AI-online and AI-offline tests returned one endpoint asset and three indicators for the selected replay.

I mapped the original Wazuh level to an independently chosen IRIS severity. A level-12 detection remained High in IRIS even when the model recommended Medium. The model's opinion did not silently downgrade the detection. IRIS enum IDs were discovered locally rather than inferred from their numeric order.

Sequential duplicate checks were useful but did not solve concurrent submissions. I added an authenticated HTTPS ingestion guard on SOAR with persistent SQLite state. The recorded eight-request concurrency test produced **one new IRIS alert and seven duplicate responses**, all referring to the same alert. Restart and full shutdown/startup checks followed. This is a lab result, not a proof of exactly-once delivery under every failure condition.

## From replay to live input

The live Wazuh integration wrapped the event in `all_fields`; replay input did not. I updated the normaliser to accept both, checking the outer and inner alert IDs when wrapped. I also removed replay labels from live metadata and used `wazuh:<manager>:<event-id>` as the live source reference.

The final live Linux marker test travelled over certificate-verified HTTPS from Wazuh to Shuffle, through the guard into IRIS, then received DARO triage. The recorded alert-creation latency was about **nine seconds for that one test**. Windows endpoint delivery was subsequently demonstrated in [Lab 10](../10-daro-v2-investigation/README.md).

## AI outage recovery

Stopping the AI gateway left the original IRIS alert available with its evidence and an `ai-pending` tag. After restoring the gateway, the retry worker updated that same alert. A systemd timer was enabled for five-minute retries, a five-minute minimum age and at most three jobs per run. It skips assigned or analyst-modified alerts.

The retry worker reduces the risk of overwriting analyst changes. The existing IRIS API does not provide an atomic compare-and-update guarantee for this design. End-to-end recovery from Shuffle or IRIS delivery outages remains a separate test.

## Current flow

```mermaid
flowchart TD
  W["Wazuh alert"] --> N["Shuffle normaliser"]
  N --> G["HTTPS ingestion guard"]
  G -->|"New event"| I["IRIS original alert"]
  G -->|"Duplicate"| D["Return existing alert ID"]
  I --> A["DARO gateway triage"]
  A --> U["Update same IRIS alert"]
  I -->|"AI pending"| R["Scheduled recovery worker"]
  R --> U
```

The [guide](../../docs/build-guide/17-resilient-ingestion.md) includes cutover and rollback checkpoints. The public Python example tests input contracts locally; it is an offline reference, not an export of my running guard, retry worker or Shuffle workflow.
