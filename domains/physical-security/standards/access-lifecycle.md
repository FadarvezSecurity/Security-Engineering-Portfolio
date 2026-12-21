# Access lifecycle

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| PHY-STD-03 | 0.1 | Draft | Security Engineer | Annual |

## 1. Purpose
Keeps access correct over time, from request to revocation, so nobody keeps access they no longer need.

## 2. Scope
**In scope:** Every person holding access to a restricted zone: employees, contractors, vendors.

**Out of scope:** One-day visitors, covered by visitors and escorts.

## 3. Requirements
Keywords follow [document control](../../../program/governance/document-control.md).

PHY-STD-03-R01. Access requests MUST state the zone, business need and end date, and be approved by the zone owner.

PHY-STD-03-R02. Provisioning SHOULD be automated from the authoritative HR or identity source.

PHY-STD-03-R03. Contractor and vendor access MUST expire automatically at the end of the engagement, and no later than 12 months.

PHY-STD-03-R04. Access MUST be revoked within one business day of termination, and the same day for involuntary terminations.

PHY-STD-03-R05. Access unused for 90 days MUST be suspended and reviewed.

PHY-STD-03-R06. Zone owners MUST recertify all access to their zones quarterly (see the quarterly access review procedure).

PHY-STD-03-R07. Lost or stolen badges MUST be disabled immediately on report.

## 4. Roles

| Role | Responsibility |
| --- | --- |
| Zone Owner | Approves and recertifies access |
| Site Operations | Provisions and revokes |
| Security Engineer | Owns the process and its metrics |

Full matrix: [roles and responsibilities](../../../program/governance/roles-and-responsibilities.md).

## 5. Evidence required

| Evidence | Retention |
| --- | --- |
| Access requests and approvals | Access duration plus 1 year |
| Quarterly review records | 3 years |
| Revocation timestamps | 3 years |

## 6. Exceptions
Any departure follows the exceptions process, with a named approver, compensating controls and an expiry date. See [exceptions and risk acceptance](../../../program/risk/exceptions-and-risk-acceptance.md).

## 7. References
- NIST SP 800-53 Rev. 5: AC-2, PE-2, PS-4, PS-5
- ISO/IEC 27001:2022 Annex A: 5.18, 7.2
