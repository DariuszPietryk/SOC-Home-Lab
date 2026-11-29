# Network evolution

[Home](../README.md)

My original Windows detection ran before the later physical networking changes. Moving Wazuh/Shuffle to Proxmox made the VMware-to-server path a separate troubleshooting problem.

The dated shared-VLAN baseline placed the two dedicated lab access links in VLAN 122 and restored Windows-to-Wazuh connectivity. Later work used SSH jumps/tunnels for management and additional local service APIs. That progression established particular working paths, not a blanket claim of tested network isolation.

I also encountered overlapping physical/VMware subnets, a duplicate address from a still-active Netplan backup and temporary download adapters. Those are reasons to inspect routes, merged configuration and actual permitted/denied traffic after each change.

The latest inventory keeps Ollama on Proxmox; its VMware relocation is planned. The [current topology](../architecture/current/README.md) and [roadmap](roadmap.md) distinguish implemented paths from pending segmentation and migration.
