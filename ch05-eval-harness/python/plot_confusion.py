"""Plot measured mock predictions, never substitute illustrative values."""
import argparse
import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np

ap=argparse.ArgumentParser()
ap.add_argument('predictions',type=Path)
ap.add_argument('output',type=Path)
args=ap.parse_args()
for name in ['Noto Sans CJK KR','AppleGothic','Malgun Gothic']:
    if any(f.name==name for f in font_manager.fontManager.ttflist):
        plt.rcParams['font.family']=name
        break
labels=['정책','정쟁','절차']
matrix=np.zeros((3,3),dtype=int)
with args.predictions.open() as f:
    for row in csv.DictReader(f):
        matrix[labels.index(row['human_label']),labels.index(row['model_label'])]+=1
fig,ax=plt.subplots(figsize=(7,4.5),layout='constrained')
from matplotlib.colors import LinearSegmentedColormap
ax.imshow(matrix,cmap=LinearSegmentedColormap.from_list('slate',['#f3f5f7','#52677e']),vmin=0)
for (i,j),v in np.ndenumerate(matrix):
    ax.text(j,i,str(v),ha='center',va='center',fontsize=20,color='white' if v>=4 else '#253546')
ax.set(xticks=range(3),yticks=range(3),xticklabels=labels,yticklabels=labels,xlabel='모의 분류',ylabel='합성 자료 기준 라벨',title=f'고정 키워드 모의 분류 · {matrix.sum()}건')
ax.set_ylabel('합성 자료\n기준 라벨', rotation=0, labelpad=42, va='center')
ax.tick_params(length=0,labelsize=12)
for spine in ax.spines.values(): spine.set_visible(False)
args.output.parent.mkdir(parents=True,exist_ok=True)
fig.savefig(args.output,dpi=200)
print(matrix.tolist())
