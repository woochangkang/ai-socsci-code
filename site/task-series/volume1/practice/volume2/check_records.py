"""CSV 연결 구조만 검사한다. 원문 의미 판정이나 모델 호출 없음."""
import csv,sys
from pathlib import Path
root=Path(__file__).resolve().parent
folder=root/(sys.argv[1] if len(sys.argv)>1 else 'examples')
def read(p):
    with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
s=read(folder/'screening.csv');e=read(folder/'evidence.csv');logs=read(folder/'search-log.csv')
assert len(s)==6 and len({x['id'] for x in s})==6, '후보 ID 수·중복 확인'
assert all(x['decision'] in ['include','exclude','duplicate','pending'] and x['reason'].strip() for x in s)
included={x['id'] for x in s if x['decision']=='include'}
assert included=={'B18','A20','N23'}, '고정 예제의 포함 목록과 다름; 기준 변경 시 수기 감사'
assert {x['source_id'] for x in e}==included
assert len({x['evidence_id'] for x in e})==len(e)
src={x['id']:x for x in read(root/'sources.csv')}
for x in e:
    assert x['doi']==src[x['source_id']]['doi']
    assert all(x[k].strip() for k in ['version','locator','population','intervention','comparison','measure','finding','limitation','judgment','checked'])
    assert x['judgment'] in ['지지','부분 지지','지지하지 않음','확인 불가']
assert logs and all(x['query'] and x['date'] and x['engine'] for x in logs)
review=(folder/'review.md').read_text(encoding='utf-8')
assert all('['+x['evidence_id']+']' in review for x in e)
print(f'PASS: {len(s)} candidates; {len(included)} included; {len(e)} evidence rows; review IDs linked')
print('NOT TESTED: source meaning, search completeness, live AI output')
