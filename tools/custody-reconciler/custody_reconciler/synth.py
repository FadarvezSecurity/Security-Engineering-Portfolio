"""Generate realistic synthetic records so the tool can be demoed without real data."""

from __future__ import annotations

import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

PART_TYPES = [("HDD", "yes"), ("SSD", "yes"), ("NVMe", "yes"), ("TPM", "yes"),
              ("NIC", "no"), ("PSU", "no"), ("Fan", "no"), ("BMC module", "unknown")]
SITES = [f"DC-{n:02d}" for n in range(1, 6)]
EXTERNAL = [("VENDOR-A", "vendor"), ("VENDOR-B", "vendor"), ("WAREHOUSE-1", "warehouse"),
            ("WAREHOUSE-2", "warehouse"), ("RECYCLER-1", "recycler")]


def generate(out_dir: Path, n: int = 500, seed: int = 7) -> None:
    rng = random.Random(seed)
    out_dir.mkdir(parents=True, exist_ok=True)
    start = datetime(2026, 1, 5, 8, 0)

    assets, sanitization, shipments = [], [], []
    for i in range(n):
        serial = f"SN{100000 + i}"
        part, data_bearing = rng.choice(PART_TYPES)
        site = rng.choice(SITES)
        assets.append([serial, part, site, data_bearing])

        ship_time = start + timedelta(days=rng.randint(1, 300), hours=rng.randint(0, 23))
        shipped = rng.random() < 0.7
        if shipped:
            dest, dest_type = rng.choice(EXTERNAL) if rng.random() < 0.8 else (rng.choice(SITES), "internal")
            shipments.append([serial, dest, dest_type, ship_time.isoformat()])

        if data_bearing != "yes":
            continue
        roll = rng.random()
        if roll < 0.06:
            continue  # never sanitized
        method = rng.choices(["purge", "destroy", "clear"], weights=[6, 3, 1])[0]
        result = "pass" if rng.random() > 0.03 else "fail"
        verifiers = 2 if rng.random() > 0.08 else 1
        offset = timedelta(days=-rng.randint(1, 10))
        if rng.random() < 0.04:
            offset = timedelta(days=rng.randint(1, 5))  # sanitized after it shipped
        sanitization.append([serial, method, result, verifiers, (ship_time + offset).isoformat()])

    _write(out_dir / "assets.csv", ["serial", "part_type", "site_id", "data_bearing"], assets)
    _write(out_dir / "sanitization.csv", ["serial", "method", "result", "verifier_count", "timestamp"], sanitization)
    _write(out_dir / "shipments.csv", ["serial", "destination_site", "destination_type", "shipped_at"], shipments)


def _write(path: Path, header: list[str], rows: list[list]) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)
