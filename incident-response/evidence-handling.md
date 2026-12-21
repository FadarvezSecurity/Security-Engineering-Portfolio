# Evidence handling

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| IR-STD-03 | 0.1 | Draft | Security Engineer | Annual |

## 1. Purpose
Preserves evidence so investigations reach the right answer and the findings hold up with auditors, insurers, partners and law enforcement.

## 2. Scope
**In scope:** Physical items (seals, devices, packaging), records (access logs, video, manifests) and witness statements gathered during an incident.

**Out of scope:** Digital forensics of running systems, handled by the cyber forensics team.

## 3. Requirements
Keywords follow [document control](../program/governance/document-control.md).

IR-STD-03-R01. Evidence MUST be preserved before it is moved, repaired or cleaned up, unless safety requires otherwise.

IR-STD-03-R02. Physical evidence MUST be photographed in place, bagged, labeled and sealed, with a chain-of-custody record started immediately.

IR-STD-03-R03. Video and access logs MUST be exported and protected from overwrite within 24 hours, before retention deletes them.

IR-STD-03-R04. Every evidence transfer MUST record who, when and why.

IR-STD-03-R05. Evidence MUST be stored in a locked, access-controlled location.

IR-STD-03-R06. Evidence MUST be kept until the incident is closed and any legal hold is released.

## 4. Roles

| Role | Responsibility |
| --- | --- |
| Incident lead | Directs evidence collection |
| Site Operations | Collects and stores evidence |
| Legal | Sets holds |

Full matrix: [roles and responsibilities](../program/governance/roles-and-responsibilities.md).

## 5. Evidence required

| Evidence | Retention |
| --- | --- |
| Evidence log and chain-of-custody records | Incident closure plus 5 years or legal hold |

## 6. Exceptions
Any departure follows the exceptions process, with a named approver, compensating controls and an expiry date. See [exceptions and risk acceptance](../program/risk/exceptions-and-risk-acceptance.md).

## 7. References
- NIST SP 800-61 Rev. 3, Incident Response Recommendations
- ISO/IEC 27037, Guidelines for digital evidence handling
