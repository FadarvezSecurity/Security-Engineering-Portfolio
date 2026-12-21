# Sanitization verification

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| DBD-STD-07 | 0.1 | Draft | Security Engineer | Annual |

## 1. Purpose
Confirms independently that sanitization actually worked, because a tool reporting "success" is not proof.

## 2. Scope
**In scope:** Every sanitized device before release from custody.

**Out of scope:** Devices that are destroyed and certified.

## 3. Requirements
Keywords follow [document control](../../../program/governance/document-control.md).

DBD-STD-07-R01. Every Purge MUST be verified by a method independent of the sanitization tool's own result.

DBD-STD-07-R02. For overwrite or block erase, verification MUST read back a sample of the media, covering the beginning, end and random locations, and confirm no original data remains.

DBD-STD-07-R03. For cryptographic erase, verification MUST confirm the key was changed and that sampled data is no longer readable as before.

DBD-STD-07-R04. Verification MUST be performed or reviewed by a second person or an automated system not controlled by the operator.

DBD-STD-07-R05. Failed or incomplete verification MUST hold the device and escalate it to Destroy.

DBD-STD-07-R06. Verification results MUST be recorded against the serial number in a certificate of sanitization.

## 4. Roles

| Role | Responsibility |
| --- | --- |
| Site Operations | Runs verification |
| Security Engineer | Defines methods; samples results |
| Internal Audit | Tests the control |

Full matrix: [roles and responsibilities](../../../program/governance/roles-and-responsibilities.md).

## 5. Evidence required

| Evidence | Retention |
| --- | --- |
| Certificate of sanitization per device | 3 years |
| Verification logs | 3 years |

## 6. Exceptions
Any departure follows the exceptions process, with a named approver, compensating controls and an expiry date. See [exceptions and risk acceptance](../../../program/risk/exceptions-and-risk-acceptance.md).

## 7. References
- NIST SP 800-88 Rev. 2, Guidelines for Media Sanitization
- IEEE 2883-2022, Standard for Sanitizing Storage
- NIST SP 800-53 Rev. 5: MP-6
