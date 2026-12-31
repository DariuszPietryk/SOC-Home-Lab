# Velociraptor DFIR

[Home](../../README.md) · [Case study](../../labs/11-velociraptor-dfir/README.md) · [Guide](../../docs/build-guide/19-velociraptor.md)

I added Velociraptor 0.77.6 to Proxmox VM 140 and enrolled WIN11-SOC. The GUI is reached through SSH while the client frontend is on the lab network. The first manual `Windows.System.Pslist` collection returned process evidence.

Administrator and Analyst roles were separated after an organisation-permission repair. The Analyst role retains client-label capability, so I have not described it as a strictly read-only AI role. A future DARO forensic identity needs its own restricted permissions.

DARO/MCP collection, device quarantine/release and AD containment remain future work. Generated configuration, repacked installers, collected artifacts and client identities are private.
