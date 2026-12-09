"""Verifica indipendente del quiz 01_Leggi_capitalizzazione: ricava i dati dal testo
e ricalcola ogni risposta in modo esatto.

Uso, dalla cartella economia/:
    python3 strumenti/verifica_02_leggi.py 02*/esercizi/*.xml
"""
import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from comune import *
dati = leggi(sys.argv[1])
P = D(100)
# Per ogni domanda: (formula sui numeri del testo, decimali, scala)
# n = numeri del testo nell'ordine; tassi in % divisi per 100.
F = {
 '01': (lambda n: n[0]*(1+n[1]*n[2]/P), 0, 'eur'),                 # C, t, i
 '02': (lambda n: n[0]/(1+n[2]*n[1]/P), 0, 'eur'),                 # M, i, t
 '03': (lambda n: (n[1]/n[2]-1)/n[0], 2, 'pct'),                   # t, M, C
 '04': (lambda n: (n[1]/n[0]-1)/(n[2]/P), 2, 'num'),               # C, M, i
 '05': (lambda n: n[0]*pw(1+n[2]/P, n[1]), 0, 'eur'),
 '06': (lambda n: n[0]/pw(1+n[1]/P, n[2]), 0, 'eur'),
 '07': (lambda n: pw(n[1]/n[2], 1/n[0])-1, 2, 'pct'),
 '08': (lambda n: ln(n[1]/n[0])/ln(1+n[2]/P), 2, 'num'),
 '09': (lambda n: n[0]*n[1]*n[2]/P, 0, 'eur'),
 '10': (lambda n: n[0]/(n[1]*n[2]/P), 0, 'eur'),
 '11': (lambda n: n[2]/(n[0]*n[1]), 2, 'pct'),
 '12': (lambda n: n[2]/(n[0]*n[1]/P), 2, 'num'),
 '13': (lambda n: n[0]/P/2, 2, 'pct'),
 '14': (lambda n: n[0]/P*6, 2, 'pct'),
 '15': (lambda n: pw(1+n[0]/P, D(1)/2)-1, 2, 'pct'),
 '16': (lambda n: pw(1+n[0]/P, 12)-1, 2, 'pct'),
 '17': (lambda n: n[2]*pw(1+n[1]/P/3, n[0]/4), 0, 'eur'),          # quadrimestrale
 '18': (lambda n: n[0]/pw(1+n[2]/P/6, n[1]/2), 0, 'eur'),          # "bimensilmente" letto come bimestrale
 '19': (lambda n: 4*(pw(n[0]/n[2], 3/n[1])-1), 2, 'pct'),          # trimestrale
 '20': (lambda n: n[2]*pw(1+n[1]/P/3, 4)*(1+D('0.5')*n[1]/P/3), 0, 'eur'),  # 18 mesi = 4,5 quadrimestri
 '21': (lambda n: n[0]*(1+n[1]*n[2]/P), 0, 'eur'),
 '22': (lambda n: n[0]/(1+n[2]*n[1]/P), 0, 'eur'),
 '23': (lambda n: (n[1]/n[2]-1)/n[0], 2, 'pct'),
 '24': (lambda n: (n[1]/n[0]-1)/(n[2]/P), 2, 'num'),
 '25': (lambda n: n[0]*pw(1+n[2]/P, n[1]), 0, 'eur'),
 '26': (lambda n: n[0]/pw(1+n[1]/P, n[2]), 0, 'eur'),
 '27': (lambda n: pw(n[1]/n[2], 1/n[0])-1, 2, 'pct'),
 '28': (lambda n: ln(n[1]/n[0])/ln(1+n[2]/P), 2, 'num'),
 '29': (lambda n: n[0]*n[1]*n[2]/P, 0, 'eur'),
 '30': (lambda n: n[0]/(n[1]*n[2]/P), 0, 'eur'),
 '31': (lambda n: n[2]/(n[0]*n[1]), 2, 'pct'),
 '32': (lambda n: n[2]/(n[0]*n[1]/P), 2, 'num'),
 '33': (lambda n: n[0]/P/3, 2, 'pct'),
 '34': (lambda n: n[0]/P*4, 2, 'pct'),
 '35': (lambda n: pw(1+n[0]/P, D(1)/3)-1, 2, 'pct'),
 '36': (lambda n: pw(1+n[0]/P, 3)-1, 2, 'pct'),
 '37': (lambda n: n[2]*pw(1+n[1]/P/6, n[0]/2), 0, 'eur'),          # bimestrale
 '38': (lambda n: n[0]/pw(1+n[2]/P/6, n[1]/2), 0, 'eur'),          # "bimensilmente" letto come bimestrale
 '39': (lambda n: 2*(pw(n[0]/n[2], 6/n[1])-1), 2, 'pct'),          # semestrale
 '40': (lambda n: n[2]*pw(1+n[1]/P/6, 6)*(1+D('0.5')*n[1]/P/6), 0, 'eur'),  # 13 mesi = 6,5 bimestri
}
for nome, (f, dec, sc) in F.items():
    n = numeri(dati[nome][0])
    controlla(nome, f(n), dec, sc, dati, nota=str([float(x) for x in n]))
stampa()
