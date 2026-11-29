# Lab 04 — Caldera response training on a Linux target

[Home](../../README.md) · [Platform](../../platforms/mitre-caldera/README.md)

**Recorded exercise:** 22 November 2026. **Scope:** authorised lab VMs only.

## Objective and setup

I moved beyond dashboard access into Caldera training, agent communication and a controlled blue-team response exercise. Caldera and the Ubuntu target were VMware guests; the exercise was separate from my Wazuh detection validation.

I worked with Sandcat/Manx contact behaviour, bootstrap abilities and manual operations. One useful access issue was that the dashboard loaded through SSH while the Manx terminal returned no useful output. Forwarding the separate WebSocket service alongside the web UI restored the interactive checks.

## Response exercise

1. I established a training TCP connection using Netcat between the Caldera host and authorised Linux target.
2. I verified the connection before running the blue-team Incident Responder training operation.
3. The ability table recorded successful discovery rows and a successful `Kill rogue process` response row.
4. The target's Netcat process reported `Killed`, and the previously connected socket was no longer present.
5. I completed the certificate challenge. A certificate document and its identifying details are not published here.

![Successful Caldera response ability rows](evidence/caldera-response-abilities.png)

The table timestamp is 22 November 2026. **The screenshot still shows the operation as running**; it supports individual ability results, not a final Finished-state claim. My completion report and the observed termination are recorded separately. The short displayed training-agent label is not an authentication key.

## What I learned

- A working UI does not establish that every plugin transport works through the same tunnel.
- An established socket, process termination and an operation's final state are different checks.
- A training flag/certificate is not evidence that Wazuh detected the same activity.
- Manual operations require deliberate review of commands rather than approving every available ability.

## Reproduction reference

The [training runbook](../../docs/build-guide/14-caldera-and-tunnels.md) describes the setup/checkpoint sequence with placeholder endpoints. It uses the installed training plugin's own commands, scoped lab permissions and a disposable target. Live deployment URLs, access tokens and full operation exports are excluded.

## Remaining work

I have not yet correlated this specific response exercise with a Wazuh alert, Sysmon trail or Shuffle action. That is the next detection/investigation iteration rather than an implied result of this training.
