import json, sys

q = json.load(open(sys.argv[1]))
out = sys.argv[2]
ORD = {1: 'primo', 2: 'secondo', 3: 'terzo', 4: 'quarto', 5: 'quinto'}
pct = lambda x: x.replace('.', ',') + '%'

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
         CAT.format(path='$course$/top/Esercizi_Esame_Luca_Grosset/11 Tassi Spot Forward')]

for k, x in enumerate(q, 23):
    s, t = x['s'], x['t']
    rows = ''.join(f'<tr><td>{m}</td><td>{pct(r)}</td></tr>\n' for m, r in enumerate(x['rates'], 1))
    html = ('<p>Assegnata la seguente struttura a scadenza per i tassi spot:</p>\n'
            '<table>\n<thead>\n<tr><th scope="col">scadenza (anni)</th><th scope="col">tasso i(t)</th></tr>\n</thead>\n'
            f'<tbody>\n{rows}</tbody>\n</table>\n'
            f'<p><br>Calcolare, in regime di capitalizzazione composta, il tasso forward al {ORD[s]} anno '
            f'per una scadenza al {ORD[t]} anno (ovvero calcolare f({s},{t})).<br>'
            'Esprimere il risultato in percentuale approssimando a due cifre decimali.</p>')
    parts.append(f'''<!-- question: 0  -->
  <question type="shortanswer">
    <name>
      <text>{k:02d}_forward</text>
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
      <text>{x['answer'].replace('.', ',')}</text>
      <feedback format="html">
        <text></text>
      </feedback>
    </answer>
  </question>

''')
parts.append('</quiz>\n')
open(out, 'w', encoding='utf-8').write(''.join(parts))
print('scritto', out)
