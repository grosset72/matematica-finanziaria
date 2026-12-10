"""Nota finale uniforme su arrotondamento e formato della risposta.

Quiz interessati (dalla cartella economia/): 02-05 (corso 2021-2022),
06 forward, 07 swap, 09 Markowitz. Il quiz sulle obbligazioni (08) è escluso.

In ogni domanda si tolgono le indicazioni di arrotondamento già presenti
e si aggiunge alla fine una delle note in NOTE, scelta secondo il tipo di
risposta. Le domande che chiedono il più piccolo numero intero (03) o il
numero di rate (04/19, 04/39) restano come sono.

Uso, dalla cartella economia/:
    python3 strumenti/nota_arrotondamento.py            # prova, non scrive
    python3 strumenti/nota_arrotondamento.py --scrivi   # applica

Se lo script è già stato applicato si ferma per assert, senza scrivere.
"""
import glob
import re
import sys

NOTE = {
    'EUR': "(Importi arrotondati all'euro come in Excel: 1234,32 € → 1234)",
    'PCT': "(Percentuali con due decimali, arrotondate come in Excel, senza %: 3,27% → 3,27)",
    'DEC': "(Due decimali, arrotondati come in Excel: 4,8333 → 4,83)",
}

FILE = {
    '02': '02-leggi_finanziarie/esercizi/*.xml',
    '03': '03-rendite/esercizi/*.xml',
    '04': '04-ammortamenti/esercizi/*.xml',
    '05': '05-valutazione_investimenti/excel/*.xml',
    '06': '06-tassi_forward/esercizi/*.xml',
    '07': '07-interest_rate_swap/esercizi/*.xml',
    '09': '09-markowitz/esercizi/*.xml',
}

# Indicazioni esistenti (tra parentesi, nel corpo del testo) -> tipo
PARENTESI = {
    "(approssimare il risultato all'Euro senza utilizzare cifre decimali)": 'EUR',
    "(esprimere la soluzione in termini percentuali approssimando a due cifre dopo la virgola)": 'PCT',
    "(esprimere il risultato in percentuale approssimando a due cifre decimali)": 'PCT',
    "(esprimere il risultato in anni approssimando a due cifre decimali)": 'DEC',
    "(esprimere il risultato in anni approssimando alla seconda cifra decimale)": 'DEC',
    "(esprimere il risultato in anni approssimando il risultato utilizzando due cifre decimali)": 'DEC',
    "(approssimare il risultato utilizzando due cifre decimali)": 'DEC',
    "(approssimare il risultato utilizzando solo due cifre decimali)": 'DEC',
    "(approssimare il risultato a due cifre decimali)": 'DEC',
}
# Frasi finali (06, 07, 09) -> tipo
FRASI = {
    "<br>Esprimere il risultato in percentuale approssimando a due cifre decimali.</p>": 'PCT',
    "<br>Approssimare il risultato all'Euro senza utilizzare cifre decimali e senza separatore delle migliaia.</p>": 'EUR',
    "<p>Riportare il risultato in percentuale (senza inserire il simbolo) con 2 cifre decimali<br>(esempio 3,45% diventa 3,45).</p>": 'PCT',
}
INTERO = "più piccolo numero intero"

# Domande senza indicazione: tipo assegnato a mano (None = nessuna nota)
SENZA = {
    '02': {'19': 'PCT', '39': 'PCT'},   # tasso nominale
    '04': {'19': None, '39': None},     # numero di rate
    '05': {'05': 'EUR', '25': 'EUR',    # rata
           '08': 'PCT', '09': 'PCT', '29': 'PCT',   # TIR
           '12': 'EUR', '13': 'EUR', '32': 'EUR', '33': 'EUR'},  # VAN
}
# Indicazione esistente generica ma risposta in percentuale
CORREGGI = {('05', '28'): 'PCT'}   # tasso interno di rendimento


def tratta(quiz, nome, t):
    """Restituisce (tipo, testo nuovo). tipo None: domanda lasciata com'è."""
    assert not any(n in t for n in NOTE.values()), (quiz, nome, 'già applicato')
    if INTERO in t:
        return None, t
    tipo = None
    for frase, k in FRASI.items():
        if frase in t:
            assert t.count(frase) == 1 and t.endswith(frase + ']]>'), (quiz, nome)
            tipo = k
            if frase.startswith('<p>'):
                t = t[:-len(frase + ']]>')] + '<p>' + NOTE[k] + '</p>]]>'
            else:
                t = t[:-len(frase + ']]>')] + '<br>' + NOTE[k] + '</p>]]>'
            return tipo, t
    for par, k in PARENTESI.items():
        if par in t:
            assert tipo is None and t.count(par) == 1, (quiz, nome)
            tipo = k
            t = re.sub(r'(?:\s|&nbsp;)*' + re.escape(par), '', t)
    if (quiz, nome) in CORREGGI:
        tipo = CORREGGI[(quiz, nome)]
    if tipo is None:
        assert nome in SENZA.get(quiz, {}) or quiz == '04', (quiz, nome, 'tipo sconosciuto')
        tipo = SENZA.get(quiz, {}).get(nome, 'EUR')
        if tipo is None:
            return None, t
    nota = NOTE[tipo]
    # fine del testo: si toglie lo spazio finale e l'eventuale <br><p></p> vuoto
    corpo = t[:-3]
    assert corpo.startswith('<![CDATA[') and t.endswith(']]>')
    corpo = re.sub(r'(?:\s|&nbsp;|<br>|<p></p>)*$', '', corpo)
    corpo = re.sub(r'(?:\s|&nbsp;|<br>)*</p>$', '</p>', corpo)
    if corpo.endswith('</table>'):
        corpo = corpo + '<p>' + nota + '</p>'
    elif corpo.endswith('</p>'):
        corpo = corpo[:-4] + '<br>' + nota + '</p>'
    else:
        raise AssertionError((quiz, nome, 'fine del testo inattesa', corpo[-80:]))
    return tipo, corpo + ']]>'


def main():
    scrivi = '--scrivi' in sys.argv
    totale = {}
    for quiz, g in FILE.items():
        (f,) = glob.glob(g)
        s = open(f, encoding='utf-8', newline='').read()
        pezzi = []
        pos = 0
        for m in re.finditer(r'<question type="(\w+)">(.*?)</question>', s, re.S):
            if m.group(1) == 'category':
                continue
            q = m.group(2)
            nome = re.search(r'<name>\s*<text>(.*?)</text>', q, re.S).group(1).strip()
            tm = re.search(r'(<questiontext format="html">\s*<text>)(.*?)(</text>)', q, re.S)
            tipo, nuovo = tratta(quiz, nome, tm.group(2))
            risp = re.findall(r'<answer fraction="100"[^>]*>\s*<text>(.*?)</text>', q, re.S)
            print(f'{quiz} {nome:>14} {str(tipo):4} {"/".join(risp)}')
            totale[tipo] = totale.get(tipo, 0) + 1
            a = m.start(2) + tm.start(2)
            pezzi.append(s[pos:a])
            pezzi.append(nuovo)
            pos = m.start(2) + tm.end(2)
        pezzi.append(s[pos:])
        nuovo_s = ''.join(pezzi)
        if scrivi:
            open(f, 'w', encoding='utf-8', newline='').write(nuovo_s)
    print(totale)


if __name__ == '__main__':
    main()
