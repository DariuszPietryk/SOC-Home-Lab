# Ollama and the dedicated DARO AI host

[Home](../../README.md) · [Inventory](../../architecture/inventory.md) · [V2 investigation case](../../labs/10-daro-v2-investigation/README.md)

I moved local inference from the small Proxmox VM to a dedicated Ubuntu host. It now has an RTX 4060 Ti 16 GB and RTX 3060 12 GB. Both contributed to recorded inference and passed the observed VRAM tests. The CPU and system RAM are not specified in the reviewed record.

I migrated model storage to a dedicated ext4 1 TB SSD at `/srv/daro-ai/models`, preserved the original copy for rollback and added mount dependencies. The recorded V1 model is `daro-soc:latest`; V2 uses the recorded `qwen3.6:27b` identifier. Those are lab observations, not claims about current upstream releases or benchmark quality.

Open WebUI is deployed for interactive models/knowledge. The later Ollama listener is loopback-only; an authenticated HTTPS gateway exposes the approved SOC triage path. Open WebUI workspace knowledge is not automatically included when Shuffle calls the underlying model through its API.

Interactive ADK agents and the automated evidence-bundle/report path are documented separately in [Lab 10](../../labs/10-daro-v2-investigation/README.md). Unsupported evidence, risk context and MITRE conclusions still require analyst review.

## Earlier CPU prototype

![November small-model listing](evidence/initial-qwen-model.png)

This is the original Qwen3 0.6B listing on the retired CPU VM. It supports that historical stage, not the current GPU deployment. The November smoke test is retained in [Lab 07](../../labs/07-iris-ollama-triage/README.md). Proxmox VM 130 was removed; the earlier VMware migration plan was superseded.
