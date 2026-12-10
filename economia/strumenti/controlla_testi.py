"""Cerca nei testi i refusi già corretti una volta e le domande che non dicono
come arrotondare.

Uso, dalla cartella economia/:
    python3 strumenti/controlla_testi.py 0[2-5]*/*/*.xml
"""
import sys, re; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from comune import leggi
refusi = [r"\banno (nominale|composto)",
          r"\b(?:dell|all|nell|dall)'(?:[2-79]|1[02-9]|[2-79]\d)(?:,\d+)?\s?%",   # dell'4%
          r"\b(?:del|al|nel|dal) (?:1|8|11|8\d)(?:,\d+)?\s?%", r"valore atteso",  # del 1%, del 8%
          r"bimensil", r"maggiori ai", r"minori uguali", r"mancavanO", r"Calcolare (periodo|valore|rata)",
          r"Si calcoli tempo", r"\d\.\d+ ?%|\d+\.\d{2,3}\b(?! ?Euro)"]
for f in sys.argv[1:]:
    d = leggi(f)
    print('==', f.split('/')[0])
    senza = [n for n, (t, a, q) in d.items() if not re.search(r'approssim|cifre|intero|come in Excel', t)]
    print('  senza indicazione di arrotondamento:', ' '.join(senza) or '-')
    for r in refusi:
        hit = [n for n, (t, a, q) in d.items() if re.search(r, t)]
        if hit: print(f'  {r!r}: {" ".join(hit)}')
