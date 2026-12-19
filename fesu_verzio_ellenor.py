import os

def z_tartomany(fn):
    if not os.path.exists(fn):
        return 'nincs ilyen fájl: ' + fn
    zs = []
    for sor in open(fn, encoding='utf-8', errors='ignore'):
        s = sor.strip()
        if s.startswith('vertex'):
            zs.append(float(s.split()[3]))
    if not zs:
        return fn + ': nincs vertex sor'
    return fn + ' z min ' + str(min(zs)) + ' z max ' + str(max(zs)) + ' csucsok ' + str(len(zs))

for fn in ['fesu_v5.stl', 'fesu_v8.stl', 'henger_tuskekkel_v8.stl']:
    print(z_tartomany(fn))
