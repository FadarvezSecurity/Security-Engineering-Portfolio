# Disposal and third parties

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| DBD-STD-08 | 0.1 | Draft | Security Engineer | Annual |

## 1. Purpose
Ensures disposal and destruction vendors destroy devices to standard, and that the organization can prove it.

## 2. Scope
**In scope:** Destruction, recycling and IT asset disposition vendors.

**Out of scope:** Carriers that only transport, covered by carrier assurance.

## 3. Requirements
Keywords follow [document control](../../../program/governance/document-control.md).

DBD-STD-08-R01. Disposal vendors MUST be assessed and approved before use, and reassessed at least annually.

DBD-STD-08-R02. Vendors SHOULD hold a recognized data destruction certification.

DBD-STD-08-R03. Destruction MUST reduce media to a particle size that meets the Destroy level for that media type; physical damage alone does not count.

DBD-STD-08-R04. Vendors MUST return a certificate of destruction listing every serial, method, date and witness.

DBD-STD-08-R05. Certificates MUST be reconciled serial by serial against what was shipped; any gap MUST be raised as an incident.

DBD-STD-08-R06. On-site destruction, or witnessed destruction, SHOULD be used for the highest-sensitivity media.

## 4. Roles

| Role | Responsibility |
| --- | --- |
| Security Engineer | Approves vendors; reconciles certificates |
| Third-Party Vendor | Destroys and certifies |
| Logistics | Ships under custody |

Full matrix: [roles and responsibilities](../../../program/governance/roles-and-responsibilities.md).

## 5. Evidence required

| Evidence | Retention |
| --- | --- |
| Vendor approvals and assessments | Contract term plus 3 years |
| Certificates of destruction | 7 years |
| Reconciliation results | 3 years |

## 6. Exceptions
Any departure follows the exceptions process, with a named approver, compensating controls and an expiry date. See [exceptions and risk acceptance](../../../program/risk/exceptions-and-risk-acceptance.md).

## 7. References
- NIST SP 800-88 Rev. 2, Guidelines for Media Sanitization
- IEEE 2883-2022, Standard for Sanitizing Storage
- NIST SP 800-161 Rev. 1
- NAID AAA Certification (i-SIGMA)
