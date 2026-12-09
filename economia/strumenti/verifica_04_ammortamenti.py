"""Verifica indipendente del quiz 03_Ammortamenti: ricava i dati dal testo e ricalcola.

Uso, dalla cartella economia/:
    python3 strumenti/verifica_04_ammortamenti.py 04*/esercizi/*.xml
"""
import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from comune import *
dati = leggi(sys.argv[1])
P = D(100)

# Ammortamento francese (rata costante): S debito, n rate, r tasso per periodo
def fr_rata(S, n, r): return S/an(n, r)
def fr_debito(S, n, r, k): return fr_rata(S, n, r)*an(n-k, r)            # dopo la k-esima rata
def fr_qcap(S, n, r, k): return fr_rata(S, n, r)*pw(1+r, -(n-k+1))       # quota capitale k-esima
def fr_qint(S, n, r, k): return r*fr_debito(S, n, r, k-1)                # quota interessi k-esima
# Ammortamento italiano (quota capitale costante)
def it_debito(S, n, k): return S - k*S/n
def it_qint(S, n, r, k): return r*it_debito(S, n, k-1)
def it_rata(S, n, r, k): return S/n + it_qint(S, n, r, k)
# Due tassi (americano con fondo): interessi al tasso i, fondo al tasso j
def due_tassi(S, n, i, j): return S*i + S/sn(n, j)

M = lambda x: x/P/12            # nominale convertibile mensilmente -> mensile
F = {
 '01': (lambda n: fr_debito(n[0], 12*n[2], n[1]/P, n[3])),
 '02': (lambda n: fr_qcap(n[0], 12*n[2], n[1]/P, n[3])),
 '03': (lambda n: fr_qint(n[0], 12*n[2], M(n[1]), n[3])),
 '04': (lambda n: fr_debito(n[0], 6*n[2], eq(n[1]/P, 6), n[3])),
 '05': (lambda n: fr_qcap(n[0], 2*n[2], eq(n[1]/P, 2), n[3])),
 '06': (lambda n: fr_qint(n[0], 4*n[2], eq(n[1]/P, 4), n[3])),
 '07': (lambda n: it_rata(n[0], 12*n[2], n[1]/P, n[3])),
 '08': (lambda n: it_debito(n[0], 12*n[2], n[3])),
 '09': (lambda n: it_qint(n[0], 12*n[2], n[1]/P, n[3])),
 '10': (lambda n: it_rata(n[0], 2*n[2], eq(n[1]/P, 2), n[3])),
 '11': (lambda n: it_debito(n[0], 4*n[2], n[3])),
 '12': (lambda n: it_qint(n[0], 6*n[2], eq(n[1]/P, 6), n[3])),
 '13': (lambda n: due_tassi(n[0], 12*n[1], n[2]/P, M(n[3]))),
 '14': (lambda n: due_tassi(n[0], 12*n[1], M(n[2]), M(n[3])) - fr_rata(n[0], 12*n[1], M(n[4]))),
 '15': (lambda n: due_tassi(n[0], 12*n[1], M(n[2]), M(n[3]))),
 '16': (lambda n: due_tassi(n[0], 12*n[1], eq(n[2]/P, 12), eq(n[3]/P, 12))),
 '17': (lambda n: due_tassi(n[0], 12*n[1], eq(n[2]/P, 12), eq(n[3]/P, 12)) - fr_rata(n[0], 12*n[1], eq(n[4]/P, 12))),
 '18': (lambda n: fr_rata(fr_debito(n[0], 12*n[2], M(n[1]), n[3]), 12*n[2]-n[3], M(n[4]))),
 '19': (lambda n: primo_n(lambda m: n[4]*an(m, M(n[1])) >= fr_debito(n[0], 12*n[2], M(n[1]), n[3]))),
 '21': (lambda n: fr_debito(n[0], 12*n[2], M(n[1]), n[3])),
 '22': (lambda n: fr_qcap(n[0], 12*n[2], M(n[1]), n[3])),
 '23': (lambda n: fr_qint(n[0], 12*n[2], M(n[1]), n[3])),
 '24': (lambda n: fr_debito(n[0], 6*n[2], eq(n[1]/P, 6), n[3])),
 '25': (lambda n: fr_qcap(n[0], 2*n[2], eq(n[1]/P, 2), n[3])),
 '26': (lambda n: fr_qint(n[0], 4*n[2], eq(n[1]/P, 4), n[3])),
 '27': (lambda n: it_rata(n[0], 12*n[2], M(n[1]), n[3])),
 '28': (lambda n: it_debito(n[0], 12*n[2], n[3])),
 '29': (lambda n: it_qint(n[0], 12*n[2], M(n[1]), n[3])),
 '30': (lambda n: it_rata(n[0], 2*n[2], eq(n[1]/P, 2), n[3])),
 '31': (lambda n: it_debito(n[0], 4*n[2], n[3])),
 '32': (lambda n: it_qint(n[0], 6*n[2], eq(n[1]/P, 6), n[3])),
 '33': (lambda n: due_tassi(n[0], 12*n[1], M(n[2]), M(n[3]))),
 '34': (lambda n: due_tassi(n[0], 12*n[1], M(n[2]), M(n[3])) - fr_rata(n[0], 12*n[1], M(n[4]))),
 '35': (lambda n: due_tassi(n[0], 12*n[1], M(n[2]), M(n[3]))),
 '36': (lambda n: due_tassi(n[0], 12*n[1], eq(n[2]/P, 12), eq(n[3]/P, 12))),
 '37': (lambda n: due_tassi(n[0], 12*n[1], eq(n[2]/P, 12), eq(n[3]/P, 12)) - fr_rata(n[0], 12*n[1], eq(n[4]/P, 12))),
 '38': (lambda n: fr_rata(fr_debito(n[0], 12*n[2], M(n[1]), n[3]), 12*n[2]-n[3], M(n[4]))),
 '39': (lambda n: primo_n(lambda m: n[4]*an(m, M(n[1])) >= fr_debito(n[0], 12*n[2], M(n[1]), n[3]))),
 '40': (lambda n: fr_rata(n[0], 12*n[2], M(n[3])) - n[0]*M(n[3])),
}
for nome, f in F.items():
    n = numeri(dati[nome][0])
    controlla(nome, f(n), 0, 'eur', dati, nota=str([float(x) for x in n]))
stampa()
