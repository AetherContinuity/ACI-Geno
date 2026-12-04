"""SQLite experience ledger. Local durable file; no automatic policy changes."""
import sqlite3
import json
import hashlib
from datetime import datetime
from situation import utc_aware

def ingest(path, run_id, records):
    if not isinstance(run_id,str) or not run_id.strip():
        raise ValueError("missing run identity")
    with sqlite3.connect(path) as db:
        db.execute("""CREATE TABLE IF NOT EXISTS experience (
          run_id TEXT, ordinal INTEGER, source TEXT, status TEXT,
          finished_at TEXT, payload TEXT, PRIMARY KEY(run_id,ordinal))""")
        for i,r in enumerate(records):
            if r["status"] not in ("validated","failed") or not r["source"]:
                raise ValueError("invalid outcome")
            t=datetime.fromisoformat(r["finished_at"])
            utc_aware(t)
            payload=json.dumps(r,sort_keys=True,allow_nan=False)
            old=db.execute("SELECT payload FROM experience WHERE run_id=? AND ordinal=?",(run_id,i)).fetchone()
            if old and old[0]!=payload:
                raise ValueError("conflicting replay")
            db.execute("INSERT OR IGNORE INTO experience VALUES (?,?,?,?,?,?)",
                       (run_id,i,r["source"],r["status"],t.isoformat(),payload))

def experience(path, as_of):
    utc_aware(as_of)
    out={}
    with sqlite3.connect(path) as db:
        for source,status,t in db.execute("SELECT source,status,finished_at FROM experience"):
            if datetime.fromisoformat(t)>as_of: continue
            row=out.setdefault(source,dict(attempts=0,validated=0,failed=0))
            row["attempts"]+=1
            row[status]+=1
    return out
