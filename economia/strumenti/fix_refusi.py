"""Correzione dei refusi nei quiz Moodle 01-04 del corso 2021-2022
(cartelle 02-leggi_finanziarie, 03-rendite, 04-ammortamenti, 05-valutazione_investimenti).

Uso, dalla cartella economia/:
    python3 strumenti/fix_refusi.py 0[2-5]*/*/*.xml

Ogni sostituzione deve comparire esattamente il numero di volte atteso:
se un controllo fallisce (per esempio perché lo script è già stato applicato)
non viene scritto nessun file. Le fini riga restano quelle originali.
"""
import sys

CORREZIONI = {
    '01_Leggi_capitalizzazione': [
        # 18 e 38: le risposte usano la capitalizzazione bimestrale
        ("bimensilmente dell'9%", "bimestralmente del 9%", 1),
        ("bimensilmente dell'6%", "bimestralmente del 6%", 1),
    ],
    '02_Rendite': [
        ("anno nominale", "annuo nominale", 4),          # 03 09 23 29
        ("anno composto", "annuo composto", 2),          # 12 32
        ("valore atteso", "valore attuale", 4),          # 09 12 29 32
        ("dell'4%", "del 4%", 2),                        # 08 28
    ],
    '03_Ammortamenti': [
        ("Calcolare rata (quota interesse + quota capitale) necessaria estinguere",
         "Calcolare la rata (quota interesse + quota capitale) necessaria per estinguere", 6),  # 13 15 16 33 35 36
        ("dell'4%", "del 4%", 1),                        # 17
        ("dell'4,75%", "del 4,75%", 2),                  # 34 37
        ("del 8%", "dell'8%", 1),                        # 14
    ],
    '04_Valutazione_investimenti': [
        ("maggiori ai due anni", "maggiori di due anni", 8),                    # 16-19 36-39
        ("minori uguali a cinque anni", "minori o uguali a cinque anni", 4),    # 17 18 37 38
        ("del 1,25%", "dell'1,25%", 1),                  # 11
        ("del 1,20%", "dell'1,20%", 1),                  # 13
        ("del 1,50%", "dell'1,50%", 1),                  # 24
        ("del 1%", "dell'1%", 1),                        # 33
        ("Calcolare periodo di recupero", "Calcolare il periodo di recupero", 4),     # 01 02 21 22
        ("Calcolare valore attuale netto", "Calcolare il valore attuale netto", 2),   # 13 33
        ("Si calcoli tempo di recupero", "Si calcoli il tempo di recupero", 2),       # 18 38
    ],
}

nuovi = {}
for path in sys.argv[1:]:
    chiave = [k for k in CORREZIONI if k in path]
    assert len(chiave) == 1, f'file non riconosciuto: {path}'
    with open(path, encoding='utf-8', newline='') as f:
        testo = f.read()
    for vecchio, nuovo, attese in CORREZIONI[chiave[0]]:
        trovate = testo.count(vecchio)
        assert trovate == attese, f'{path}: {vecchio!r} compare {trovate} volte invece di {attese}'
        testo = testo.replace(vecchio, nuovo)
    nuovi[path] = testo
assert len(nuovi) == len(CORREZIONI), 'servono tutti e quattro i file'

for path, testo in nuovi.items():
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(testo)
    print('corretto:', path)
