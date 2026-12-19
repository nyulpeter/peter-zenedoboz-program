def z_tartomany(fn):
    zs = []
    for sor in open(fn, encoding='utf-8', errors='ignore'):
        s = sor.strip()
        if s.startswith('vertex'):
            zs.append(float(s.split()[3]))
    return min(zs), max(zs), max(zs) - min(zs)

for fn in ['henger_tuskekkel_v8.stl', 'fesu_v8.stl']:
    a, b, d = z_tartomany(fn)
    print(fn, 'z min', round(a, 3), 'z max', round(b, 3), 'magassag', round(d, 3))
