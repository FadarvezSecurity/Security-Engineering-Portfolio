# Shipment receipt and inspection

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| LOG-PRC-02 | 0.1 | Draft | Site Operations | Annual |

## 1. Purpose
Accepts a shipment into custody only after its seals and contents are verified.

## 2. When to use it
Any inbound shipment of hardware.

## 3. Steps
1. Compare the vehicle, carrier and driver against the expected handoff details.
2. Before breaking any seal, check every seal number and condition against the separately sent shipping documents.
3. If any seal is broken, missing or mismatched, stop and follow seal exception handling.
4. Break seals in the presence of two people and keep them with the receipt record.
5. Reconcile every serial number against the manifest.
6. Inspect packaging and devices for tampering, rework or damage.
7. Quarantine any discrepancy; accept the rest into custody and sign the receipt record.

## 4. Evidence
- Receipt inspection checklist
- Serial reconciliation result
- Signed receipt record

## 5. Exceptions
Steps that cannot be completed as written are escalated to the Security Engineer and handled through [exceptions and risk acceptance](../../../program/risk/exceptions-and-risk-acceptance.md).

## 6. Related documents
- [Hardware integrity on receipt](../standards/hardware-integrity-on-receipt.md)
- [Seal exception handling](seal-exception-handling.md)
