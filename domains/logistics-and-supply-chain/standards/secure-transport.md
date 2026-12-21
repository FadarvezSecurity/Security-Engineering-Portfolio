# Secure transport

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| LOG-STD-01 | 0.1 | Draft | Program Owner | Annual |

## 1. Purpose
Protects data-bearing devices in transit between sites, vendors and disposal partners.

## 2. Scope
**In scope:** Shipments of data-bearing devices, sanitized or not.

**Out of scope:** See the device security policy.

## 3. Requirements
Requirements use MUST, SHOULD and MAY as defined in [document control](../../../program/governance/document-control.md).

LOG-STD-01-R01. Unsanitized data-bearing devices MUST NOT be shipped outside controlled custody, except to an approved destruction vendor under exception or contract.
LOG-STD-01-R02. Every container MUST be closed with a uniquely numbered tamper-evident seal, recorded before dispatch.
LOG-STD-01-R03. The receiver MUST verify seal number and condition and reconcile serials against the manifest before accepting custody.
LOG-STD-01-R04. A broken, missing or mismatched seal MUST trigger the broken-or-missing-seal playbook (incident-response/playbooks/logistics/).
LOG-STD-01-R05. Carriers SHOULD provide tracking and a named chain of handoffs.

## 4. Roles
See [roles and responsibilities](../../../program/governance/roles-and-responsibilities.md).

## 5. Evidence required
| Requirement | Evidence | Retention |
| --- | --- | --- |
| R01 | Sanitization status per serial on the manifest, or the approved exception or destruction contract | 3 years |
| R02 | Seal numbers recorded on the manifest and bill of lading, with a dispatch photo | 3 years |
| R03 | Signed receipt record: seal check result and serial reconciliation | 3 years |
| R04 | Incident ticket for each seal exception | 3 years after closure |
| R05 | Carrier tracking history and handoff record per shipment | 1 year |

## 6. Exceptions
Exceptions follow the [exceptions and risk acceptance](../../../program/risk/exceptions-and-risk-acceptance.md) process: named approver, compensating controls and an expiry date.

## 7. References
- NIST SP 800-88 Rev. 2, Guidelines for Media Sanitization
- IEEE 2883-2022, Standard for Sanitizing Storage
- NIST SP 800-53 Rev. 5 (PE, MP, SR families)
- NIST SP 800-161 Rev. 1, Cybersecurity Supply Chain Risk Management
