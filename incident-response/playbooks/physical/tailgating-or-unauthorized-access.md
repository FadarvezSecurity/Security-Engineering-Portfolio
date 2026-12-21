# Playbook: Tailgating or unauthorized access

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| IR-PLB-PHY-01 | 0.1 | Draft | Security Engineer | Annual |

## Trigger
A person enters, or is found in, a restricted zone without their own authorized credential use: reported by staff, seen on video, or flagged by analytics or anti-passback.

## Severity
Medium by default. High if the zone holds data-bearing devices or the person is unidentified. Critical if equipment is missing or tampered with. Use the [severity matrix](../../../incident-response/severity-matrix.md) to adjust.

## First 30 minutes
- Locate the person; if on site, escort them out of the zone and identify them.
- Do not confront aggressively; involve security staff.
- Export video of the entry and their movements.
- Check access logs for who badged in with them.

## Contain
- Disable any credential used improperly.
- Check the areas they reached for tampering or missing equipment.
- If data-bearing devices may be affected, run an inventory of the area.

## Investigate
- Was it a mistake, policy ignorance, or intent?
- Why did controls not stop it: missing anti-passback, no mantrap, held door?
- Has this person or door done this before?

## Recover
- Restore normal access once cleared.
- Fix any door or control fault found.
- Coach or take action with the people involved, through their manager.

## Close-out evidence
- Video export and access logs
- Identity of the person and the escort or badge holder
- Area inventory result if run
- Control fixes made

## Lessons learned
Track tailgating events per door. Repeat doors need a design fix (portal, anti-passback, alarm tuning), not just reminders. Run a [post-incident review](../../../incident-response/post-incident-review.md) for High and Critical incidents.
