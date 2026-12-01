# Ollama — Local triage experiment

[Home](../../README.md) · [Workflow case study](../../labs/07-iris-ollama-triage/README.md)

I deployed Ollama on Proxmox VM 130, downloaded Qwen3 0.6B and tested a custom `soc-l1-analyst`. Later configuration notes specify Qwen3 1.7B; the active custom model's runtime base still needs a recorded metadata check. Shuffle can call the lab API. One recorded request took around two minutes on the CPU VM.

![Initial small-model download and local listing](evidence/initial-qwen-model.png)

This image records the `qwen3:0.6b` download/listing stage. It does not confirm the later custom model's active base or a VMware migration. Its displayed model digest is an image/model identifier, not a credential.

I observed unsupported evidence details and overclassification in model responses. The model is not a reliable autonomous incident authority. Independent parsing/evidence checks are planned, and the latest Python node is only a hardcoded output test.

Moving Ollama to a VMware guest after the iMac memory upgrade is planned; the later integration still used VM 130. Open WebUI was proposed but is not documented as deployed. Current live software patch versions should be checked locally rather than inferred from older notes.
