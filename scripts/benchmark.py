import os, tempfile, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_t = tempfile.mkdtemp(prefix="bench-")
os.environ["DATABASE_URL"] = f"sqlite:///{os.path.join(_t,'b.db')}"
from sqlalchemy import text
from app.db import engine, metadata, todos
metadata.create_all(engine)
with engine.begin() as c:
    for s in range(1, 50001, 1000):
        c.execute(todos.insert(), [{"title": "x", "description": "x"} for i in range(s, s+1000)])
def tq(sql, n=50):
    import time, statistics
    s=[]
    with engine.connect() as c:
        for _ in range(n):
            t=time.perf_counter(); c.execute(text(sql)).fetchall(); s.append((time.perf_counter()-t)*1000)
    return statistics.median(s)
old = tq("SELECT * FROM todos")
new = tq("SELECT * FROM todos ORDER BY id DESC LIMIT 20")

print("rows in table: 50000")
print("rounds per query: 50 (median reported)")
print("upstream unbounded SELECT * : %.3f ms" % old)
print("fork paginated LIMIT 20 : %.3f ms" % new)
print("speedup : %.2fx" % (old/new))
print("note: local SQLite disk file; numbers are from this run only.")
