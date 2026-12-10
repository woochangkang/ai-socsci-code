#!/usr/bin/env python3
"""Independently verify the captured base-R result with Python stdlib."""
import csv
import hashlib
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parent
source = root / "starter/data-raw/practice_survey.csv"
canonical = root.parents[1] / "ch01-git/practice_survey.csv"
assert source.read_bytes() == canonical.read_bytes(), "Source differs from chapter 1"
with source.open(encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))
counts = Counter(row["gender"] for row in rows)
assert set(counts) == {"남성", "여성"}, counts
with (root / "result/output/gender_counts.csv").open(encoding="utf-8-sig", newline="") as f:
    result = list(csv.DictReader(f))
assert result == [{"gender": label, "n": str(counts[label])} for label in ["남성", "여성"]], result
assert sum(int(row["n"]) for row in result) == len(rows) == 300
print("남성:", counts["남성"])
print("여성:", counts["여성"])
print("합계:", len(rows))
print("원자료 SHA256:", hashlib.sha256(source.read_bytes()).hexdigest())
print("R 결과와 Python 독립 집계 일치: PASS")
