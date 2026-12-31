# Lab 07 — Building a local AI-assisted investigation workflow

[Home](../../README.md) · [Setup and checkpoints](../../docs/build-guide/15-iris-ollama-workflow.md)

**Historical snapshot:** 29 November 2026. **Scope:** synthetic alert/API tests and a Python action smoke test.

> December follow-up: [Lab 09](../09-resilient-live-ingestion/README.md) records the working live ingestion/recovery path, and [Lab 10](../10-daro-v2-investigation/README.md) records investigations on the dedicated AI host. The fixed-output test below is retained as an earlier milestone.

## Objective

I am extending my detection lab with an investigation-recording path: receive an alert in Shuffle, request local model assistance and record useful findings in DFIR-IRIS. I want evidence-based recommendations for an analyst, not an unsupported model verdict closing an alert.

## Infrastructure I implemented

- DFIR-IRIS 2.4.29 in its own Compose project on the existing Shuffle VM, with separate service ports and persistent data.
- Both application stacks running together in the recorded check; capacity remains constrained.
- A separate Proxmox Ollama VM, an initial Qwen3 0.6B model and a custom `soc-l1-analyst` used in the API tests. Later configuration notes specify Qwen3 1.7B; I still need to record the active model's metadata to confirm that base at runtime.
- A Shuffle HTTP call to `/api/chat`, then an additional Shuffle Tools Python step before IRIS.

Ollama remains on Proxmox in the latest tests. Moving it to the iMac after a RAM upgrade is planned. Open WebUI and CyberChef are not claimed installed.

## Integration milestones and troubleshooting

| Stage | What happened | What it establishes |
|---|---|---|
| Synthetic webhook | Manually submitted Wazuh-shaped JSON reached Shuffle | Trigger/payload test; not automatic detector forwarding |
| IRIS alert creation | Fixed field-type/time errors, customer access and an invalid customer reference; test alert became visible | API acceptance plus stored test alert |
| Severity | The IRIS test displayed Low while Wazuh context was level 13 | Field IDs need explicit mapping; not severity parity |
| Ollama request | Early HTTP 500/cancellation and slow inference; a later request returned HTTP 200 after about two minutes | Reachability/inference, not a correct assessment |
| Complete webhook run | About 3 min 12 sec; HTTP and IRIS actions succeeded and the HTTP body became accessible | Network/API path; distinguishes full runs from individual action tests |
| Raw model note | Inserting the full model JSON string into IRIS produced HTTP 400; a plain note worked | Serialization/mapping issue was isolated, not definitively proven to have one cause |
| Simple dynamic value | The model name appeared in an IRIS note labelled unvalidated | Basic variable substitution/storage worked |
| Python action | Hardcoded structured result returned successfully | Python action output format only; no real parsing/evidence validation yet |

The cleanup UI had been set to None during the missing-results investigation. That did not establish a cleanup setting as the root cause. Inspecting the actual webhook execution was more useful than repeatedly changing that setting.

## November configured workflow

![Four-node workflow canvas](evidence/workflow-canvas.png)

**Webhook → HTTP/Ollama → Shuffle Tools/Python → IRIS.** The selected IRIS note variable is `$shuffle_tools_1.message.iris_note`.

![Synthetic Python action output](evidence/python-test-only-result.png)

The result explicitly contains `validation_status: TEST_ONLY` and `auto_close_allowed: false`. The [smoke-test script](tests/python_action_smoke_test.py) reproduces that fixed-output check. It does not read Ollama, validate a model decision or provide a deployed security control.

## Model limitations I observed

One test selected the expected high-level verdict but invented a change reference, account and hash. Other incomplete-evidence PowerShell tests were labelled suspected compromise when the intended policy called for a second opinion. That is a reliability finding, not evidence of autonomous analyst capability.

The proposed labels are `BENIGN`, `NEEDS_SECOND_OPINION` and `SUSPECTED_COMPROMISE`. None alone authorises automatic closure. Prompt instructions and valid JSON are not substitutes for checking evidence and the orchestration code.

## Stopping point on 29 November 2026

The final full run showing the Python-generated note actually stored in IRIS has **not** been verified after the latest mapping. The node still returns synthetic data and the model request still uses a fixed prompt. Dynamic Windows detection → validated model assessment → stored IRIS finding is therefore unfinished.

Next I need to verify the note, pass actual current-alert fields to the model, implement/test independent JSON and evidence checks, handle timeouts/malformed/contradictory outputs, map severity, prevent duplicate records and test human-review failure paths. Deterministic PowerShell decoding is a later planned stage.
