"""Funzioni comuni agli script di verifica: calcolo con Decimal a 60 cifre,
lettura dei file Moodle XML, arrotondamento, rendite, bisezione.
"""
# Strumenti comuni per la verifica: calcolo con Decimal a 60 cifre,
# arrotondamento e distanza dal confine di arrotondamento.
import re, html, sys
import xml.etree.ElementTree as ET
from decimal import Decimal as D, getcontext, ROUND_HALF_UP
getcontext().prec = 60

def ln(x): return D(x).ln()
def exp(x): return D(x).exp()
def pw(b, e):
    b, e = D(b), D(e)
    if e == e.to_integral_value():
        return b ** int(e)
    return exp(e * ln(b))

def plain(s):
    s = re.sub(r'(?i)<br\s*/?>', '\n', s)
    s = re.sub(r'(?i)</(p|div|tr|h\d|li)>', '\n', s)
    s = re.sub(r'(?i)</t[dh]>', ' | ', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = html.unescape(s).replace('\xa0', ' ')
    s = re.sub(r'[ \t]+', ' ', s)
    return re.sub(r'\n\s*\n+', '\n', s).strip()

def leggi(path):
    """Restituisce {nome: (testo, [risposte con fraction 100])}"""
    out = {}
    for q in ET.parse(path).getroot():
        if q.get('type') == 'category':
            continue
        name = q.find('name/text').text.strip()
        qt = plain(q.find('questiontext/text').text or '')
        ans = [a.find('text').text for a in q.findall('answer') if a.get('fraction') == '100']
        out[name] = (qt, ans, q)
    return out

def fmt(x, dec):
    """Arrotonda x a dec decimali e scrive con la virgola."""
    q = D(1).scaleb(-dec)
    r = D(x).quantize(q, rounding=ROUND_HALF_UP)
    s = format(r, 'f').replace('.', ',')
    return s

def margine(x, dec):
    """Distanza dal confine di arrotondamento, in unità dell'ultima cifra."""
    u = D(x) * D(10) ** dec
    fr = u - u.to_integral_value(rounding='ROUND_FLOOR')
    return abs(fr - D('0.5'))

risultati = []
def controlla(nome, valore, dec, scala, dati, nota=''):
    """scala: 'eur' (dec=0) oppure 'pct' (valore in frazione, mostrato in %) oppure 'num'."""
    testo, ans, _ = dati[nome]
    v = D(valore) * (100 if scala == 'pct' else 1)
    atteso = fmt(v, dec)
    m = margine(v, dec)
    ok = atteso in ans and len(ans) == 1
    flag = []
    if not ok: flag.append('ERRATA')
    if m < D('0.15'): flag.append(f'VICINO AL CONFINE ({m:.3f})')
    if scala == 'pct' and dec > 0 and atteso.endswith('0'): flag.append('finisce con 0')
    if scala == 'num' and dec > 0 and atteso.endswith('0'): flag.append('finisce con 0')
    risultati.append((nome, ans, atteso, f'{v:.8f}', flag, nota))

def stampa():
    for nome, ans, atteso, v, flag, nota in risultati:
        print(f'{nome:>4}  Moodle={",".join(ans):>10}  calcolo={atteso:>10}  esatto={v:>20}  {" ".join(flag)}  {nota}')
    err = sum('ERRATA' in r[4] for r in risultati)
    print(f'--- {len(risultati)} domande, {len(risultati)-err} risposte corrette, {err} errate')

def numeri(testo):
    """Numeri nel testo, in formato italiano (1.000,50), nell'ordine in cui compaiono."""
    out = []
    for m in re.finditer(r'(?<![\w,.])\d{1,3}(?:\.\d{3})+(?:,\d+)?|(?<![\w,.])\d+(?:,\d+)?', testo):
        s = m.group().replace('.', '').replace(',', '.')
        out.append(D(s))
    return out

# Rendite a rata costante, tasso r per periodo
def sn(n, r): return (pw(1+r, n)-1)/r          # montante unitario posticipato
def an(n, r): return (1-pw(1+r, -n))/r         # valore attuale unitario posticipato
def eq(i, k): return pw(1+i, D(1)/k)-1         # tasso per periodo 1/k equivalente all'annuo composto i

def bisezione(f, a, b, it=200):
    """Radice di f in [a,b] (f(a), f(b) di segno opposto)."""
    fa = f(a)
    for _ in range(it):
        m = (a+b)/2; fm = f(m)
        if (fm > 0) == (fa > 0): a, fa = m, fm
        else: b = m
    return (a+b)/2

def primo_n(cond, nmax=100000):
    """Il più piccolo intero n >= 1 per cui cond(n) è vera."""
    for n in range(1, nmax):
        if cond(n): return n
