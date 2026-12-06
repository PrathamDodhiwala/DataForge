import csv, json
from pathlib import Path
rows=[{'id':i%100,'region':' North ' if i%2 else 'south','amount':-1 if i%13==0 else i*2} for i in range(120)]
with open('raw.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
clean={}; rejected=[]; duplicates=0
for r in csv.DictReader(open('raw.csv')):
 i=int(r['id']); a=int(r['amount']); region=r['region'].strip().title()
 if a<0: rejected.append(r);continue
 if i in clean: duplicates+=1;continue
 clean[i]={'id':i,'region':region,'amount':a}
with open('clean.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['id','region','amount']);w.writeheader();w.writerows(clean.values())
Path('rejected.json').write_text(json.dumps(rejected,indent=2))
assert len(clean)+len(rejected)+duplicates==len(rows)
assert all(r['amount']>=0 for r in clean.values())
print(json.dumps(dict(input=len(rows),valid=len(clean),rejected=len(rejected),duplicates=duplicates,reconciled=True)))
