"""Offline calibration exercise. Python 3.9+, no external dependencies."""
import csv
import json
import random
import sys
from collections import Counter
from pathlib import Path
from review import grade as original

LABELS = ("ACCEPT", "UNSUPPORTED", "CALCULATION", "VERDICT", "INVALID")
# Hand-specified inputs and reference answers, independent of the grader.
# buy, sell, round-trip fee, gross, net, direction (10 units)
TRUTHS = [
    (100, 103, 40, 30, -10, "loss"),
    (100, 103, 0, 30, 30, "profit"),
    (100, 103, None, 30, None, None),
    (80, 82, 20, 20, 0, "flat"),
    (100, 98, 5, -20, -25, "loss"),
    (100, 101, 9, 10, 1, "profit"),
    (100, 100, 0, 0, 0, "flat"),
    (100, 100, None, 0, None, None),
    (99, 90, None, -90, None, None),
    (32, 32, 1, 0, -1, "loss"),
    (90, 92, 21, 20, -1, "loss"),
    (70, 71, None, 10, None, None),
]


def strict(buy, sell, fee, answer):
    """Validate JSON types first, then reuse the original arithmetic rules."""
    if any(type(n) is not int or n < 0 for n in (buy, sell)):
        raise ValueError("Invalid source price")
    if fee is not None and (type(fee) is not int or fee < 0):
        raise ValueError("Invalid source fee")
    if type(answer) not in (list, tuple) or len(answer) != 3:
        return "INVALID"
    gross, net, direction = answer
    if type(gross) is not int or (net is not None and type(net) is not int):
        return "INVALID"
    if direction not in (None, "profit", "loss", "flat"):
        return "INVALID"
    return original(buy, sell, fee, answer)


def dataset():
    rows = []
    for buy, sell, fee, g, n, d in TRUTHS:
        def add(candidate, label):
            rows.append(dict(buy=buy, sell=sell, fee=fee, answer=candidate, key=label))
        add([g, n, d], "ACCEPT")
        add([g + 1, n, d], "CALCULATION")
        add([g, n, "loss" if d == "profit" else "profit"],
            "UNSUPPORTED" if fee is None else "VERDICT")
        if fee is None:
            add([g, g, None], "UNSUPPORTED")
        else:
            add([g, n - 1, d], "CALCULATION")
        add([bool(g), n, d], "INVALID")
        add([g, bool(n), d], "INVALID")
        add([str(g), n, d], "INVALID")
        add([g, n, "win"], "INVALID")
    random.Random(341).shuffle(rows)
    for i, row in enumerate(rows, 1):
        row["id"] = f"R{i:03}"
    return rows


def report(fn, rows):
    counts = Counter()
    for r in rows:
        result = fn(r["buy"], r["sell"], r["fee"], r["answer"])
        counts[r["key"], result] += 1
    correct = sum(counts[k, k] for k in LABELS)
    false_accept = sum(counts[k, "ACCEPT"] for k in LABELS[1:])
    print(fn.__name__, "correct:", correct, "false accepts:", false_accept)
    print("key / output", *LABELS)
    for label in LABELS:
        print(label, *[counts[label, k] for k in LABELS])
    return correct, false_accept


def read_labels(path, ids):
    values = {}
    with open(path, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            key = row["id"]
            if key in values or key not in ids or row["label"] not in LABELS:
                raise ValueError("Duplicate, unknown ID or invalid label")
            values[key] = row["label"]
    if set(values) != ids:
        raise ValueError("Missing labels")
    return values


def compare(left, right, ids):
    a, b = Counter(left.values()), Counter(right.values())
    disagreements = sorted(i for i in ids if left[i] != right[i])
    observed = 1 - len(disagreements) / len(ids)
    chance = sum(a[k] * b[k] for k in LABELS) / len(ids)**2
    kappa = None if chance == 1 else (observed - chance) / (1 - chance)
    return observed, kappa, disagreements


if __name__ == "__main__":
    data = dataset()
    if len(sys.argv) == 1:
        print("Synthetic examples:", len(data), dict(Counter(r['key'] for r in data)))
        report(original, data)
        report(strict, data)
    elif sys.argv[1:] == ["--export"]:
        blind = [{k:v for k,v in r.items() if k != "key"} for r in data]
        Path("cases.json").write_text(json.dumps(blind, indent=2)+"\n", encoding="utf-8")
    elif len(sys.argv) == 3:
        key = {r["id"]:r["key"] for r in data}
        ids = set(key)
        a, b = (read_labels(p, ids) for p in sys.argv[1:])
        for name, labels in [("A", a), ("B", b)]:
            wrong = [i for i in ids if labels[i] != key[i]]
            print(name, "correct", len(ids)-len(wrong), "false accepts",
                  sum(labels[i]=="ACCEPT" for i in wrong))
        print("Agreement, Cohen's kappa, disagreement IDs:", compare(a, b, ids))
    else:
        sys.exit("Usage: python3 pilot.py [--export | a.csv b.csv]")
