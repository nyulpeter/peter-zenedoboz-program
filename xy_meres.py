import re

def tartomany(fn):
    xs, ys, zs = [], [], []
    for sor in open(fn, encoding='utf-8', errors='ignore'):
        s = sor.strip()
        if s.startswith('vertex'):
            _, x, y, z = s.split()[:4]
            xs.append(float(x)); ys.append(float(y)); zs.append(float(z))
    return {'x': (min(xs), max(xs)), 'y': (min(ys), max(ys)), 'z': (min(zs), max(zs)), 'csucsok': len(xs)}

for f in ['fesu_v8.stl', 'henger_tuskekkel_v8.stl']:
    try:
        print(f, tartomany(f))
    except Exception as e:
        print(f, 'hiba:', e)
