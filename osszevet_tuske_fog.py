import re

def xs(fajl, osztaly=None):
    with open(fajl, encoding='utf-8') as f:
        s = f.read()
    out = []
    for m in re.findall(r'<line[^>]*/>', s):
        if 'y1="0"' in m and 'y2="7"' in m:
            x = re.search(r'x1="([^"]+)"', m)
            if x:
                out.append(float(x.group(1)))
    return out

henger = xs('kivagott_darabok/henger.svg')
fesu = xs('kivagott_darabok/fesu.svg')
print('henger tuske db:', len(henger), 'elso:', henger[:3], 'utolso:', henger[-1:])
print('fesu fog db:', len(fesu), 'elso:', fesu[:3], 'utolso:', fesu[-1:])
for i, (a, b) in enumerate(zip(henger, fesu)):
    if abs(a - b) > 0.05:
        print('elteres', i + 1, 'henger', round(a, 2), 'fesu', round(b, 2))
print('kesz')
