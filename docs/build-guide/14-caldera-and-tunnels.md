# 14 — Caldera training and SSH access checkpoints

[Guide index](README.md) · [Case study](../../labs/04-caldera-response-training/README.md)

This runbook describes the authorised lab exercise sequence; actual endpoint values and agent deployment material remain private. Use the installed training plugin's release-specific procedure on disposable targets.

## Access and agents

1. Verify the Caldera service/UI, intended target, agent contact channel and lab firewall permissions.
2. Open the local UI tunnel. If the Manx console loads but commands return no output, check the plugin transport as well as the UI. My working setup required separate forwards for the UI and TCP 7012 WebSocket service.
3. Use [the placeholder SSH configuration](../../configs/ssh/lab-tunnels.example), substitute values privately and verify host identities. Local listeners are explicitly loopback-bound. An SSH tunnel does not start the Caldera server.
4. Verify the intended agent/group/platform and current contact. Keep access keys, deployment URLs, full configuration and personal shell output out of the public record.

## Controlled response exercise

1. Snapshot/prepare the intended training target and select the training plugin's Blue Team procedure.
2. Establish the designated Netcat listener/client connection on the approved lab hosts and exercise port. Test the socket state before the operation.
3. Review the Incident Responder adversary, group, fact source and planner settings against the installed training challenge. Restrict it to the intended disposable target; don't treat a later target group as automatically safe.
4. Inspect individual ability results. Compare the Netcat process state and connected socket after response.
5. Inspect final operation/cleanup state and the training flag separately. In my evidence image, successful ability rows are visible while the operation still says running; that image alone is not a Finished-state record.
6. Preserve reviewed result evidence and clean up the exercise connection, temporary rules and agents as intended. A Wazuh detection of this activity requires a separate correlated test.

The installed [Caldera training documentation](https://caldera.readthedocs.io/en/5.3.0/Training.html) is the release reference. This portfolio does not publish live agent launch strings or response payloads.
