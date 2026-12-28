"""Command-line helpers for EcoLoop."""

import argparse
import json
from pathlib import Path

from ecoloop.models import Observation


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="ecoloop",
        description="Create a simple biodiversity observation record.",
    )
    parser.add_argument("--version", action="version", version="EcoLoop 0.1.0")
    subparsers = parser.add_subparsers(dest="command", required=True)
    observe = subparsers.add_parser("observe", help="record a biodiversity observation")
    observe.add_argument("--date", required=True, help="observation date (YYYY-MM-DD)")
    observe.add_argument("--name", required=True, help="species or common name; use 'unknown' if unsure")
    observe.add_argument("--location", default="", help="general location; avoid sensitive exact coordinates")
    observe.add_argument("--notes", default="")
    observe.add_argument("--status", choices=["unknown", "tentative", "verified"], default="tentative")
    observe.add_argument("--output", type=Path, default=Path("observations.jsonl"))

    args = parser.parse_args()
    if args.command == "observe":
        try:
            record = Observation(
                observed_on=args.date,
                taxon_name=args.name,
                identification_status=args.status,
                general_location=args.location,
                notes=args.notes,
            )
        except ValueError as exc:
            parser.error(str(exc))
        with args.output.open("a", encoding="utf-8") as file:
            file.write(json.dumps(record.to_dict(), ensure_ascii=False) + "\\n")
        print(f"Saved observation {record.observation_id} to {args.output}")


if __name__ == "__main__":
    main()
