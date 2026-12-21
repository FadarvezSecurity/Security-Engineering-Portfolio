# Risk assessment method

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| RSK-01 | 0.1 | Draft | Program Owner | Annual |

Follows NIST SP 800-30 Rev. 1 and ISO 31000:2018, with semi-quantitative scoring and an optional Open FAIR analysis for the top risks.

## Scope and inputs

Pick one asset or process, for example "SSD retirement from the data hall to the ITAD vendor." Inputs: threat assessments, incident history, audit and gap assessment findings, and design changes.

Protect the **data the device can hold**, not the hardware's value. If classification or encryption state is unknown, assume the highest tier and no encryption.

## Method

1. **Scope and context.** Define the asset or process and its boundaries.
2. **Identify assets and data.** Inventory device types, where data lives on each (from the statement of volatility), the data classification, and the encryption state.
3. **Identify threats.** Insiders, theft in transit, vendor mishandling, process error (a record says "clean" when the device is not), counterfeit or tampered hardware.
4. **Identify vulnerabilities.** Untracked components, manual serial entry, unverified sanitization, brokers hiding the real carrier, missing contract terms, custody gaps at handoffs.
5. **Rate likelihood and impact** on the scales below. Inherent risk = likelihood × impact.
6. **Map existing controls and rate them.** Preventive (encryption, sanitization before departure, physical layers), detective (reconciliation, alerts, CCTV), corrective (incident response, destruction). Rate each on design and on evidence that it actually operates.
7. **Calculate residual risk and choose a treatment.**
8. **Record it in the risk register.**
9. **Monitor and review.**

## Likelihood scale

| Score | Level | Description |
| --- | --- | --- |
| 1 | Rare | No history; needs an unusual combination of failures |
| 2 | Unlikely | Could happen; seen in the industry, not here |
| 3 | Possible | Has happened before or a weakness is known |
| 4 | Likely | Expected within a year without new controls |
| 5 | Almost certain | Happening now or repeatedly |

Base likelihood on history, threat capability, and how easy the weakness is to exploit.

## Impact scale

| Score | Level | Description |
| --- | --- | --- |
| 1 | Minimal | No sensitive data; no regulatory or customer effect |
| 2 | Minor | Limited internal data; contained quickly |
| 3 | Moderate | Sensitive data at risk; reportable internally |
| 4 | Major | Customer or personal data exposed; regulatory notice likely |
| 5 | Severe | Large-scale exposure; legal, regulatory and trust damage |

Impact covers how much data, how sensitive, regulatory consequences, and harm to the people whose data it is.

## Scoring and risk rating

| Score (L × I) | Rating | Expected action |
| --- | --- | --- |
| 1 to 4 | Low | Accept or monitor |
| 5 to 9 | Medium | Treat within the planning cycle |
| 10 to 16 | High | Treat with a dated plan; senior owner signs |
| 20 to 25 | Critical | Stop or contain now; executive owner signs |

## Treatment options

- **Mitigate:** add or strengthen controls.
- **Transfer:** contract terms plus vendor attestation. Accountability stays with the program.
- **Avoid:** stop the activity, for example never ship unsanitized media.
- **Accept:** a named owner signs, with an expiry date. See [exceptions and risk acceptance](exceptions-and-risk-acceptance.md).

## Risk register fields

| Field | Content |
| --- | --- |
| ID | RSK-### |
| Risk statement | Threat, vulnerability, asset, consequence |
| Inherent score | L × I before controls |
| Controls | Control IDs, and whether tooling enforces them today |
| Residual score | L × I after controls |
| Treatment | Mitigate, transfer, avoid or accept |
| Owner | Named role |
| Due date | For open treatment actions |
| Review date | Next scheduled review |

## Review cadence

Track key risk indicators continuously. Reassess after any incident or design change. Run a full review at least once a year.

## Worked example

| Step | Result |
| --- | --- |
| Risk | A failed drive is sent to a vendor for failure analysis without being sanitized |
| Inherent | Likelihood 3 × impact 5 = **15, High** |
| Controls | Encryption at rest with the key destroyed (cryptographic erase), sealed and tracked shipment, contract with destroy-and-certify terms, certificates reconciled per serial |
| Residual | Likelihood 1 × impact 4 = **4, Low** |
| Treatment | Transfer plus mitigate |
| Owner | Asset owner, with security oversight |

## References

NIST SP 800-30 Rev. 1, ISO 31000:2018, NIST SP 800-37 Rev. 2, Open FAIR (The Open Group), NIST SP 800-88 Rev. 2.
