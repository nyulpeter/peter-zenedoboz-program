import re
def xs(f):
    s=open(f,encoding='utf-8').read()
    out=[]
    for m in re.findall(r'<line[^>]*/>', s):
        if re.search(r'y1=.0.', m) and re.search(r'y2=.7.', m):
            x=re.search(r'x1=.([0-9.]+).', m)
            if x: out.append(float(x.group(1)))
    return out
h=xs('kivagott_darabok/henger.svg')
f=xs('kivagott_darabok/fesu.svg')
print('henger', len(h), 'fesu', len(f))
for i,(a,b) in enumerate(zip(h,f)):
    if abs(a-b)>0.05: print('elteres', i+1, a, b)
print('kesz')
