# 19 - Velociraptor server, client and first collection

[Guide index](README.md) · [Case study](../../labs/11-velociraptor-dfir/README.md)

This follows my recorded 0.77.6 deployment. Check current upstream requirements and package integrity when reproducing it. Generated configuration contains trust/access material and stays private.

## 1. Prepare a separate server

Create the Ubuntu VM on the intended lab bridge after checking actual Proxmox root and VM storage separately. My VM 140 used 2 vCPU, 4 GiB RAM and a 40 GiB disk. Do not add a general internet adapter merely to download a package.

Obtain the official release on a connected management machine, verify its vendor digest/signature as available, and transfer through an approved path. Generate a private server configuration and install the service following the upstream deployment instructions. Do not reuse example keys or upload the generated configuration.

Verify locally on the server:

```bash
systemctl is-active velociraptor_server.service
systemctl is-enabled velociraptor_server.service
ss -lnt
```

My recorded client frontend was on the lab address/8000. GUI/8889 and other internal services were on loopback. Check the actual effective bindings before exposing a tunnel.

## 2. Access the GUI through SSH

Compare the VM's host fingerprint at its console. For a reused address, investigate the identity change before replacing a stored key. Use a private alias with `ProxyJump proxmox` and a loopback-only forward.

Example structure in [the December SSH example](../../configs/ssh/december-access.example). Substitute values privately, then on the iMac:

```bash
ssh -N -o ExitOnForwardFailure=yes velociraptor-web
```

A blank terminal is normal for `-N`; keep it running. Check the local listener and use the browser on that same machine. Establish and verify the service's certificate trust before normal authenticated use.

## 3. Separate administrator and analyst access

Create a dedicated administrator before reducing the ordinary user's rights. Check organisation membership as well as password authentication. In my deployment the Analyst role retained client-label permission. A future DARO forensic identity needs a narrower policy rather than inheriting that role unquestioned.

## 4. Generate a client-specific package

Retrieve the official Windows MSI, verify its integrity and generate the intended organisation's **client** configuration. Check the `server_urls` field locally; `localhost` on the Windows endpoint means that Windows machine, not the forensic server.

On an authorised packaging machine, with the verified binary and private client configuration available:

```bash
velociraptor config repack --msi velociraptor-windows.msi \
  client.config.yaml WIN11-SOC-velociraptor.msi
```

Names above are generic local package filenames. Record the repacked package's new hash and compare it after transfer to Windows. Keep both generated configuration and repacked installer private. Do not distribute the server configuration to endpoints.

## 5. Enrol and validate the chosen Windows target

Use the approved ISO/transfer path. On WIN11-SOC, compare the package hash and verify the approved frontend port. Install the repacked MSI with administrative permission, then inspect the service:

```powershell
Get-Service *velociraptor*
```

Verify the correct endpoint appears in the GUI. A service running locally alone is not proof of enrolment. I corrected the client destination and then observed WIN11-SOC online.

## 6. Collect one bounded artifact

Select WIN11-SOC, open Collected Artifacts, create a collection for `Windows.System.Pslist`, then inspect its status and result rows. Compare PID/PPID, paths, command lines and executing identities. Preserve collection scope and identifiers privately. A signed executable or familiar name does not prove benign behaviour.

Manual process collection is the current verified milestone. Automated DARO/MCP collection, quarantine/release and AD containment were not completed. Preserve that boundary when repeating the exercise.

References: [Velociraptor deployment](https://docs.velociraptor.app/docs/deployment/), [client repacking](https://docs.velociraptor.app/docs/deployment/clients/).
