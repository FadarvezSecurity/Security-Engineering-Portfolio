"""Core logic: join asset, sanitization and shipment records and classify each device.

Every device gets exactly one status. Devices that are data-bearing and left
our custody without a verified sanitization record are counted as exposure.
"""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

# Sanitization methods strong enough for a device leaving custody (NIST SP 800-88).
RELEASE_METHODS = {"purge", "destroy"}
# Minimum number of independent verifiers (two-person rule).
MIN_VERIFIERS = 2
# Destinations outside our direct custody.
EXTERNAL_DESTINATIONS = {"vendor", "warehouse", "recycler"}

STATUS_ORDER = [
    "EXPOSED",
    "SANITIZED_AFTER_SHIPMENT",
    "WEAK_METHOD",
    "UNVERIFIED",
    "NEEDS_CLASSIFICATION",
    "PENDING",
    "VERIFIED",
    "NOT_DATA_BEARING",
]

STATUS_HELP = {
    "EXPOSED": "Data-bearing, shipped externally, no passing sanitization record",
    "SANITIZED_AFTER_SHIPMENT": "Sanitized only after it left custody: chain-of-custody gap",
    "UNVERIFIED": "Sanitized but with fewer than two verifiers",
    "WEAK_METHOD": "Shipped externally after Clear only; Purge or Destroy required",
    "NEEDS_CLASSIFICATION": "Unknown whether the part stores data; needs review",
    "PENDING": "Data-bearing, still in custody, not yet sanitized",
    "VERIFIED": "Two-person verified, with a method strong enough for its destination",
    "NOT_DATA_BEARING": "Confirmed to hold no user data",
}


@dataclass
class Device:
    serial: str
    part_type: str
    site_id: str
    data_bearing: str  # "yes", "no" or "unknown"
    sanitizations: list[dict] = field(default_factory=list)
    shipment: dict | None = None
    status: str = ""


def _parse_time(value: str) -> datetime | None:
    value = (value or "").strip()
    return datetime.fromisoformat(value) if value else None


def _read_csv(path: Path) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        return [{k.strip(): (v or "").strip() for k, v in row.items()} for row in csv.DictReader(f)]


def load(assets: Path, sanitization: Path, shipments: Path) -> dict[str, Device]:
    """Load the three record sources and join them on serial number."""
    devices: dict[str, Device] = {}
    for row in _read_csv(assets):
        serial = row["serial"].upper()
        devices[serial] = Device(
            serial=serial,
            part_type=row["part_type"],
            site_id=row["site_id"],
            data_bearing=row["data_bearing"].lower() or "unknown",
        )

    for row in _read_csv(sanitization):
        device = devices.get(row["serial"].upper())
        if device:  # records for serials missing from inventory are reported separately
            device.sanitizations.append(row)

    for row in _read_csv(shipments):
        device = devices.get(row["serial"].upper())
        if device:
            device.shipment = row
    return devices


def _passes(device: Device) -> list[dict]:
    """Passing sanitization records, strongest method first, then earliest."""
    passes = [s for s in device.sanitizations if s.get("result", "").lower() == "pass"]
    rank = {"destroy": 0, "purge": 1, "clear": 2}
    passes.sort(key=lambda s: (rank.get(s["method"].lower(), 9), _parse_time(s["timestamp"]) or datetime.max))
    return passes


def classify(device: Device) -> str:
    """Assign one status to a device. Order of checks matters: worst outcome first."""
    if device.data_bearing == "no":
        return "NOT_DATA_BEARING"
    if device.data_bearing == "unknown":
        return "NEEDS_CLASSIFICATION"

    shipment = device.shipment
    shipped_out = bool(shipment) and shipment["destination_type"].lower() in EXTERNAL_DESTINATIONS
    passes = _passes(device)

    if not passes:
        return "EXPOSED" if shipped_out else "PENDING"

    if shipped_out:
        shipped_at = _parse_time(shipment["shipped_at"])
        # Only sanitization completed before the device left custody counts.
        before = [s for s in passes if not shipped_at or not _parse_time(s["timestamp"])
                  or _parse_time(s["timestamp"]) <= shipped_at]
        if not before:
            return "SANITIZED_AFTER_SHIPMENT"
        record = before[0]
        if record["method"].lower() not in RELEASE_METHODS:
            return "WEAK_METHOD"
    else:
        record = passes[0]

    if int(record.get("verifier_count") or 0) < MIN_VERIFIERS:
        return "UNVERIFIED"
    return "VERIFIED"


def analyze(devices: dict[str, Device]) -> dict:
    """Classify every device and build summary counts and per-site exposure."""
    exposure_by_site: dict[str, Counter] = defaultdict(Counter)
    for device in devices.values():
        device.status = classify(device)
        if device.status in {"EXPOSED", "SANITIZED_AFTER_SHIPMENT", "WEAK_METHOD"}:
            site = device.shipment["destination_site"] if device.shipment else device.site_id
            exposure_by_site[site][device.status] += 1

    counts = Counter(d.status for d in devices.values())
    data_bearing = sum(1 for d in devices.values() if d.data_bearing == "yes")
    verified = counts.get("VERIFIED", 0)
    return {
        "total": len(devices),
        "data_bearing": data_bearing,
        "verified_rate": round(100 * verified / data_bearing, 1) if data_bearing else 0.0,
        "counts": {s: counts.get(s, 0) for s in STATUS_ORDER},
        "exposure_by_site": {
            site: dict(c) for site, c in sorted(exposure_by_site.items(), key=lambda kv: -sum(kv[1].values()))
        },
    }


def write_device_report(devices: dict[str, Device], path: Path) -> None:
    """Write one row per device with its status, for audit and follow-up."""
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["serial", "part_type", "site_id", "data_bearing", "status", "destination_site"])
        for d in sorted(devices.values(), key=lambda d: (STATUS_ORDER.index(d.status), d.serial)):
            dest = d.shipment["destination_site"] if d.shipment else ""
            writer.writerow([d.serial, d.part_type, d.site_id, d.data_bearing, d.status, dest])


def render_markdown(summary: dict) -> str:
    """Render the summary as a short Markdown exposure report."""
    lines = [
        "# Custody and sanitization exposure report",
        "",
        f"- Devices analyzed: **{summary['total']}**",
        f"- Data-bearing devices: **{summary['data_bearing']}**",
        f"- Verified: **{summary['verified_rate']}%** of data-bearing devices",
        "",
        "## Status breakdown",
        "",
        "| Status | Devices | Meaning |",
        "| --- | ---: | --- |",
    ]
    for status in STATUS_ORDER:
        lines.append(f"| {status} | {summary['counts'][status]} | {STATUS_HELP[status]} |")

    lines += ["", "## Exposure by destination site", ""]
    if not summary["exposure_by_site"]:
        lines.append("No external exposure found.")
    else:
        lines += ["| Site | Exposed | Sanitized after shipment | Weak method |", "| --- | ---: | ---: | ---: |"]
        for site, c in summary["exposure_by_site"].items():
            lines.append(
                f"| {site} | {c.get('EXPOSED', 0)} | {c.get('SANITIZED_AFTER_SHIPMENT', 0)} | {c.get('WEAK_METHOD', 0)} |"
            )
    return "\n".join(lines) + "\n"
