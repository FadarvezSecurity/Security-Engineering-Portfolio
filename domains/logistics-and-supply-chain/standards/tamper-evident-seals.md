# Tamper-evident seals

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| LOG-STD-02 | 0.1 | Draft | Security Engineer | Annual |

## 1. Purpose
Makes any opening of a shipment visible and recorded, so a container that was tampered with is caught at receipt rather than discovered later.

## 2. Scope
**In scope:** Every container, pallet, case and vehicle carrying hardware between sites, vendors and disposal partners.

**Out of scope:** Internal moves inside a single restricted area.

## 3. Requirements
Keywords follow [document control](../../../program/governance/document-control.md).

LOG-STD-02-R01. Seals MUST be uniquely numbered and come from a controlled inventory; unused seals MUST be stored in a locked location and counted at least monthly.

LOG-STD-02-R02. Seals MUST be single-use and tamper-evident by design. Tape alone MUST NOT be treated as a seal.

LOG-STD-02-R03. The seal number MUST be recorded on the shipping documents before dispatch, and photographed in place.

LOG-STD-02-R04. Each seal MUST be applied by one person and checked by a second person before dispatch.

LOG-STD-02-R05. Seals SHOULD be applied to every opening of a container, not only the main door.

LOG-STD-02-R06. Destroyed, damaged or voided seals MUST be logged and kept until reconciled.

LOG-STD-02-R07. Receivers MUST compare the seal number and condition against the shipping documents before breaking the seal.

## 4. Roles

| Role | Responsibility |
| --- | --- |
| Logistics | Owns seal inventory, application and dispatch records |
| Site Operations | Applies and checks seals; inspects at receipt |
| Security Engineer | Owns this standard; investigates seal exceptions |

Full matrix: [roles and responsibilities](../../../program/governance/roles-and-responsibilities.md).

## 5. Evidence required

| Evidence | Retention |
| --- | --- |
| Seal inventory log and monthly counts | 2 years |
| Seal record per shipment, with photos | 2 years |
| Voided seal log | 2 years |

## 6. Exceptions
Any departure follows the exceptions process, with a named approver, compensating controls and an expiry date. See [exceptions and risk acceptance](../../../program/risk/exceptions-and-risk-acceptance.md).

## 7. References
- TAPA Trucking Security Requirements (TSR) and Facility Security Requirements (FSR)
- NIST SP 800-53 Rev. 5: MP-5, SR-3, SR-9
- ISO/IEC 27001:2022 Annex A: 7.10
