# Alarm and video monitoring

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| PHY-STD-06 | 0.1 | Draft | Security Engineer | Annual |

## 1. Purpose
Detects and records intrusion and unusual activity, so the response starts quickly and investigations have evidence.

## 2. Scope
**In scope:** Intrusion alarms, door alarms and video surveillance at every site.

**Out of scope:** Environmental monitoring (fire, temperature), covered by facilities.

## 3. Requirements
Keywords follow [document control](../../../program/governance/document-control.md).

PHY-STD-06-R01. Every restricted zone entry, and every room holding data-bearing devices, MUST be covered by video.

PHY-STD-06-R02. Video MUST capture enough detail to identify a person at entry points.

PHY-STD-06-R03. Video MUST be retained for at least 120 days and protected from deletion or alteration.

PHY-STD-06-R04. Alarms MUST be monitored 24/7 with a defined response time per zone.

PHY-STD-06-R05. Camera and alarm health MUST be monitored; a failed device covering a restricted entry MUST be restored or covered by a guard within 24 hours.

PHY-STD-06-R06. Security devices MUST be on a segmented network, with default credentials changed.

PHY-STD-06-R07. Video analytics MAY be used to flag tailgating or loitering, with every alert confirmed by a person.

## 4. Roles

| Role | Responsibility |
| --- | --- |
| Site Operations | Monitors alarms and video; responds |
| Security Engineer | Defines coverage and retention; reviews device health |

Full matrix: [roles and responsibilities](../../../program/governance/roles-and-responsibilities.md).

## 5. Evidence required

| Evidence | Retention |
| --- | --- |
| Camera coverage map | Current |
| Alarm response records | 1 year |
| Device health reports | 1 year |
| Video | 120 days minimum |

## 6. Exceptions
Any departure follows the exceptions process, with a named approver, compensating controls and an expiry date. See [exceptions and risk acceptance](../../../program/risk/exceptions-and-risk-acceptance.md).

## 7. References
- NIST SP 800-53 Rev. 5: PE-6
- ISO/IEC 27001:2022 Annex A: 7.4
- IEC 62676 (video surveillance systems)
