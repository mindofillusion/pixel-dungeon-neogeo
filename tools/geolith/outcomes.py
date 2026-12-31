"""Classify complete Geolith surveys, keeping rejected runs visible."""
import argparse
from collections import Counter
import csv
from pathlib import Path
import re
from survey import FIELDS, panel


def inspect(sources, output, indices=None):
    expected = list(panel())
    rows = {}
    hashes = set()
    policies = set()
    required = set(range(len(expected))) if indices is None else set(indices)
    if indices is not None and len(required) != len(indices):
        raise ValueError("Duplicate requested indices")
    for folder in sources:
        policy = folder/"policy.txt"
        # The first M201 direct survey predates policy selection.
        policies.add(policy.read_text().strip() if policy.exists() else "direct")
        digest = (folder/"ROM.sha256").read_text().split()[0]
        if not re.fullmatch("[0-9a-f]{64}", digest):
            raise ValueError("Invalid ROM hash")
        hashes.add(digest)
        with (folder/"campaigns.tsv").open() as stream:
            reader = csv.DictReader(stream, delimiter="\t")
            if tuple(reader.fieldnames) != FIELDS:
                raise ValueError("Unexpected columns")
            for row in reader:
                i = int(row["index"])
                if i in rows or not 0 <= i < len(expected):
                    raise ValueError(f"Unknown or duplicate case {i}")
                args = tuple(row[k] for k in ("bios", "seed", "class", "hard"))
                if args != tuple(map(str, expected[i])):
                    raise ValueError(f"Panel mismatch {i}")
                text = (folder/f"{i:03}.log").read_text()
                if re.findall(r"^boot +\d+ +([a-f0-9]{64})", text, re.M) != [digest]:
                    raise ValueError(f"Boot hash {i}")
                outcome = "review"
                if not int(row["exit"]):
                    if (re.search(r"^OK 26 profondeurs, 5 cles, amulette, surface \d+$", text, re.M)
                        and "OK scenario " in text and row["phase"]=="RETOUR" and row["floor"]=="1"
                        and "Traceback" not in text):
                        outcome = "surface"
                else:
                    # Only classify an actual state tuple (signature, HP=0, mode=2).
                    death = re.search(r"^AssertionError: \(26702, \d+, (\d+), 0, \d+, \d+, \d+, 2, (\d+),", text, re.M)
                    if death and death[2] == row["seed"]:
                        outcome = "death-"+death[1]
                row.pop("seconds")
                row["outcome"]=outcome
                rows[i] = row
    if len(policies) != 1 or not policies <= {"direct", "careful", "plate", "leather"}:
        raise ValueError("Mixed or unknown strategies")
    if len(hashes) != 1 or set(rows) != required:
        raise ValueError("Expected one ROM and all requested cases")
    with output.open("x", newline="") as stream:
        writer=csv.DictWriter(stream, fieldnames=(*FIELDS[:-1],"outcome"),
                              delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows[i] for i in sorted(rows))
    print(hashes.pop())
    for hard in ("0","1"):
        print(hard, Counter(r["outcome"] for r in rows.values() if r["hard"]==hard))
    return any(r["outcome"]=="review" for r in rows.values())


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("output",type=Path)
    cli.add_argument("sources",nargs="+",type=Path)
    cli.add_argument("--indices", type=int, nargs="+",
                     help="require exactly this subset instead of all 128 cases")
    args=cli.parse_args()
    raise SystemExit(int(inspect(**vars(args))))
