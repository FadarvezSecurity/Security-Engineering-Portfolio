# Document control

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| GOV-01 | 0.1 | Draft | Program Owner | Annual |

## 1. Purpose
Defines how program documents are identified, written, versioned, reviewed and retired, so every reader knows which version is authoritative and what each requirement word means.

## 2. Document types

| Type | Answers | ID prefix | Length |
| --- | --- | --- | --- |
| Policy | Why, and who is accountable | POL | 1 page |
| Standard | What must be true | STD | Under 2 pages |
| Procedure | How to do it, step by step | PRC | Under 2 pages |
| Playbook | What to do when it goes wrong | PLB | Under 2 pages |
| Decision record | Why we chose one option over others | ADR | 1 page |
| Template | The evidence a document requires | None | As needed |

## 3. Requirement keywords
Requirements use the keywords from RFC 2119:

- **MUST / MUST NOT:** mandatory. Not meeting it requires an approved exception.
- **SHOULD / SHOULD NOT:** expected unless there is a documented reason not to.
- **MAY:** optional.

Every requirement is numbered (for example STD-08-R03) so controls, evidence and exceptions can point to it.

## 4. Structure
Policies, standards and procedures use the same sections: Purpose, Scope, Requirements, Roles, Evidence required, Exceptions, References. Playbooks use: Trigger, Severity, First 30 minutes, Contain, Investigate, Recover, Close-out evidence, Lessons learned. Decision records use: Context, Options considered, Decision, Trade-offs, Consequences. Short reference documents, such as the severity matrix and escalation guide, use only the sections they need.

## 5. Versioning and status
- Versions follow MAJOR.MINOR. A MAJOR change alters a requirement; a MINOR change clarifies wording.
- Status is one of Draft, Approved, Retired.
- Every change is made through version control, with the reason in the commit message.

## 6. Review
Each document is reviewed at least annually, and after any incident, audit finding or standard update that affects it. The reviewer records the review date and outcome even if nothing changes.

## 7. References
- RFC 2119, Key words for use in RFCs to Indicate Requirement Levels
