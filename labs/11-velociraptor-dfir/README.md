# Lab 11 - Adding Velociraptor and collecting endpoint evidence

[Home](../../README.md) · [Installation and checks](../../docs/build-guide/19-velociraptor.md)

**Recorded work:** late December 2026. **Status:** server and WIN11-SOC client working; first manual process collection completed.

## Why I added it

Wazuh alerts and historical searches gave me useful context, but I also wanted direct forensic evidence from an endpoint. I added Velociraptor as a separate DFIR service before attempting any AI or containment integration.

## What I did

I recovered Proxmox root-filesystem space, removed the redundant Ollama VM after moving inference to the physical AI host, and created Velociraptor VM 140. The Ubuntu guest was provisioned with 2 vCPU, 4 GiB RAM and a 40 GiB disk. I also expanded its root logical volume into available guest space.

The server ran Velociraptor 0.77.6. I kept its GUI on loopback and used an SSH jump through Proxmox to reach it from the iMac. The client frontend was reachable on the lab network. When a reused address triggered an SSH host-key warning, I compared the new fingerprint with the VM console before trusting it.

I separated administrator and analyst accounts. An access error after login was an organisation/role problem, not failed password authentication. I repaired the role assignment without reinstalling the service. I also noted that the Analyst role retained client-label permission, so it must not be described as a strictly read-only AI identity.

## Windows client and first collection

I verified the official Windows package, generated a client configuration, repacked the MSI and transferred it to WIN11-SOC using controlled file-transfer media. I kept the server configuration private. The client initially pointed at `localhost`; I corrected the intended frontend address while preserving its trust configuration and restarted it.

WIN11-SOC then appeared in Velociraptor. I ran `Windows.System.Pslist` and inspected the returned process evidence. The record shows standard Windows processes, executable paths and signature information. A trusted signature or familiar filename does not establish that a process is safe.

## Recorded checks

| Check | Result |
|---|---|
| Server service and startup | Running / enabled |
| GUI access | Working through the iMac/Proxmox SSH path |
| Role separation | Administrator and Analyst roles restored and checked |
| WIN11-SOC enrolment | Confirmed by the endpoint appearing in the GUI |
| Manual process collection | Results returned |
| DC01 forensic client | Not deployed in this record |
| DARO/MCP integration | Pending |
| Device isolation / release | Pending |

The [guide](../../docs/build-guide/19-velociraptor.md) explains the sequence and the checks. The public repository excludes generated client/server configurations, repacked installers, collected artifacts, device identifiers and credentials.
