# Repair and return

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| DBD-STD-05 | 0.1 | Draft | Security Engineer | Annual |

## 1. Purpose
Prevents data from leaving with failed parts sent back for warranty, repair or failure analysis.

## 2. Scope
**In scope:** Data-bearing devices returned to a vendor for any reason.

**Out of scope:** Devices destroyed on site.

## 3. Requirements
Keywords follow [document control](../../../program/governance/document-control.md).

DBD-STD-05-R01. Data-bearing devices MUST be sanitized to Purge, and verified, before return, wherever the failure allows it.

DBD-STD-05-R02. If a device cannot be sanitized (for example, it won't power on), it MUST NOT be returned unless the vendor has contracted secure handling: sealed custody, sanitization or destruction under its own certification, and evidence back.

DBD-STD-05-R03. Where no such contract exists, the device MUST be destroyed and a warranty credit claimed by serial or photo instead ("keep your drive").

DBD-STD-05-R04. Returns MUST follow the chain-of-custody and secure transport standards.

DBD-STD-05-R05. Vendors MUST return a certificate of sanitization or destruction for every unsanitized device they receive.

## 4. Roles

| Role | Responsibility |
| --- | --- |
| Site Operations | Prepares returns |
| Security Engineer | Approves unsanitized returns; verifies certificates |
| Third-Party Vendor | Handles and certifies |

Full matrix: [roles and responsibilities](../../../program/governance/roles-and-responsibilities.md).

## 5. Evidence required

| Evidence | Retention |
| --- | --- |
| Return authorization with sanitization status | 3 years |
| Vendor certificates | 3 years |

## 6. Exceptions
Any departure follows the exceptions process, with a named approver, compensating controls and an expiry date. See [exceptions and risk acceptance](../../../program/risk/exceptions-and-risk-acceptance.md).

## 7. References
- NIST SP 800-88 Rev. 2, Guidelines for Media Sanitization
- NIST SP 800-53 Rev. 5: MA-2, MP-6
- NIST SP 800-161 Rev. 1
