"""Replay archived catalogue evidence without network access."""
import hashlib
import json
from pathlib import Path
from datetime import datetime, timedelta
from geo import BBox, sentinel_catalogue
from situation import Observation, utc_aware

def recall_catalogue(directory, area, as_of, ttl=timedelta(hours=1)):
    utc_aware(as_of)
    p=Path(directory)
    raw=(p/"raw.json").read_bytes()
    digest=hashlib.sha256(raw).hexdigest()
    if digest!=(p/"sha256.txt").read_text().split()[0]:
        raise ValueError("archive checksum mismatch")
    if (p/"status.txt").read_text().strip()!="200":
        raise ValueError("archive HTTP failure")
    t=datetime.fromisoformat((p/"retrieved.txt").read_text().strip().replace("Z","+00:00"))
    utc_aware(t)
    if t>as_of: return ()
    if ttl<=timedelta(0): raise ValueError("invalid TTL")
    d=sentinel_catalogue(json.loads(raw),area,t)
    return (Observation("kuopio","sentinel_catalogue_count",len(d["scenes"]),
        "count","observed",digest,t,t,t,t+ttl),)
