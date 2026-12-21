# Severity matrix

| Document ID | Version | Status | Owner (role) | Review cycle |
| --- | --- | --- | --- | --- |
| IR-STD-01 | 0.1 | Draft | Security Engineer | Annual |

Pick the **highest** row that matches. When unsure, go one level higher, then adjust once facts are known.

| Severity | Examples | Response start | Escalate to | Update cadence |
| --- | --- | --- | --- | --- |
| **Critical** | Confirmed unsanitized data-bearing device outside custody; intrusion into a data hall; theft of a shipment containing data-bearing devices | 15 minutes | Program Owner, Legal and Privacy within 1 hour | Every 2 hours |
| **High** | Data-bearing device missing with unknown location; broken seal on a shipment with data-bearing devices; forced door into a restricted zone | 30 minutes | Program Owner within 4 hours | Every 4 hours |
| **Medium** | Tailgating into a restricted zone; seal mismatch with contents intact; lost badge used after report | 4 hours | Security Engineer lead | Daily |
| **Low** | Held door alarm with no entry; lost badge disabled before use; paperwork error with custody confirmed | Next business day | Logged only | At closure |

## Factors that raise severity
- Data-bearing devices involved, especially unsanitized
- Evidence of intent (forced entry, tampering, repeat behavior)
- Third party involved or external visibility
- Control failure that could affect other sites
