import csv
from decimal import Decimal as D
from pathlib import Path

with Path("inputs/observations.csv").open(encoding="utf-8") as f:
    groups = {r["period"]: r for r in csv.DictReader(f)}

for label in ("2025 Jan–Sep", "2026 Jan–Sep"):
    row = groups[label]
    p, o, z = (D(row[field]) for field in ("peak", "off", "zero"))
    net = p*6 + o*4 - 4*(p + o + z)
    assert net == 2*p - 4*z
    print(label, "AED million above flat rate", net, "offset", round(200*z/p, 1), "%")
    assert round(200*z/p, 1) == D("57.3")

assert net == D("132.6")
for start in ("2025","2026"):
    print(start, "April–September peak trips (millions)",
          sum(D(groups[start+" "+q]["peak"]) for q in ("Q2","Q3")))
