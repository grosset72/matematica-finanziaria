"""Scrive l'XML Moodle delle nuove domande sugli swap a partire dal JSON di genera_swap.py.

Uso: python3 scrivi_swap.py out.json file.xml
"""
import json, sys

q = json.load(open(sys.argv[1]))
out = sys.argv[2]
PRIMA = 31


def eur(n):
    return f'{n:,}'.replace(',', '.')


def pt(b):
    """Punti base -> '3%' oppure '2,75%'."""
    return f'{b // 100}%' if b % 100 == 0 else f'{b // 100},{b % 100:02d}%'


def prep(b):
    """Preposizione davanti al tasso: del 3%, dell'1,25%, dell'8%, dello 0,50%."""
    s = pt(b)
    ip = s.split(',')[0].rstrip('%')
    if ip == '0':
        return 'dello ' + s
    if ip in ('1', '11') or ip.startswith('8'):
        return "dell'" + s
    return 'del ' + s


def cella(b):
    return '<b><i>i(5)</i></b>' if b is None else f'{b // 100},{b % 100:02d}%'


CAT = '''<!-- question: 0  -->
  <question type="category">
    <category>
      <text>{path}</text>
    </category>
    <info format="moodle_auto_format">
      <text></text>
    </info>
    <idnumber></idnumber>
  </question>

'''

parts = ['<?xml version="1.0" encoding="UTF-8"?>\n<quiz>\n',
         CAT.format(path='$course$/top/Esercizi_Esame_Luca_Grosset'),
         CAT.format(path='$course$/top/Esercizi_Esame_Luca_Grosset/12 Interest rate swap')]

for k, x in enumerate(q, PRIMA):
    tipo, N0, D, c = x['tipo'], x['N0'], x['D'], x['c']
    if D:
        noz = (f'un capitale di {eur(N0)} Euro che diminuisce di {eur(D)} Euro ogni anno '
               f'(quindi il nozionale è {eur(N0)} Euro il primo anno, {eur(N0 - D)} Euro il secondo, '
               f'{eur(N0 - 2 * D)} Euro il terzo, ...)')
    else:
        noz = f'un nozionale di {eur(N0)} Euro'
    if c is None:
        fisso = 'ad un tasso fisso annuo costante durante tutta la durata del contratto'
    elif c[1] == c[0]:
        fisso = f'ad un tasso fisso {prep(c[0])} annuo, costante durante tutta la durata del contratto,'
    else:
        fisso = (f"al tasso fisso {prep(c[0])} incrementato {prep(c[1] - c[0])} rispetto all'anno precedente "
                 f'per tutti gli anni successivi al primo ({pt(c[0])} primo anno, {pt(c[1])} secondo anno, '
                 f'{pt(c[2])} terzo anno, ...)')
    if tipo == 'spot5':
        domanda = ('Calcolare il tasso di interesse spot <b><i>i(5)</i></b> affinché il valore del contratto '
                   'alla sottoscrizione sia nullo.<br>'
                   'Esprimere il risultato in percentuale approssimando a due cifre decimali.')
    elif c is None:
        domanda = ('Calcolare il tasso di interesse annuo fisso necessario affinché il valore del contratto '
                   'alla sottoscrizione sia nullo.<br>'
                   'Esprimere il risultato in percentuale approssimando a due cifre decimali.')
    else:
        domanda = ('Calcolare il valore del contratto al momento della sottoscrizione.<br>'
                   "Approssimare il risultato all'Euro senza utilizzare cifre decimali "
                   "e senza separatore delle migliaia.")
    rows = ''.join(f'<tr><td>{m}</td><td>{cella(b)}</td></tr>\n' for m, b in enumerate(x['curva'], 1))
    html = (f'<p>In un contratto di Interest Rate Swap della durata di 5 anni basato su {noz} '
            f'vengono pagati gli interessi annui (immediati, posticipati) {fisso} e si ricevono gli '
            'interessi variabili calcolati rispetto ad un indice per il quale si è in grado di stimare '
            'la seguente struttura spot (tassi annui in regime di capitalizzazione composta):</p>\n'
            '<table>\n<thead>\n<tr><th scope="col">scadenza (anno)</th>'
            '<th scope="col">tasso variabile i(t)</th></tr>\n</thead>\n'
            f'<tbody>\n{rows}</tbody>\n</table>\n'
            f'<p><br>{domanda}</p>')
    parts.append(f'''<!-- question: 0  -->
  <question type="shortanswer">
    <name>
      <text>{k:02d}_irs</text>
    </name>
    <questiontext format="html">
      <text><![CDATA[{html}]]></text>
    </questiontext>
    <generalfeedback format="html">
      <text></text>
    </generalfeedback>
    <defaultgrade>1.0000000</defaultgrade>
    <penalty>0.3333333</penalty>
    <hidden>0</hidden>
    <idnumber></idnumber>
    <usecase>0</usecase>
    <answer fraction="100" format="moodle_auto_format">
      <text>{x['answer']}</text>
      <feedback format="html">
        <text></text>
      </feedback>
    </answer>
  </question>

''')
parts.append('</quiz>\n')
open(out, 'w', encoding='utf-8').write(''.join(parts))
print('scritto', out, '-', len(q), 'domande')
