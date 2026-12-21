# Exceptions and risk acceptance

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| RSK-02 | 0.1 | Draft | Program Owner | Annual |

How a team asks to deviate from a standard, and who can say yes. Every exception is a risk acceptance, so it follows the [risk assessment method](risk-assessment-method.md).

## When an exception is allowed

An exception MAY be granted when a requirement cannot be met yet, for a defined period, and the residual risk is understood and owned.

An exception MUST NOT be granted for:

- Shipping unsanitized or unverified data-bearing media to an untrusted party.
- Skipping chain-of-custody records for data-bearing devices.
- Disabling alarm, access logging or video on a zone that holds data-bearing devices.
- Removing a two-person or separation-of-duties control on destruction decisions.

## Request contents

| Field | Content |
| --- | --- |
| Requirement ID | The exact requirement, for example DBD-STD-06-R03 |
| Reason | Why it cannot be met now |
| Scope | Sites, assets, serials or processes covered |
| Duration | Start and end date |
| Risk | Inherent and residual score, using the risk method |
| Compensating controls | What reduces the risk in the meantime |
| Remediation plan | How and when the requirement will be met |
| Requester and owner | Named roles |

## Approvers by risk level

| Residual risk | Approver | Maximum duration |
| --- | --- | --- |
| Low (1 to 4) | Domain owner | 12 months |
| Medium (5 to 9) | Security program owner | 6 months |
| High (10 to 16) | Security leadership plus the business owner | 90 days |
| Critical (20 to 25) | Not accepted. Contain or stop the activity | n/a |

The requester cannot approve their own exception.

## Compensating controls

| Domain | Examples |
| --- | --- |
| Physical security | Guard posting or escort in place of a failed reader; increased video review; temporary lock with key log |
| Logistics | Escorted or direct transport; extra seal checks at each handoff; GPS with alerting |
| Data-bearing devices | Hold in a locked cage until sanitized; encryption with keys destroyed; destruction instead of reuse |

A compensating control MUST address the same risk as the requirement it replaces, and its evidence MUST be kept.

## Expiry and renewal

- Exceptions expire on their end date. Nothing renews automatically.
- A renewal is a new request, with evidence of progress on the remediation plan.
- When an exception lapses, the requirement applies again right away. A lapsed exception for a High risk is handled as a finding.

## Exception register

Track every exception with: ID, requirement ID, scope, residual risk, approver, start date, end date, compensating controls, status (open, expired, closed).

Report open exceptions, exceptions expiring within 30 days, and lapsed exceptions to the program owner monthly.

## References

NIST SP 800-37 Rev. 2, NIST SP 800-53 Rev. 5 (CA-5 plan of action and milestones, PM-4), ISO/IEC 27001:2022 clause 6.1.3, ISO 31000:2018.
