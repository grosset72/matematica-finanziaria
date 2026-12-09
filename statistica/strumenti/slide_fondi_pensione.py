import re, sys, os, shutil, random
from xml.sax.saxutils import escape

W = sys.argv[1]  # unpacked dir
S = os.path.join(W, 'ppt', 'slides')

BU = '<a:buFont typeface="Arial" panose="020B0604020202020204" pitchFamily="34" charset="0"/><a:buChar char="&#8226;"/>'
SZ = '2000'

def run(text, bold=False):
    b = '1' if bold else '0'
    sp = ' xml:space="preserve"' if text != text.strip() else ''
    return (f'<a:r><a:rPr lang="it-IT" sz="{SZ}" b="{b}" dirty="0"><a:latin typeface="Google Sans"/></a:rPr>'
            f'<a:t{sp}>{escape(text)}</a:t></a:r>')

def para(parts, lvl=0):
    """parts: list of (text, bold)"""
    if lvl == 0:
        ppr = f'<a:pPr marL="285750" indent="-285750"><a:spcBef><a:spcPts val="600"/></a:spcBef>{BU}</a:pPr>'
    else:
        ppr = f'<a:pPr marL="742950" lvl="1" indent="-285750"><a:spcBef><a:spcPts val="300"/></a:spcBef>{BU}</a:pPr>'
    return '<a:p>' + ppr + ''.join(run(t, b) for t, b in parts) + '</a:p>'

def B(t): return (t, True)
def N(t): return (t, False)

SZ = '1800'
slide27 = [
    para([B('Fondi chiusi (negoziali)'), N(': per i lavoratori di una categoria o azienda; contributo del datore di lavoro; costi bassi')]),
    para([B('Fondi aperti'), N(': istituiti da banche, SGR, SIM, assicurazioni; aperti a tutti')]),
    para([B('PIP'), N(': contratti assicurativi, solo adesione individuale; costi in genere più alti')]),
    para([N('Si può versare il TFR; si sceglie un comparto (garantito, obbligazionario, bilanciato, azionario)')]),
    para([N('Al pensionamento: fino al '), B('60%'), N(' in capitale, il resto in rendita (anche a durata definita o con prelievi liberi)')]),
    para([N('Anticipazioni (spese sanitarie, prima casa, altre esigenze); trasferimento ad altro fondo dopo 2 anni')]),
    para([N('Dal 1° luglio 2026 adesione automatica dei neoassunti del settore privato (rinuncia entro 60 giorni)')]),
    para([N('Vigilanza COVIP; per confrontare i costi si usa l’ISC')]),
]

SZ = '2000'
slide28 = [
    para([N('Contributi '), B('deducibili'), N(' dal reddito fino a '), B('5.300 Euro'), N(' all’anno dal 2026 (il TFR versato non rientra nel limite)')]),
    para([N('es.: aliquota marginale 43%, versati 5.000 Euro → 2.150 Euro di IRPEF in meno')], lvl=1),
    para([N('Rendimenti tassati al '), B('20%'), N(' sul maturato annuo (12,5% sulla parte in titoli di stato)')]),
    para([N('Prestazioni tassate al '), B('15%'), N(', ridotto dello 0,30% per ogni anno oltre il 15°, fino a un '), B('minimo del 9%')]),
    para([N('Anticipazioni per prima casa e altre esigenze: 23%')]),
    para([B('Niente imposta di bollo'), N(' dello 0,20%')]),
    para([N('Nessuna garanzia, salvo il comparto garantito!')]),
]

def make(src, dst, body, link=None):
    x = open(os.path.join(S, src), encoding='utf-8').read()
    # subtitle
    assert x.count('<a:t>Azioni, ETF</a:t>') == 1
    x = x.replace('<a:t>Azioni, ETF</a:t>', '<a:t>Fondi pensione</a:t>')
    # body text box CasellaDiTesto 1: replace all paragraphs of its txBody
    m = re.search(r'(name="CasellaDiTesto 1".*?<a:lstStyle/>)(.*?)(</p:txBody>)', x, re.S)
    assert m
    x = x[:m.start(2)] + ''.join(body) + x[m.end(2):]
    # link box
    if link:
        m = re.search(r'(name="CasellaDiTesto 2".*?<a:lstStyle/>)(.*?)(</p:txBody>)', x, re.S)
        assert m
        x = x[:m.start(2)] + f'<a:p><a:r><a:rPr lang="it-IT" dirty="0"/><a:t>{link}</a:t></a:r></a:p>' + x[m.end(2):]
    # fresh slide creationId
    x = re.sub(r'(<p14:creationId [^>]*val=")\d+', lambda mm: mm.group(1) + str(random.randint(10**9, 4*10**9)), x)
    open(os.path.join(S, dst), 'w', encoding='utf-8').write(x)
    # rels: drop notes slide (would be shared with the source slide)
    r = open(os.path.join(S, '_rels', src + '.rels'), encoding='utf-8').read()
    r = re.sub(r'<Relationship [^>]*notesSlide[^>]*/>', '', r)
    if link:
        r = re.sub(r'Target="https://www\.justetf\.com/it/"', f'Target="{link}"', r)
    open(os.path.join(S, '_rels', dst + '.rels'), 'w', encoding='utf-8').write(r)

for f in ('slide27.xml', 'slide28.xml'):
    assert not os.path.exists(os.path.join(S, f))
SP=None
make('slide24.xml', 'slide27.xml', slide27, link='https://www.covip.it/')
make('slide25.xml', 'slide28.xml', slide28)

# content types
p = os.path.join(W, '[Content_Types].xml')
ct = open(p, encoding='utf-8').read()
ov = '<Override PartName="/ppt/slides/slide{n}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>'
ct = ct.replace('</Types>', ov.format(n=27) + ov.format(n=28) + '</Types>')
open(p, 'w', encoding='utf-8').write(ct)

# presentation rels
p = os.path.join(W, 'ppt', '_rels', 'presentation.xml.rels')
pr = open(p, encoding='utf-8').read()
used = [int(i) for i in re.findall(r'Id="rId(\d+)"', pr)]
r27, r28 = f'rId{max(used)+1}', f'rId{max(used)+2}'
rel = '<Relationship Id="{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/{t}"/>'
pr = pr.replace('</Relationships>', rel.format(i=r27, t='slide27.xml') + rel.format(i=r28, t='slide28.xml') + '</Relationships>')
open(p, 'w', encoding='utf-8').write(pr)

# presentation sldIdLst: after slide25 (rId26)
p = os.path.join(W, 'ppt', 'presentation.xml')
px = open(p, encoding='utf-8').read()
ids = [int(i) for i in re.findall(r'<p:sldId id="(\d+)"', px)]
a, b = max(ids) + 1, max(ids) + 2
anchor = '<p:sldId id="383" r:id="rId26"/>'
assert px.count(anchor) == 1
px = px.replace(anchor, anchor + f'<p:sldId id="{a}" r:id="{r27}"/><p:sldId id="{b}" r:id="{r28}"/>')
open(p, 'w', encoding='utf-8').write(px)

# app.xml slide count
p = os.path.join(W, 'docProps', 'app.xml')
ax = open(p, encoding='utf-8').read()
ax = ax.replace('<Slides>26</Slides>', '<Slides>28</Slides>')
open(p, 'w', encoding='utf-8').write(ax)
print('ok', r27, r28, a, b)
