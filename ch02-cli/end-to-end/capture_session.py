#!/usr/bin/env python3
"""Optional: repeat the two AI turns. Requires Claude Code login; may incur usage.
Writes ONLY to a new temp directory. Never replaces the published capture.
"""
from pathlib import Path
import json
import os
import shutil
import subprocess
import tempfile
import uuid

root = Path(__file__).resolve().parent
work = Path(tempfile.mkdtemp(prefix="ch02-agent-"))
shutil.copytree(root / "starter", work, dirs_exist_ok=True)
(work / ".gitignore.example").rename(work / ".gitignore")
for name in ("R", "output"):
    (work / name).mkdir(exist_ok=True)
logs = Path(tempfile.mkdtemp(prefix="ch02-capture-"))
for command in (["git", "init", "-q"], ["git", "add", "."],
                ["git", "-c", "user.name=Book demo", "-c", "user.email=demo@example.invalid",
                 "-c", "commit.gpgsign=false", "commit", "-qm", "Prepare synthetic survey exercise"]):
    subprocess.run(command, cwd=work, check=True)
env = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE_") and k != "CLAUDECODE"}
args = ["claude", "-p", "--setting-sources", "project", "--strict-mcp-config", "--no-chrome",
        "--tools", "Read,Write,Edit,Bash", "--allowedTools", "Read,Write,Edit,Bash(Rscript *)",
        "--permission-mode", "manual", "--output-format", "stream-json", "--verbose"]
session = str(uuid.uuid4())
print("Project:", work, "\nNew capture:", logs, flush=True)
for turn in (1, 2):
    prompt = (root / f"capture/prompt{turn}.txt").read_text().rstrip("\n")
    command = args + (["--session-id", session] if turn == 1 else ["--resume", session]) + [prompt]
    with (logs / f"turn{turn}.jsonl").open("w") as stdout, (logs / f"turn{turn}.stderr.txt").open("w") as stderr:
        done = subprocess.run(command, cwd=work, env=env, stdout=stdout, stderr=stderr, timeout=240)
    events = [json.loads(line) for line in (logs / f"turn{turn}.jsonl").read_text().splitlines() if line.strip()]
    result = next((event for event in reversed(events) if event.get("type") == "result"), {})
    text = result.get("result", "")
    (logs / f"response{turn}.txt").write_text(text + "\n")
    print(text, flush=True)
    if done.returncode or result.get("is_error") or not result:
        raise SystemExit("Capture failed; inspect logs. No example output was fabricated.")
    if turn == 1:
        status = subprocess.run(["git", "status", "--short"], cwd=work, text=True, capture_output=True, check=True).stdout
        (logs / "after-plan-status.txt").write_text(status)
        if status:
            raise SystemExit("Plan changed files; inspect before continuing.")
print("Inspect generated code and verify the source checksum before committing.")
