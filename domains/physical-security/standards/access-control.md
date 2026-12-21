# Access control

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| PHY-STD-02 | 0.1 | Draft | Security Engineer | Annual |

## 1. Purpose
Ensures only authorized people can enter restricted zones, and that every entry is recorded.

## 2. Scope
**In scope:** Electronic access control systems, credentials and readers at every restricted zone.

**Out of scope:** Mechanical keys, covered by the keys and locks standard.

## 3. Requirements
Keywords follow [document control](../../../program/governance/document-control.md).

PHY-STD-02-R01. Access MUST be granted by zone, least privilege, and tied to an approved business need.

PHY-STD-02-R02. Credentials MUST use secure smart card technology with mutual authentication; low-frequency proximity cards MUST NOT be used for restricted zones.

PHY-STD-02-R03. Reader-to-controller communication SHOULD use an encrypted, supervised protocol such as OSDP Secure Channel.

PHY-STD-02-R04. Anti-passback MUST be enabled on data hall entries.

PHY-STD-02-R05. Door-held and door-forced alarms MUST be enabled on every restricted door and monitored 24/7.

PHY-STD-02-R06. The access control system MUST be on a segmented network, with administrative access limited and logged.

PHY-STD-02-R07. Access logs MUST be retained and protected from alteration.

## 4. Roles

| Role | Responsibility |
| --- | --- |
| Security Engineer | Defines access control requirements and system configuration |
| Site Operations | Administers credentials and responds to alarms |
| Zone Owner | Approves access to their zone |

Full matrix: [roles and responsibilities](../../../program/governance/roles-and-responsibilities.md).

## 5. Evidence required

| Evidence | Retention |
| --- | --- |
| Access logs | 1 year minimum |
| System configuration baseline | Current + changes |
| Alarm records | 1 year |

## 6. Exceptions
Any departure follows the exceptions process, with a named approver, compensating controls and an expiry date. See [exceptions and risk acceptance](../../../program/risk/exceptions-and-risk-acceptance.md).

## 7. References
- NIST SP 800-53 Rev. 5: PE-2, PE-3, PE-6, AC-2
- ISO/IEC 27001:2022 Annex A: 7.2, 5.15
- NIST SP 800-116 Rev. 1
- SIA OSDP
