# Public evidence and privacy review

[Home](../README.md) · [Security policy](../SECURITY.md)

## Update review — 29 November 2026

The new material describes generic VM roles, documented tests and placeholder procedures. Live addressing, personal home paths, private domain names/SIDs, credentials, keys, live webhook paths and full configuration exports are excluded. The private working PDFs are not public deliverables.

Seven newly selected screenshots were reviewed at full resolution and recorded in the [dated image manifest](reviewed-images-2026-11-29.json). They show Caldera ability results, Windows build/health checks, a Wazuh result table, the workflow canvas, the synthetic Python output and an initial Ollama model listing. Selection/extraction preserves the screenshot content; no fabricated or generated dashboard evidence is included.

The images contain generic technical role labels, built-in account names, rule IDs, timestamps, a short Caldera training-agent label and a public model digest. None of those displayed values is a password, agent authentication key or access token. Detailed SID/FQDN, raw event, private network and IRIS-record captures are excluded.

The original evidence-review manifest remains separate; its exact earlier bytes are not replaced by the dated list. The combined current repository was checked against both review manifests, retaining the seven earlier images alongside the seven new selections. Prior Git history is outside this file review.

## Domain-integration follow-up

I rechecked the later Ubuntu results before updating its status. The public walkthrough records the successful realmd/SSSD join, AD authentication/groups, Servers OU and automatic home creation using local prompts and generic role labels. It includes no actual domain name, account principal, SID, private address, password or captured home-directory path. The identity screenshots stay private because they contain those identifiers. No additional screenshot is included in this correction.

The current inventory and status pages distinguish that completed domain integration from Ubuntu Wazuh enrollment, which has not been verified. The Ollama notes also distinguish the later 1.7B configuration text from an independently recorded active base model.

## Check scope

Publication checking covers text patterns, allowed file types, relative links, syntax and exact hashes of registered images. It cannot establish every possible secret is absent or validate live infrastructure. The latest source records end before the final Python-note write is verified, and the documentation preserves that limitation.

## Connected-repository verification

The update was reconciled with the existing main-branch tree rather than replacing the repository wholesale. Existing files were preserved, the original PowerShell case study links to its dated follow-up, and the root ignore rules now exclude common private logs, configuration and VM exports. The combined local tree passed the full checker with all relative links resolved and all 14 reviewed image hashes unchanged. These checks do not scan every historical commit or test running services.
