# Security Engineering Portfolio

**A complete, open security program for data center infrastructure: physical security, logistics and supply chain, and data-bearing devices, held together by one shared governance, risk and incident response program.**

> **Disclaimer:** Personal project. Generic, written from public standards. Not affiliated with or endorsed by any employer.

## Domain map

```mermaid
flowchart TB
    P["Program (shared)<br/>governance · policy · risk · exceptions"]
    P --> PHY["Physical security<br/>zones · access control · visitors · monitoring"]
    P --> LOG["Logistics and supply chain<br/>transport · seals · carriers · receipt integrity"]
    P --> DBD["Data-bearing devices<br/>classification · custody · sanitization · disposal"]
    PHY --> IR["Incident response (cross-domain)<br/>severity · on-call · playbooks"]
    LOG --> IR
    DBD --> IR
    IR --> T["Tools<br/>Python, tested, synthetic data"]
```

## How to read this repo

| Folder | What's in it |
| --- | --- |
| [program/](program/) | Shared across every domain ([overview](program/program-overview.md)): governance, the umbrella policy, risk assessment, exceptions |
| [domains/physical-security/](domains/physical-security/) | Layered zones, access control and lifecycle, visitors, keys, alarm and video monitoring, third-party facilities |
| [domains/logistics-and-supply-chain/](domains/logistics-and-supply-chain/) | Secure transport, tamper-evident seals, carrier assurance, hardware integrity on receipt |
| [domains/data-bearing-devices/](domains/data-bearing-devices/) | Classification, volatility disclosure, custody, repair, sanitization, verification, disposal |
| [incident-response/](incident-response/) | Cross-domain severity, on-call, escalation, evidence handling and playbooks |
| [templates/](templates/) | The evidence forms the documents require, by domain |
| [mappings/](mappings/) | Crosswalk to NIST, ISO, TAPA and IEEE standards |
| [tools/](tools/) | A Python tool that enforces the custody standard, with tests |

## Tools

| Tool | What it does | Status |
| --- | --- | --- |
| [custody-reconciler](tools/custody-reconciler/) | Joins asset, sanitization and shipment records; flags devices that left custody without verified sanitization | Working, 13 tests |

## Status

See the [roadmap](roadmap.md).

## License

Documentation: CC BY 4.0. Code in `tools/`: MIT.
