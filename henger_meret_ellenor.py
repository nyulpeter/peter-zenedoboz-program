import re
def fut(p):
    s = open('kivagott_darabok/henger.svg', encoding='utf-8').read()
    w = float(re.search(r'<rect[^>]*width="([\d.]+)"', s).group(1))
    xs = [float(x) for x in re.findall(r'<line class="cut" x1="([\d.]+)"', s)]
    kilog = [x for x in xs if x > w]
    return {"rect_szel": w, "fogak": len(xs), "kilogo": kilog}
