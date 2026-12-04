"""Verifica indipendente delle domande Moodle su tassi forward e Markowitz.

Uso (da domande/): python3 ../strumenti/verifica_forward_markowitz.py file1.xml [file2.xml ...]
Ricava i dati dal testo e ricalcola: forward in regime composto con Decimal a 60 cifre,
portafoglio di minima varianza w = S^-1 1 / 1' S^-1 1 con Fraction esatte.
Stampa risposta nel file, risposta ricalcolata, distanza dal confine di arrotondamento.
"""
import re,sys
from fractions import Fraction as F
from decimal import Decimal as D, getcontext, ROUND_HALF_UP
getcontext().prec=60
import html
blocks=[]
for f in sys.argv[1:]:
    s=open(f,newline='').read()
    for name,q,a in re.findall(r'<question type="shortanswer">.*?<name>\s*<text>(.*?)</text>.*?<questiontext.*?<!\[CDATA\[(.*?)\]\]>.*?<answer fraction="100"[^>]*>\s*<text>(.*?)</text>',s,re.S):
        t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',q))).strip()
        blocks.append((name,t,a))
ORD={'primo':1,'secondo':2,'terzo':3,'quarto':4,'quinto':5}
ok=bad=0
def pct(s): return D(s.replace(',','.'))/100
def fmt(x):  # x in %
    return str(x.quantize(D('0.01'),ROUND_HALF_UP)).replace('.',',')
for name,t,a in blocks:
    note=[]
    if 'forward' in name:
        rates=dict((int(k),pct(v)) for k,v in re.findall(r'\b([1-5]) (\d+,\d+)%',t))
        s,u=map(int,re.search(r'f\((\d),(\d)\)',t).groups())
        o=re.search(r'forward al (\w+) anno per una scadenza al (\w+) anno',t)
        if (ORD[o[1]],ORD[o[2]])!=(s,u): note.append('ordinali≠f(s,t)')
        if not t.count('f(%d,%d))'%(s,u)): note.append('parentesi')
        if 'composta' not in t: note.append('regime non indicato')
        if sorted(rates)!=[1,2,3,4,5]: note.append('tabella?')
        x=(((1+rates[u])**u/(1+rates[s])**s)**(D(1)/(u-s))-1)*100
    elif 'Markowitz' in name:
        g=lambda lab: [F(v) for v in re.findall(r'(-?\d+)%',re.search(lab+r' = \((.*?)\)',t).group(1))]
        mu=g('μ 4 \)'); sg=g('σ 4 \)'); rho=g('ρ 34 \)')
        if 'minima varianza' not in t: note.append('richiesta?')
        R=[[F(1)]*4 for _ in range(4)]
        for (i,j),r in zip([(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)],rho): R[i][j]=R[j][i]=r/100
        C=[[R[i][j]*sg[i]*sg[j] for j in range(4)] for i in range(4)]
        # risolvi C y = 1 (Gauss esatto)
        A=[row[:]+[F(1)] for row in C]
        for c in range(4):
            p=next(r for r in range(c,4) if A[r][c]!=0); A[c],A[p]=A[p],A[c]
            for r in range(4):
                if r!=c and A[r][c]:
                    k=A[r][c]/A[c][c]; A[r]=[x-k*y for x,y in zip(A[r],A[c])]
        y=[A[i][4]/A[i][i] for i in range(4)]
        w=[v/sum(y) for v in y]
        m=sum(wi*mi for wi,mi in zip(w,mu))  # già in %
        x=D(m.numerator)/D(m.denominator)
    else: continue
    exp=fmt(x)
    frac=(x*100)%1; margin=abs(frac-D('0.5'))
    flag='OK' if exp==a else 'ERRATA'
    if flag=='OK': ok+=1
    else: bad+=1
    print(f'{name:14} {a:>6} {exp:>6} margine {float(margin):.3f} {flag} {" ".join(note)}')
print(f'{ok} corrette, {bad} errate')
