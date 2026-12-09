"""Verifica indipendente delle domande sugli swap.

Rilegge l'XML, ricava i dati dal testo (nozionale, tasso fisso, curva spot) e
ricalcola ogni risposta con Decimal a 60 cifre, usando f_k v_k = v_{k-1} - v_k
(un calcolo diverso da quello di genera_swap.py). Controlla anche gli elenchi tra
parentesi, il formato delle risposte, la distanza dal confine di arrotondamento
e che le tabelle non si ripetano.

Uso: python3 verifica_swap.py file.xml [altro.xml ...]
"""
import html, re, sys
from decimal import Decimal as D, getcontext, ROUND_FLOOR

getcontext().prec = 60


def num(s):
    return D(s.replace('.', '').replace(',', '.'))


def floor(x):
    return x.to_integral_value(rounding=ROUND_FLOOR)


def sconti(i):
    return [D(1)] + [(1 + x) ** -(k + 1) for k, x in enumerate(i)]


def valore(N, c, i):
    v = sconti(i)
    return sum(N[k] * ((v[k] - v[k + 1]) - c[k] * v[k + 1]) for k in range(5))


def equilibrio(N, i):
    v = sconti(i)
    return (sum(N[k] * (v[k] - v[k + 1]) for k in range(5))
            / sum(N[k] * v[k + 1] for k in range(5)))


def radice_i5(N, c, i4):
    lo, hi = D(0), D('0.2')
    assert valore(N, c, i4 + [lo]) < 0 < valore(N, c, i4 + [hi])
    for _ in range(220):
        m = (lo + hi) / 2
        if valore(N, c, i4 + [m]) > 0:
            hi = m
        else:
            lo = m
    return lo


def controlla(testo, risposta):
    """-> (errori, avvisi, risposta ricalcolata, margine, chiave della tabella)"""
    t = html.unescape(re.sub(r'\s+', ' ', testo))
    errori, avvisi = [], []
    m = re.search(r'capitale di ([\d.]+) Euro che diminuisce di ([\d.]+) Euro ogni anno', t)
    if m:
        N0, Q = num(m[1]), num(m[2])
        N = [N0 - k * Q for k in range(5)]
        e = re.search(r'il nozionale è ([\d.]+) Euro il primo anno, ([\d.]+) Euro il secondo, '
                      r'([\d.]+) Euro il terzo', t)
        if not e or [num(g) for g in e.groups()] != N[:3]:
            errori.append('elenco dei nozionali incoerente')
        if N[4] <= 0:
            errori.append('nozionale non positivo')
    else:
        N = [num(re.search(r'nozionale di ([\d.]+) Euro', t)[1])] * 5
    m = re.search(r"tasso fisso (?:del |dell'|dello )([\d,]+)% incrementato (?:del |dell'|dello )([\d,]+)%", t)
    if m:
        b, d = num(m[1]) / 100, num(m[2]) / 100
        c = [b + k * d for k in range(5)]
        e = re.search(r'\(([\d,]+)% primo anno, ([\d,]+)% secondo anno, ([\d,]+)% terzo anno', t)
        if not e or [num(g) / 100 for g in e.groups()] != c[:3]:
            errori.append('elenco dei tassi fissi incoerente')
    else:
        m = re.search(r"tasso fisso (?:del |dell'|dello )([\d,]+)%", t)
        c = [num(m[1]) / 100] * 5 if m else None
    righe = re.findall(r'<td>\s*(\d)\s*</td>\s*<td>(.*?)</td>', t)
    if [int(a) for a, _ in righe] != [1, 2, 3, 4, 5]:
        return ['tabella non leggibile'], avvisi, None, None, None
    i = []
    for _, cel in righe:
        if 'i(5)' in cel:
            i.append(None)
            continue
        mm = re.fullmatch(r'(\d+,\d\d)%', cel.strip())
        if not mm:
            return [f'cella {cel!r}'], avvisi, None, None, None
        i.append(num(mm[1]) / 100)
    noti = [x for x in i if x is not None]
    if any(a >= b for a, b in zip(noti, noti[1:])):
        avvisi.append('curva non strettamente crescente')

    if i[4] is None:
        if c is None:
            return ['manca il tasso fisso'], avvisi, None, None, None
        x, pct = radice_i5(N, c, i[:4]) * 10000, True
        if x / 10000 <= i[3]:
            avvisi.append('i(5) non maggiore di i(4)')
    elif c is None:
        x, pct = equilibrio(N, i) * 10000, True
    else:
        x, pct = valore(N, c, i), False
    if pct:
        atteso = '%d,%02d' % divmod(int(floor(x + D('0.5'))), 100)
        if not re.fullmatch(r'\d+,\d\d', risposta):
            errori.append('formato della risposta')
        if risposta.endswith('0'):
            avvisi.append('risposta che finisce con 0')
    else:
        atteso = str(int(floor(x + D('0.5'))))
        if not re.fullmatch(r'-?\d+', risposta):
            errori.append('formato della risposta')
        if 'senza separatore delle migliaia' not in t:
            errori.append('manca «senza separatore delle migliaia»')
    margine = abs(x - floor(x) - D('0.5'))
    if margine < D('0.15'):
        avvisi.append('vicina al confine di arrotondamento')
    if risposta != atteso:
        errori.append(f'risposta {risposta}, ricalcolata {atteso}')
    return errori, avvisi, atteso, margine, tuple(i)


tot = ok = 0
tabelle = {}
for path in sys.argv[1:]:
    x = open(path, encoding='utf-8', newline='').read()
    blocchi = re.findall(r'<question type="shortanswer">(.*?)</question>', x, re.S)
    print(f'== {path.split("/")[-1]}: {len(blocchi)} domande')
    for bl in blocchi:
        nome = re.search(r'<name>\s*<text>([^<]+)</text>', bl)[1]
        testo = re.search(r'<!\[CDATA\[(.*?)\]\]>', bl, re.S)[1]
        risp = re.findall(r'<answer fraction="([\d.]+)"[^>]*>\s*<text>([^<]*)</text>', bl)
        if len(risp) != 1 or float(risp[0][0]) != 100:
            errori, avvisi, atteso, margine, chiave = ['serve una sola risposta al 100%'], [], None, None, None
            r = risp[0][1] if risp else ''
        else:
            r = risp[0][1]
            errori, avvisi, atteso, margine, chiave = controlla(testo, r)
        if chiave is not None:
            tabelle.setdefault(chiave, []).append(nome)
        tot += 1
        ok += not errori
        stato = 'OK' if not errori else 'ERRORE: ' + '; '.join(errori)
        extra = (' [' + '; '.join(avvisi) + ']') if avvisi else ''
        mg = f'{margine:.3f}' if margine is not None else '-'
        print(f'  {nome:8} {r:>7} {str(atteso):>7}  margine {mg}  {stato}{extra}')
doppie = [v for v in tabelle.values() if len(v) > 1]
for v in doppie:
    print('  tabella ripetuta in', ', '.join(v))
print(f'{ok}/{tot} risposte corrette; {len(doppie)} tabelle ripetute')
