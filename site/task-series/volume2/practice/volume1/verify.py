"""독립 합계/개수 검사. analyze.py를 import하지 않는다."""
import csv
import sys
from pathlib import Path
root = Path(__file__).resolve().parent
target = root / (sys.argv[1] if len(sys.argv) > 1 else 'output/q1.csv')
variable = 'q2' if target.name.startswith('q2') else 'q1'
records = list(csv.DictReader((root / 'data/voter2026.csv').open(encoding='utf-8')))
reported = list(csv.DictReader(target.open(encoding='utf-8')))
assert [r['group'] for r in reported] == ['전체', '남성', '여성'], '그룹 누락 또는 중복'
assert len(records) == 500 and len({r['id'] for r in records}) == 500
for row in reported:
    subset = [r for r in records if row['group'] == '전체' or r['gender'] == row['group']]
    count = 0
    total = 0
    missing = 0
    for r in subset:
        value = int(r[variable])
        if value == -9:
            missing += 1
        else:
            assert 1 <= value <= 5
            count += 1
            total += value
    assert int(row['total_n']) == len(subset)
    assert int(row['missing_n']) == missing
    assert int(row['used_n']) == count, '유효 N 불일치: ' + row['group']
    assert int(row['sum']) == total, '합계 불일치: ' + row['group']
    assert abs(float(row['mean']) - total/count) <= 0.0005, '평균 불일치'
freq = list(csv.DictReader((root/'output/frequency.csv').open(encoding='utf-8')))
assert len(freq)==2 and {r['gender'] for r in freq}=={'남성','여성'}
for row in freq:
    n = sum(r['gender']==row['gender'] for r in records)
    assert int(row['n'])==n and abs(float(row['percent'])-100*n/len(records))<0.00001
print('PASS: groups, counts, missing values, sums, means, frequency')
print('NOT TESTED: AI execution, causal claims, population inference')
