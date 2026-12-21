# Volatility disclosure

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| DBD-STD-02 | 0.1 | Draft | Security Engineer | Annual |

## 1. Purpose
Requires every hardware supplier to state, before a product is approved, exactly which components keep data and how to clear them.

## 2. Scope
**In scope:** New hardware products, major revisions and new suppliers.

**Out of scope:** Software-only products.

## 3. Requirements
Keywords follow [document control](../../../program/governance/document-control.md).

DBD-STD-02-R01. Suppliers MUST complete a volatility questionnaire for every product before approval.

DBD-STD-02-R02. The disclosure MUST list every non-volatile component: type, capacity, what it stores, whether users can write to it, and the supported sanitization method.

DBD-STD-02-R03. Disclosures MUST be signed by an accountable person at the supplier and updated for every hardware revision.

DBD-STD-02-R04. A product MUST NOT be approved while its disclosure is missing or incomplete.

DBD-STD-02-R05. The Security Engineer MUST review each disclosure and feed it into device classification.

DBD-STD-02-R06. Purchase contracts SHOULD require disclosure updates within 30 days of a hardware change.

## 4. Roles

| Role | Responsibility |
| --- | --- |
| Third-Party Vendor | Completes and maintains disclosures |
| Security Engineer | Reviews and approves |
| Procurement | Enforces the requirement in contracts |

Full matrix: [roles and responsibilities](../../../program/governance/roles-and-responsibilities.md).

## 5. Evidence required

| Evidence | Retention |
| --- | --- |
| Signed volatility questionnaires | Life of product plus 3 years |
| Review and approval record | Life of product plus 3 years |

## 6. Exceptions
Any departure follows the exceptions process, with a named approver, compensating controls and an expiry date. See [exceptions and risk acceptance](../../../program/risk/exceptions-and-risk-acceptance.md).

## 7. References
- NIST SP 800-161 Rev. 1
- NIST SP 800-53 Rev. 5: SR-3, SA-4
- NIST SP 800-88 Rev. 2, Guidelines for Media Sanitization
