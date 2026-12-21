# Custody and sanitization exposure report

- Devices analyzed: **500**
- Data-bearing devices: **250**
- Verified: **75.6%** of data-bearing devices

## Status breakdown

| Status | Devices | Meaning |
| --- | ---: | --- |
| EXPOSED | 11 | Data-bearing, shipped externally, no passing sanitization record |
| SANITIZED_AFTER_SHIPMENT | 5 | Sanitized only after it left custody: chain-of-custody gap |
| WEAK_METHOD | 16 | Shipped externally after Clear only; Purge or Destroy required |
| UNVERIFIED | 20 | Sanitized but with fewer than two verifiers |
| NEEDS_CLASSIFICATION | 62 | Unknown whether the part stores data; needs review |
| PENDING | 9 | Data-bearing, still in custody, not yet sanitized |
| VERIFIED | 189 | Two-person verified, with a method strong enough for its destination |
| NOT_DATA_BEARING | 188 | Confirmed to hold no user data |

## Exposure by destination site

| Site | Exposed | Sanitized after shipment | Weak method |
| --- | ---: | ---: | ---: |
| WAREHOUSE-2 | 3 | 0 | 5 |
| WAREHOUSE-1 | 3 | 2 | 2 |
| RECYCLER-1 | 1 | 2 | 4 |
| VENDOR-A | 1 | 1 | 3 |
| VENDOR-B | 3 | 0 | 2 |
