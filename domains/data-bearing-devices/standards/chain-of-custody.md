# Chain of custody

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| DBD-STD-04 | 0.1 | Draft | Program Owner | Annual |

## 1. Purpose
Keeps an unbroken, recorded custody trail for every data-bearing device from intake to final disposition.

## 2. Scope
**In scope:** Every handoff, location change and holder of a data-bearing device.

**Out of scope:** See the device security policy.

## 3. Requirements
Requirements use MUST, SHOULD and MAY as defined in [document control](../../../program/governance/document-control.md).

DBD-STD-04-R01. Every data-bearing device MUST be recorded by serial number at intake.
DBD-STD-04-R02. Every handoff MUST record the device serial, the giving and receiving role, location and time.
DBD-STD-04-R03. Custody records MUST be reconciled against asset and sanitization records at least monthly.
DBD-STD-04-R04. A custody break MUST be raised as an incident under the incident response policy within one business day.
DBD-STD-04-R05. Custody records SHOULD be captured by scan rather than manual entry.

## 4. Roles
See [roles and responsibilities](../../../program/governance/roles-and-responsibilities.md).

## 5. Evidence required
| Requirement | Evidence | Retention |
| --- | --- | --- |
| R01 | Intake record per serial | Life of device plus 3 years |
| R02 | Handoff log: serial, giving and receiving role, location, time | Life of device plus 3 years |
| R03 | Monthly reconciliation report with exceptions and their resolution | 3 years |
| R04 | Incident ticket linked to the affected serials | 3 years after closure |
| R05 | Share of custody events captured by scan, reported monthly | 1 year |

## 6. Exceptions
Exceptions follow the [exceptions and risk acceptance](../../../program/risk/exceptions-and-risk-acceptance.md) process: named approver, compensating controls and an expiry date.

## 7. References
- NIST SP 800-88 Rev. 2, Guidelines for Media Sanitization
- IEEE 2883-2022, Standard for Sanitizing Storage
- NIST SP 800-53 Rev. 5 (PE, MP, SR families)
