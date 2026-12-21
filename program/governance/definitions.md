# Definitions

| Term | Definition |
| --- | --- |
| Data-bearing device (DBD) | Any component that can retain data after power is removed: HDDs, SSDs, NVMe modules, flash on boards, and some controllers and firmware stores. |
| Volatile memory | Memory that loses its contents when power is removed, such as DRAM. |
| Non-volatile memory | Memory that keeps its contents without power. Any part with non-volatile user-accessible storage is treated as data-bearing until shown otherwise. |
| Chain of custody | The unbroken, recorded sequence of who held a device, where and when, from intake to final disposition. |
| Custody break | Any gap in that record: a missing handoff, an unrecorded location or a time with no accountable holder. |
| Sanitization | Making data on media infeasible to recover. NIST SP 800-88 defines three levels: Clear, Purge and Destroy. |
| Clear | Logical techniques (such as overwrite) that protect against simple, non-invasive recovery. |
| Purge | Physical or logical techniques that make recovery infeasible even with state-of-the-art laboratory methods. Includes cryptographic erase where supported and verified. |
| Destroy | Rendering media unusable and recovery infeasible, such as shredding, disintegration or incineration. |
| Cryptographic erase | Sanitizing by destroying the encryption key of a self-encrypting drive, so the remaining data cannot be decrypted. |
| Verification | Independent confirmation that sanitization worked, separate from the tool's own success report. |
| Tamper-evident seal | A seal that shows visible, recorded evidence if it is opened or removed. |
| Exception | An approved, time-limited departure from a requirement, with compensating controls. |
| Statement of volatility | A vendor's disclosure of which components in a product can store data, and how to clear them. |
| Restricted area | A space where access is limited to people with an approved business need, enforced by an access control system. |
| Access lifecycle | Request, approval, provisioning, review and revocation of a person's access to a restricted area. |
| Tailgating | Entering a restricted area behind someone else without presenting your own credential. |
| Anti-passback | An access control rule that blocks a credential from being used to enter again before it has been used to exit. |
| Manifest | The shipping document listing every item, by serial number, in a shipment. |
