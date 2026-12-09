"""Verifica indipendente del quiz 02_Rendite: ricava i dati dal testo e ricalcola.
Rendita differita e anticipata: prima rata alla fine del differimento.

Uso, dalla cartella economia/:
    python3 strumenti/verifica_03_rendite.py 03*/esercizi/*.xml
"""
import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from comune import *
dati = leggi(sys.argv[1])
P = D(100)
F = {
 # montante posticipato, nominale convertibile: r = j/k
 '01': (lambda n: n[0]*sn(n[1], n[2]/P/2), 0, 'eur'),                    # R, n semestri, j
 '02': (lambda n: n[1]/sn(4*n[0], n[2]/P/4), 0, 'eur'),                  # anni, M, j trim
 '03': (lambda n: primo_n(lambda m: n[1]*sn(m, n[2]/P/12) > n[0]), 0, 'eur'),  # M, R, j mens
 '04': (lambda n: n[0]*sn(n[1], eq(n[2]/P, 12)), 0, 'eur'),              # R, mesi, i
 '05': (lambda n: n[1]/sn(6*n[0], eq(n[2]/P, 6)), 0, 'eur'),             # anni, M, i  (bimestrale)
 '06': (lambda n: primo_n(lambda m: n[1]*sn(m, eq(n[2]/P, 4)) > n[0]), 0, 'eur'),
 '07': (lambda n: n[0]*an(12*n[1], n[2]/P/12), 0, 'eur'),                # R, anni, j mens
 '08': (lambda n: n[2]/an(4*n[0], n[1]/P/4), 0, 'eur'),                  # anni, j, VA
 '09': (lambda n: primo_n(lambda m: n[0]*an(m, n[1]/P/2) > n[2]), 0, 'eur'),   # R, j, VA
 '10': (lambda n: n[0]*an(12*n[1], eq(n[2]/P, 12)), 0, 'eur'),
 '11': (lambda n: n[2]/an(3*n[0], eq(n[1]/P, 3)), 0, 'eur'),
 '12': (lambda n: primo_n(lambda m: n[0]*an(m, eq(n[1]/P, 12)) > n[2]), 0, 'eur'),
 '13': (lambda n: n[0]/(n[1]/P/6), 0, 'eur'),                            # perpetua
 '14': (lambda n: n[1]*(n[0]/P/6), 0, 'eur'),                            # j, VA
 '15': (lambda n: 2*n[0]/n[1], 2, 'pct'),                                # R, VA
 '16': (lambda n: n[0]/(n[1]/P/12)*pw(1+n[1]/P/12, -12), 0, 'eur'),      # differita 1 anno, posticipata
 '17': (lambda n: n[2]*(n[1]/P/6)*pw(1+n[1]/P/6, n[0]/2-1), 0, 'eur'),   # differita 14 mesi, anticipata: prima rata a 14 mesi
 '18': (lambda n: bisezione(lambda i: n[0]*an(n[1], i)-n[2], D('1e-9'), D(1)), 2, 'pct'),
 '19': (lambda n: bisezione(lambda i: n[0]*sn(n[1], i)-n[2], D('1e-9'), D(1)), 2, 'pct'),
 '20': (lambda n: n[0]*an(n[1], n[2]/P/12)*(1+n[2]/P/12), 0, 'eur'),     # anticipata
 '21': (lambda n: n[0]*sn(n[1], n[2]/P/2), 0, 'eur'),
 '22': (lambda n: n[1]/sn(4*n[0], n[2]/P/4), 0, 'eur'),
 '23': (lambda n: primo_n(lambda m: n[1]*sn(m, n[2]/P/12) > n[0]), 0, 'eur'),
 '24': (lambda n: n[0]*sn(n[1], eq(n[2]/P, 12)), 0, 'eur'),
 '25': (lambda n: n[1]/sn(6*n[0], eq(n[2]/P, 6)), 0, 'eur'),
 '26': (lambda n: primo_n(lambda m: n[1]*sn(m, eq(n[2]/P, 4)) > n[0]), 0, 'eur'),
 '27': (lambda n: n[0]*an(12*n[1], n[2]/P/12), 0, 'eur'),
 '28': (lambda n: n[2]/an(4*n[0], n[1]/P/4), 0, 'eur'),
 '29': (lambda n: primo_n(lambda m: n[0]*an(m, n[1]/P/2) > n[2]), 0, 'eur'),
 '30': (lambda n: n[0]*an(12*n[1], eq(n[2]/P, 12)), 0, 'eur'),
 '31': (lambda n: n[2]/an(3*n[0], eq(n[1]/P, 3)), 0, 'eur'),
 '32': (lambda n: primo_n(lambda m: n[0]*an(m, eq(n[1]/P, 12)) > n[2]), 0, 'eur'),
 '33': (lambda n: n[0]/(n[1]/P/6), 0, 'eur'),
 '34': (lambda n: n[1]*(n[0]/P/6), 0, 'eur'),
 '35': (lambda n: 2*n[0]/n[1], 2, 'pct'),
 '36': (lambda n: n[0]/(n[1]/P/12)*pw(1+n[1]/P/12, -12), 0, 'eur'),
 '37': (lambda n: n[2]*(n[1]/P/6)*pw(1+n[1]/P/6, n[0]/2-1), 0, 'eur'),
 '38': (lambda n: bisezione(lambda i: n[0]*an(n[1], i)-n[2], D('1e-9'), D(1)), 2, 'pct'),
 '39': (lambda n: bisezione(lambda i: n[0]*sn(n[1], i)-n[2], D('1e-9'), D(1)), 2, 'pct'),
 '40': (lambda n: n[0]*an(n[1], n[2]/P/12)*(1+n[2]/P/12), 0, 'eur'),
}
for nome, (f, dec, sc) in F.items():
    n = numeri(dati[nome][0])
    controlla(nome, f(n), dec, sc, dati, nota=str([float(x) for x in n]))
stampa()
# controllo della convenzione per le differite anticipate: prima rata un periodo dopo
for nome in ('17', '37'):
    n = numeri(dati[nome][0])
    print(nome, 'convenzione alternativa (prima rata un bimestre dopo la fine del differimento):',
          fmt(n[2]*(n[1]/P/6)*pw(1+n[1]/P/6, n[0]/2), 0))
# durate: valori ai due interi vicini
for nome, kind in (('03','s'),('06','s'),('09','a'),('12','a'),('23','s'),('26','s'),('29','a'),('32','a')):
    print(nome, 'durata', dati[nome][1])
