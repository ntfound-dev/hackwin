#!/usr/bin/env python3
"""Check a hackwin scorecard. Exit 0 only when every applicable gate is pass or na."""
import json
import sys

GATES = ("rules", "idea", "build", "pitch", "review", "submit")
OK = {"pass", "na"}

def main() -> int:
    if len(sys.argv) != 2:
        print("usage: check_gates.py <scorecard.json>", file=sys.stderr)
        return 2
    data = json.loads(open(sys.argv[1], encoding="utf-8").read())
    gates = data.get("gates") or {}
    problems = []
    for name in GATES:
        status = str(gates.get(name, "unknown")).strip().lower()
        if status not in OK:
            problems.append(f"{name}={status or 'missing'}")
    if problems:
        print("NOT READY")
        for item in problems:
            print(f"- {item}")
        return 1
    print("READY")
    print("records only; review evidence quality separately")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
