# Security program policy

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| POL-01 | 0.1 | Draft | Program Owner | Annual |

## 1. Purpose
Data center infrastructure is protected by three things working together: controlling who can reach it, controlling how hardware moves, and controlling the data stored on devices until it is provably gone. This policy sets the principles every domain standard builds on.

## 2. Scope
**In scope:** all sites, hardware and people involved in operating the organization's data center infrastructure, including third parties.

**Out of scope:** end-user devices and corporate offices, covered by other programs.

## 3. Requirements
Requirements use MUST, SHOULD and MAY as defined in RFC 2119.

POL-01-R01. Each domain (physical security, logistics and supply chain, data-bearing devices) MUST have approved standards that implement this policy.

POL-01-R02. Access to restricted areas MUST be limited to people with an approved, reviewed business need.

POL-01-R03. Hardware in transit MUST remain in recorded, tamper-evident custody from dispatch to receipt.

POL-01-R04. A data-bearing device MUST NOT leave controlled custody unless it has passed verified sanitization at the level its standard requires, or has been destroyed.

POL-01-R05. When evidence of a control is missing, the outcome MUST be treated as if the control failed (fail closed).

POL-01-R06. Security incidents MUST be handled under the cross-domain incident response program.

POL-01-R07. Departures from any requirement MUST follow the exceptions process.

## 4. Roles

| Role | Responsibility |
| --- | --- |
| Program Owner | Owns this policy and approves exceptions |
| Security Engineer | Writes the standards and checks evidence |
| Site Operations | Runs the controls day to day |

## 5. Evidence required
Each domain standard defines its own evidence. Evidence MUST be retained for at least the audit period of the frameworks the organization is assessed against.

## 6. Exceptions
Exceptions need a named approver, compensating controls and an expiry date.

## 7. References
- NIST SP 800-53 Rev. 5 (PE, MP, SR, IR families)
- ISO/IEC 27001:2022 Annex A
- NIST Cybersecurity Framework 2.0
