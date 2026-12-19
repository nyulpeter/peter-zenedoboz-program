import re

def xs(fajl):
    s = open(fajl, encoding='utf-8').read()
    out = []
    for m in re.findall(r'<line[^>]*/>', s):
        if re.search(r"y1=[\"']0[\"']", m) and re.search(r"y2=[\"']7[\"']", m):
            x = re.search(r"x1=[\"']([\d.]+)[\"']", m)
            out.append(float(x.group(1)))
    return out

h = xs('kivagott_darabok/henger.svg')
f = xs('kivagott_darabok/fesu.svg')
print('henger db:', len(h), 'fesu db:', len(f))
print('henger x:', h)
print('fesu x:', f)
if len(h) == len(f):
    print('max elteres mm:', max(abs(a - b) for a, b in zip(h, f)))
