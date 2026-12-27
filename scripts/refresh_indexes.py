"""Refresh derived CSV and offline viewer data. Never changes lesson Markdown."""
from pathlib import Path
import csv,json
ROOT=Path(__file__).resolve().parents[1]
raw=(ROOT/"data/catalog.json").read_text(encoding="utf-8").strip()
data=json.loads(raw)
fields=["id","stable_key","block_id","order","title","status","path","previous","next"]
with (ROOT/"data/catalog.csv").open("w",encoding="utf-8-sig",newline="") as f:
    w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
    w.writerows({k:l.get(k) for k in fields} for b in data["blocks"] for l in b["lessons"])
(ROOT/"viewer/catalog.js").write_text("window.CURRICULUM = "+raw+";\n",encoding="utf-8")
with (ROOT/"data/glossary.csv").open("w",encoding="utf-8-sig",newline="") as f:
    w=csv.DictWriter(f,fieldnames=["term","simple","formal"]);w.writeheader();w.writerows(data["glossary"])
print("Índices derivados actualizados. No se modificó ningún archivo de clase.")
