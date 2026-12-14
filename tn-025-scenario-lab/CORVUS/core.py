"""CORVUS native memory and deterministic cognition; no network or actuation."""
import argparse
import hashlib
import json
import sqlite3
import uuid
from datetime import datetime, timezone

def instant(s):
    d = datetime.fromisoformat(s.replace("Z", "+00:00"))
    if d.tzinfo is None:
        raise ValueError("timezone required")
    return d.astimezone(timezone.utc).isoformat(timespec="microseconds")

def canonical(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False, allow_nan=False, separators=(",", ":"))

class Core:
    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.row_factory = sqlite3.Row
        with self.db:
            self.db.execute("CREATE TABLE IF NOT EXISTS identity (id TEXT PRIMARY KEY)")
            self.db.execute("INSERT INTO identity SELECT ? WHERE NOT EXISTS (SELECT 1 FROM identity)", (str(uuid.uuid4()),))
            self.db.execute("""CREATE TABLE IF NOT EXISTS observations (
                id TEXT PRIMARY KEY, entity TEXT NOT NULL, metric TEXT NOT NULL,
                source TEXT NOT NULL, kind TEXT NOT NULL, valid_at TEXT NOT NULL,
                known_at TEXT NOT NULL, retrieved_at TEXT NOT NULL, expires_at TEXT,
                payload TEXT NOT NULL)""")
            self.db.execute("CREATE INDEX IF NOT EXISTS obs_lookup ON observations(entity,metric,source,kind,valid_at)")
    def close(self):
        self.db.close()
    @property
    def identity(self):
        return self.db.execute("SELECT id FROM identity").fetchone()[0]
    def ingest(self, observation):
        o = dict(observation)
        for k in ("entity","metric","source","unit","kind"):
            if not isinstance(o.get(k), str) or not o[k].strip():
                raise ValueError("missing "+k)
        if o["kind"] not in ("observed","forecast","simulated","assumed"):
            raise ValueError("invalid kind")
        if "value" not in o or o["value"] is None:
            raise ValueError("missing value")
        for k in ("valid_at","known_at","retrieved_at"):
            o[k] = instant(o[k])
        if o["kind"] == "observed" and o["valid_at"] > o["known_at"]:
            raise ValueError("future observation")
        if o["known_at"] > o["retrieved_at"]:
            raise ValueError("known after retrieval")
        o["expires_at"] = instant(o["expires_at"]) if o.get("expires_at") else None
        if o["expires_at"] and o["expires_at"] < o["known_at"]:
            raise ValueError("expiry before knowledge")
        payload = canonical(o)
        key = hashlib.sha256(payload.encode()).hexdigest()
        with self.db:
            self.db.execute("INSERT OR IGNORE INTO observations VALUES (?,?,?,?,?,?,?,?,?,?)",
                (key,o["entity"],o["metric"],o["source"],o["kind"],o["valid_at"],o["known_at"],o["retrieved_at"],o["expires_at"],payload))
        return key
    def assess(self, as_of, targets=()):
        t = instant(as_of)
        rows = self.db.execute("""SELECT * FROM observations WHERE known_at<=? AND retrieved_at<=?
            AND (valid_at<=? OR kind='forecast') ORDER BY valid_at,known_at,retrieved_at,id""",(t,t,t))
        groups = {}
        for r in rows:
            o = json.loads(r["payload"])
            groups.setdefault((o["entity"],o["metric"],o["source"],o["kind"],o["unit"]),[]).append(o)
        latest, changes, tasks, comparable = [], [], [], {}
        for key, history in sorted(groups.items()):
            o = history[-1]
            stale = bool(o["expires_at"] and o["expires_at"] <= t)
            latest.append({"observation":o,"stale":stale})
            if stale:
                tasks.append({"reason":"stale","entity":key[0],"metric":key[1],"source":key[2]})
            elif o["kind"] == "observed":
                comparable.setdefault((key[0],key[1],key[4],o["valid_at"]),[]).append(o)
            if len(history)>1 and canonical(history[-2]["value"]) != canonical(o["value"]):
                changes.append({"previous":history[-2],"current":o})
        conflicts = [v for v in comparable.values() if len({canonical(o["value"]) for o in v})>1]
        for v in conflicts:
            tasks.append({"reason":"conflict","entity":v[0]["entity"],"metric":v[0]["metric"]})
        for entity, metric in targets:
            if not any(x["observation"]["entity"]==entity and x["observation"]["metric"]==metric
                       and x["observation"]["kind"]=="observed" and not x["stale"] for x in latest):
                tasks.append({"reason":"missing_current_observation","entity":entity,"metric":metric})
        return {"identity":self.identity,"as_of":t,"latest":latest,"changes":changes,"conflicts":conflicts,"tasks":tasks}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--db",required=True)
    p.add_argument("--ingest",help="JSONL observations")
    p.add_argument("--as-of",required=True)
    p.add_argument("--target",action="append",nargs=2,default=[])
    a=p.parse_args()
    c=Core(a.db)
    try:
        if a.ingest:
            with open(a.ingest,encoding="utf-8") as f:
                for line in f:
                    if line.strip():
                        c.ingest(json.loads(line))
        print(json.dumps(c.assess(a.as_of,a.target),ensure_ascii=False,indent=2))
    finally:
        c.close()

if __name__=="__main__":
    main()
