# 18 - Read-only DARO investigations and durable jobs

[Guide index](README.md) · [Case study](../../labs/10-daro-v2-investigation/README.md) · [Demonstration](../../labs/10-daro-v2-investigation/DEMONSTRATION.md)

I kept the existing gateway/IRIS ingestion path and developed the V2 investigation layer beside it. My private deployment uses several Python modules, credentials and systemd services. The public repository includes a reviewed scope example and test fixtures, not a complete export of that running project.

## 1. Prepare local inference

Check installed models, the active listener, available storage and GPU use on the dedicated AI host. Preserve the working V1 model. The recorded V2 model ID is `qwen3.6:27b`; this is the model used in the lab record, not a recommendation to assume a current upstream release.

```bash
ollama list
ollama ps
nvidia-smi
findmnt /srv/daro-ai
```

The models moved to a dedicated ext4 SSD. The service was configured to require that mount so a missing disk would not silently redirect writes onto the root filesystem. Keep an existing model copy until the migrated configuration is verified.

## 2. Prove a tool call before connecting live systems

Install ADK and the Ollama connector in an isolated virtual environment using the upstream instructions. The record reports ADK 2.17.1 and LiteLLM 1.115.1 with a clean dependency check; check compatibility in the environment being reproduced.

Start with a fixed, harmless offline rule lookup. Verify both a found and a not-found response and inspect the actual tool-call log. Then add restricted live evidence readers. Do not accept the model merely claiming to have queried a system.

## 3. Give each data source a limited identity

- IRIS: alert-read permissions and the intended customer scope. Read original event evidence, not previously generated AI conclusions.
- Wazuh API: explicit rule-file access and approved endpoint lookups. Keep impersonation, administration and active response outside that identity.
- Indexer: read permissions plus document-level restrictions for the approved Windows hosts. Test allowed data, excluded manager documents and denied administration separately.
- SSH link: a dedicated forwarding-only identity, independently checked host key and the intended Indexer destination. The recorded remote-command and unapproved-forward tests were denied.

Do not infer write/delete protection from document-level filtering. Those operations were not independently tested in the record. The restricted rule reader also cannot retrieve every detector; disclose a denied rule lookup rather than bypassing its permissions.

## 4. Document the Indexer TLS exception

Most renewed service certificates passed strict checks. The legacy Indexer CA lacked a required extension in the newer Python client. The recorded client keeps normal chain and hostname verification but relaxes `VERIFY_X509_STRICT` for that connection and verifies the expected leaf fingerprint before sending credentials.

Treat this as a temporary compatibility exception. Keep the pin and CA private, update pins through a trusted process after certificate renewal and plan a compliant CA replacement. The requested wrong-pin test has no confirmed result in the reviewed record. This repository does not ship a new certificate-bypass deployment snippet.

## 5. Separate interactive delegation from automation

I tested ADK triage, endpoint and correlation agents under an orchestrator. Each returned actual tool results. The automated worker then used deterministic Python evidence collection followed by a structured model report request; the model was not given unrestricted tools in that path.

The scope planner derives the endpoint and a bounded retrospective window from validated source evidence. Check ID type, explicit membership and matching name. Do not let an absent name match a missing dictionary key. Missing/invalid/future timestamps prevent historical expansion. The recorded initial window is ten minutes with a 20-alert cap.

The public [scope example](../../labs/10-daro-v2-investigation/examples/investigation_scope.py) exercises these fail-closed cases locally. It is not a substitute for server-side permissions.

## 6. Add persistence and verify one complete job

Use durable jobs with unique alert/source identity, attempts and a lease. Record evidence and the report separately. The lab uses SQLite, a 15-minute lease, up to three attempts and a ten-minute worker timeout.

IRIS discovery uses read-only access and pagination, starting beyond a demonstration baseline rather than investigating every old alert. It runs each minute; a worker timer runs every 30 seconds. The recorded discovery scan cap is 100 pages. Test duplicate enqueue, empty queue, claim/completion and report persistence before enabling discovery. Test actual outage recovery and backlog limits separately.

A timer-driven oneshot may correctly be inactive between executions. Read-only status checks on the AI host:

```bash
systemctl list-timers daro-discovery.timer daro-investigator.timer --all
systemctl status daro-indexer-tunnel --no-pager
```

Review the [demonstration](../../labs/10-daro-v2-investigation/DEMONSTRATION.md) and original evidence before any case decision. Job completion does not close an incident. Automated report write-back, MCP deep investigation and approved remediation remain future work.

References: [Google ADK](https://github.com/google/adk-python), [OpenSearch document-level security](https://docs.opensearch.org/latest/security/access-control/document-level-security/), [Ollama structured outputs](https://docs.ollama.com/capabilities/structured-outputs).
