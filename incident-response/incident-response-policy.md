# Incident response policy

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| IR-POL-01 | 0.1 | Draft | Security Engineer | Annual |

## 1. Purpose
Ensures every security incident across physical, logistics and data-bearing device domains is detected, handled, documented and learned from the same way.

## 2. Scope
**In scope:** Security incidents at any site, in transit, or at a third party handling the organization's hardware.

**Out of scope:** Purely cyber incidents with no physical or hardware element, handled by the cyber incident response team (with handoff both ways).

## 3. Requirements
Keywords follow [document control](../program/governance/document-control.md).

IR-POL-01-R01. Anyone who suspects an incident MUST report it to the on-call Security Engineer immediately.

IR-POL-01-R02. Every incident MUST be logged, given a severity from the severity matrix, and assigned an incident lead.

IR-POL-01-R03. Response MUST follow the relevant playbook; where none exists, the on-call runbook applies.

IR-POL-01-R04. Evidence MUST be preserved under the evidence handling standard.

IR-POL-01-R05. Incidents involving possible data exposure MUST be escalated to Legal and Privacy within the time set by the severity matrix.

IR-POL-01-R06. Every High or Critical incident MUST have a post-incident review within 10 business days.

IR-POL-01-R07. Third parties MUST notify the organization of incidents affecting its hardware within 24 hours.

## 4. Roles

| Role | Responsibility |
| --- | --- |
| Security Engineer (on-call) | Triage, lead response, coordinate |
| Site Operations | First response on site |
| Program Owner | Executive escalation and decisions |
| Legal and Privacy | Notification obligations |

Full matrix: [roles and responsibilities](../program/governance/roles-and-responsibilities.md).

## 5. Evidence required

| Evidence | Retention |
| --- | --- |
| Incident record | 5 years |
| Post-incident review | 5 years |

## 6. Exceptions
Any departure follows the exceptions process, with a named approver, compensating controls and an expiry date. See [exceptions and risk acceptance](../program/risk/exceptions-and-risk-acceptance.md).

## 7. References
- NIST SP 800-61 Rev. 3, Incident Response Recommendations
- NIST SP 800-53 Rev. 5: IR family
- ISO/IEC 27001:2022 Annex A: 5.24 to 5.28
