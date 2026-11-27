#!/usr/bin/env python3
"""Compare a completed connected-graph census with the corresponding Table 2 row."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COLUMNS = {
    "conexas": "connected", "chi1": "chi1", "aciclicas": "acyclic_F2",
    "I": "I", "I_S": "I_S", "I_SV": "I_SV", "3-Dis": "3_Dis",
    "2-Dis": "2_Dis", "1-Dis": "1_Dis", "0-Dis": "0_Dis", "-1-Dis": "cones",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return json.loads(path.read_text())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_row(run, table, homology_dir):
    cfg = read(run / "config.json")
    agg = read(run / "aggregate.json")
    n = cfg["n"]
    with table.open(newline="") as f:
        matches = [r for r in csv.DictReader(f) if int(r["n"]) == n]
    require(len(matches) == 1, f"No unique reference row at order {n}")
    row = matches[0]
    universe = "connected_K4_free" if n == 14 else "connected"
    required_flags = {"c", "k"} if n == 14 else {"c"}
    flags = cfg["geng_args"]
    require(flags and all(x.startswith("-") and x[1:] for x in flags) and
            set("".join(x[1:] for x in flags)) == required_flags and row["universe"] == universe,
            f"Generator flags {flags} do not match the reference universe {universe}")
    require(cfg["mode"] == agg["mode"] == "tabla" and agg["ok"] is True and
            n == agg["n"] and agg["coverage"] == agg["mod"] == cfg["mod"],
            "Incomplete table enumeration")
    cfg_bytes = json.dumps(cfg, sort_keys=True, separators=(",", ":")).encode()
    require(agg["config_sha256"] == hashlib.sha256(cfg_bytes).hexdigest(),
            "The aggregate refers to a different configuration")
    attempt_id = agg["attempt_id"]
    require(attempt_id == Path(attempt_id).name, "Invalid aggregation attempt identifier")
    attempt = read(run / "aggregate_attempts" / (attempt_id + ".json"))
    require(attempt["attempt_id"] == attempt_id and attempt["status"] == "ok" and
            attempt["aggregate_sha256"] == digest(run / "aggregate.json"),
            "The aggregation attempt does not certify this aggregate")
    counts = agg["counts"]
    for raw, column in COLUMNS.items():
        require(counts[raw] == int(row[column]), f"Disagreement in {column} at order {n}")
    positive = (run / "I_NO_IS.g6").read_text().splitlines()
    remaining = (run / "ACICLICA_NO_IS_INDECISA.g6").read_text().splitlines()
    require(len(positive) == len(set(positive)) == counts["I"] - counts["I_S"] and
            len(remaining) == len(set(remaining)) == counts["I_indecisas"] and
            counts["aciclicas"] == counts["I"] + len(remaining) and
            not (set(positive) & set(remaining)), "Exceptional graph counts are inconsistent")
    if remaining:
        records = read(homology_dir / "summary.json")
        require(records["source_kind"] == "exact_campaign" and records["PASS"] is True and
                records["processed"] == records["certified_non_I"] == len(remaining) and
                records["raw_counts"] == counts, "Incomplete homology decisions")
        inputs = {Path(name).name: sha for name, sha in records["input_sha256"].items()}
        for name in ("aggregate.json", "config.json", "I_NO_IS.g6", "ACICLICA_NO_IS_INDECISA.g6"):
            require(inputs.get(name) == digest(run / name), f"Adjudication input differs: {name}")
        adjudicated = []
        for line in (homology_dir / "adjudications.jsonl").read_text().splitlines():
            record = json.loads(line)
            groups = record["integer_homology"]["reduced_homology"]
            require(record["PASS"] is True and record["integer_homology"]["g6"] == record["g6"] and
                    any(group["free_rank"] or group["torsion"] for group in groups),
                    f"No integral obstruction for {record['g6']}")
            adjudicated.append(record["g6"])
        require(sorted(adjudicated) == sorted(remaining), "Adjudications do not cover the residuals")
    require(int(row["acyclic_Z"]) == counts["I"], "Derived integral column differs")
    return {"n": n, "universe": universe, "table_counts": 12, "residuals": len(remaining)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--campaign", required=True, type=Path)
    parser.add_argument("--table", type=Path, default=ROOT / "data/cardinalities.csv")
    parser.add_argument("--homology", type=Path, help="default: campaign path with suffix -homology")
    args = parser.parse_args()
    try:
        result = check_row(args.campaign, args.table,
                           args.homology or Path(str(args.campaign) + "-homology"))
        print(json.dumps(result, indent=2))
    except (OSError, KeyError, ValueError) as exc:
        parser.exit(1, f"Verification failed: {exc}\n")
