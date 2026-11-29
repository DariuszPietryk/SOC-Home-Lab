# 11 — Session validation and maintenance

[Guide index](README.md) · [Current status](../current-deployment.md)

I record what each stage proves rather than treating a running service as proof of a complete investigation pipeline.

| Stage | Check |
|---|---|
| Network | Intended physical/virtual attachment, allowed service paths and explicit denied paths |
| Domain | DNS discovery, relevant AD services/shares and normal-user authentication |
| Agent | Local service plus manager-side Active status |
| Event | Local generation, manager receipt and the correct archive/alert search source |
| Detection | Exact matching rule, event/time correlation and positive/negative scope |
| Automation | Trigger, API status/body and the actual stored downstream record |
| AI | Independent schema/value/evidence checks; currently unfinished, not implied by HTTP success |

After a change, verify service recovery and planned restarts, inspect resource pressure from meaningful host/guest measurements, and document the date/outcome. Current archive collection is intentional in the latest validated visibility exercise; its retention/storage policy and live setting need review. Temporary diagnostic collection should return to the intended setting, rather than all archive logging being disabled by habit.

Temporary download adapters, routes and firewall rules require explicit cleanup/revalidation. The latest Python test's selected note variable is a configuration checkpoint; a new IRIS record must still be opened to prove storage after that change.

Keep operational logs/configuration in private records. Review public changes and run the repository checks before committing. File checks do not test live VMs or inspect the entire existing remote history.
