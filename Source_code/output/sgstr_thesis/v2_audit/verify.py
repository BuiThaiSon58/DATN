"""Submission checks independent of Word. Run after reproduce.py."""
from pathlib import Path
from collections import Counter
import json
import argparse

root = Path(__file__).resolve().parents[3]
parser = argparse.ArgumentParser()
parser.add_argument("--run", type=Path, help="Specific reproduced/<timestamp> directory")
args = parser.parse_args()
run = args.run or max((root/"reproduced").glob("*/"), default=None)
if not run:
    parser.error("Run python reproduce.py first")
def check(ok, label):
    if not ok:
        raise ValueError(label)
    print("OK", label)
def read(p):
    return json.loads(p.read_text("utf-8-sig"))
def rows(name):
    return [json.loads(line) for line in (root/"data/gold"/name).read_text("utf-8-sig").splitlines()]
one = rows("rq1/final_top100/candidate_annotations.jsonl")
two = rows("rq2/pair_labels.jsonl")
check(len({(x["query_id"],x["chunk_id"]) for x in one}) == 8700 and
      Counter(x["relevance"] for x in one) == {0:8581,1:119} and
      len({x["query_id"] for x in one if x["relevance"]}) == 75, "RQ1 Gold")
check(len({(x["query_id"],x["unit_id"],x["chunk_id"]) for x in two}) == 6482 and
      Counter(x["label"] for x in two) == {"FULL":92,"PARTIAL":165,"NONE":6225}, "RQ2 Gold")
check(sum(x["source_eligible"] for x in rows("rq2/temporal_source.jsonl")) == 17, "Temporal")
for name in ("RQ1_METRICS.json","RQ2_METRICS.json"):
    check(read(run/"rq"/name) == read(root/"results/rq1_rq2/final-official-20261224"/name), name)
check(read(run/"final/REPLAY_VALIDATION.json")["status"] == "LOCAL_SCORING_REPLAY_MATCH", "Final v1")
audit = read(root/"reviewer/audit/gold/EXCLUSION_ACCOUNTING.json")
check(len(audit["rows"]) == 48 and Counter(x["category"] for x in audit["rows"]) == audit["counts"], "48 exclusions")
gold = root/"chunk/benchmark/data/final_test/gold/value_period_gold.jsonl"
if gold.is_file():
    check(gold.read_bytes() == (root/"reviewer/inputs/gold"/gold.name).read_bytes(), "Final v1 Gold")
else:
    print("Final v1 benchmark copy absent. Use --full for byte comparison.")
