# Playbook: Forced or held door alarm

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| IR-PLB-PHY-02 | 0.1 | Draft | Security Engineer | Annual |

## Trigger
The access control system reports a door forced open (opened without a valid credential or exit request) or held open past its limit.

## Severity
Low for a held door with no entry. Medium for repeat held doors. High for a forced door into a restricted zone. Use the [severity matrix](../../../incident-response/severity-matrix.md) to adjust.

## First 30 minutes
- Check live video of the door.
- Dispatch security or site staff to the door.
- For a forced door, treat it as an intrusion until proven otherwise.

## Contain
- Secure the door; post a guard if it cannot be secured.
- For forced entry into a zone with data-bearing devices, start an area inventory.

## Investigate
- Review video before and after the alarm.
- Check for hardware faults: door contact, lock, closer.
- Look for patterns: same door, same time, same people.

## Recover
- Repair the door or alarm.
- Return monitoring to normal and confirm the alarm clears.

## Close-out evidence
- Alarm record and video export
- Repair work order
- Inventory result if run

## Lessons learned
Nuisance alarms train people to ignore alarms. Fix the root fault and tune hold times instead of muting. Run a [post-incident review](../../../incident-response/post-incident-review.md) for High and Critical incidents.
