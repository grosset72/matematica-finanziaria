"""Genera 34 domande Moodle (shortanswer) sugli interest rate swap a 5 anni:
con le 16 originali si arriva a 50, circa 7 per tipo.

Chi sottoscrive paga il fisso e riceve il variabile; flussi annui posticipati.
Struttura spot i(1..5) in regime composto, v_k = (1+i_k)^-k,
forward f_k = (1+i_k)^k / (1+i_{k-1})^(k-1) - 1,
valore V = sum_k N_k (f_k - c_k) v_k.

Sette tipi, come le 16 domande originali:
  fisso          nozionale costante, tasso fisso costante: V all'Euro
  crescente      nozionale costante, tasso fisso crescente: V
  equilibrio     nozionale costante: tasso fisso che annulla V (in %)
  amm_fisso      nozionale decrescente, tasso fisso costante: V
  amm_equil      nozionale decrescente: tasso fisso che annulla V
  amm_crescente  nozionale decrescente, tasso fisso crescente: V
  spot5          nozionale costante, tasso fisso costante: i(5) che annulla V (in %)

Calcolo esatto con Fraction; per i(5) si verifica in modo razionale che la
radice cada nell'intervallo di arrotondamento della risposta.
Filtri:
  - valore esatto a distanza >= 0,15 unita' dell'ultima cifra dal confine di
    arrotondamento (0,15 Euro; 0,0015 punti percentuali);
  - risposte in % che non finiscono con 0; risposte in Euro diverse da 0;
  - stessa risposta con un calcolo in virgola mobile (come in un foglio di calcolo);
  - curve tutte diverse tra loro e da quelle delle domande originali.
Gli arrotondamenti intermedi non si controllano: all'esame si usa un foglio di calcolo.

Uso: python3 genera_swap.py out.json
"""
import json, math, random, sys
from decimal import Decimal, getcontext, ROUND_FLOOR
from fractions import Fraction as F

getcontext().prec = 60
random.seed(20261128)

TIPI = [('fisso', 3), ('crescente', 5), ('equilibrio', 5), ('amm_fisso', 5),
        ('amm_equil', 5), ('amm_crescente', 5), ('spot5', 6)]
NOZIONALI = [100000, 120000, 150000, 200000, 250000]
QUOTE = [10000, 15000, 20000, 25000, 30000, 40000, 50000]   # riduzione annua del nozionale
INCREMENTI = [20, 25, 30, 40, 50]                           # punti base
MARGINE = F(15, 100)
# tabelle delle domande originali (punti base; None = i(5) incognito)
USATE = {(400, 425, 475, 500, 525), (200, 225, 250, 275, 300), (200, 250, 270, 290, 300),
         (200, 225, 250, 275, 325), (200, 250, 270, 290, 295), (210, 250, 270, 290, 290),
         (200, 250, 270, 290, 350), (200, 250, 270, 290, None)}


def bp(x):
    return F(x, 10000)


def sconti(r):
    return [(1 + bp(x)) ** -(k + 1) for k, x in enumerate(r)]


def forward(v):
    w = [F(1)] + v
    return [w[k] / w[k + 1] - 1 for k in range(5)]


def valore(N, c, r):
    v = sconti(r)
    f = forward(v)
    return sum(N[k] * (f[k] - bp(c[k])) * v[k] for k in range(5))


def equilibrio(N, r):
    v = sconti(r)
    f = forward(v)
    return sum(N[k] * f[k] * v[k] for k in range(5)) / sum(N[k] * v[k] for k in range(5))


def montanti_float(r):
    m = [(1 + x / 10000) ** (k + 1) for k, x in enumerate(r)]
    f = [m[0] - 1] + [m[k] / m[k - 1] - 1 for k in range(1, 5)]
    return m, f


def valore_float(N, c, r):
    m, f = montanti_float(r)
    return sum(float(N[k]) * (f[k] - c[k] / 10000) / m[k] for k in range(5))


def equilibrio_float(N, r):
    m, f = montanti_float(r)
    return (sum(float(N[k]) * f[k] / m[k] for k in range(5))
            / sum(float(N[k]) / m[k] for k in range(5)))


def euro(x):
    """Fraction -> (risposta all'Euro, margine rispettato)."""
    s = str(math.floor(x + F(1, 2)))
    frac = x - math.floor(x)
    return s, abs(frac - F(1, 2)) >= MARGINE and s not in ('0', '-0')


