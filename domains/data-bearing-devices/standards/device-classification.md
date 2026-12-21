# Device classification

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| DBD-STD-01 | 0.1 | Draft | Security Engineer | Annual |

## 1. Purpose
Decides which components can hold data, so every downstream control (custody, sanitization, disposal) applies to the right parts and nothing data-bearing slips through as "just a part."

## 2. Scope
**In scope:** Every hardware component type before it enters service, including parts on boards and modules.

**Out of scope:** Fully volatile components confirmed to lose all data at power-off.

## 3. Requirements
Keywords follow [document control](../../../program/governance/document-control.md).

DBD-STD-01-R01. Every component type MUST be classified as data-bearing, non-data-bearing or unknown before first use.

DBD-STD-01-R02. A component MUST be classified as data-bearing if it has any non-volatile storage that can hold user data, configuration secrets or keys.

DBD-STD-01-R03. Unknown components MUST be handled as data-bearing until classification is confirmed (fail closed).

DBD-STD-01-R04. Classification MUST be based on vendor volatility disclosure plus engineering review, not part name alone.

DBD-STD-01-R05. Classifications MUST be recorded in the asset system by part number and applied to every serial.

DBD-STD-01-R06. Classifications MUST be revisited when a part's hardware or firmware revision changes.

## 4. Roles

| Role | Responsibility |
| --- | --- |
| Security Engineer | Owns classification decisions |
| Site Operations | Applies classification at intake |

Full matrix: [roles and responsibilities](../../../program/governance/roles-and-responsibilities.md).

## 5. Evidence required

| Evidence | Retention |
| --- | --- |
| Classification register by part number | Life of part plus 3 years |
| Engineering review notes | Life of part plus 3 years |

## 6. Exceptions
Any departure follows the exceptions process, with a named approver, compensating controls and an expiry date. See [exceptions and risk acceptance](../../../program/risk/exceptions-and-risk-acceptance.md).

## 7. References
- NIST SP 800-88 Rev. 2, Guidelines for Media Sanitization
- IEEE 2883-2022, Standard for Sanitizing Storage
- NIST SP 800-53 Rev. 5: MP-3, CM-8
