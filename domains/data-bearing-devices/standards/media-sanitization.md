# Media sanitization

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| DBD-STD-06 | 0.1 | Draft | Program Owner | Annual |

## 1. Purpose
Sets the required sanitization level for each type of media and destination, so data is unrecoverable before a device leaves custody.

## 2. Scope
**In scope:** All data-bearing devices leaving service, being reused or leaving custody.

**Out of scope:** See the device security policy.

## 3. Requirements
Requirements use MUST, SHOULD and MAY as defined in [document control](../../../program/governance/document-control.md).

DBD-STD-06-R01. The required level MUST be determined by media type, encryption capability and destination, following NIST SP 800-88 and IEEE 2883.
DBD-STD-06-R02. Devices reused inside controlled custody MAY be Cleared.
DBD-STD-06-R03. Devices leaving controlled custody MUST be Purged or Destroyed.
DBD-STD-06-R04. Cryptographic erase MAY be used as Purge only for self-encrypting drives whose encryption is verified to be active and whose key can be confirmed destroyed.
DBD-STD-06-R05. A device whose sanitization fails, or whose sanitization cannot be verified, MUST be held and escalated to Destroy.
DBD-STD-06-R06. Physical damage alone (drilling, bending) MUST NOT be treated as Destroy.

## 4. Roles
See [roles and responsibilities](../../../program/governance/roles-and-responsibilities.md).

## 5. Evidence required
| Requirement | Evidence | Retention |
| --- | --- | --- |
| R01 | Sanitization decision recorded per serial: media type, encryption state, destination, required level | 3 years after disposal |
| R02, R03 | Sanitization record per serial: method, tool and version, operator, date, result | 3 years after disposal |
| R04 | Proof encryption was active and the key was destroyed (tool log or controller report) | 3 years after disposal |
| R05 | Hold and escalation record, then destruction certificate | 3 years after disposal |
| R06 | Destruction certificate stating method and particle size | 3 years after disposal |

## 6. Exceptions
Exceptions follow the [exceptions and risk acceptance](../../../program/risk/exceptions-and-risk-acceptance.md) process: named approver, compensating controls and an expiry date.

## 7. References
- NIST SP 800-88 Rev. 2, Guidelines for Media Sanitization
- IEEE 2883-2022, Standard for Sanitizing Storage
- NIST SP 800-53 Rev. 5 (PE, MP, SR families)
