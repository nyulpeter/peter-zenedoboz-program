import re

with open('kivagott_darabok/henger.svg', encoding='utf-8') as f:
    s = f.read()

for m in re.findall(r'<line[^>]*/>', s):
    print(m)
