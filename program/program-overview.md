# Program overview

How a mature security program for data center hardware works, across all three domains. Written from public standards only.

## Summary

The program runs on risk, not checklists. It tracks every asset by serial number from receiving to final destruction, layers physical controls so no single failure exposes data, treats every handoff as a custody event, and proves controls work with independent evidence.

## 1. Governance and ownership

- A written charter, a policy, standards and procedures, plus a RACI for every lifecycle stage. See [governance](governance/).
- Three lines of defense: operations runs the controls, security sets requirements and oversees, internal audit gives independent assurance.
- Exceptions are time-bound, risk-accepted by a named owner, and tracked to closure. See [exceptions and risk acceptance](risk/exceptions-and-risk-acceptance.md).
- Sources: NIST CSF 2.0 (Govern function), ISO/IEC 27001:2022 clauses 4 to 10, ASIS Enterprise Security Risk Management (ESRM) guideline.

## 2. Risk management

- The method that drives every other section. See [risk assessment method](risk/risk-assessment-method.md).
- Sources: NIST SP 800-30 Rev. 1, ISO 31000:2018, NIST SP 800-37 Rev. 2 (Risk Management Framework), Open FAIR (The Open Group).

## 3. Physical security (defense in depth)

- Layers run from the site perimeter to the building, the data hall, the cage or rack, and high-security rooms for media handling and destruction.
- Controls:
  - Badge plus a second factor at inner layers, with anti-tailgating (mantraps or turnstiles).
  - Visitor escort and logging.
  - Key and credential management, with access reviewed periodically and removed promptly.
  - CCTV on entry points and media rooms, with a defined retention period.
  - Alarm monitoring and guard response.
  - A two-person rule for high-risk tasks.
- Sources: NIST SP 800-53 Rev. 5 PE family (PE-2, PE-3, PE-6), ISO/IEC 27001:2022 Annex A 7.1 to 7.4, ANSI/TIA-942 and EN 50600, ASIS Physical Asset Protection standard.

## 4. Data-bearing device lifecycle

- **Inventory:** every device is serialized at receiving, including drives, SSDs, NVMe, flash on boards and management controllers. Classification follows the data the device can hold.
- **Statement of volatility:** get one from the vendor before a new hardware platform is deployed, not at retirement, so you know where data lives up front.
- **Sanitization:** apply Clear, Purge or Destroy based on data sensitivity and where the device goes next. Internal reuse, resale and disposal carry different risk.
- **Verification:** check results after sanitization. A tool's success code is not proof on its own.
- **Failed sanitization:** the device goes to destruction, never into a retry loop or an exception.
- **Records:** a certificate of sanitization per serial, reconciled against inventory.
- Sources: NIST SP 800-88 Rev. 2 (2025; Rev. 1 from 2014 is still widely cited), IEEE 2883-2022, NSA/CSS Evaluated Products Lists for destruction devices, NIST SP 800-53 MP-6, ISO/IEC 27001:2022 Annex A 7.10 and 7.14.

## 5. Logistics and transport

- Every handoff is a custody event: who, which serial, when, and which seal number.
- Controls:
  - Tamper-evident seals, with seal numbers recorded on the bill of lading and checked at receipt.
  - Vetted carriers, with the actual hauler identified, not only the broker.
  - GPS tracking, no-stop or limited-stop rules, and two drivers for high-value loads.
  - Reconciliation at receipt.
  - A defined response when a seal is broken or missing.
- Unsanitized media leaving a site should be the exception. When it does leave, it needs stronger controls: encryption, a sealed and tracked load, and destruction at the destination with certificates.
- Sources: TAPA Trucking Security Requirements (TSR) and Facility Security Requirements (FSR), ISO 28000:2022, CBP C-TPAT minimum security criteria.

## 6. Supply chain (inbound and returns)

- Assess supplier security before onboarding and periodically after.
- Contracts include right to audit, data handling and destruction terms, and breach notification.
- Supply chain integrity covers counterfeit and tamper risk, firmware integrity and hardware bills of material.
- Returns (RMA), failure analysis and repair are outbound data risks, not just procurement events. Either sanitize before the device leaves, or the recipient is contractually bound to destroy it and provide a certificate.
- IT asset disposition (ITAD) vendors are certified and audited.
- Sources: NIST SP 800-161 Rev. 1, NIST SP 800-53 SR family, NIST CSF 2.0 GV.SC, NIST SP 800-193, ITAD certifications (NAID AAA, R2v3, e-Stewards, ADISA).

## 7. Incident management

- Classify incidents by severity and data exposure.
- Default presumption: unverified media is unsanitized until proven otherwise.
- Every incident gets a root cause, corrective actions, and tracking until they are verified.
- Sources: NIST SP 800-61 Rev. 3, ISO/IEC 27035. See [incident response](../incident-response/).

## 8. Assurance and continuous monitoring

- Key risk and performance indicators, for example: devices without a sanitization record, time from failure to recorded status, certificate and inventory mismatches, seal exceptions, overdue access reviews.
- Automated detection over manual checks: alerts open tickets automatically.
- Independent forensic validation: a lab samples sanitized devices and tries to recover data.
- Tabletop exercises, internal audit, and external certification (ISO 27001, SOC 2 trust services criteria).

## 9. People

- Background screening for roles that handle media.
- Separation of duties: the person who sanitizes is not the person who approves.
- No single person can override a destruction decision or edit a serial number.
- Role-based training and insider threat awareness.
