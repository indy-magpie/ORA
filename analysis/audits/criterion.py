"""Regenerate ORA-15 descriptive tables from the audited, as-printed cells."""
import argparse
import csv
from collections import Counter, defaultdict
from decimal import Decimal
from itertools import combinations
from pathlib import Path

D = Decimal
AUDIT = Path("data/audit")


def cells(name, key, value):
    result = defaultdict(dict)
    with (AUDIT / name).open(newline="") as f:
        for row in csv.DictReader(f):
            fields = result[row[key]]
            if row["field"] in fields:
                raise ValueError(f"Repeated cell: {row[key]} {row['field']}")
            fields[row["field"]] = (row[value], row["source_locator"])
    return result


def write(out, name, fields, rows):
    with (out/name).open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(fields.split())
        w.writerows(rows)


def profile(row):
    values = [row[letter][0] for letter in "ABCDEFGHI"]
    if any(v in {"","-"} for v in values):
        return None
    percentages = list(map(D,values))
    return [v/sum(percentages) for v in percentages]


def tvd(a,b):
    return sum(abs(x-y) for x,y in zip(a,b))/2


def run(out):
    out.mkdir(parents=True,exist_ok=True)
    lab = cells("ORA-04-treatment-cells.csv","treatment_id","source_representation")
    field = cells("ORA-06-field-cells.csv","sample_id","source_value")
    foods = []
    rapeseed = {}
    pure = defaultdict(list)
    for ident,r in lab.items():
        food = r["precursor_feedstock"][0].strip()
        value,loc = r["APAA_C20_over_C18"]
        group = r["commodity_group"][0]
        if "S1B" in loc:
            foods.append((ident,group,food,value,loc))
        elif p := profile(r):
            if food=="Rape seed oil":
                temperature = r["temperature_C"][0]
                duration = r["duration_h"][0]
                tube = "open" if "open" in r["atmosphere"][0].lower() or r["atmosphere"][0]=="no" else "sealed"
                if r["atmosphere"][0] not in {"no","yes | sealed under nitrogen | evacuated"}:
                    raise ValueError(r["atmosphere"])
                rapeseed[ident] = ((temperature,duration,tube),p,D(r["E"][0])/D(r["H"][0]))
            elif food in {"C18:1","C18:2","α-C18:3"}:
                pure[food].append(p)
    write(out,"laboratory.csv","treatment group food reported_ratio locator",foods)
    groups=defaultdict(list)
    for ident,group,food,value,loc in foods:
        groups[group].append(value)
    summary=[]
    for group,values in sorted(groups.items()):
        numbers=[D(v) for v in values if v not in {"","-"}]
        summary.append((group,len(values),len(numbers),numbers.count(0),sum(v>0 for v in numbers),min(numbers),max(numbers)))
    write(out,"groups.csv","group rows numeric printed_zero positive minimum maximum",summary)
    aquatic=[(D(v),i,f) for i,g,f,v,_ in foods if g.startswith("Aquatic")]
    outside=[(D(v),i,f) for i,g,f,v,_ in foods if not g.startswith("Aquatic")]
    low=min(v for v,_,_ in aquatic)
    high=max(v for v,_,_ in outside)
    write(out,"margin.csv","lowest_aquatic aquatic_ids highest_outside outside_ids difference",[(low,"|".join(i for v,i,_ in aquatic if v==low),high,"|".join(i for v,i,_ in outside if v==high),low-high)])
    field_rows=[]
    for ident,r in field.items():
        value,loc=r["APAA_C20_over_C18"]
        field_rows.append((ident,r["foodstuff"][0],r["burial_state"][0],value,loc))
    write(out,"field.csv","sample food burial reported_ratio locator",field_rows)
    pairs=[]
    for (a,(ca,pa,_)),(b,(cb,pb,_)) in combinations(rapeseed.items(),2):
        changed="|".join(k for k,x,y in zip(("temperature","duration","tube"),ca,cb) if x!=y)
        pairs.append((a,*ca,b,*cb,changed,float(tvd(pa,pb))))
    write(out,"rapeseed-pairs.csv","first first_C first_h first_tube second second_C second_h second_tube differing TVD",pairs)
    write(out,"rapeseed-EH.csv","treatment temperature_C duration_h tube E_over_H",[(i,*c,float(eh)) for i,(c,_,eh) in rapeseed.items()])
    if len(rapeseed)!=8 or sorted(map(len,pure.values()))!=[2,2,2]:
        raise ValueError("Unexpected reference or rapeseed coverage")
    means={acid:[sum(v)/len(ps) for v in zip(*ps)] for acid,ps in pure.items()}
    distances=[(a,b,float(tvd(x,y))) for (a,x),(b,y) in combinations(means.items(),2)]
    write(out,"references.csv","first second TVD",distances)
    maximum=max(pairs,key=lambda row:row[-1])
    print("Laboratory groups:",summary,"; aquatic and outside extrema:",low,high,"margin",low-high)
    print("Field printed ratios:",Counter(row[3] for row in field_rows))
    print(len(pairs),"complete-profile pairs; maximum:",maximum,"reference distances:",distances)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out",type=Path)
    run(parser.parse_args().out)
