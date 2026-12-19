import math
def fut(p):
    f = float(p.get("frekvencia", 440))
    t = float(p.get("vastagsag_mm", 0.5)) / 1000
    E = float(p.get("E_GPa", 200)) * 1e9
    rho = float(p.get("suruseg", 7800))
    c = (1.875 ** 2 / (2 * math.pi)) * t * math.sqrt(E / (12 * rho))
    L = math.sqrt(c / f)
    return {"frekvencia": f, "hossz_mm": round(L * 1000, 2)}