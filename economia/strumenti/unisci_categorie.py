"""Unisce le sottocategorie NN_Esame e NN_Esercizi nella categoria principale.

Quiz interessati (corso 2021-2022): 02-05 e 08. Il nome della categoria
principale resta quello attuale ($course$/top/Esercizi Matematica
Finanziaria/NN_Nome). Si tolgono i blocchi categoria delle sottocategorie
e le domande si riordinano per nome (01, 02, ...). Il testo di ogni domanda
resta identico, byte per byte.

Uso, dalla cartella economia/:
    python3 strumenti/unisci_categorie.py            # prova, non scrive
    python3 strumenti/unisci_categorie.py --scrivi   # applica

Se lo script è già stato applicato si ferma per assert, senza scrivere.
"""
import glob
import re
import sys

FILE = [
    '02-leggi_finanziarie/esercizi/*.xml',
    '03-rendite/esercizi/*.xml',
    '04-ammortamenti/esercizi/*.xml',
    '05-valutazione_investimenti/excel/*.xml',
    '08-obbligazioni/esercizi/*.xml',
]

SEP = re.compile(r'(?=<!-- question: \d+  -->)')


def unisci(testo):
    assert '\r\n' not in testo
    pezzi = SEP.split(testo)
    testa, blocchi = pezzi[0], pezzi[1:]
    coda = ''
    # l'ultimo blocco contiene anche </quiz>
    m = re.search(r'\n</quiz>\s*$', blocchi[-1])
    coda = blocchi[-1][m.start():]
    blocchi[-1] = blocchi[-1][:m.start()] + '\n'

    categorie = [b for b in blocchi if 'type="category"' in b]
    domande = [b for b in blocchi if 'type="category"' not in b]
    nomi_cat = [re.search(r'<text>(.*?)</text>', b).group(1) for b in categorie]
    assert len(categorie) == 3, nomi_cat
    principale = nomi_cat[0]
    assert '/' not in principale.split('Esercizi Matematica Finanziaria/')[1]
    assert nomi_cat[1].startswith(principale + '/') and nomi_cat[1].endswith('_Esame')
    assert nomi_cat[2].startswith(principale + '/') and nomi_cat[2].endswith('_Esercizi')

    def nome(b):
        return re.search(r'<name>\s*<text>(.*?)</text>', b, re.S).group(1)
    nomi = [nome(b) for b in domande]
    assert len(set(nomi)) == len(nomi)
    domande.sort(key=lambda b: int(nome(b)))
    nuovo = testa + categorie[0] + ''.join(domande).rstrip('\n') + coda
    return nuovo, principale, nomi_cat[1:], len(domande)


def main():
    scrivi = '--scrivi' in sys.argv
    for schema in FILE:
        (percorso,) = glob.glob(schema)
        with open(percorso, encoding='utf-8', newline='') as f:
            testo = f.read()
        nuovo, principale, tolte, n = unisci(testo)
        print(f'{percorso}\n  categoria: {principale}\n  tolte: {tolte}\n  domande: {n}')
        if scrivi:
            with open(percorso, 'w', encoding='utf-8', newline='') as f:
                f.write(nuovo)
    print('scritto' if scrivi else 'prova: nessun file modificato (usare --scrivi)')


if __name__ == '__main__':
    main()
