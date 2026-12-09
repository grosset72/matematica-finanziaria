"""Verifica del quiz 07_Obbligazioni (domande cloze). I dati sono ricopiati a mano
dal testo dentro lo script; le risposte vengono lette dai campi cloze.
Convenzioni: rendimenti composti annui, Act/365 per le date, 30/360 dove il testo
lo dice, tassa del 12,5% pagata all'acquisto, giorni della scadenza arrotondati.

Uso, dalla cartella economia/:
    python3 strumenti/verifica_08_obbligazioni.py 08*/esercizi/*.xml
"""
import sys, re, datetime as dt; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from comune import *
dati = leggi(sys.argv[1])
P = D(100)

def risposte(nome):
    """Risposte corrette dei campi cloze, nell'ordine."""
    raw = dati[nome][2].find('questiontext/text').text
    raw = html.unescape(re.sub(r'<[^>]+>', '', raw)).replace('\xa0', ' ')
    out = []
    for peso, tipo, corpo in re.findall(r'\{(\d+):(SHORTANSWER|MULTICHOICE):([^}]*)\}', raw):
        corr = [a[1:] for a in corpo.split('~') if a.startswith('=')]
        out.append(corr[0] if corr else '?')
    return out

righe = []
def ck(nome, calcolati, note=''):
    """calcolati: lista di (valore, decimali) oppure stringhe già pronte."""
    mood = risposte(nome)
    calc = [c if isinstance(c, str) else fmt(c[0], c[1]) for c in calcolati]
    det = [c if isinstance(c, str) else f'{c[0]:.6f}' for c in calcolati]
    stato = []
    for k, (m, c) in enumerate(zip(mood, calc)):
        if ' '.join(m.split()) != c:
            stato.append(f'campo {k+1}: Moodle {m!r} ≠ calcolo {c!r}')
        elif m != m.strip():
            note = (note + '; ' if note else '') + f'campo {k+1}: spazio nella risposta {m!r}'
    if len(mood) != len(calc): stato.append(f'campi {len(mood)} vs {len(calc)}')
    righe.append((nome, mood, calc, det, stato, note))

def nel_testo(nome, *valori):
    """I dati ricopiati nello script devono comparire nel testo (formato italiano)."""
    for v in valori:
        assert v in dati[nome][0], f'domanda {nome}: {v} non compare nel testo'

def ys(F, Pr, t): return (F/Pr - 1)/t                      # rendimento semplice
def yc(F, Pr, t): return pw(F/Pr, 1/t) - 1                  # rendimento composto (annuo)
def T(nome): return dati[nome][0]

# --- ZCB: il giorno (o i giorni) dopo stesso rendimento semplice, 30/360
n = numeri(T('36'))   # 11 mesi, P0, P1
P0, P1, t0 = D('29878'), D('29881.12'), D(330)/360; t1 = t0 - D(1)/360
F = (t0 - t1)/(t0/P1 - t1/P0)
ck('36', [(F, 0), (ys(F, P0, t0)*P, 2)], f'dati: P0={P0} P1={P1} (1 giorno dopo)')
def zcb_dopo(nome, F, P0, mesi, giorni):
    t0 = D(mesi*30)/360; t1 = t0 - D(giorni)/360
    i = ys(F, P0, t0); P1 = F/(1+i*t1)
    ck(nome, [(P1, 0), (i*P, 2), (P1-P0, 4)])
zcb_dopo('37', D(4000), D(3696), 6, 2)
zcb_dopo('39', D(9000), D(8899), 9, 3)
def zcb_F(nome, P0, P1, mesi, giorni):
    t0 = D(mesi*30)/360; t1 = t0 - D(giorni)/360
    F = (t0 - t1)/(t0/P1 - t1/P0)
    ck(nome, [(F, 0), (ys(F, P0, t0)*P, 2)])
zcb_F('38', D(7696), D(7701), 4, 2)
zcb_F('40', D(17789), D(17791), 6, 3)

