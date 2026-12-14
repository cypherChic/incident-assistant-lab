"""Read-only lookup with fictional data and a simulated identity."""

import argparse
import json

RECORDS = {
    "INC-001": {
        "title": "Camera offline",
        "observed_at": "08:10",
        "summary": "The camera stopped reporting. The cause is unknown.",
        "private_note": "Fictional maintenance note excluded from responses.",
    },
    "INC-002": {
        "title": "Equipment inventory mismatch",
        "observed_at": "11:25",
        "summary": "The recorded count differed from the physical inventory.",
        "private_note": "Fictional back-office note excluded from responses.",
    },
    "INC-003": {
        "title": "Door alarm cleared",
        "observed_at": "14:40",
        "summary": "The door alarm cleared during an equipment check.",
        "private_note": "Fictional access note excluded from responses.",
    },
}

ACCESS = {
    "viewer": {"INC-001", "INC-003"},
    "supervisor": {"INC-001", "INC-002", "INC-003"},
}

PUBLIC_FIELDS = ("title", "observed_at", "summary")


def lookup_incident(actor: str, record_id: str) -> dict[str, str] | None:
    """Return approved fields, or None for unavailable records."""
    if record_id not in ACCESS.get(actor, ()):
        return None
    record = RECORDS.get(record_id)
    if record is None:
        return None
    return {"id": record_id, **{field: record[field] for field in PUBLIC_FIELDS}}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("actor", help="Fictional demo role: viewer or supervisor")
    parser.add_argument("record_id", help="Example: INC-001")
    args = parser.parse_args()

    result = lookup_incident(args.actor, args.record_id)
    if result is None:
        print("Record unavailable.")
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
