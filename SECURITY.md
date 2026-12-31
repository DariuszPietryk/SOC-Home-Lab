# Security and evidence policy

This is an educational lab for authorised systems. Personal devices, home infrastructure and storage are outside the emulation scope.

## Public documentation

I publish generic roles, architecture concepts, harmless tests, configuration placeholders and selected reviewed evidence. Credentials, API/enrollment keys, private webhook identifiers, session tokens, personal details, operational addresses, device identifiers and raw logs remain private.

The public evidence set is described in the [privacy review](docs/publication-review.md). Full service configuration, generated password archives, Wazuh agent keys and Caldera `conf/local.yml` are not included.

## Evidence review

New screenshots require full-resolution visual inspection, metadata review and registration of their exact hash. Browser profiles, URLs, prompts, side panels and hidden metadata can disclose information beyond the intended result. Original private evidence is kept separate from public exports.

The publication checker supports this review:

```bash
python3 scripts/check_repo.py
```

It is not a complete secret scanner. `.gitignore` also does not remove files that are already tracked, and a clean working tree does not establish that existing history is free of secrets.

## Credential exposure

An exposed credential must be revoked or rotated, then removed from published material and history using the hosting provider's supported process. Deleting only the current file is insufficient. Public issues must not repeat the exposed value.

## Operational boundaries

Administrative services are restricted to intended management paths. Allowed and denied routes require explicit tests before emulation; a failed ping does not prove isolation. Temporary raw-event archiving and outbound update access are returned to their intended settings after diagnosis.

## December AI and forensic material

I keep customer data, private knowledge sources, generated Velociraptor configuration/installers, API credentials, model weights, raw collections, SQLite databases and actual investigation reports outside the public tree. Public contract/scope examples and fixtures are synthetic and are labelled separately from executed lab work.

The current AI tools use separate read identities and bounded evidence. Human approval remains a prerequisite for future response; integrated account/endpoint remediation is not implemented. The documented Indexer TLS compatibility exception retains chain/hostname checks and a private leaf pin while compliant CA replacement remains open.

No new December screenshot was selected for publication. Relevant source views were inspected privately; the 14 previously reviewed images remain unchanged. Review of the final proposed tree does not establish that every historical object, chat attachment or running host is free of sensitive information.
