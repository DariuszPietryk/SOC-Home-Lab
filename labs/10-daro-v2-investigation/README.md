# Lab 10 - DARO V2 evidence collection and queued investigation

[Home](../../README.md) · [Setup and validation](../../docs/build-guide/18-daro-investigation.md) · [Demonstration](DEMONSTRATION.md) · [Scope example](examples/investigation_scope.py)

**Recorded milestone:** 27 December 2026. **Status:** read-only investigation and local report generation working; automated report publishing and response remain unfinished.

## What I was trying to achieve

Initial triage could describe an alert, but I wanted the lab to retrieve supporting evidence and make its limits visible. I kept the working V1 ingestion path and added a separate V2 investigation layer on the dedicated AI host.

## Local inference and specialist agents

I added a second GPU and dedicated model storage, then tested the recorded `qwen3.6:27b` model through Ollama. The RTX 4060 Ti 16 GB and RTX 3060 12 GB both contributed to inference. Their memory is not one physically unified pool. Both cards completed the recorded VRAM tests without errors; that does not establish permanent hardware reliability.

I installed Google ADK and LiteLLM in a virtual environment. The first agent used an offline rule lookup. I tested both an existing rule and a missing rule before adding live tools. I then built triage, endpoint and historical-correlation agents and exercised an interactive ADK orchestrator that delegated to them.

## Evidence access and restrictions

| Evidence source | Implemented access / recorded check |
|---|---|
| IRIS | Dedicated alert-read identity, customer/source checks, original Wazuh evidence rather than previous AI conclusions |
| Wazuh API | Dedicated RBAC identity; rule-file access and approved endpoint lookups; manager endpoint excluded from the endpoint tool |
| Indexer | Dedicated read role and document-level restrictions to WIN11-SOC/DC01; bounded historical searches |
| SSH link | Dedicated tunnel identity; remote commands and forwarding to an unapproved destination both rejected in tests |
| Local output | Original evidence bundle and model report stored together for later review |

The Indexer test returned 1,038 permitted documents, zero restricted manager documents and HTTP 403 for administrative role information. These are counts from one test index. Write/delete denial was not independently exercised. Document-level filtering is not a substitute for removing write privileges.

The Indexer uses a documented compatibility exception for its legacy CA: chain and hostname verification remain enabled, with a leaf-certificate pin checked before credentials are sent. Strict certificate-format verification is relaxed only for that client. The wrong-pin negative test was requested but its result is not captured in the reviewed record; compliant CA replacement remains future work.

## Automation beyond the interactive ADK session

For automated investigations I used deterministic Python evidence collection, then supplied a bounded evidence bundle to a structured-report model call. The automated worker does not give the model unrestricted live tools. This is distinct from the interactive ADK delegation test.

A scope planner selects the allowed endpoint and time range from validated event fields. A persistent SQLite queue deduplicates jobs, tracks attempts and uses leases. IRIS discovery runs every minute; the worker checks jobs every 30 seconds. The recorded implementation used a 15-minute lease, three attempts and a ten-minute worker timeout. Discovery started after a demonstration baseline and capped each scan at 100 pages. Backlog and outage reconciliation still need broader testing.

## Controlled end-to-end result

A harmless, manually approved Caldera ability on WIN11-SOC generated rule `100101`, reached IRIS, was discovered and queued, and produced a local investigation report. The recorded detection-to-report time was **90 seconds**, including a **42.3-second worker run**, with one investigation attempt and no duplicate job. This is a single demonstration, not a service-level target.

I reviewed the output rather than treating completion as accuracy. The report underweighted elevated execution and time-of-week context. A Defender Event 5007 was independently found among six retrieved historical alerts, but its causal relationship to the PowerShell activity was not established. A benign test marker did not prove authorisation on its own.

## Where I am now

MCP deep investigation is not operational. Automated V2 report publication to IRIS, completed case escalation, account disablement and endpoint containment are not verified. Velociraptor now works manually in [Lab 11](../11-velociraptor-dfir/README.md); connecting it to DARO is a later milestone. Human review remains necessary for findings and response decisions.
