# Device intake

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| DBD-PRC-01 | 0.1 | Draft | Site Operations | Annual |

## 1. Purpose
Brings every data-bearing device into custody with a classification, a serial-level record and a location.

## 2. When to use it
Any device received at a site: new, returned, repaired or transferred.

## 3. Steps
1. Complete shipment receipt and inspection first.
2. Scan every serial number; look up its part number's classification.
3. Treat unknown part numbers as data-bearing and flag them for classification.
4. Record serial, part number, classification, site, location and receiving role in the asset system.
5. Place data-bearing devices directly into secure storage or install them; never leave them in open receiving areas.
6. Reconcile the intake count against the shipment manifest and resolve any difference the same day.

## 4. Evidence
- Intake record per serial
- Reconciliation against manifest

## 5. Exceptions
Steps that cannot be completed as written are escalated to the Security Engineer and handled through [exceptions and risk acceptance](../../../program/risk/exceptions-and-risk-acceptance.md).

## 6. Related documents
- [Device classification](../standards/device-classification.md)
- [Chain of custody](../standards/chain-of-custody.md)
