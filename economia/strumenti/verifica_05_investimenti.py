"""Verifica indipendente del quiz 04_Valutazione_investimenti: ricava i dati dal testo
e ricalcola. Periodo di recupero con interpolazione lineare tra le date dei flussi.

Uso, dalla cartella economia/:
    python3 strumenti/verifica_05_investimenti.py 05*/excel/*.xml
"""
import sys, re; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from comune import *
dati = leggi(sys.argv[1])
P = D(100)

def tabella(testo):
    """Flussi (t, importo) dalla tabella; numeri del testo prima della tabella."""
    fl = [(D(t), D(v.replace('.', '').replace('+', ''))) for t, v in
          re.findall(r'(\d+)\s*\|\s*\|\s*([+-][\d.]+)\s*Euro', testo)]
    pre = numeri(testo.split('tempo (anni)')[0])
    return fl, pre

def van(fl, sconto): return sum(v*sconto(t) for t, v in fl)
def tir(fl): return bisezione(lambda i: van(fl, lambda t: pw(1+i, -t)), D('-0.99'), D(2))
def ip(fl, sconto):
    """Indice di profitto: valore attuale delle entrate / uscita iniziale."""
    return sum(v*sconto(t) for t, v in fl if v > 0) / -sum(v*sconto(t) for t, v in fl if v < 0)
def recupero(fl, sconto):
    """Periodo di recupero con interpolazione lineare tra le date dei flussi."""
    cum = D(0); prec_t = D(0)
    for t, v in fl:
        x = v*sconto(t)
        if cum < 0 and cum + x >= 0:
            return prec_t + (t-prec_t)*(-cum)/x
        cum += x; prec_t = t
def comp(i): return lambda t: pw(1+i, -t)
def spot(f): return lambda t: pw(1+f(t), -t)          # f(t): tasso spot per la scadenza t
def perpetua(C, R, anni=400): return [(D(0), -C)] + [(D(k), R) for k in range(1, anni)]

def q(nome):
    return dati[nome][0]
def flussi_testo(nome):
    """Domande 01/02/21/22: uscita iniziale e tre entrate a 1, 3, 7 anni."""
    n = numeri(q(nome))
    return [(D(0), -n[0]), (D(1), n[1]), (D(3), n[2]), (D(7), n[3])], n

R = {}
for nome in ('01', '21'):
    fl, n = flussi_testo(nome); R[nome] = (recupero(fl, lambda t: D(1)), 2, 'num', n)
for nome in ('02', '22'):
    fl, n = flussi_testo(nome); R[nome] = (recupero(fl, comp(n[4]/P)), 2, 'num', n)
for nome in ('03', '23'):
    n = numeri(q(nome)); R[nome] = (recupero(perpetua(n[0], n[1]), lambda t: D(1)), 2, 'num', n)
for nome in ('04', '24'):
    n = numeri(q(nome)); R[nome] = (recupero(perpetua(n[0], n[1]), comp(n[2]/P)), 2, 'num', n)
for nome in ('05', '25'):
    n = numeri(q(nome)); R[nome] = (n[0]/n[1], 0, 'eur', n)          # rata = C / periodo di recupero
for nome in ('06', '07', '26'):
    fl, pre = tabella(q(nome)); R[nome] = (tir(fl), 2, 'pct', fl)
for nome in ('08', '28'):
    n = numeri(q(nome)); fl = [(D(0), -n[0])] + [(D(k), n[1]) for k in range(1, int(n[2])+1)]
    R[nome] = (tir(fl), 2, 'pct', n)
n = numeri(q('27')); R['27'] = (tir([(D(0), -n[0])] + [(D(k), n[1]) for k in range(1, int(n[2])+1)]), 2, 'pct', n)
for nome in ('09', '29'):
    n = numeri(q(nome))   # C, R; prima rata a t=2: R/(i(1+i)) = C
    R[nome] = (bisezione(lambda i: n[1]/(i*(1+i)) - n[0], D('1e-6'), D(1)), 2, 'pct', n)
for nome in ('10', '11', '30', '31'):
    fl, pre = tabella(q(nome)); R[nome] = (van(fl, comp(pre[0]/P)), 0, 'eur', (pre, fl))
for nome in ('12', '32'):
    n = numeri(q(nome)); R[nome] = (n[1]*an(n[2], n[3]/P) - n[0], 0, 'eur', n)
for nome in ('13', '33'):
    n = numeri(q(nome)); i = n[2]/P; R[nome] = (n[1]/i/(1+i) - n[0], 0, 'eur', n)
for nome in ('14', '15', '34', '35'):
    fl, pre = tabella(q(nome)); R[nome] = (ip(fl, comp(pre[0]/P)), 2, 'num', (pre, fl))
# tassi spot a gradini
def gradini(soglie, tassi):
    def f(t):
        for s, r in zip(soglie, tassi):
            if t <= s: return r/P
        return tassi[-1]/P
    return f
for nome in ('16', '36'):
    fl, pre = tabella(q(nome)); f = gradini([2], [pre[0], pre[1]])
    R[nome] = (van(fl, spot(f)), 0, 'eur', (pre, fl))
for nome in ('17', '37'):
    fl, pre = tabella(q(nome)); f = gradini([2, 5], [pre[0], pre[1], pre[2]])
    R[nome] = (ip(fl, spot(f)), 2, 'num', (pre, fl))
for nome in ('18', '38'):
    fl, pre = tabella(q(nome)); f = gradini([2, 5], [pre[0], pre[1], pre[2]])
    R[nome] = (recupero(fl, spot(f)), 2, 'num', (pre, fl))
for nome in ('19', '39'):
    fl, pre = tabella(q(nome)); f = gradini([2, 6], [pre[0], pre[1], pre[2]])
    R[nome] = (van(fl, spot(f)), 0, 'eur', (pre, fl))
for nome in ('20', '40'):
    fl, pre = tabella(q(nome)); a, b = pre[0]/P, pre[1]/P
    R[nome] = (van(fl, spot(lambda t: a + b*(t-1))), 0, 'eur', (pre, fl))

for nome in sorted(R):
    v, dec, sc, info = R[nome]
    controlla(nome, v, dec, sc, dati)
stampa()
print()
for nome in sorted(R):
    print(nome, R[nome][3] if not isinstance(R[nome][3], tuple) else (R[nome][3][0], [(int(t), int(x)) for t, x in R[nome][3][1]]))