# --- due ZCB + un CB emessi insieme
def due_zcb(nome, m1, m2, flussi, totale, premio, chiede_tasso):
    # flussi: entrate alle date m1, m2, ... ; cedola del CB = penultimo flusso
    c = flussi[-2]; Fcb = flussi[-1] - c; Pcb = Fcb - premio
    F1, F2 = flussi[0] - c, flussi[1] - c
    resto = totale - Pcb
    i = bisezione(lambda i: F1/(1+i*D(m1)/12) + F2/(1+i*D(m2)/12) - resto, D('1e-9'), D(2))
    p1, p2 = F1/(1+i*D(m1)/12), F2/(1+i*D(m2)/12)
    ck(nome, [(p1, 0), (p2, 0), (i*P, 2) if chiede_tasso else (Pcb, 0)], f'i={i*P:.4f}%')
due_zcb('41', 6, 12, [D(2600), D(1900), D(600), D(10600)], D(12950), D(80), False)
due_zcb('42', 6, 12, [D(1600), D(2300), D(700), D(10700)], D(12300), D(100), False)
due_zcb('43', 3, 6, [D(2100), D(1400), D(100), D(10100)], D(13200), D(60), True)
due_zcb('44', 6, 12, [D(2500), D(1800), D(500), D(10500)], D(13000), D(60), True)
due_zcb('45', 4, 8, [D(2100), D(1450), D(50), D(12050)], D(15300), D(70), True)

# --- compravendita di un CB a cedole semestrali (prezzo secco + rateo)
def compravendita(nome, secco_a, F, tasso, mesi_vendita, mesi_cedola, secco_v):
    ced = F*tasso/P/2
    tq_a = secco_a + ced*(6 - mesi_cedola)/6
    trascorsi = (mesi_vendita - mesi_cedola) % 6        # mesi dall'ultimo stacco alla vendita
    tq_v = secco_v + ced*D(trascorsi)/6
    flussi = [(D(mesi_cedola)/12, ced), (D(mesi_vendita)/12, tq_v)]
    i = bisezione(lambda i: sum(v*pw(1+i, -t) for t, v in flussi) - tq_a, D('1e-9'), D(2))
    ck(nome, [(tq_a, 0), (tq_v, 0), (i*P, 2)], f'tel quel {tq_a} / {tq_v}')
compravendita('46', D(955), D(1000), D(4), 5, 2, D(977))
compravendita('47', D(1460), D(1500), D(5), 5, 3, D(1480))
compravendita('48', D(1960), D(2000), D('4.5'), 5, 1, D(1975))
compravendita('49', D(2950), D(3000), D('4.4'), 4, 2, D(2960))
compravendita('50', D(4389), D(4500), D('3.5'), 5, 3, D(4401))

# --- ZCB a 6 mesi con e senza tasse (12,5% sullo scarto, pagata all'acquisto)
for nome, F, Pr in (('51', 5500, 5390), ('52', 2760, 2700), ('53', 1870, 1789), ('54', 2100, 2065), ('55', 3400, 3310)):
    F, Pr = D(F), D(Pr); t = D(1)/2
    tassa = D('0.125')*(F-Pr)
    ck(nome, [(ys(F, Pr, t)*P, 2), (ys(F, Pr+tassa, t)*P, 2)],
       f'tassa alla scadenza darebbe {fmt(ys(F-tassa, Pr, t)*P, 2)}')

# --- ZCB comprato dopo l'emissione e rivenduto (rendimenti composti annui)
def zcb_cv(nome, m_acq, Pa, F, m_dopo, Pv, F_da_rend=None):
    t_cv = D(m_dopo)/12; t_a = D(12-m_acq)/12; t_v = D(12-m_acq-m_dopo)/12
    r_cv = yc(Pv, Pa, t_cv)
    if F is None:
        y_acq = F_da_rend(r_cv)
        F = Pa*pw(1+y_acq, t_a)
        ck(nome, [(r_cv*P, 2), (F, 0), (yc(F, Pv, t_v)*P, 2)],
           f'F esatto={F:.4f}; con F arrotondato: {fmt(yc(D(fmt(F,0)), Pv, t_v)*P, 2)}')
    else:
        ck(nome, [(r_cv*P, 2), (yc(F, Pa, t_a)*P, 2), (yc(F, Pv, t_v)*P, 2)],
           f'semplici: {fmt(ys(Pv,Pa,t_cv)*P,2)} {fmt(ys(F,Pa,t_a)*P,2)} {fmt(ys(F,Pv,t_v)*P,2)}')
