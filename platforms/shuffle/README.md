# Shuffle, IRIS and resilient ingestion

[Home](../../README.md) · [Live-ingestion case](../../labs/09-resilient-live-ingestion/README.md) · [Guide](../../docs/build-guide/17-resilient-ingestion.md)

I run Shuffle and IRIS 2.4.29 on Proxmox VM 120, alongside the ingestion guard and AI enrichment retry service. I preserved the separate `shuffle` and `dfir-iris` projects and their data after correcting an early project-name conflict.

The current recorded flow accepts selected actual Wazuh alerts, preserves evidence in IRIS before AI, creates native assets/observables and uses independent severity mapping. The guard prevents the tested duplicate submissions. AI enrichment updates the same alert; a bounded retry worker can recover pending analysis after an outage.

The live integration uses verified HTTPS and currently selects `100101,100102`. It is not a feed of every Wazuh alert. Replay and live metadata remain distinct. The earlier [November prototype](../../labs/07-iris-ollama-triage/README.md) is historical.

Actual hooks, tokens, customer/account IDs, Compose environments and workflow exports are private. General delivery-outage recovery and concurrent analyst-edit protection still need broader testing. A successful action wrapper does not replace checking the HTTP result and the stored IRIS record.
