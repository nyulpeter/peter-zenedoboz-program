import os

def fut(p):
    fn = p.get("fajl", "")
    if not os.path.exists(fn):
        return "nincs ilyen fájl: " + fn
    with open(fn, encoding="utf-8", errors="ignore") as f:
        return f.read(300)