def pct(x):
    """Tasso (Fraction, es. 0.0297) -> ('2,97', margine rispettato e niente 0 finale)."""
    y = x * 10000
    s = '%d,%02d' % divmod(math.floor(y + F(1, 2)), 100)
    frac = y - math.floor(y)
    return s, abs(frac - F(1, 2)) >= MARGINE and not s.endswith('0')


def curva():
    """Curva crescente: 1,00%..4,00% il primo anno, poi +0,05%..+0,50% ogni anno, al massimo 6%."""
    while True:
        r = [random.randint(20, 80) * 5]
        for _ in range(4):
            r.append(r[-1] + random.randint(1, 10) * 5)
        if r[-1] <= 600:
            return tuple(r)


def spot5(c_bp, r4):
    """Fattore di sconto v5 che annulla V (nozionale costante) e i(5) in Decimal."""
    c = bp(c_bp)
    S4 = sum(sconti(r4))
    v5 = (1 - c * S4) / (1 + c)
    i5 = (Decimal(v5.denominator) / Decimal(v5.numerator)) ** (Decimal(1) / 5) - 1
    return v5, i5


def spot5_float(c_bp, r4):
    c = c_bp / 10000
    S4 = sum((1 + x / 10000) ** -(k + 1) for k, x in enumerate(r4))
    return ((1 - c * S4) / (1 + c)) ** (-1 / 5) - 1


domande, tentativi = [], 0
for tipo, n in TIPI:
    fatte = 0
    while fatte < n:
        tentativi += 1
        r = curva()
        N0 = random.choice(NOZIONALI)
        if tipo.startswith('amm'):
            D = random.choice([d for d in QUOTE if 5 * d <= N0])
        else:
            D = 0
        N = [F(N0 - k * D) for k in range(5)]
        tab = r[:4] + (None,) if tipo == 'spot5' else r
        if tab in USATE:
            continue
        q = {'tipo': tipo, 'N0': N0, 'D': D, 'curva': list(tab)}

        if tipo in ('fisso', 'amm_fisso', 'crescente', 'amm_crescente'):
            if tipo.endswith('fisso'):
                cstar = equilibrio(N, r) * 10000
                c0 = 5 * round(cstar / 5) + 5 * random.randint(-20, 20)
                c = [c0] * 5
            else:
                b, d = random.randint(2, 14) * 25, random.choice(INCREMENTI)
                c = [b + k * d for k in range(5)]
            if c[0] < 50:
                continue
            V = valore(N, c, r)
            if tipo.endswith('crescente') and abs(V) > F(N0) * F(5, 100):
                continue
            ans, ok = euro(V)
            if not ok or euro(F(valore_float(N, c, r)))[0] != ans:
                continue
            q.update(c=c, answer=ans, exact='%.6f' % float(V))

        elif tipo in ('equilibrio', 'amm_equil'):
            x = equilibrio(N, r)
            ans, ok = pct(x)
            if not ok or pct(F(equilibrio_float(N, r)))[0] != ans:
                continue
            q.update(c=None, answer=ans, exact='%.6f' % float(x * 100))

        else:  # spot5
            cstar = equilibrio(N, r) * 10000
            c0 = 5 * round(cstar / 5) + 5 * random.randint(-2, 2)
            v5, i5 = spot5(c0, r[:4])
            if v5 <= 0:
                continue
            y = i5 * 10000                                    # centesimi di punto
            if not (r[3] + 5 < y <= r[3] + 80):               # curva crescente e plausibile
                continue
            frac = y - y.to_integral_value(rounding=ROUND_FLOOR)
            if abs(frac - Decimal('0.5')) < Decimal('0.15'):
                continue
            k = int((y + Decimal('0.5')).to_integral_value(rounding=ROUND_FLOOR))
            ans = '%d,%02d' % divmod(k, 100)
            if ans.endswith('0'):
                continue
            # verifica razionale: (1+lo)^5 <= 1/v5 < (1+hi)^5
            lo, hi = 1 + F(2 * k - 1, 20000), 1 + F(2 * k + 1, 20000)
            assert lo ** 5 <= 1 / v5 < hi ** 5, (r, c0)
            if pct(F(spot5_float(c0, r[:4])))[0] != ans:
                continue
            q.update(c=[c0] * 5, answer=ans, exact='%.6f' % float(i5 * 100))

        USATE.add(tab)
        domande.append(q)
        fatte += 1

json.dump(domande, open(sys.argv[1], 'w'), indent=1)
print(len(domande), 'domande;', tentativi, 'tentativi')
