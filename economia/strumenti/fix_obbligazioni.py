"""Correzione delle risposte sbagliate nel quiz 07_Obbligazioni (cartella 08-obbligazioni).
I dati delle domande non cambiano: cambiano solo le risposte, ricalcolate in modo esatto
con verifica_08_obbligazioni.py.

Uso, dalla cartella economia/:
    python3 strumenti/fix_obbligazioni.py 08*/esercizi/*.xml

Ogni correzione deve trovare la domanda e la risposta esattamente una volta:
se un controllo fallisce (per esempio perché lo script è già stato applicato)
il file non viene scritto. Le fini riga restano quelle originali.
"""
import sys, re

CORREZIONI = [
    # (domanda, vecchia risposta, nuova risposta)
    ('36', '{2:SHORTANSWER:~=31259}', '{2:SHORTANSWER:~=30944}'),   # valore facciale: esatto 30944,23
    ('36', '{1:SHORTANSWER:~=5,04}', '{1:SHORTANSWER:~=3,89}'),     # rendimento semplice: esatto 3,8930
    ('06', '{1:SHORTANSWER:~=1,62}', '{1:SHORTANSWER:~=1,64}'),     # Act/365, 197 giorni: esatto 1,6417
    ('27', '{1:SHORTANSWER:~=4,37}', '{1:SHORTANSWER:~=4,38}'),     # esatto 4,37504
    ('29', '{1:SHORTANSWER:~=14,67}', '{1:SHORTANSWER:~=14,68}'),   # esatto 14,6765
]

path = sys.argv[1]
with open(path, encoding='utf-8', newline='') as f:
    testo = f.read()
for nome, vecchio, nuovo in CORREZIONI:
    blocchi = [b for b in re.findall(r'<question type="cloze">.*?</question>', testo, re.S)
               if re.search(r'<name>\s*<text>' + nome + r'</text>', b)]
    assert len(blocchi) == 1, f'domanda {nome}: {len(blocchi)} blocchi'
    b = blocchi[0]
    assert b.count(vecchio) == 1 and testo.count(vecchio) == 1, f'domanda {nome}: {vecchio} non trovato una sola volta'
    assert testo.count(b) == 1
    testo = testo.replace(b, b.replace(vecchio, nuovo))
with open(path, 'w', encoding='utf-8', newline='') as f:
    f.write(testo)
print('corretto:', path)
