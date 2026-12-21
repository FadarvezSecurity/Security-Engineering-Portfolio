# Secure storage

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| DBD-STD-03 | 0.1 | Draft | Security Engineer | Annual |

## 1. Purpose
Protects data-bearing devices while they are out of service: spares, failed parts, and devices waiting for sanitization or shipment.

## 2. Scope
**In scope:** Storage cages, lockers and rooms holding data-bearing devices at any site.

**Out of scope:** Devices installed and running in racks.

## 3. Requirements
Keywords follow [document control](../../../program/governance/document-control.md).

DBD-STD-03-R01. Data-bearing devices out of service MUST be stored in a locked, access-controlled area inside a restricted zone.

DBD-STD-03-R02. Storage areas MUST be covered by video and access logging.

DBD-STD-03-R03. Unsanitized devices MUST be physically separated and labeled from sanitized devices.

DBD-STD-03-R04. Every device in storage MUST be recorded by serial and location; inventories MUST be reconciled at least monthly.

DBD-STD-03-R05. Access to storage SHOULD be limited to roles that handle devices.

DBD-STD-03-R06. Devices awaiting sanitization SHOULD NOT stay in storage for more than 30 days.

## 4. Roles

| Role | Responsibility |
| --- | --- |
| Site Operations | Operates storage and reconciles inventory |
| Security Engineer | Owns requirements; investigates discrepancies |

Full matrix: [roles and responsibilities](../../../program/governance/roles-and-responsibilities.md).

## 5. Evidence required

| Evidence | Retention |
| --- | --- |
| Storage inventory and reconciliations | 3 years |
| Storage access logs | 1 year |

## 6. Exceptions
Any departure follows the exceptions process, with a named approver, compensating controls and an expiry date. See [exceptions and risk acceptance](../../../program/risk/exceptions-and-risk-acceptance.md).

## 7. References
- NIST SP 800-53 Rev. 5: MP-4, PE-3
- ISO/IEC 27001:2022 Annex A: 7.10
