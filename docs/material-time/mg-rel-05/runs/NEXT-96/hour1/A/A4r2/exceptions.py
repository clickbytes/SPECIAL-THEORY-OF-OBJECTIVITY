"""Exploratory directional exceptions in all registered histories, no reselection."""
from pathlib import Path
import json
import math
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'A1'))
from evidence import dump


def main():
    rows=[]
    for path in sorted((HERE/'history').glob('h*.json')):
        record=json.loads(path.read_text())['record']
        index={(r['g'],r['root'],r['band']):r['gap'] for r in record['measurements']}
        for g in (5,6):
            row=dict(h=record['h'],g=g)
            for name,a,b in [('MS','middle','short'),('FM','far','middle'),('FS','far','short')]:
                x,y=[index[g,r,a]/index[g,r,b] for r in (0,1)]
                row.update({name+'_T':x,name+'_D':y,name:math.sqrt(x*y)})
            rows.append(row)
    dump(HERE/'directions.csv',rows)
    for g in (5,6):
        group=[r for r in rows if r['g']==g]
        print(g,'both rising',sum(x['MS']>1 and x['FM']>1 for x in group))
        for name in ('MS','FM','FS','FS_T','FS_D'):
            print(g,name,sum(x[name]<1 for x in group),min((x[name],x['h']) for x in group))


if __name__=='__main__':
    main()
