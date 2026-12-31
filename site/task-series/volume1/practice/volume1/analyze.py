"""고정 계산. AI 호출 없음. 프로젝트 루트에서 python3 analyze.py 실행."""
import argparse
import csv
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument('--variable', choices=['q1', 'q2'], default='q1')
parser.add_argument('--include-missing', action='store_true', help='오류 감사용: -9를 평균에 포함')
args = parser.parse_args()
root = Path(__file__).resolve().parent
with (root / 'data/voter2026.csv').open(encoding='utf-8', newline='') as stream:
    rows = list(csv.DictReader(stream))
assert len(rows) == 500, '행 수가 500이 아닙니다'
assert len({r['id'] for r in rows}) == 500, '중복 ID가 있습니다'
assert all(r['gender'] in ['남성', '여성'] for r in rows), '미등록 성별입니다'
assert all(int(r[args.variable]) in [-9, 1, 2, 3, 4, 5] for r in rows), '허용 범위 밖 값입니다'
out = root / 'output'
out.mkdir(exist_ok=True)
with (out / 'frequency.csv').open('w', encoding='utf-8', newline='') as stream:
    w = csv.writer(stream, lineterminator='\n')
    w.writerow(['gender', 'n', 'percent'])
    for gender in ['남성', '여성']:
        n = sum(r['gender'] == gender for r in rows)
        w.writerow([gender, n, f'{100*n/len(rows):.1f}'])
suffix = '-wrong' if args.include_missing else ''
filename = f'{args.variable}{suffix}.csv'
with (out / filename).open('w', encoding='utf-8', newline='') as stream:
    w = csv.writer(stream, lineterminator='\n')
    w.writerow(['group', 'total_n', 'missing_n', 'used_n', 'sum', 'mean'])
    for group in ['전체', '남성', '여성']:
        selected = [r for r in rows if group == '전체' or r['gender'] == group]
        values = [int(r[args.variable]) for r in selected]
        missing = values.count(-9)
        used = values if args.include_missing else [x for x in values if x != -9]
        w.writerow([group, len(values), missing, len(used), sum(used), f'{sum(used)/len(used):.3f}'])
print(f'rows={len(rows)} unique_ids={len({r["id"] for r in rows})}')
print('synthetic=true weighted=false')
print((out / filename).read_text(encoding='utf-8'), end='')
print('saved=output/frequency.csv,output/' + filename)
