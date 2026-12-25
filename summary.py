"""Recompute policy totals from aggregate source counts."""
import csv
from pathlib import Path


def main():
    with Path(__file__).with_name("counts.csv").open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    if len(rows) != 4 or len({row["panel"] for row in rows}) != 4:
        raise ValueError("Expected four distinct sources")
    fields = ("cases", "original_correct", "restored_correct", "ridge_correct", "ridge_rechecks")
    totals = dict.fromkeys(fields, 0)
    for row in rows:
        cases = int(row["cases"])
        for key in fields:
            value = int(row[key])
            if cases <= 0 or not 0 <= value <= cases:
                raise ValueError(f"Invalid {key} for {row['panel']}")
            totals[key] += value
    n = totals["cases"]
    selective = n + totals["ridge_rechecks"]
    always = 2 * n
    policies = [
        ("Original only", totals["original_correct"], n),
        ("Restore first", totals["restored_correct"], n),
        ("Selective recheck", totals["ridge_correct"], selective),
        ("Always recheck", totals["restored_correct"], always),
    ]
    for name, correct, calls in policies:
        print(f"{name:20} {correct}/{n} ({correct/n:.2%}), {calls} calls")
    print(f"Calls saved vs always rechecking: {always-selective} ({1-selective/always:.1%})")


if __name__ == "__main__":
    main()
