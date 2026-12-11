#!/usr/bin/env python3
"""Minimal writer-critic loop scaffold.

Default mode is --mock (no API). With --live, requires ANTHROPIC_API_KEY
and the `anthropic` package.
"""
from __future__ import annotations

import argparse
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def write(p: Path, text: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def mock_critique(draft: str) -> str:
    return (
        "① 인과 방향의 가정이 정당화되지 않음 — 역방향(참여→신뢰) 문헌 미언급.\n"
        "② '하락'은 종단 술어인데 설계 서술이 횡단면으로 읽힘.\n"
        "③ 사례(2026 한국)의 이론적 이점이 없음.\n"
        "④ 첫 문단에 퍼즐(통념과 어긋나는 관찰)이 없음.\n"
    )


def mock_revise(draft: str, accepted: str) -> str:
    return (
        draft.rstrip()
        + "\n\n<!-- 개정 반영(모의) -->\n"
        + "모의 모드는 문장을 개정하지 않고 선택된 반론만 기록한다.\n"
        + f"\n<!-- 수용된 반론 메모 -->\n{accepted}\n"
    )


def parse_gate(text: str, critique: str | None = None) -> str:
    """Require one explicit decision per critique; never accept unmarked text."""
    lines = []
    decisions = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        match = re.fullmatch(r"(.+?)\s*\[(수용|기각:\s*[^\[\]]+)\]", line)
        if not match or re.search(r"\[(?:수용|기각)", match.group(1)):
            raise ValueError("모든 반론 끝에 [수용] 또는 [기각: 사유] 하나를 적으세요.")
        if match.group(2).startswith("기각:") and not match.group(2)[3:].strip():
            raise ValueError("기각 사유가 비어 있습니다.")
        decisions.append(match.group(1).strip())
        if match.group(2) == "수용":
            lines.append(line)
    if critique is not None and decisions != [x.strip() for x in critique.splitlines() if x.strip()]:
        raise ValueError("게이트의 반론 내용·순서·개수가 저장된 반론과 다릅니다.")
    return "\n".join(lines)


def live_call(system: str, user: str, model: str) -> str:
    try:
        import anthropic
    except ImportError as e:
        raise SystemExit("live mode needs: pip install anthropic") from e
    client = anthropic.Anthropic()
    msg = client.messages.create(
        model=model,
        max_tokens=2000,
        system=system,
        messages=[{"role": "user", "content": user}],
    )
    return "\n".join(block.text for block in msg.content if block.type == "text")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--draft", type=Path, default=ROOT / "sample" / "intro_v0.md")
    ap.add_argument("--round", type=int, default=1)
    ap.add_argument("--live", action="store_true")
    ap.add_argument("--model", default=os.environ.get("ANTHROPIC_MODEL"))
    ap.add_argument("--output-dir", type=Path, default=ROOT / "output")
    ap.add_argument(
        "--gate-file",
        type=Path,
        help="Human gate file with one [수용]/[기각: 사유] mark per critique line.",
    )
    args = ap.parse_args()
    if args.round not in (1, 2):
        ap.error("이 실습의 라운드는 1 또는 2입니다.")
    if args.live and not args.model:
        ap.error("--live에는 --model 또는 ANTHROPIC_MODEL을 지정하세요.")
    if args.gate_file and not args.gate_file.is_file():
        ap.error("지정한 게이트 파일이 없습니다.")
    out = args.output_dir
    cpath = out / f"round{args.round}_critique.md"
    rpath = out / f"round{args.round}_revision.md"
    if rpath.exists():
        ap.error("개정본이 이미 있습니다. 기존 기록을 보존하고 새 출력 폴더를 지정하세요.")
    draft = read(args.draft)
    critic_sys = read(ROOT / "prompts" / "critic.md")
    writer_sys = read(ROOT / "prompts" / "writer.md")

    if args.gate_file:
        if not cpath.is_file():
            ap.error("먼저 같은 라운드의 반론을 생성하세요.")
        critique = read(cpath)
    elif cpath.exists():
        ap.error("반론 기록이 이미 있습니다. 기존 게이트를 편집해 --gate-file로 이어가세요.")
    elif args.live:
        critique = live_call(critic_sys, draft, args.model)
    else:
        critique = mock_critique(draft)
    if not args.gate_file:
        write(cpath, critique)
        print(f"wrote {cpath}")

    if args.gate_file and args.gate_file.exists():
        try:
            accepted = parse_gate(read(args.gate_file), critique)
        except ValueError as exc:
            ap.error(str(exc))
        write(out / f"round{args.round}_decisions.md", read(args.gate_file))
        if not accepted:
            print("수용 0건: 개정하지 않습니다. 기각 사유를 decisions 파일에 보존했습니다.")
            return
    else:
        # template gate file for human
        gpath = out / f"round{args.round}_gate.md"
        gate_tmpl = critique + "\n\n# 인간 게이트\n# 각 항목 끝에 [수용] 또는 [기각: 사유]를 적고 --gate-file 로 다시 실행하라.\n"
        write(gpath, gate_tmpl)
        print(f"wrote gate template {gpath}")
        print("Edit the gate file, then rerun with --gate-file and same --round to revise.")
        return

    if args.live:
        user = f"원고:\n{draft}\n\n수용된 반론:\n{accepted}"
        revised = live_call(writer_sys, user, args.model)
    else:
        revised = mock_revise(draft, accepted)
    write(rpath, revised)
    print(f"wrote {rpath}")


if __name__ == "__main__":
    main()
