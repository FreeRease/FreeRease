"""Recalculate the two case studies from aggregate counts. Python 3.9+, standard library."""

import csv
from collections import Counter
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent


def read_table(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def check(condition, message):
    if not condition:
        raise ValueError(message)


def verify_ynat():
    rows = read_table("ynat/prediction-counts.csv")
    labels = {row["actual"] for row in rows}
    models = ("lstm", "linear_svc")
    counts = {model: Counter() for model in models}
    changes = Counter()
    seen = set()
    for row in rows:
        y, old, new = row["actual"], row["lstm"], row["linear_svc"]
        n = int(row["count"])
        key = (y, old, new)
        check(n > 0 and key not in seen and {old, new} <= labels, f"Invalid row: {row}")
        seen.add(key)
        for model in models:
            counts[model][y, row[model]] += n
        if (old == y) != (new == y):
            winner = "lstm" if old == y else "linear_svc"
            changes["all", winner] += n
            changes[y, winner] += n

    print("KLUE YNAT | Dev")
    for model, matrix in counts.items():
        actual = {y: sum(matrix[y, p] for p in labels) for y in labels}
        predicted = {p: sum(matrix[y, p] for y in labels) for p in labels}
        total = sum(actual.values())
        check(len(labels) == 7 and total == 9107 and actual["사회"] == 3701, "Unexpected cohort")
        accuracy = sum(matrix[y, y] for y in labels) / total
        macro_f1 = mean(2 * matrix[y, y] / (actual[y] + predicted[y]) for y in labels)
        hits = matrix["사회", "사회"]
        print(f"  {model}: accuracy={accuracy:.2%}, macro-F1={macro_f1:.4f}, "
              f"social recall={hits}/{actual['사회']} ({hits / actual['사회']:.2%}), "
              f"social as lifestyle={matrix['사회', '생활문화']}")
    for subset in ("all", "사회"):
        print(f"  {subset}: SVC only={changes[subset, 'linear_svc']}, "
              f"LSTM only={changes[subset, 'lstm']}")


def verify_vault():
    print("Vault | hand support overlap")
    rows = read_table("vault/support-counts.csv")
    check(sorted(r["seed"] for r in rows) == ["2026", "2027", "2028"], "Unexpected seeds")
    for row in rows:
        both, old, new, neither = (int(row[k]) for k in
                                   ("both", "male_only", "augmented_only", "neither"))
        total = both + old + new + neither
        check(total == 64 and min(both, old, new, neither) >= 0, "Invalid support counts")
        print(f"  {row['seed']}: {both + old}/{total} -> {both + new}/{total}, "
              f"gained={new}, lost={old}")

    print("Vault | MAE (training mean, landing, landing + timing)")
    groups = read_table("vault/score-errors.csv")
    check(sorted(r["timing"] for r in groups) == ["complete", "imputed"], "Invalid groups")
    complete = [r for r in groups if r["timing"] == "complete"]
    columns = ("mean_abs_sum", "landing_abs_sum", "multi_phase_abs_sum")
    for rows, expected in ((groups, 19), (complete, 14)):
        n = sum(int(r["attempts"]) for r in rows)
        check(n == expected, "Unexpected number of attempts")
        errors = [sum(float(r[col]) for r in rows) / n for col in columns]
        print(f"  n={n}: " + ", ".join(f"{value:.3f}" for value in errors))


if __name__ == "__main__":
    verify_ynat()
    verify_vault()
