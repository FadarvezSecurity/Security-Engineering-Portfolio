# Playbook: Shipment shortage or theft

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| IR-PLB-LOG-02 | 0.1 | Draft | Security Engineer | Annual |

## Trigger
A shipment arrives with fewer items than the manifest, or a carrier reports theft or loss.

## Severity
High by default. Critical if data-bearing devices are missing or unsanitized. Use the [severity matrix](../../../incident-response/severity-matrix.md) to adjust.

## First 30 minutes
- Confirm the shortage with a second count.
- Notify Logistics, the carrier and the Security Engineer.
- Preserve all shipping documents, seals and packaging.

## Contain
- Freeze further shipments on the same lane or carrier until the cause is known.
- If theft is confirmed, Legal decides on law enforcement involvement.

## Investigate
- Was the shortage packed short, lost in transit, or stolen?
- Check dispatch photos, seal records and carrier tracking.
- List the missing serials and their sanitization status.

## Recover
- Recover items if possible.
- For unsanitized data-bearing devices, assess data exposure with Legal and Privacy.

## Close-out evidence
- Missing serial list with sanitization status
- Carrier and police reports if any
- Exposure assessment

## Lessons learned
Check the dispatch two-person count and manifest controls; most "shortages" start at packing. Run a [post-incident review](../../../incident-response/post-incident-review.md) for High and Critical incidents.
