# Sanitization

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| DBD-PRC-02 | 0.1 | Draft | Site Operations | Annual |

## 1. Purpose
Sanitizes a data-bearing device to the required level and produces the evidence that releases it.

## 2. When to use it
A data-bearing device is leaving service, being reused or leaving custody.

## 3. Steps
1. Look up the required level from media type, encryption and destination.
2. Confirm the device serial matches the work order.
3. Run the sanitization method for the media type: overwrite or block erase, cryptographic erase for verified self-encrypting drives, or Destroy.
4. Run independent verification.
5. If sanitization or verification fails, tag the device "HOLD: escalate to Destroy" and move it to the unsanitized area.
6. Generate the certificate of sanitization with serial, method, tool, result, verifier and date.
7. Mark the device released in the asset system only when the certificate is complete.

## 4. Evidence
- Certificate of sanitization
- Verification log
- Hold tags for failures

## 5. Exceptions
Steps that cannot be completed as written are escalated to the Security Engineer and handled through [exceptions and risk acceptance](../../../program/risk/exceptions-and-risk-acceptance.md).

## 6. Related documents
- [Media sanitization](../standards/media-sanitization.md)
- [Sanitization verification](../standards/sanitization-verification.md)
