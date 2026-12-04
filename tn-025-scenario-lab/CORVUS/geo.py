"""Geographic search areas, not inferred satellite scene footprints."""
from dataclasses import dataclass
from math import isfinite
from datetime import datetime
from situation import utc_aware

@dataclass(frozen=True)
class BBox:
    west: float
    south: float
    east: float
    north: float
    def __post_init__(self):
        if not all(isfinite(x) for x in (self.west,self.south,self.east,self.north)):
            raise ValueError("nonfinite coordinate")
        if not (-180 <= self.west < self.east <= 180 and -90 <= self.south < self.north <= 90):
            raise ValueError("invalid EPSG:4326 bounds")
    def intersects(self, other):
        return (self.west <= other.east and other.west <= self.east and
                self.south <= other.north and other.south <= self.north)

def sentinel_catalogue(payload, area, retrieved_at):
    """Adapt metsa s2search response. No pixel or coverage inference."""
    utc_aware(retrieved_at)
    items=payload["items"]
    if not isinstance(items,list) or payload["n"] != len(items):
        raise ValueError("invalid catalogue count")
    result=[]
    seen=set()
    for item in items:
        t=datetime.fromisoformat(item["datetime"].replace("Z","+00:00"))
        utc_aware(t)
        cloud=item["cloud"]
        if t>retrieved_at or not isfinite(cloud) or not 0<=cloud<=100:
            raise ValueError("invalid scene metadata")
        if not item["id"] or item["id"] in seen:
            raise ValueError("missing or duplicate scene id")
        seen.add(item["id"])
        result.append(dict(scene_id=item["id"],acquired_at=t,retrieved_at=retrieved_at,
            known_at=retrieved_at,query_area=area,scene_footprint=None,
            cloud_pct_scene=cloud,source="aci-metsa-proxy/?s2search"))
    return dict(scenes=tuple(result),matched=payload.get("matched"),
                completeness="unknown",kind="catalogue_metadata")
