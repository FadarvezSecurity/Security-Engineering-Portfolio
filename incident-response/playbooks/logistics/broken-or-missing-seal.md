# Playbook: Broken or missing seal

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| IR-PLB-LOG-01 | 0.1 | Draft | Security Engineer | Annual |

## Trigger
A shipment arrives, or is found in transit, with a seal broken, missing or not matching the shipping documents.

## Severity
Medium if contents are confirmed intact. High if the shipment contains data-bearing devices. Critical if devices are missing. Use the [severity matrix](../../../incident-response/severity-matrix.md) to adjust.

## First 30 minutes
- Stop: do not open further.
- Photograph seal and container as found.
- Isolate the shipment under two-person control.
- Notify Logistics and the carrier.

## Contain
- Follow the seal exception handling procedure.
- Hold the whole shipment until a witnessed inventory is complete.

## Investigate
- Reconcile every serial against the manifest.
- Get the carrier's custody chain: handoffs, stops, tracking.
- Compare seal photos at dispatch and receipt.

## Recover
- Accept intact items into custody; quarantine anything inspected and questionable.
- Log any missing data-bearing device as a separate incident.

## Close-out evidence
- Seal photos at dispatch and receipt
- Witnessed inventory
- Carrier custody records
- Carrier incident report

## Lessons learned
Feed findings into carrier performance reviews. Repeat issues on a lane or carrier mean a route or carrier change. Run a [post-incident review](../../../incident-response/post-incident-review.md) for High and Critical incidents.
