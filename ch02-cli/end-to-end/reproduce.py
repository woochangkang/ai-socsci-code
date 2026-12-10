#!/usr/bin/env python3
"""Re-run the saved R script without an AI account, in a fresh temporary project."""
from pathlib import Path
import hashlib
import shutil
import subprocess
import tempfile

root = Path(__file__).resolve().parent
with tempfile.TemporaryDirectory(prefix="ch02-reproduce-") as tmp:
    project = Path(tmp)
    shutil.copytree(root / "starter", project, dirs_exist_ok=True)
    (project / ".gitignore.example").rename(project / ".gitignore")
    (project / "R").mkdir(exist_ok=True)
    (project / "output").mkdir(exist_ok=True)
    shutil.copy2(root / "result/R/01_gender.R", project / "R/01_gender.R")
    source = project / "data-raw/practice_survey.csv"
    before = hashlib.sha256(source.read_bytes()).hexdigest()
    subprocess.run(["Rscript", "R/01_gender.R"], cwd=project, check=True)
    assert (project / "output/gender_counts.csv").read_bytes() == (
        root / "result/output/gender_counts.csv").read_bytes(), "CSV differs from captured output"
    assert hashlib.sha256(source.read_bytes()).hexdigest() == before, "Source changed"
    print("저장된 CSV와 재실행 결과 바이트 일치: PASS")
    print("원자료 SHA256 불변: PASS")
subprocess.run(["python3", str(root / "verify.py")], check=True)
