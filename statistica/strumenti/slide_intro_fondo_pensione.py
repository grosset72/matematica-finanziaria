import re, sys, os, shutil, random

W, PHOTO = sys.argv[1], sys.argv[2]
S = os.path.join(W, 'ppt', 'slides')
assert not os.path.exists(os.path.join(S, 'slide29.xml'))
media = 'image26.jpeg'
assert not os.path.exists(os.path.join(W, 'ppt', 'media', media))
shutil.copy(PHOTO, os.path.join(W, 'ppt', 'media', media))

x = open(os.path.join(S, 'slide23.xml'), encoding='utf-8').read()
for old, new in [('<a:t>Investimenti a lungo termine</a:t>', '<a:t>Investimento a lungo termine</a:t>'),
                 ('<a:t>Azioni, ETF</a:t>', '<a:t>Fondo pensione</a:t>')]:
    assert x.count(old) == 1, old
    x = x.replace(old, new)

# photo: 1894 x 1796 px, centred below the header
pw, ph = 1894, 1796
h = 4800000
w = round(h * pw / ph)
xo = (9144000 - w) // 2
yo = 1650000
old = '<a:off x="1828562" y="2301875"/><a:ext cx="5401149" cy="3032224"/>'
assert x.count(old) == 1
x = x.replace(old, f'<a:off x="{xo}" y="{yo}"/><a:ext cx="{w}" cy="{h}"/>')
x = x.replace('name="Immagine 3">', 'name="Immagine 3" descr="Il docente seduto su una panchina accanto alla statua di un orsetto">', 1)
x = re.sub(r'(<p14:creationId [^>]*val=")\d+', lambda m: m.group(1) + str(random.randint(10**9, 4*10**9)), x)
open(os.path.join(S, 'slide29.xml'), 'w', encoding='utf-8').write(x)

r = open(os.path.join(S, '_rels', 'slide23.xml.rels'), encoding='utf-8').read()
r = re.sub(r'<Relationship [^>]*notesSlide[^>]*/>', '', r)
assert '../media/image25.png' in r
r = r.replace('../media/image25.png', '../media/' + media)
open(os.path.join(S, '_rels', 'slide29.xml.rels'), 'w', encoding='utf-8').write(r)

p = os.path.join(W, '[Content_Types].xml')
ct = open(p, encoding='utf-8').read()
ct = ct.replace('</Types>', '<Override PartName="/ppt/slides/slide29.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/></Types>')
open(p, 'w', encoding='utf-8').write(ct)

p = os.path.join(W, 'ppt', '_rels', 'presentation.xml.rels')
pr = open(p, encoding='utf-8').read()
rid = 'rId%d' % (max(int(i) for i in re.findall(r'Id="rId(\d+)"', pr)) + 1)
pr = pr.replace('</Relationships>', f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide29.xml"/></Relationships>')
open(p, 'w', encoding='utf-8').write(pr)

# insert before the "Caratteristiche - Fondi pensione" slide (slide27.xml)
rid27 = re.search(r'Id="(rId\d+)"[^>]*Target="slides/slide27.xml"', pr).group(1)
p = os.path.join(W, 'ppt', 'presentation.xml')
px = open(p, encoding='utf-8').read()
sid = max(int(i) for i in re.findall(r'<p:sldId id="(\d+)"', px)) + 1
anchor = re.search(rf'<p:sldId id="\d+" r:id="{rid27}"/>', px).group(0)
px = px.replace(anchor, f'<p:sldId id="{sid}" r:id="{rid}"/>' + anchor)
open(p, 'w', encoding='utf-8').write(px)

p = os.path.join(W, 'docProps', 'app.xml')
ax = open(p, encoding='utf-8').read()
ax = ax.replace('<Slides>28</Slides>', '<Slides>29</Slides>')
open(p, 'w', encoding='utf-8').write(ax)
print('ok', rid, sid, w, h, xo)
