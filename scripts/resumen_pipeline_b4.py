"""Reproduce los proxies CI históricos desde el CSV versionado; no consulta producción."""
import csv
from datetime import datetime
from pathlib import Path
from statistics import mean

rows = list(csv.DictReader((Path(__file__).resolve().parents[1] / "docs/pipeline-historico.csv").open(encoding="utf-8")))
def dt(x):
    return datetime.fromisoformat(x.replace("Z", "+00:00"))
ok = [r for r in rows if r["conclusion"] == "success"]
bad = [r for r in rows if r["conclusion"] == "failure"]
lead = [(dt(r["updated_utc"]) - dt(r["commit_utc"])).total_seconds() for r in ok]
rest = []
for f in bad:
    following = sorted((r for r in ok if r["workflow"] == f["workflow"] and dt(r["created_utc"]) > dt(f["created_utc"])), key=lambda r: dt(r["created_utc"]))
    if following:
        rest.append((dt(following[0]["updated_utc"]) - dt(f["updated_utc"])).total_seconds())
print("Corridas:", len(rows), "verdes:", len(ok), "rojas:", len(bad), "otras:", len(rows)-len(ok)-len(bad))
print("Verdes/día:", len(ok)/16, "SHA push distintos:", len({r["sha"] for r in ok if r["event"] == "push"}))
print("Lead CI s:", mean(lead), min(lead), max(lead))
print("Fallo CI %:", 100*len(bad)/len(rows))
print("Restauración CI s:", rest, mean(rest))
