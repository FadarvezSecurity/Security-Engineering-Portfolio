# Playbook: Lost or stolen badge

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| IR-PLB-PHY-03 | 0.1 | Draft | Security Engineer | Annual |

## Trigger
A person reports their access badge lost or stolen, or a badge is found unattended.

## Severity
Low if disabled before any use. Medium if used after loss. High if used to enter a restricted zone by someone other than the owner. Use the [severity matrix](../../../incident-response/severity-matrix.md) to adjust.

## First 30 minutes
- Disable the badge immediately.
- Check the access log for any use since it was last in the owner's possession.

## Contain
- If the badge was used after loss, treat it as unauthorized access and run that playbook.
- Issue a replacement only after identity check.

## Investigate
- Where and when was it lost?
- Was it stolen with other items, such as keys?

## Recover
- Confirm the old badge is disabled in every system, including leased sites' systems.

## Close-out evidence
- Disable timestamp
- Access log review result
- Replacement issue record

## Lessons learned
Measure time from report to disable. Make reporting easy and judgment-free so people report fast. Run a [post-incident review](../../../incident-response/post-incident-review.md) for High and Critical incidents.
