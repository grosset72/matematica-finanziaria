"""Stampa le domande di un file Moodle XML come testo semplice, con le risposte.

Uso, dalla cartella economia/:
    python3 strumenti/stampa_domande.py file.xml
"""
import sys, re, html
import xml.etree.ElementTree as ET

def plain(s):
    s = re.sub(r'(?i)<br\s*/?>', '\n', s)
    s = re.sub(r'(?i)</(p|div|tr|h\d|li)>', '\n', s)
    s = re.sub(r'(?i)</t[dh]>', ' | ', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = html.unescape(s).replace('\xa0', ' ')
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r'\n\s*\n+', '\n', s)
    return s.strip()

tree = ET.parse(sys.argv[1])
cat = ''
for q in tree.getroot():
    t = q.get('type')
    if t == 'category':
        cat = q.find('category/text').text.split('/')[-1]
        continue
    name = q.find('name/text').text
    qt = plain(q.find('questiontext/text').text or '')
    print(f'##### [{cat}] {name} ({t})')
    print(qt)
    for a in q.findall('answer'):
        tol = a.find('tolerance')
        print(f'  -> ANS fraction={a.get("fraction")} text={a.find("text").text!r}' + (f' tol={tol.text}' if tol is not None else ''))
    us = q.find('usecase')
    if us is not None: print('  usecase', us.text)
    gf = q.find('generalfeedback/text')
    if gf is not None and gf.text and gf.text.strip(): print('  FEEDBACK:', plain(gf.text)[:300])
    print()
