"""Validate the canonical curriculum, derived indexes, links and lesson files."""
from pathlib import Path
import csv, json, re, sys
ROOT = Path(__file__).resolve().parents[1]
def run():
    c=json.loads((ROOT/"data/catalog.json").read_text(encoding="utf-8"))
    blocks=c["blocks"]; lessons=[l for b in blocks for l in b["lessons"]]
    ids=[l["id"] for l in lessons]; b_ids=[b["id"] for b in blocks]
    assert len(ids)==len(set(ids)), "IDs de clase duplicados"
    assert len(b_ids)==len(set(b_ids)), "IDs de bloque duplicados"
    assert len({l["stable_key"] for l in lessons})==len(lessons), "Claves persistentes duplicadas"
    assert len({l["path"] for l in lessons})==len(lessons), "Rutas duplicadas"
    assert len({l["title"].casefold() for l in lessons})==len(lessons), "Títulos duplicados"
    assert c["totals"]=={"blocks":len(blocks),"lessons":len(lessons)}
    for b in blocks:
        assert len(b["lessons"])==b["lesson_count"]
        assert (ROOT/b["path"]).is_file()
        orders=[l["order"] for l in b["lessons"]]
        assert orders==list(range(1,len(orders)+1)), b["id"]
        for l in b["lessons"]:
            assert l["id"]==f'{b["id"]}-C{l["order"]:02d}'
            assert l["block_id"]==b["id"]
            assert l["status"] in {"preliminary","draft","review","validated","published"}
            p=ROOT/l["path"]; assert p.is_file(),p
            t=p.read_text(encoding="utf-8")
            assert f'id: "{l["id"]}"' in t and f'# {l["title"]}' in t,p
            for link in re.findall(r'\]\(([^)]+)\)',t):
                if link.startswith(("https://","http://","#","mailto:")): continue
                if link.endswith(".md"): assert (p.parent/link).is_file(),(p,link)
    for i,l in enumerate(lessons):
        assert l["previous"]==(ids[i-1] if i else None)
        assert l["next"]==(ids[i+1] if i+1<len(ids) else None)
    assert sum(len(b["lessons"]) for b in blocks)==len(lessons)
    for r in c["roles"]:
        assert r["block_ids"] and set(r["block_ids"])<=set(b_ids)
    for s in c["sources"]:
        assert set(s["block_ids"])<=set(b_ids)
    with (ROOT/"data/catalog.csv").open(encoding="utf-8-sig",newline="") as f:
        rows=list(csv.DictReader(f))
        assert [r["id"] for r in rows]==ids
    expected="window.CURRICULUM = "+(ROOT/"data/catalog.json").read_text(encoding="utf-8").strip()+";\n"
    assert (ROOT/"viewer/catalog.js").read_text(encoding="utf-8")==expected
    for x in ["README.md","AGENTS.md","PROMPT-MAESTRO.md","docs/ESTANDAR-PEDAGOGICO.md","docs/HOJA-DE-RUTA.md","viewer/index.html","viewer/app.js","viewer/style.css"]:
        assert (ROOT/x).is_file(), x
    print(f'OK: {len(blocks)} bloques, {len(lessons)} clases, {len(c["roles"])} rutas, {len(c["glossary"])} voces y {len(c["sources"])} fuentes candidatas.')
if __name__=="__main__":
    try: run()
    except (AssertionError,KeyError,ValueError,FileNotFoundError) as e:
        print("ERROR:",e,file=sys.stderr); raise SystemExit(1)