zcb_cv('02', 5, D(1476), D(1500), 4, D(1482))
zcb_cv('04', 3, D(2070), None, 6, D(2090), lambda r: D('1.03')*r)
zcb_cv('01', 2, D(989), D(1000), 4, D(993))
zcb_cv('03', 4, D(1471), None, 6, D(1485), lambda r: D('0.03'))
zcb_cv('05', 5, D(990), D(1000), 4, D(995))

# --- quotazione di ZCB e rendimento Act/Act
def quot(nome, Ftot, q, Funit, d0, d1):
    giorni = (d1 - d0).days
    y365 = yc(D(100), q, D(giorni)/365); y360 = yc(D(100), q, D(giorni)/360)
    ck(nome, [(Funit*q/P, 0), (Ftot*q/P, 0), (y365*P, 2)],
       f'giorni={giorni}; con base 360: {fmt(y360*P, 2)}; semplice/365: {fmt(ys(D(100), q, D(giorni)/365)*P, 2)}')
quot('06', D(180000), D('99.125'), D(1000), dt.date(2017,5,2), dt.date(2017,11,15))
quot('08', D(140000), D('98.654'), D(1000), dt.date(2017,6,24), dt.date(2017,10,20))
quot('10', D(19000), D('98.897'), D(2000), dt.date(2017,8,3), dt.date(2017,9,22))
quot('07', D(120000), D('98.259'), D(1000), dt.date(2017,7,23), dt.date(2017,11,25))
quot('09', D(240000), D('98.771'), D(1000), dt.date(2017,7,2), dt.date(2017,11,20))

# --- CB: emissione, cedole
ck('12', ['sotto la pari', (D(2500)*D('7.2')/P/2, 0), (D(2500)*D('7.2')/P/12, 0)])
ck('16', ['sotto la pari', (D(2500)*D('6.4')/P/2, 0), (D(2500)*D('6.4')/P/12, 0)])
ck('11', ['alla pari', (D(2500)*D(4)/P/2, 0), (D(2500)*D(4)/P/6, 0)])
for nome, prezzo, ced, premio, k in (('14', 3700, 60, 20, 6), ('20', 1400, 15, 21, 3), ('19', 2700, 35, 20, 6)):
    F = D(prezzo + premio); r = 2*D(ced)/F
    ck(nome, [(F, 0), (r*P, 2), (F*r/k, 0)])
for nome, prezzo, ced, k in (('18', 3700, 40, 4), ('13', 4200, 50, 4)):
    F = D(prezzo); r = 2*D(ced)/F
    ck(nome, [(r*P, 2), (F*r/k, 0)])

# --- CB: cedola dal rendimento alla scadenza
def ced_da_y(nome, y, anni, premio, k, F):
    j = pw(1+y/P, D(1)/k) - 1; n = anni*k
    c = (F - premio - F*pw(1+j, -n))/an(n, j)
    ck(nome, [(c, 0), (c*k/F*P, 2)], f'con la cedola arrotondata: {fmt(D(fmt(c,0))*k/F*P, 2)}')
ced_da_y('15', D('5.30'), 4, D(60), 2, D(1500))
ced_da_y('17', D(6), 3, D(80), 4, D(1000))

# --- CB: rendimento alla scadenza dal prezzo tel quel (date)
def cb_date(nome, oggi, cedola, scad, F, tasso, tq):
    g1, g2 = (cedola - oggi).days, (scad - oggi).days
    c = F*tasso/P/2
    y = bisezione(lambda y: c*pw(1+y, -D(g1)/365) + (F+c)*pw(1+y, -D(g2)/365) - tq, D('1e-9'), D(2))
    ck(nome, [str(g1), str(g2), (y*P, 2)])
cb_date('22', dt.date(2017,3,25), dt.date(2017,5,20), dt.date(2017,11,20), D(1000), D('5.2'), D(1019))
cb_date('24', dt.date(2017,3,25), dt.date(2017,4,5), dt.date(2017,10,5), D(1000), D('4.2'), D(1016))
def cb_mesi(nome, F, anni, c, trascorsi, tq):
    tempi = [m - trascorsi for m in range(6, 12*anni+1, 6) if m > trascorsi]
    fl = [(D(t)/12, c + (F if t + trascorsi == 12*anni else 0)) for t in tempi]
    y = bisezione(lambda y: sum(v*pw(1+y, -t) for t, v in fl) - tq, D('1e-9'), D(2))
    ck(nome, [(y*P, 2)], f'scadenze residue (mesi): {tempi}')
