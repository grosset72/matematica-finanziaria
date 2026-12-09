import json, sys

q = json.load(open(sys.argv[1]))
out = sys.argv[2]
P = lambda v: ', '.join(f'{x}%' for x in v)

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
         CAT.format(path='$course$/top/Esercizi_Esame_Luca_Grosset/13 Markowitz')]

for k, x in enumerate(q, 6):
    html = (
        '<p>Si consideri un portafoglio composto da <strong>4 attività rischiose</strong>. '
        'I rendimenti attesi per un singolo periodo delle attività sono:</p>\n'
        f'<p>μ = (μ<sub>1</sub>, μ<sub>2</sub>, μ<sub>3</sub>, μ<sub>4</sub>) = ({P(x["mu"])}).</p>\n'
        '<p>Mentre le deviazioni standard dei singoli rendimenti sono:</p>\n'
        f'<p>(σ<sub>1</sub>, σ<sub>2</sub>, σ<sub>3</sub>, σ<sub>4</sub>) = ({P(x["sigma"])}).</p>\n'
        '<p>Si ipotizzi che il coefficiente di correlazione tra i rendimenti sia</p>\n'
        '<p>(ρ<sub>12</sub>, ρ<sub>13</sub>, ρ<sub>14</sub>, ρ<sub>23</sub>, ρ<sub>24</sub>, ρ<sub>34</sub>) = '
        f'({P(x["rho"])})</p>\n'
        '<p>Si assuma che non vi siano vincoli di vendita allo scoperto e che la somma dei pesi del portafoglio sia pari a 1.</p>\n'
        '<p>Calcolare il <strong>rendimento atteso del portafoglio di minima varianza</strong>.</p>\n'
        '<p>Riportare il risultato in percentuale (senza inserire il simbolo) con 2 cifre decimali<br>'
        '(esempio 3,45% diventa 3,45).</p>')
    parts.append(f'''<!-- question: 0  -->
  <question type="shortanswer">
    <name>
      <text>{k:02d} Markowitz</text>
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
print('scritto', out)
