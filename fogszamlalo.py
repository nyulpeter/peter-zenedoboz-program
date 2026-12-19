import re

with open('kivagott_darabok/fesu.svg', encoding='utf-8') as f:
    s = f.read()

vonal = len(re.findall(r'<line', s))
ut = len(re.findall(r'<path', s))
print('line elemek:', vonal, 'path elemek:', ut)
