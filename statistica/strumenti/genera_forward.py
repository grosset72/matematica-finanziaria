"""Genera 50 domande Moodle (shortanswer) sui tassi forward f(s,t).

Regime composto: (1+i_s)^s (1+f)^(t-s) = (1+i_t)^t.
Ogni risposta (in %, 2 decimali) e' verificata in tre modi:
  1. Decimal a 60 cifre;
  2. verifica razionale esatta (Fraction) che il valore esatto cade
     nell'intervallo [v-0,005%, v+0,005%) della risposta v;
  3. calcoli "da studente" con arrotondamenti intermedi a 5, 6 e 8 decimali
     e con tre procedure diverse: devono dare tutti la stessa risposta.
Si scartano i casi vicini al confine di arrotondamento e le risposte che
finiscono con 0 (per esempio 3,60, che uno studente potrebbe scrivere 3,6).
"""
import random, sys, json
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 60
random.seed(20261126)

N = 50
PAIRS = [(1, 2), (1, 3), (1, 4), (1, 5), (2, 3), (2, 4), (2, 5), (3, 4), (3, 5), (4, 5)]
MARGIN = Decimal('0.15')   # distanza minima dal confine, in unita' di 0,01% (= 0,0015%)


def forward_decimal(r, s, t):
    i = [Decimal(x) / 100 for x in r]
    ratio = (1 + i[t - 1]) ** t / (1 + i[s - 1]) ** s
    f = ratio ** (Decimal(1) / (t - s)) - 1
    return f * 100          # in percentuale


def rnd2(x):
    """Arrotondamento commerciale (half up) a 2 decimali di un Decimal in %."""
    return x.quantize(Decimal('0.01'), rounding='ROUND_HALF_UP')


def exact_check(r, s, t, v):
    """Verifica razionale: (1+lo)^n <= (1+i_t)^t/(1+i_s)^s < (1+hi)^n."""
    i = [Fraction(Decimal(x)) / 100 for x in r]
    ratio = (1 + i[t - 1]) ** t / (1 + i[s - 1]) ** s
    n = t - s
    lo = 1 + (Fraction(Decimal(v)) - Fraction(1, 200)) / 100
    hi = 1 + (Fraction(Decimal(v)) + Fraction(1, 200)) / 100
    return lo ** n <= ratio < hi ** n


def student_paths(r, s, t):
    """Calcoli in virgola mobile con arrotondamenti intermedi a d decimali."""
    out = set()
    for d in (5, 6, 8):
        R = lambda x: round(x, d)
        i = [float(x) / 100 for x in r]
        # (a) montanti, rapporto, radice
        a = R(R((1 + i[t - 1]) ** t) / R((1 + i[s - 1]) ** s))
        fa = R(a ** (1 / (t - s))) - 1
        # (b) fattori di sconto v(t) = (1+i)^-t
        vs, vt = R((1 + i[s - 1]) ** -s), R((1 + i[t - 1]) ** -t)
        fb = R(R(vs / vt) ** (1 / (t - s))) - 1
        # (c) logaritmi
        import math
        fc = math.exp(R((t * math.log(1 + i[t - 1]) - s * math.log(1 + i[s - 1])) / (t - s))) - 1
        for f in (fa, fb, fc):
            out.add(str(rnd2(Decimal(repr(f * 100)))))
    return out


def random_curve():
    """Curva crescente: tassi multipli di 0,05%, tra 0,50% e 5,00%."""
    while True:
        start = random.randint(10, 60) * 5          # 0,50%..3,00% in centesimi di punto
        steps = [random.randint(1, 12) * 5 for _ in range(4)]   # 0,05%..0,60%
        r = [start]
        for st in steps:
            r.append(r[-1] + st)
        if r[-1] <= 500:
            return tuple('%d.%02d' % divmod(x, 100) for x in r)


questions, seen = [], set()
order = [PAIRS[k % len(PAIRS)] for k in range(N)]
random.shuffle(order)
for s, t in order:
    while True:
        r = random_curve()
        # tabelle tutte diverse, e niente coppie (i_s, i_t) ripetute per la stessa (s,t)
        if r in seen or (s, t, r[s - 1], r[t - 1]) in seen:
            continue
        f = forward_decimal(r, s, t)
        v = rnd2(f)
        frac = (f * 100) - (f * 100).to_integral_value(rounding='ROUND_FLOOR')   # parte dopo la 2a cifra
        if abs(frac - Decimal('0.5')) < MARGIN:     # unico confine: ...,xx5
            continue
        if str(v).endswith('0'):
            continue
        assert exact_check(r, s, t, v), (r, s, t, v)
        paths = student_paths(r, s, t)
        if paths != {str(v)}:
            continue
        seen.add(r)
        seen.add((s, t, r[s - 1], r[t - 1]))
        questions.append({'rates': r, 's': s, 't': t, 'exact': str(f)[:12], 'answer': str(v)})
        break

json.dump(questions, open(sys.argv[1], 'w'), indent=1)
print(len(questions), 'domande')
