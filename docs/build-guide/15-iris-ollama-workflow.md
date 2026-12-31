# 15 — IRIS and local AI workflow checkpoints

[Guide index](README.md) · [Case study](../../labs/07-iris-ollama-triage/README.md)

**Historical guide - November 2026.** For the later implementation use [guide 17](17-resilient-ingestion.md) and [guide 18](18-daro-investigation.md).

This describes the November setup sequence and its stopping point. It is not a claim that a finished AI validator or autonomous response system exists.

## Platform setup and access

1. On VM 120, inspect CPU/RAM/storage and merged Netplan configuration. My duplicate address persisted because a backup still ended in `.yaml`; a runtime deletion alone would not prevent reload.
2. Deploy the official IRIS 2.4.29 release as a separate Compose project alongside Shuffle, using non-conflicting ports, private secrets and persistent volumes. Verify both stacks under measured load rather than treating a suggested allocation as a minimum guarantee.
3. Create a dedicated IRIS integration account, appropriate alert permissions and customer access. Keep the key in private integration configuration. Resolve actual destination/customer/enum IDs locally, not from example numbers.
4. Deploy Ollama on the separate VM, download a small model during a controlled window and verify a local request. My initial listing confirms Qwen3 0.6B. Later custom-model configuration notes use Qwen3 1.7B; record `ollama list` and `ollama show soc-l1-analyst` locally to confirm the actual active model before comparing performance. Restrict the API to the intended lab source; the API is not made safe by merely choosing a private address.
5. Verify temporary adapters/default routes and desired firewall policy after downloads. The planned VMware move must be retested rather than inferred from the purchased RAM.

## Synthetic integration sequence

1. Start the intended Shuffle webhook and use the included [synthetic alert](../../labs/07-iris-ollama-triage/examples/synthetic-alert.json). It is not a live Windows event.
2. Configure the IRIS Add alert action with proper numeric IDs, timestamp and customer membership. Verify both API status/body and the actual alert in IRIS. The test's Low severity is not a correct automatic mapping of Wazuh level 13.
3. Configure an HTTP POST to the private Ollama `/api/chat` endpoint, a fixed test prompt and `stream: false`. A valid API response alone is not a correct classification.
4. Use a full webhook execution for downstream mapping checks. An individual Test Action result does not establish the entire workflow's state or timing. In the recorded successful run, the full workflow took about 3 min 12 sec.
5. Verify the HTTP response path through the actual installed app's result. Simple model-name substitution worked in IRIS; directly inserting the model's nested JSON string caused HTTP 400. Don't assume one fixed Liquid expression or hand-built Python string is valid across app versions.

## Latest Python smoke test

The node between HTTP and IRIS uses [the fixed-output test](../../labs/07-iris-ollama-triage/tests/python_action_smoke_test.py). The confirmed output has verdict `NEEDS_SECOND_OPINION`, status `TEST_ONLY` and closure false. Select the actual output variable, recorded here as `$shuffle_tools_1.message.iris_note`, for the IRIS note.

**Next verification:** run the synthetic webhook once and inspect the newly stored IRIS note. The latest record stops before that stored result, so this remains a checkpoint rather than a completed outcome.

## Work that is not yet implemented

- Actual incoming Wazuh event fields in place of the fixed model prompt.
- Safe transport of response data into code as data, never executable source interpolation.
- Independent parsing, allowed values, schema/type and evidence-reference checks.
- Contradictory/unsupported-output handling, timeouts and a tested human-review failure path.
- Severity mapping, unique source references/idempotency, reliable note serialization.
- Automated forwarding/retest of a new real Windows detection through the whole updated path.

Ollama supports JSON/schema output controls; those still do not verify truth or evidence support. A model claiming that activity is benign does not establish legitimate activity or authorise closure.

References: [IRIS alert API](https://docs.dfir-iris.org/2.4.24/_static/iris_api_reference_v2.0.1.html), [Ollama chat API](https://docs.ollama.com/api/chat).
