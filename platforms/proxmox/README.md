# Proxmox VE

[Home](../../README.md) · [Inventory](../../architecture/inventory.md)

I use the 32 GB mini PC for DC01 (100), Wazuh (110), SOAR/IRIS/guard/retry (120) and Velociraptor (140). The old Ollama VM 130 was removed after the physical AI host took over. IRIS and the guard share SOAR rather than being additional VMs.

December work included boot ordering, root-filesystem storage recovery and guest filesystem expansion for the new DFIR server. Root storage and the VM thin pool needed separate checks. High host-side memory usage did not itself establish Windows guest memory pressure.

[Foundation guide](../../docs/build-guide/01-proxmox.md) · [December operations](../../docs/build-guide/16-operations-and-pki.md) · [Velociraptor](../../labs/11-velociraptor-dfir/README.md)

Management uses the documented separate bridge/path. Shared lab connectivity is not a comprehensive isolation audit. Operational configuration, addresses, backups and credentials stay private.
