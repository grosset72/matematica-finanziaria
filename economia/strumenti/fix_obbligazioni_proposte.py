"""Seconda correzione del quiz 07_Obbligazioni (cartella 08-obbligazioni), dopo fix_obbligazioni.py.
Proposte approvate dall'autore il 9/12/2026:
- Esercizi 27: scarto 0,07% -> 0,05% (il rendimento esatto 4,37504 era a 0,004 dal confine);
  risposte 991 e 3,69;
- scadenza del secondo ZCB (Esercizi 31, 33, 35; Esame 32, 34): si arrotonda al giorno più vicino
  e la regola è scritta nel testo; 32 -> 30/07/2017 e 34 -> 14/05/2017 (prezzi costruiti su 142
  e 109 giorni); in 31 e 35 cambia il prezzo del secondo ZCB (1498,26 = 8 giorni;
  1741,34 = 121 giorni) e la risposta resta uguale;
- refusi: «mancavanO» (47), decimali col punto in 13 domande, spazio iniziale in 5 risposte.

Uso, dalla cartella economia/:
    python3 strumenti/fix_obbligazioni_proposte.py 08*/esercizi/*.xml

Le sostituzioni avvengono solo nel testo della domanda indicata e ognuna deve comparire
esattamente una volta: se un controllo fallisce (per esempio perché lo script è già stato
applicato) il file non viene scritto. Le fini riga restano quelle originali.
"""
import sys, re

REGOLA = " Arrotondare il numero di giorni all'intero più vicino."

CORREZIONI = {
    '27': [('0,07%', '0,05%'), ('{2:SHORTANSWER:~= 989}', '{2:SHORTANSWER:~=991}'),
           ('{1:SHORTANSWER:~=4,38}', '{1:SHORTANSWER:~=3,69}')],
    '31': [('1465.46', '1465,46'), ('1498.10', '1498,26'),
           ('Il primo scade il 15/07/2017.', 'Il primo scade il 15/07/2017.' + REGOLA)],
    '32': [('1465.46', '1465,46'), ('1467.90', '1467,90'),
           ('Il primo scade il 10/08/2017.', 'Il primo scade il 10/08/2017.' + REGOLA),
           ('{3:SHORTANSWER:~= 29/07/2017}', '{3:SHORTANSWER:~=30/07/2017}')],
    '33': [('2447.56', '2447,56'), ('2437.89', '2437,89'),
           ('Il primo scade il 21/09/2017.', 'Il primo scade il 21/09/2017.' + REGOLA)],
    '34': [('2777.16', '2777,16'), ('2781.80', '2781,80'),
           ('Il primo scade il 11/06/2017.', 'Il primo scade il 11/06/2017.' + REGOLA),
           ('{3:SHORTANSWER:~=13/05/2017}', '{3:SHORTANSWER:~=14/05/2017}')],
    '35': [('1744.16', '1744,16'), ('1741.11', '1741,34'),
           ('Il primo scade il 20/05/2017.', 'Il primo scade il 20/05/2017.' + REGOLA),
           ('{3:SHORTANSWER:~= 26/05/2017}', '{3:SHORTANSWER:~=26/05/2017}')],
    '36': [('29881.12', '29881,12')],
    '06': [('99.125', '99,125')],
    '08': [('98.654', '98,654')],
    '10': [('98.897', '98,897')],
    '07': [('98.259', '98,259')],
    '09': [('98.771', '98,771')],
    '22': [('5.2%', '5,2%')],
    '24': [('4.2%', '4,2%')],
    '46': [('{1:SHORTANSWER:~= 968}', '{1:SHORTANSWER:~=968}')],
    '21': [('{3:SHORTANSWER:~= 8,40}', '{3:SHORTANSWER:~=8,40}')],
    '47': [('mancavanO', 'mancavano')],
}

path = sys.argv[1]
with open(path, encoding='utf-8', newline='') as f:
    testo = f.read()
blocchi = re.findall(r'<question type="cloze">.*?</question>', testo, re.S)
for nome, sost in CORREZIONI.items():
    b = [x for x in blocchi if re.search(r'<name>\s*<text>' + nome + r'</text>', x)]
    assert len(b) == 1, f'domanda {nome}: {len(b)} blocchi'
    b = b[0]
    m = re.search(r'(<questiontext format="html">\s*<text>)(.*?)(</text>\s*</questiontext>)', b, re.S)
    qt = m.group(2)
    for vecchio, nuovo in sost:
        assert qt.count(vecchio) == 1, f'domanda {nome}: {vecchio!r} compare {qt.count(vecchio)} volte'
        qt = qt.replace(vecchio, nuovo)
    nuovo_b = b[:m.start(2)] + qt + b[m.end(2):]
    assert testo.count(b) == 1
    testo = testo.replace(b, nuovo_b)
with open(path, 'w', encoding='utf-8', newline='') as f:
    f.write(testo)
print('corretto:', path, '-', len(CORREZIONI), 'domande')
