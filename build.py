"""Recreate Taza's tables, interface data and artwork. Python 3.9+."""
import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import io
import json
from pathlib import Path
from xml.sax.saxutils import escape

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true", help="Compare generated files without writing")


def check(test, detail):
    if not test:
        raise ValueError(detail)


def save(name, s):
    if args.check:
        check((root/name).read_bytes() == s.encode(), "Mismatch in "+name)
    else:
        (root/name).write_bytes(s.encode())


def js(name, data):
    save(name, json.dumps(data, ensure_ascii=False, allow_nan=False, separators=(",", ":"))+"\n")


def table(name, rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    save(name+".csv", buf.getvalue())
    if name == "data":
        js("records.json", rows)


ink, gray, teal, orange, grid = "#10293f", "#456077", "#006f6a", "#bd4918", "#dce6ec"
art = []


def text(x, y, s, size=19, color=ink, bold=False, align="start"):
    art.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{align}" font-size="{size}" fill="{color}" font-weight="{700 if bold else 400}">{escape(str(s))}</text>')


def rect(x, y, w, h, color):
    art.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{color}"/>')


def start(title, subtitle, height):
    art.clear()
    art.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="1060" height="{height}" viewBox="0 0 1060 {height}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(subtitle)}</desc>')
    art.append('<g font-family="Arial,Helvetica,sans-serif">')
    rect(0, 0, 1060, height, "#ffffff")
    rect(40, 28, 52, 6, orange)
    text(40, 80, title, 32, ink, True)
    text(40, 119, subtitle, 20, gray)
    rect(40, height-67, 980, 1, grid)
    text(40, height-27, "Taza · taza.ae", 19, teal, True)
    text(1020, height-27, credit, 17, gray, False, "end")


def finish(name):
    save(name+".svg", "\n".join(art)+"\n</g></svg>\n")


def bars(name, title, subtitle, values, unit="", digits=1, highlight=(), note=""):
    h = 243+len(values)*44+(45 if note else 0)
    start(title, subtitle, h)
    scale = 597 / max(x for k,x in values)
    for i,(key, x) in enumerate(values):
        y = 169+44*i
        color = orange if key in highlight else teal
        text(40, y+6, key, 19, ink, True)
        rect(279, y-12, 599, 24, "#ecf1f4")
        rect(279, y-12, x*scale, 24, color)
        text(1015, y+7, f"{x:,.{digits}f}"+unit, 20, color, True, "end")
    if note:
        text(40, h-96, note, 18, ink)
    finish(name)


from decimal import Decimal as D

args=parser.parse_args()
credit="Salik Company PJSC · Dubai Financial Market filings · nominal AED before VAT"
sources=json.loads((root/"inputs/sources.json").read_text())
with (root/"inputs/observations.csv").open(encoding="utf-8") as f:
    records=list(csv.DictReader(f))
series={}
for r in records:
    check(r["source"] in sources, "Missing source")
    series[r["period"]]=tuple(D(r[k]) for k in ["total","classified","peak","off","zero","usage"])
check(len(series)==10, "Unexpected number of periods")
for year in ("2025","2026"):
    add=lambda n: tuple(map(sum,zip(*(series[f"{year} Q{i}"] for i in range(1,n+1)))))
    check(all(abs(u-v)<=D(".2") for u,v in zip(add(3),series[year+" Jan–Sep"])),"Quarter reconciliation")
    if year=="2025":
        check(all(abs(u-v)<=D(".25") for u,v in zip(add(4),series["2025 full year"])),"Year reconciliation")
    series[year+" Apr–Sep"]=tuple(x+y for x,y in zip(series[year+" Q2"],series[year+" Q3"]))


def num(v):
    return float(round(v,5))


rows, audit=[],[]
for period,(total,count,p,o,z,fees) in series.items():
    u=D(".10" if "Apr–Sep" in period else ".05")
    n=p+o+z
    check(abs(n-count)<=4*u,"Volume reconciliation")
    value=6*p+4*o
    extra=2*p
    saving=4*z
    net=extra-saving
    check(net==value-4*n and abs(value-fees)<=11*u,"Revenue reconciliation")
    rows.append(dict(period=period,peak_pct=num(100*p/n),off_peak_pct=num(100*o/n),zero_pct=num(100*z/n),
                     zero_of_all_pct=num(100*z/total),mean_aed=num(value/n),paying_mean_aed=num(value/(p+o)),
                     premium_aed_m=num(extra),offset_aed_m=num(saving),net_aed_m=num(net),
                     offset_pct=num(100*saving/extra),difference_pct=num(100*net/(4*n)),
                     peak_value_pct=num(100*6*p/value)))
    audit.append(dict(period=period,band_sum_m=num(n),reported_group_m=num(count),estimated_aed_m=num(value),
                      reported_usage_aed_m=num(fees),residual_aed_m=num(value-fees),
                      net_low_aed_m=num(net-6*u),net_high_aed_m=num(net+6*u),
                      offset_low_pct=num(200*(z-u)/(p+u)),offset_high_pct=num(200*(z+u)/(p-u))))
table("data",rows)
table("audit",audit)
comparisons=[]
for label in ("Q1","Q2","Q3","Jan–Sep","Apr–Sep"):
    a,b=(series[f"{y} {label}"] for y in (2025,2026))
    n1,n2=sum(a[2:5]),sum(b[2:5])
    r1,r2=(6*a[2]+4*a[3])/n1,(6*b[2]+4*b[3])/n2
    def delta(i):
        return num(b[i]-a[i])
    comparisons.append(dict(window=label,peak_change_m=delta(2),off_change_m=delta(3),zero_change_m=delta(4),
                            volume_effect_aed_m=num((n2-n1)*r1),mix_effect_aed_m=num(n2*(r2-r1)),
                            estimated_change_aed_m=num(n2*r2-n1*r1),usage_change_aed_m=delta(5)))
table("change",comparisons)
check(rows[8]["net_aed_m"]==132.6 and comparisons[4]["peak_change_m"]==-11.4,"Check headline figures")
js("controls.json",[["p","AED 6 trips",{"min":0,"max":5000,"step":1},"12"],
                    ["o","AED 4 trips",{"min":0,"max":5000,"step":1},"24"],
                    ["z","AED 0 trips",{"min":0,"max":5000,"step":1},"4"],
                    ["w","Network comparison",list(series),"2026 Jan–Sep"]])
bars("chart","How much of the peak premium did free trips offset?",
     "Value of AED 0 trips at a flat AED 4, divided by the extra AED 2 on each peak trip",
     [(r["period"],r["offset_pct"]) for r in rows[:7]],"%",1,["2025 Q1","2026 Q1"],
     "January 2025 had a flat rate through the 30th. Each quarter holds its own trip counts fixed.")
start("Where the toll money came from", "January–September 2026 · shares of classified trips and estimated base toll value",510)
for i,(k,label,color) in enumerate([("peak","AED 6",orange),("off","AED 4",teal),("zero","AED 0",gray)]):
    rect(42+i*206,154,22,22,color)
    text(76+i*206,173,label,19,ink,True)
r=rows[8]
for i,(title,vals) in enumerate([("Trips",[r["peak_pct"],r["off_peak_pct"],r["zero_pct"]]),
                                 ("Toll value",[r["peak_value_pct"],100-r["peak_value_pct"],0])]):
    x,y=200,210+i*91
    text(42,y+38,title,22,ink,True)
    for v,color in zip(vals,[orange,teal,gray]):
        if v:
            rect(x,y,v*8.15,60,color)
            text(x+v*4.075,y+38,f"{v:.1f}%",20,"#ffffff",True,"middle")
            x+=v*8.15
text(42,410,"The AED 0 band accounts for 10.6% of classified trips and contributes no base toll value.",18,gray)
finish("mix")
start("The nine-month total hides a change of direction",
      "Change in trips in the AED 6 band, 2026 against 2025 · millions",530)
for y in (-10,-5,0,5,10,15):
    rect(90,302-9*y,920,1.5 if y==0 else 1,gray if y==0 else grid)
    text(76,309-9*y,str(y),18,gray,False,"end")
for i,r in enumerate(comparisons[:3]+[comparisons[3]]):
    x=200+i*229
    value=r["peak_change_m"]
    color=teal if value>=0 else orange
    rect(x-59,min(302,302-9*value),118,9*abs(value),color)
    text(x,302-9*value+(-10 if value>0 else 25),f"{value:+.1f}",21,color,True,"middle")
    text(x,433,r["window"],19,ink,True,"middle")
rect(771,143,1,289,grid)
finish("peak")
print(len(rows),"toll comparisons verified")
