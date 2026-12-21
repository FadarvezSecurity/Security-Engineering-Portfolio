# Layered zones

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| PHY-STD-01 | 0.1 | Draft | Security Engineer | Annual |

## 1. Purpose
Divides each site into zones of increasing protection, so an intruder must defeat several independent controls to reach critical assets, and each layer delays them long enough for a response.

## 2. Scope
**In scope:** All sites operating data center infrastructure, owned or leased.

**Out of scope:** Corporate offices with no infrastructure.

## 3. Requirements
Keywords follow [document control](../../../program/governance/document-control.md).

PHY-STD-01-R01. Each site MUST define at least four zones: perimeter, building, secure corridor, and data hall or equivalent; high-risk areas (cages, media rooms, sanitization rooms) MUST be a fifth, innermost zone.

PHY-STD-01-R02. Each zone boundary MUST have a controlled entry point; all other openings MUST be alarmed.

PHY-STD-01-R03. Delay at the inner zones MUST be greater than the time needed for a response to arrive (detect, delay, respond).

PHY-STD-01-R04. Movement into the data hall MUST pass through a mantrap, portal or equivalent single-person control.

PHY-STD-01-R05. High-security zones MUST require a second authentication factor.

PHY-STD-01-R06. Zone maps MUST be kept current and reviewed after any construction or layout change.

## 4. Roles

| Role | Responsibility |
| --- | --- |
| Security Engineer | Designs zones and approves changes |
| Site Operations | Operates zone controls and reports changes |

Full matrix: [roles and responsibilities](../../../program/governance/roles-and-responsibilities.md).

## 5. Evidence required

| Evidence | Retention |
| --- | --- |
| Approved zone map per site | Current + previous version |
| Zone design review record | 3 years |

## 6. Exceptions
Any departure follows the exceptions process, with a named approver, compensating controls and an expiry date. See [exceptions and risk acceptance](../../../program/risk/exceptions-and-risk-acceptance.md).

## 7. References
- NIST SP 800-53 Rev. 5: PE-2, PE-3
- ISO/IEC 27001:2022 Annex A: 7.1, 7.2, 7.3
- ASIS Physical Security Principles; CPTED
