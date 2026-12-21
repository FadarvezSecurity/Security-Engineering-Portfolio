"""Command-line entry point.

    custody-reconciler demo --out examples/
    custody-reconciler analyze --assets a.csv --sanitization s.csv --shipments sh.csv --out report/
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from . import core, synth


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="custody-reconciler", description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)

    demo = sub.add_parser("demo", help="Generate synthetic data and analyze it")
    demo.add_argument("--out", type=Path, default=Path("examples"))
    demo.add_argument("--devices", type=int, default=500)

    analyze = sub.add_parser("analyze", help="Analyze your own CSV exports")
    analyze.add_argument("--assets", type=Path, required=True)
    analyze.add_argument("--sanitization", type=Path, required=True)
    analyze.add_argument("--shipments", type=Path, required=True)
    analyze.add_argument("--out", type=Path, default=Path("report"))

    args = parser.parse_args(argv)
    if args.command == "demo":
        data_dir = args.out / "data"
        synth.generate(data_dir, n=args.devices)
        paths = (data_dir / "assets.csv", data_dir / "sanitization.csv", data_dir / "shipments.csv")
    else:
        paths = (args.assets, args.sanitization, args.shipments)

    devices = core.load(*paths)
    summary = core.analyze(devices)
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "report.md").write_text(core.render_markdown(summary), encoding="utf-8")
    (args.out / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    core.write_device_report(devices, args.out / "devices.csv")

    exposed = sum(sum(c.values()) for c in summary["exposure_by_site"].values())
    print(f"Analyzed {summary['total']} devices; {exposed} external exposures across "
          f"{len(summary['exposure_by_site'])} sites. Report: {args.out / 'report.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
