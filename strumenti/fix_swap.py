"""Correzioni di testo alle 16 domande originali sugli interest rate swap.

Uso: python3 fix_swap.py file.xml
Già applicato: la riesecuzione fallisce per assert.
"""
import re, sys

p = sys.argv[1]
x = open(p, encoding='utf-8', newline='').read()

def fix(m):
    t = m.group(1)
    # senza questo controllo la riesecuzione raddoppierebbe la frase sul regime composto
    assert 'capitalizzazione composta' not in t, 'correzioni già applicate'
    # regime composto
    t, n = re.subn(r'la seguente struttura spot',
                   'la seguente struttura spot (tassi annui in regime di capitalizzazione composta)', t)
    assert n == 1, t[:200]
    # refusi
    t = t.replace('il terso', 'il terzo')
    t = t.replace('del 1%', "dell'1%")
    t = t.replace('del 0,50%', 'dello 0,50%')
    t = t.replace('Calcolare a quale tasso costante per il quale il valore del contratto è nullo alla sottoscrizione.',
                  'Calcolare il tasso fisso annuo costante per il quale il valore del contratto alla sottoscrizione è nullo.')
    t = t.replace('Calcolare tasso di interesse spot', 'Calcolare il tasso di interesse spot')
    t = t.replace("Esprimere il risultato all'Euro", "Approssimare il risultato all'Euro")
    # aggiunta in un secondo momento (27/11/2026), applicata a parte al file gia' corretto
    t = t.replace("all'Euro senza utilizzare cifre decimali.",
                  "all'Euro senza utilizzare cifre decimali e senza separatore delle migliaia.")
    # spazi
    t = re.sub(r'(&nbsp;| )+', ' ', t)
    t = re.sub(r' {2,}', ' ', t)
    t = t.replace(' . ', '. ').replace('. </p>', '.</p>')
    # celle con <br>
    t = re.sub(r'<td>([^<]*)<br></td>', r'<td>\1</td>', t)
    # colonna vuota e caption vuota
    t = re.sub(r'<th scope="col">\s*</th>\s*', '', t)
    t = re.sub(r'<td>\s*</td>\s*', '', t)
    t = re.sub(r'<caption>\s*</caption>\s*', '', t)
    t = t.replace('<table><caption', '<table>\n<caption')
    # paragrafi vuoti e a capo superflui
    t = re.sub(r'<p><br>\s*</p>(<br>)?', '', t)
    t = re.sub(r'<p>\s*</p>\s*', '', t)
    t = re.sub(r'(<br>\s*)+$', '', t)
    t = re.sub(r'<p><br>', '<p>', t)
    return '<![CDATA[' + t + ']]>'

x2, n = re.subn(r'<!\[CDATA\[(.*?)\]\]>', fix, x, flags=re.S)
assert n == 16, n
for bad in ('terso', 'del 1%', 'del 0,50%', 'a quale tasso', '&nbsp;', '<td></td>', '<th scope="col"></th>'):
    assert bad not in x2, bad
open(p, 'w', encoding='utf-8', newline='').write(x2)
print('fixed', n)
