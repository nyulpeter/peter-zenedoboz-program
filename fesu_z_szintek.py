import os
from collections import Counter

def fut(p):
    fn = p.get("fajl", "fesu_v8.stl")
    if not os.path.exists(fn):
        return "nincs ilyen fájl: " + fn
    zs = []
    for sor in open(fn, encoding='utf-8', errors='ignore'):
        s = sor.strip()
        if s.startswith('vertex'):
            zs.append(round(float(s.split()[3]), 2))
    if not zs:
        return "nincs csúcs a fájlban"
    c = Counter(zs)
    return {"min": min(zs), "max": max(zs), "kulonbozo_z_szintek": len(c), "leggyakoribb_z": sorted(c.items(), key=lambda x: -x[1])[:6]}
