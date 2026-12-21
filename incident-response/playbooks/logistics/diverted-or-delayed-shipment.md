# Playbook: Diverted or delayed shipment

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| IR-PLB-LOG-03 | 0.1 | Draft | Security Engineer | Annual |

## Trigger
Tracking shows a shipment off its planned route, stopped unexpectedly, or overdue without explanation.

## Severity
Medium for an unexplained delay. High for a route diversion or loss of tracking with data-bearing devices on board. Use the [severity matrix](../../../incident-response/severity-matrix.md) to adjust.

## First 30 minutes
- Contact the carrier dispatcher for the vehicle's location and status.
- Confirm the driver's identity matches the handoff record.

## Contain
- Ask the carrier to stop at a secure location if diverted.
- Alert the receiving site to inspect closely on arrival.

## Investigate
- Get the full tracking history and the carrier's explanation.
- Check for subcontracting without approval.

## Recover
- On arrival, run full receipt inspection and seal verification.
- If items are missing, move to the shortage or theft playbook.

## Close-out evidence
- Tracking history
- Carrier explanation
- Receipt inspection result

## Lessons learned
Unplanned stops and diversions break the contract terms in carrier assurance; record them for the carrier review. Run a [post-incident review](../../../incident-response/post-incident-review.md) for High and Critical incidents.
