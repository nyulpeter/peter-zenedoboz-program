import re

with open('kivagott_darabok/henger.svg', encoding='utf-8') as f:
    s = f.read()

vonal = len(re.findall(r'<line', s))
ut = len(re.findall(r'<path', s))
teglalap = len(re.findall(r'<rect', s))
print('line elemek:', vonal, '| path elemek:', ut, '| rect elemek:', teglalap)
