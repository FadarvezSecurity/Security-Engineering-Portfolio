# Third-party operated facilities

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| PHY-STD-07 | 0.1 | Draft | Security Engineer | Annual |

## 1. Purpose
Holds leased, colocation and partner-operated sites to the same outcomes as owned sites, even though someone else runs the controls.

## 2. Scope
**In scope:** Any site where a landlord or partner operates the building, perimeter or access control system.

**Out of scope:** Fully owned and operated sites.

## 3. Requirements
Keywords follow [document control](../../../program/governance/document-control.md).

PHY-STD-07-R01. Before signing, every site MUST pass a security assessment against this program's physical standards.

PHY-STD-07-R02. Contracts MUST include security requirements, incident notification within 24 hours, access-log sharing and the right to audit.

PHY-STD-07-R03. The provider MUST supply current access lists for the organization's spaces at least monthly; the organization MUST reconcile them against its own records.

PHY-STD-07-R04. The organization's cages or suites SHOULD use its own access control or locks in addition to the provider's.

PHY-STD-07-R05. Providers MUST supply an independent assurance report (such as SOC 2 Type II) at least annually, or allow an on-site audit.

PHY-STD-07-R06. Gaps MUST be tracked with an owner and due date, with compensating controls until closed.

## 4. Roles

| Role | Responsibility |
| --- | --- |
| Security Engineer | Assesses sites, writes requirements, reconciles access |
| Third-Party Vendor | Operates controls and supplies evidence |
| Program Owner | Accepts residual risk |

Full matrix: [roles and responsibilities](../../../program/governance/roles-and-responsibilities.md).

## 5. Evidence required

| Evidence | Retention |
| --- | --- |
| Pre-signing assessment | Contract term plus 2 years |
| Monthly access reconciliations | 3 years |
| Provider assurance reports | 3 years |

## 6. Exceptions
Any departure follows the exceptions process, with a named approver, compensating controls and an expiry date. See [exceptions and risk acceptance](../../../program/risk/exceptions-and-risk-acceptance.md).

## 7. References
- NIST SP 800-53 Rev. 5: PE family, SA-9
- ISO/IEC 27001:2022 Annex A: 5.19 to 5.22, 7.1 to 7.4
