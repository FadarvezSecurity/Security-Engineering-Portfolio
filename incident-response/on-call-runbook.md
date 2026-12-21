# On-call runbook

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| IR-PRC-01 | 0.1 | Draft | Security Engineer | Annual |

## When paged
1. Acknowledge within 15 minutes.
2. Get the facts: what happened, where, when, who reported, what's at risk.
3. Set a severity from the [severity matrix](severity-matrix.md).
4. Open the incident record and name yourself incident lead.
5. Open the matching [playbook](README.md#playbooks). If none fits, continue below.

## First hour (no playbook)
1. **Contain:** stop it getting worse. Secure the area, hold the shipment, disable the credential.
2. **Preserve:** start evidence handling before anyone moves anything.
3. **Escalate:** follow [escalation and communications](escalation-and-communications.md) for the severity.
4. **Record:** every action, with times, in the incident record.

## Handoff
At shift change, hand over in writing: status, open actions, owners, next update time. The incident lead role transfers explicitly; it is never assumed.

## Close
Close only when the playbook's close-out evidence is complete, and book the post-incident review for High and Critical incidents.