cb_mesi('21', D(1000), 3, D(35), 14, D(991))
cb_mesi('23', D(1000), 4, D(36), 17, D(992))
cb_mesi('25', D(2000), 4, D(68), 25, D(1998))

# --- ZCB: rendimento composto supera il semplice di d punti
def zcb_diff(nome, mesi, F, d):
    t = D(mesi)/12
    x = bisezione(lambda x: (pw(x, 1/t) - 1) - (x - 1)/t - d/P, D('1.0000001'), D(2))
    Pr = F/x
    ck(nome, [(Pr, 0), (yc(F, Pr, t)*P, 2)],
       f'con il prezzo arrotondato: rendimento {fmt(yc(F, D(fmt(Pr,0)), t)*P, 2)}')
zcb_diff('26', 9, D(1000), D('0.09'))
zcb_diff('28', 4, D(1000), D('0.12'))
zcb_diff('30', 8, D(2500), D('0.21'))
zcb_diff('27', 3, D(1000), D('0.05'))
zcb_diff('29', 10, D(2000), D('0.17'))

# --- due ZCB con lo stesso rendimento semplice: scadenza del secondo
def scadenza2(nome, F, oggi, P1, scad1, P2):
    g1 = D((scad1 - oggi).days)
    g2 = g1*(F/P2 - 1)/(F/P1 - 1)
    ris = (oggi + dt.timedelta(days=int(fmt(g2, 0)))).strftime('%d/%m/%Y')
    tronc = (oggi + dt.timedelta(days=int(g2))).strftime('%d/%m/%Y')
    ck(nome, [ris], f'giorni esatti={g2:.4f}; troncando i giorni: {tronc}')
scadenza2('32', D(1500), dt.date(2017,3,10), D('1465.46'), dt.date(2017,8,10), D('1467.90'))
scadenza2('34', D(2800), dt.date(2017,1,25), D('2777.16'), dt.date(2017,6,11), D('2781.80'))
scadenza2('31', D(1500), dt.date(2017,2,3), D('1465.46'), dt.date(2017,7,15), D('1498.26'))
scadenza2('33', D(2500), dt.date(2017,3,25), D('2447.56'), dt.date(2017,9,21), D('2437.89'))
scadenza2('35', D(1800), dt.date(2017,1,25), D('1744.16'), dt.date(2017,5,20), D('1741.34'))

# --- i dati ricopiati compaiono nel testo (formato italiano, virgola decimale)
nel_testo('36', '29878', '29881,12', '11 mesi')
nel_testo('27', '3 mesi', '1000 euro', '0,05%')
nel_testo('31', '1500', '3/2/2017', '1465,46', '1498,26', '15/07/2017', 'intero più vicino')
nel_testo('32', '1500', '10/3/2017', '1465,46', '1467,90', '10/08/2017', 'intero più vicino')
nel_testo('33', '2500', '25/3/2017', '2447,56', '2437,89', '21/09/2017', 'intero più vicino')
nel_testo('34', '2800', '25/1/2017', '2777,16', '2781,80', '11/06/2017', 'intero più vicino')
nel_testo('35', '1800', '25/1/2017', '1744,16', '1741,34', '20/05/2017', 'intero più vicino')
for nome, q in (('06', '99,125'), ('08', '98,654'), ('10', '98,897'), ('07', '98,259'), ('09', '98,771')):
    nel_testo(nome, q)
nel_testo('22', '5,2%', '1019'); nel_testo('24', '4,2%', '1016')

ok = 0
for nome, mood, calc, det, stato, note in righe:
    print(f'{nome}: Moodle {mood}  calcolo {calc}  {"OK" if not stato else "; ".join(stato)}')
    print(f'      esatti {det}  {note}')
    ok += not stato
print(f'--- {len(righe)} domande controllate, {ok} senza differenze')
print('non controllate:', sorted(set(dati) - {r[0] for r in righe}))
