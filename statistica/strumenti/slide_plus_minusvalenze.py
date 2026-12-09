import re, sys, os, random
from xml.sax.saxutils import escape

W, SZ = sys.argv[1], sys.argv[2]
S = os.path.join(W, 'ppt', 'slides')
BU = '<a:buFont typeface="Arial" panose="020B0604020202020204" pitchFamily="34" charset="0"/><a:buChar char="&#8226;"/>'

def run(text, bold=False, ital=False):
    sp = ' xml:space="preserve"' if text != text.strip() else ''
    i = ' i="1"' if ital else ''
    return (f'<a:r><a:rPr lang="it-IT" sz="{SZ}" b="{1 if bold else 0}"{i} dirty="0"><a:latin typeface="Google Sans"/></a:rPr>'
            f'<a:t{sp}>{escape(text)}</a:t></a:r>')

def para(parts, lvl=0):
    if lvl == 0:
        ppr = f'<a:pPr marL="285750" indent="-285750"><a:spcBef><a:spcPts val="600"/></a:spcBef>{BU}</a:pPr>'
    else:
        ppr = f'<a:pPr marL="742950" lvl="1" indent="-285750"><a:spcBef><a:spcPts val="300"/></a:spcBef>{BU}</a:pPr>'
    return '<a:p>' + ppr + ''.join(run(*p) for p in parts) + '</a:p>'

def B(t): return (t, True)
def N(t): return (t, False)
def I(t): return (t, False, True)

slideA = [
    para([B('Plusvalenza'), N(': vendo a un prezzo più alto di quello di acquisto → tassata al '), B('26%'), N(' (12,5% sui titoli di stato)')]),
    para([B('Minusvalenza'), N(': vendo in perdita → non si paga nulla e la perdita resta come credito, il cosiddetto '), B('zainetto fiscale')]),
    para([B('Compensazione'), N(': le minusvalenze riducono le plusvalenze realizzate nello stesso anno e nei '), B('4 anni successivi'), N(', poi scadono')]),
    para([N('es.: plusvalenza di 1.000 Euro, minusvalenza dell’anno prima di 600 Euro → si paga il 26% su 400 Euro = 104 Euro invece di 260')], lvl=1),
]
slideB = [
    para([B('Attenzione agli ETF!')]),
    para([N('i guadagni sono '), I('redditi di capitale'), N(': non si compensano con le minusvalenze')], lvl=1),
    para([N('le perdite sono '), I('redditi diversi'), N(': compensano i guadagni su azioni e obbligazioni')], lvl=1),
    para([N('Dividendi e cedole non si compensano mai')]),
    para([B('Regime amministrato'), N(': la banca compensa in automatico')]),
    para([B('Regime dichiarativo'), N(': si compensa nella dichiarazione dei redditi')]),
]

def make(dst, subtitle, body):
    assert not os.path.exists(os.path.join(S, dst))
    x = open(os.path.join(S, 'slide25.xml'), encoding='utf-8').read()
    assert x.count('<a:t>Azioni, ETF</a:t>') == 1
    x = x.replace('<a:t>Azioni, ETF</a:t>', f'<a:t>{subtitle}</a:t>')
    m = re.search(r'(name="CasellaDiTesto 1".*?<a:lstStyle/>)(.*?)(</p:txBody>)', x, re.S)
    x = x[:m.start(2)] + ''.join(body) + x[m.end(2):]
    x = re.sub(r'(<p14:creationId [^>]*val=")\d+', lambda mm: mm.group(1) + str(random.randint(10**9, 4*10**9)), x)
    open(os.path.join(S, dst), 'w', encoding='utf-8').write(x)
    r = open(os.path.join(S, '_rels', 'slide25.xml.rels'), encoding='utf-8').read()
    r = re.sub(r'<Relationship [^>]*notesSlide[^>]*/>', '', r)
    open(os.path.join(S, '_rels', dst + '.rels'), 'w', encoding='utf-8').write(r)

make('slide30.xml', 'Plusvalenze e minusvalenze', slideA)
make('slide31.xml', 'Compensazione', slideB)

p = os.path.join(W, '[Content_Types].xml')
ct = open(p, encoding='utf-8').read()
ov = '<Override PartName="/ppt/slides/slide{n}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>'
ct = ct.replace('</Types>', ov.format(n=30) + ov.format(n=31) + '</Types>')
open(p, 'w', encoding='utf-8').write(ct)

p = os.path.join(W, 'ppt', '_rels', 'presentation.xml.rels')
pr = open(p, encoding='utf-8').read()
n = max(int(i) for i in re.findall(r'Id="rId(\d+)"', pr))
ra, rb = f'rId{n+1}', f'rId{n+2}'
rel = '<Relationship Id="{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/{t}"/>'
pr = pr.replace('</Relationships>', rel.format(i=ra, t='slide30.xml') + rel.format(i=rb, t='slide31.xml') + '</Relationships>')
open(p, 'w', encoding='utf-8').write(pr)

rid25 = re.search(r'Id="(rId\d+)"[^>]*Target="slides/slide25.xml"', pr).group(1)
p = os.path.join(W, 'ppt', 'presentation.xml')
px = open(p, encoding='utf-8').read()
s = max(int(i) for i in re.findall(r'<p:sldId id="(\d+)"', px))
anchor = re.search(rf'<p:sldId id="\d+" r:id="{rid25}"/>', px).group(0)
px = px.replace(anchor, anchor + f'<p:sldId id="{s+1}" r:id="{ra}"/><p:sldId id="{s+2}" r:id="{rb}"/>')
open(p, 'w', encoding='utf-8').write(px)

p = os.path.join(W, 'docProps', 'app.xml')
ax = open(p, encoding='utf-8').read()
ax = ax.replace('<Slides>29</Slides>', '<Slides>31</Slides>')
open(p, 'w', encoding='utf-8').write(ax)
print('ok', ra, rb)
