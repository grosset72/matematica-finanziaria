#!/usr/bin/env python3
"""Anteprima HTML delle domande Moodle (shortanswer) contenute nei file XML.

Uso: python3 anteprima_domande.py out.html file1.xml [file2.xml ...]

Ogni domanda è mostrata come in Moodle (testo, casella di risposta),
con la risposta corretta sotto, nascondibile dal pulsante in alto.
"""
import html
import re
import sys
import xml.etree.ElementTree as ET

CSS = """
:root { --bg:#f4f5f7; --card:#fff; --ink:#1d2125; --mut:#5f6b7a; --line:#dee2e6;
        --acc:#0f6cbf; --ok:#357a32; --okbg:#e6f2e5; --info:#e7f1fb; }
* { box-sizing:border-box; }
body { margin:0; background:var(--bg); color:var(--ink);
       font:15px/1.5 -apple-system, "Segoe UI", Roboto, sans-serif; }
header { position:sticky; top:0; z-index:5; background:#fff; border-bottom:1px solid var(--line);
         padding:10px 16px; display:flex; flex-wrap:wrap; gap:8px; align-items:center; }
header h1 { font-size:17px; margin:0 12px 0 0; }
.tab { border:1px solid var(--line); background:#fff; border-radius:6px; padding:5px 10px;
       cursor:pointer; font-size:13px; }
.tab.on { background:var(--acc); color:#fff; border-color:var(--acc); }
label.sw { margin-left:auto; font-size:13px; color:var(--mut); cursor:pointer; }
main { max-width:860px; margin:0 auto; padding:16px; }
.file { display:none; } .file.on { display:block; }
.file h2 { font-size:15px; color:var(--mut); font-weight:600; margin:4px 0 14px; }
.q { display:flex; gap:12px; margin-bottom:18px; }
.info { flex:0 0 120px; background:var(--info); border:1px solid #c5dcf2; border-radius:6px;
        padding:8px 10px; font-size:12px; color:var(--mut); align-self:flex-start; }
.info b { display:block; font-size:14px; color:var(--ink); }
.body { flex:1; min-width:0; background:var(--card); border:1px solid var(--line);
        border-radius:6px; padding:14px 16px; }
.body table { border-collapse:collapse; margin:8px 0; }
.body th, .body td { border:1px solid var(--line); padding:4px 10px; text-align:center; }
.body th { background:#f8f9fa; font-weight:600; }
.ans { margin-top:12px; display:flex; align-items:center; gap:8px; }
.ans input { width:180px; padding:5px 8px; border:1px solid #8f959e; border-radius:4px; font:inherit; }
.sol { margin-top:10px; padding:6px 10px; background:var(--okbg); color:var(--ok);
       border-radius:4px; font-size:14px; }
body.nosol .sol { display:none; }
@media (max-width:600px) { .q { flex-direction:column; } .info { flex:none; } }
"""

JS = """
document.querySelectorAll('.tab').forEach(t => t.onclick = () => {
  document.querySelectorAll('.tab,.file').forEach(e => e.classList.remove('on'));
  t.classList.add('on'); document.getElementById(t.dataset.f).classList.add('on');
  window.scrollTo(0,0);
});
document.getElementById('sw').onchange = e => document.body.classList.toggle('nosol', !e.target.checked);
"""


def etichetta(nome_file):
    m = re.search(r'(\d\d) ([^-]+?)-(nuove [\d-]+|\d{8}-\d{4})', nome_file)
    if not m:
        return nome_file
    return f"{m.group(1)} {m.group(2)} — {'originali' if m.group(3)[0].isdigit() else m.group(3)}"


def main():
    out, files = sys.argv[1], sys.argv[2:]
    tabs, sezioni = [], []
    for i, f in enumerate(files):
        root = ET.parse(f).getroot()
        nome = etichetta(f.rsplit('/', 1)[-1])
        cat = ''
        blocchi = []
        for q in root.iter('question'):
            if q.get('type') == 'category':
                cat = q.findtext('category/text')
                continue
            name = q.findtext('name/text')
            testo = q.findtext('questiontext/text') or ''
            voto = float(q.findtext('defaultgrade') or 1)
            risposte = [(a.get('fraction'), a.findtext('text')) for a in q.findall('answer')]
            sol = '; '.join(f"{html.escape(t)}" + ('' if fr == '100' else f" ({fr}%)")
                            for fr, t in risposte)
            blocchi.append(f"""
<div class="q"><div class="info"><b>{html.escape(name)}</b>Punti max: {voto:g}</div>
<div class="body">{testo}
<div class="ans">Risposta: <input type="text"></div>
<div class="sol">Risposta corretta: <b>{sol}</b></div></div></div>""")
        fid = f"f{i}"
        tabs.append(f'<button class="tab{" on" if i == 0 else ""}" data-f="{fid}">'
                    f'{html.escape(nome)} ({len(blocchi)})</button>')
        sezioni.append(f'<section class="file{" on" if i == 0 else ""}" id="{fid}">'
                       f'<h2>{html.escape(cat)}</h2>{"".join(blocchi)}</section>')
    doc = f"""<!doctype html><html lang="it"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Anteprima domande</title><style>{CSS}</style></head><body>
<header><h1>Anteprima domande Moodle</h1>{''.join(tabs)}
<label class="sw"><input type="checkbox" id="sw" checked> mostra soluzioni</label></header>
<main>{''.join(sezioni)}</main><script>{JS}</script></body></html>"""
    with open(out, 'w', encoding='utf-8') as fh:
        fh.write(doc)


if __name__ == '__main__':
    main()
