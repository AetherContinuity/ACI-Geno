# CORVUS GEO v0.1
Source inventory, not live verification.
- aci-metsa-proxy index.js v2.2: ?s2search uses Earth Search Sentinel-2 L2A, bbox longitude/latitude EPSG:4326; ?cog forwards Range for allowed Sentinel COG keys. Search returns at most 100 scenes, sorted ascending; no pagination or scene geometry in response. Scene cloud percentage is not local cloud coverage.
- Same worker WFS src=mki,ruoka,ryhti,ryhtilupa: forest use declarations, agricultural parcels, buildings, permits. WFS bbox EPSG:3067; never pass geographic degrees directly. Discover type names and schemas before queries.
- aci-corine-proxy: /fragmentation point samples, /ndvi area statistics, /ndvi-image rendered PNG. Not parcel-scale fragmentation or thermal imagery.
- BEM FinBIF: species observations, not absence evidence.
- NVE proxy: hydrology; separate weather and hydrological semantics.
Initial GEO adapter accepts archived catalogue JSON and explicit query bbox; no network calls. Actual scene footprint unknown. No Sentinel-1 or Landsat integration verified. Preserve raw payload and hash in acquisition layer before deriving records.
