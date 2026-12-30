"""Writes page/lab.json, the tables and queries behind the live lab at https://abhinav-tarkar.github.io/sql/
Run: python build_page.py   (Python 3 standard library only). CI fails if the file is out of date."""
import json, re
from run import con, here, queries

columns = {}
for table, body in re.findall(r"CREATE TABLE (\w+) \((.*?)\n\);", (here / "schema.sql").read_text(), re.S):
    columns[table] = [{"name": m[0], "type": m[1], "note": m[2]} for m in re.findall(r"^\s*(\w+)\s+(TEXT|REAL)[^\n]*?(?:--\s*([^\n]*))?$", body, re.M)]
tables = [{"name": t, "columns": c, "rows": [list(r) for r in con.execute(f"SELECT * FROM {t}")]} for t, c in columns.items()]
item = lambda title, sql, prefix: {"id": re.match(r"Q(\d+)", title)[1], "title": re.sub(r"^Q\d+\.\s*(E\d+ · )?", "", title), "sql": sql}
lab = {"schema": (here / "schema.sql").read_text(), "tables": tables,
       "queries": [item(t, s, "q") for t, s in queries()], "exercises": [item(t, s, "e") for t, s in queries("solutions.sql")]}
text = json.dumps(lab, indent=1, ensure_ascii=False) + "\n"
text = re.sub(r"\[\s*((?:\"[^\"]*\"|-?[\d.]+|null)(?:,\s*(?:\"[^\"]*\"|-?[\d.]+|null))*)\s*\]", lambda m: "[" + re.sub(r"\s*\n\s*", " ", m[1]) + "]", text)
(here / "page" / "lab.json").write_text(text, encoding="utf-8")
print(f"page/lab.json: {len(tables)} tables, {len(lab['queries'])} queries, {len(lab['exercises'])} exercises")
