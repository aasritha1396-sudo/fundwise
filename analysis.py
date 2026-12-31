import json
import sqlite3

QUERY = """SELECT department,
       ROUND(SUM(allocated)) AS allocated,
       ROUND(SUM(spent)) AS spent,
       ROUND(100.0 * SUM(spent) / SUM(allocated), 1) AS used_pct
FROM budget
GROUP BY department
ORDER BY used_pct"""


def analyse(payload, months):
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE budget(department TEXT, initiative TEXT, allocated REAL, spent REAL)")
    db.executemany("INSERT INTO budget VALUES(:department, :initiative, :allocated, :spent)", json.loads(payload))
    rows = [
        {"department": d, "allocated": a, "spent": s, "used": u, "projected": round(s * 12 / months)}
        for d, a, s, u in db.execute(QUERY)
    ]
    db.close()
    return json.dumps({"query": QUERY, "rows": rows})
