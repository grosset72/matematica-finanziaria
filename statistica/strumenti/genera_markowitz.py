"""Genera 55 domande Moodle: rendimento atteso del portafoglio di minima varianza
(4 titoli, vendite allo scoperto ammesse, somma dei pesi = 1).

w = S^-1 1 / (1' S^-1 1),  E[R] = mu' w.   Calcolo esatto con Fraction.
Filtri:
  - S definita positiva (minori principali > 0);
  - E[R] in % a distanza >= 0,0015 punti dal confine di arrotondamento x,xx5;
  - risposta che non finisce con 0;
  - stessa risposta anche con pesi arrotondati a 4 decimali, con e senza
    l'ultimo peso ricavato come 1 - somma degli altri;
  - stessa risposta con un calcolo in virgola mobile (come in Excel).
"""
import random, json, sys
from fractions import Fraction as F

random.seed(20261127)
N = 55
IDX = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


def solve(A, b):
    n = len(A)
    M = [list(row) + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                k = M[r][c] / M[c][c]
                M[r] = [a - k * bb for a, bb in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def det(A):
    A = [list(r) for r in A]
    n, d = len(A), F(1)
    for c in range(n):
        p = next((r for r in range(c, n) if A[r][c] != 0), None)
        if p is None:
            return F(0)
        if p != c:
            A[c], A[p] = A[p], A[c]
            d = -d
        d *= A[c][c]
        for r in range(c + 1, n):
            k = A[r][c] / A[c][c]
            A[r] = [a - k * bb for a, bb in zip(A[r], A[c])]
    return d


def cov(sig, rho):
    s = [F(x, 100) for x in sig]
    R = [[F(1) if i == j else F(0) for j in range(4)] for i in range(4)]
    for (i, j), r in zip(IDX, rho):
        R[i][j] = R[j][i] = F(r, 100)
    return [[R[i][j] * s[i] * s[j] for j in range(4)] for i in range(4)]


def gmv(mu, sig, rho):
    S = cov(sig, rho)
    z = solve(S, [F(1)] * 4)
    w = [x / sum(z) for x in z]
    m = [F(x, 100) for x in mu]
    return S, w, sum(a * b for a, b in zip(w, m)) * 100       # in %


def round2(x):          # x Fraction in %, half up a 2 decimali -> stringa "6,69"
    c = (x * 100 + F(1, 2)).__floor__()
    return '%d,%02d' % divmod(c, 100)


def float_gmv(mu, sig, rho):
    s = [x / 100 for x in sig]
    S = [[(1.0 if i == j else 0.0) for j in range(4)] for i in range(4)]
    for (i, j), r in zip(IDX, rho):
        S[i][j] = S[j][i] = r / 100
    S = [[S[i][j] * s[i] * s[j] for j in range(4)] for i in range(4)]
    # Gauss in float
    M = [row[:] + [1.0] for row in S]
    for c in range(4):
        for r in range(4):
            if r != c:
                k = M[r][c] / M[c][c]
                M[r] = [a - k * b for a, b in zip(M[r], M[c])]
    z = [M[i][4] / M[i][i] for i in range(4)]
    w = [x / sum(z) for x in z]
    return sum(a * b / 100 for a, b in zip(w, mu)) * 100


def random_data():
    mu = sorted(random.sample(range(1, 16), 4))                 # 1%..15%, distinti
    sig = sorted(random.sample(range(5, 31), 4))                # 5%..30%, distinti
    rho = [random.choice(range(-20, 45, 5)) for _ in range(6)]  # -20%..40%
    return tuple(mu), tuple(sig), tuple(rho)


questions, seen = [], set()
tries = 0
while len(questions) < N:
    tries += 1
    mu, sig, rho = random_data()
    if (mu, sig, rho) in seen or (sig, rho) in seen:
        continue
    S = cov(sig, rho)
    if not all(det([r[:k] for r in S[:k]]) > 0 for k in range(1, 5)):
        continue
    _, w, m = gmv(mu, sig, rho)
    ans = round2(m)
    if ans.endswith('0'):
        continue
    frac = m * 100 - (m * 100).__floor__()
    if abs(frac - F(1, 2)) < F(15, 100):
        continue
    mus = [F(x, 100) for x in mu]
    ok = True
    for d in (4,):
        wr = [F(round(x, d)) for x in w]
        wr2 = wr[:3] + [1 - sum(wr[:3])]
        for ww in (wr, wr2):
            if round2(sum(a * b for a, b in zip(ww, mus)) * 100) != ans:
                ok = False
    if round2(F(float_gmv(mu, sig, rho))) != ans:
        ok = False
    if not ok:
        continue
    seen.add((mu, sig, rho)); seen.add((sig, rho))
    questions.append({'mu': mu, 'sigma': sig, 'rho': rho, 'answer': ans,
                      'exact': float(m), 'weights': [float(x) for x in w]})

json.dump(questions, open(sys.argv[1], 'w'), indent=1)
print(len(questions), 'domande;', tries, 'tentativi')
