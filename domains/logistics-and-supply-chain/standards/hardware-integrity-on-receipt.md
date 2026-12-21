# Hardware integrity on receipt

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| LOG-STD-04 | 0.1 | Draft | Security Engineer | Annual |

## 1. Purpose
Catches hardware that was swapped, tampered with or counterfeited before it enters service.

## 2. Scope
**In scope:** New, returned and repaired hardware arriving at any site.

**Out of scope:** Consumables with no firmware or storage.

## 3. Requirements
Keywords follow [document control](../../../program/governance/document-control.md).

LOG-STD-04-R01. Receipt MUST start only after seal verification against the shipping documents.

LOG-STD-04-R02. Every serial number MUST be reconciled against the purchase order or transfer manifest. Missing, extra or unknown serials MUST be quarantined.

LOG-STD-04-R03. Packaging and devices MUST be inspected for signs of opening, rework or damage.

LOG-STD-04-R04. Firmware versions and, where supported, cryptographic device identity or attestation SHOULD be checked against expected values before deployment.

LOG-STD-04-R05. Quarantined items MUST stay in secure storage until the Security Engineer releases them.

LOG-STD-04-R06. Integrity failures MUST be reported to the supplier and recorded as supply chain incidents.

## 4. Roles

| Role | Responsibility |
| --- | --- |
| Site Operations | Performs receipt inspection and serial reconciliation |
| Security Engineer | Defines expected values; decides on quarantined items |
| Logistics | Resolves discrepancies with carriers and suppliers |

Full matrix: [roles and responsibilities](../../../program/governance/roles-and-responsibilities.md).

## 5. Evidence required

| Evidence | Retention |
| --- | --- |
| Receipt inspection checklist per shipment | 2 years |
| Serial reconciliation results | 2 years |
| Quarantine and release log | 3 years |

## 6. Exceptions
Any departure follows the exceptions process, with a named approver, compensating controls and an expiry date. See [exceptions and risk acceptance](../../../program/risk/exceptions-and-risk-acceptance.md).

## 7. References
- NIST SP 800-161 Rev. 1, Cybersecurity Supply Chain Risk Management
- NIST SP 800-53 Rev. 5: SR-4, SR-10, SR-11
- NIST SP 800-193, Platform Firmware Resiliency Guidelines
