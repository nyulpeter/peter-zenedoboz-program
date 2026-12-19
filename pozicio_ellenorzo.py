import re

def xs(f):
    s = open(f, encoding='utf-8').read()
    return [float(x) for x in re.findall(r"<line[^>]*x1=[\"']([\d.]+)[\"'][^>]*y1=[\"']0[\"'][^>]*y2=[\"']7[\"']", s)]

h = xs('kivagott_darabok/henger.svg')
f = xs('kivagott_darabok/fesu.svg')
print('henger db:', len(h), 'fesu db:', len(f))
k = [round(abs(a - b), 2) for a, b in zip(h, f)]
print('max elteres mm:', max(k) if k else 'nincs adat')
print('elteresek:', k)
