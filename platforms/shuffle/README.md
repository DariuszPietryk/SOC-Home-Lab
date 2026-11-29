# Shuffle SOAR and DFIR-IRIS

[Home](../../README.md) · [Latest case study](../../labs/07-iris-ollama-triage/README.md)

I run Shuffle and a separate IRIS 2.4.29 Compose project on Proxmox VM 120. Their combined runtime was checked before adding the new integration. My earlier real Linux-event workflow remains a separate validated exercise.

The newer investigation flow creates IRIS alerts from synthetic JSON and can call Ollama. Simple dynamic model-name mapping worked; the full model assessment and independent Python validation are still being developed. The latest action returns fixed `TEST_ONLY` data and does not validate model evidence.

Actual hooks, account/customer identifiers, API keys and Compose environments are private. Retention, resource pressure and duplicate-record prevention remain active considerations.
