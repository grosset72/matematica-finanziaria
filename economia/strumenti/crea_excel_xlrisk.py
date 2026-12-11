"""Crea i due fogli Excel della guida a XLRisk.

    economia/11-simulazione_montecarlo/excel/Portafoglio.xlsx
    economia/11-simulazione_montecarlo/excel/Prelievi.xlsx

Le celle sono quelle descritte in ../11-simulazione_montecarlo/appunti/GuidaXLRisk.tex
(Figure 1 e 2): se si cambia la guida, va cambiato anche questo script.
Serve openpyxl:  python3 -m pip install openpyxl
Le formule sono scritte con i nomi inglesi e la virgola, come le salva Excel;
l'Excel italiano le mostra con i nomi italiani e il punto e virgola.
"""
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.formula import DataTableFormula

CARTELLA = Path(__file__).resolve().parent.parent / "11-simulazione_montecarlo" / "excel"

VERDE = PatternFill("solid", fgColor="C6EFCE")    # funzioni di XLRisk
GIALLO = PatternFill("solid", fgColor="FFF2A8")   # variabili decisionali
AZZURRO = PatternFill("solid", fgColor="BDE5F8")  # output
GRASSETTO = Font(bold=True)
TITOLO = Font(bold=True, size=14)
NOTA = Font(italic=True, color="666666")

CLASSI = ["LCS", "SCS", "CB", "GB"]
MEDIE = [1.1163, 1.1652, 1.0580, 1.0550]
DEVST = [0.2087, 0.3551, 0.0778, 0.0666]
PEARSON = [[1, 0.799, 0.237, 0.111],
           [0.799, 1, 0.087, -0.022],
           [0.237, 0.087, 1, 0.930],
           [0.111, -0.022, 0.930, 1]]
SPEARMAN = [[1, 0.814, 0.178, 0.027],
            [0.814, 1, 0.094, -0.038],
            [0.178, 0.094, 1, 0.915],
            [0.027, -0.038, 0.915, 1]]
COL = "BCDE"  # colonne delle quattro classi

NOTA_NOME = ("Aprite il file con XLRisk già caricato. Se le celle verdi mostrano #NOME?, "
             "premete Ctrl+Alt+F9 (Mac: Cmd+Alt+F9) per ricalcolare tutto.")


def larghezze(ws, valori):
    for i, w in enumerate(valori, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w


def parametri(ws, riga, intestazione=True):
    """Media, dev. standard e parametri m, s delle lognormali, da `riga` in giù."""
    if intestazione:
        for c, nome in zip(COL, CLASSI):
            ws[f"{c}{riga - 1}"] = nome
            ws[f"{c}{riga - 1}"].font = GRASSETTO
            ws[f"{c}{riga - 1}"].alignment = Alignment(horizontal="right")
    rm, rs, rlm, rls = riga, riga + 1, riga + 2, riga + 3
    ws[f"A{rm}"], ws[f"A{rs}"] = "Media 1+r", "Dev. standard"
    ws[f"A{rlm}"], ws[f"A{rls}"] = "m (lognormale)", "s (lognormale)"
    for c, m, s in zip(COL, MEDIE, DEVST):
        ws[f"{c}{rm}"], ws[f"{c}{rs}"] = m, s
    for c in "DE":  # CB e GB sono lognormali
        ws[f"{c}{rls}"] = f"=SQRT(LN(1+({c}{rs}/{c}{rm})^2))"
        ws[f"{c}{rlm}"] = f"=LN({c}{rm})-{c}{rls}^2/2"
    for r in range(rm, rls + 1):
        for c in COL:
            ws[f"{c}{r}"].number_format = "0.0000"


def matrice(ws, riga, colonna, dati, solo_inferiore):
    """Scrive una matrice 4x4 con intestazioni; restituisce l'intervallo dei dati."""
    c0 = colonna
    for k, nome in enumerate(CLASSI):
        ws.cell(riga - 1, c0 + 1 + k, nome).font = GRASSETTO
        ws.cell(riga + k, c0, nome).font = GRASSETTO
        for j in range(4):
            if solo_inferiore and j > k:
                continue
            ws.cell(riga + k, c0 + 1 + j, dati[k][j]).number_format = "0.000"
    return (f"${get_column_letter(c0 + 1)}${riga}:"
            f"${get_column_letter(c0 + 4)}${riga + 3}")


# ---------------------------------------------------------------------------
def portafoglio():
    wb = Workbook()
    ws = wb.active
    ws.title = "Portafoglio"
    larghezze(ws, [20, 11, 11, 11, 11, 12, 4, 60])

    ws["A1"] = "Portafoglio.xlsx"
    ws["A1"].font = TITOLO
    ws["A3"], ws["B3"] = "Capitale iniziale", 10000
    ws["B3"].number_format = "#,##0"

    parametri(ws, 6)

    ws["A10"] = "Spearman"
    ws["A10"].font = GRASSETTO
    corr = matrice(ws, 11, 1, SPEARMAN, solo_inferiore=True)  # B11:E14

    ws["A15"], ws["A16"], ws["A17"] = "Ipotesi", "Rendimento 1+r", "Allocazione"
    for k, c in enumerate(COL, start=1):
        if c in "BC":  # azioni: normali
            ws[f"{c}15"] = f"=RiskNormal({c}6,{c}7,RiskCorrmat({corr},{k}))"
            ws[f"{c}16"] = f"=MAX(0,{c}15)"
        else:          # obbligazioni: lognormali
            ws[f"{c}15"] = f"=RiskLogNorm({c}8,{c}9,RiskCorrmat({corr},{k}))"
            ws[f"{c}16"] = f"={c}15"
        ws[f"{c}15"].fill = VERDE
        for r in (15, 16):
            ws[f"{c}{r}"].number_format = "0.0000"
    for c in "BCD":
        ws[f"{c}17"] = 0.25
        ws[f"{c}17"].fill = GIALLO
    ws["E17"] = "=1-B17-C17-D17"
    for c in COL:
        ws[f"{c}17"].number_format = "0%"
    ws["F16"] = "Valore"
    ws["F16"].font = GRASSETTO
    ws["F18"] = "=B3*SUMPRODUCT(B16:E16,B17:E17)"
    ws["F18"].fill = AZZURRO
    ws["F18"].number_format = "#,##0"

    ws["A20"], ws["B20"] = "Matrice valida?", "=RiskIsValidCorrmat(B11:E14)"

    note = [
        "Legenda: verde = funzioni di XLRisk; giallo = variabili decisionali; azzurro = output.",
        NOTA_NOME,
        "Simulazione: Setup (Seed, per esempio 1234) → Iterations 10000 → "
        "selezionate F18 e Add Output («Valore») → Run.",
        "Con l'allocazione uniforme la media attesa è 10.986 euro (guida, §3.3).",
    ]
    for i, t in enumerate(note):
        ws[f"H{3 + i}"] = t
        ws[f"H{3 + i}"].font = NOTA

    # --- Foglio della soluzione analitica (Risolutore) ---------------------
    wa = wb.create_sheet("Analitica")
    larghezze(wa, [14, 11, 11, 13, 11, 3, 6, 9, 9, 9, 9])
    wa["A1"] = "Soluzione analitica con il Risolutore"
    wa["A1"].font = TITOLO
    for c, t in zip("ABCD", ["Classe", "Quota", "Media 1+r", "Dev. standard"]):
        wa[f"{c}3"] = t
        wa[f"{c}3"].font = GRASSETTO
    for i, (nome, m, s) in enumerate(zip(CLASSI, MEDIE, DEVST)):
        r = 4 + i
        wa[f"A{r}"], wa[f"B{r}"], wa[f"C{r}"], wa[f"D{r}"] = nome, 0.25, m, s
        wa[f"B{r}"].fill = GIALLO
        wa[f"B{r}"].number_format = "0.0%"
        wa[f"C{r}"].number_format = wa[f"D{r}"].number_format = "0.0000"
    wa["A8"] = "Portafoglio"
    wa["A8"].font = GRASSETTO
    wa["B8"] = "=SUM(B4:B7)"
    wa["C8"] = "=SUMPRODUCT(B4:B7,C4:C7)"
    wa["D8"] = "=SQRT(SUMPRODUCT(MMULT(B10:E13,B4:B7),B4:B7))"
    wa["B8"].number_format = "0.0%"
    wa["C8"].number_format = "0.0000"
    wa["D8"].number_format = "0.00%"
    wa["C8"].fill = AZZURRO

    wa["A9"] = "Covarianze"
    wa["A9"].font = GRASSETTO
    wa["G3"] = "Pearson"
    wa["G3"].font = GRASSETTO
    matrice(wa, 4, 7, PEARSON, solo_inferiore=False)  # H4:K7
    for i in range(4):
        wa[f"A{10 + i}"] = CLASSI[i]
        for j in range(4):
            cella = f"{COL[j]}{10 + i}"
            wa[cella] = (f"={get_column_letter(8 + j)}{4 + i}"
                         f"*$D${4 + i}*$D${4 + j}")
            wa[cella].number_format = "0.00000"
    for j, nome in enumerate(CLASSI):
        wa[f"{COL[j]}9"] = nome
        wa[f"{COL[j]}9"].font = GRASSETTO

    note = [
        "Dati → Risolutore. Obiettivo C8, Max; celle variabili B4:B7;",
        "vincoli B8 = 1, D8 <= 0,1, B4:B7 <= 1; variabili non negative;",
        "metodo GRG non lineare. Risultato atteso: circa 17%, 16%, 0%, 67%.",
    ]
    for i, t in enumerate(note):
        wa[f"A{16 + i}"] = t
        wa[f"A{16 + i}"].font = NOTA

    wb.save(CARTELLA / "Portafoglio.xlsx")


# ---------------------------------------------------------------------------
def prelievi():
    wb = Workbook()
    ws = wb.active
    ws.title = "Prelievi"
    larghezze(ws, [14, 11, 9, 9, 9, 10, 8, 8, 8, 13, 10, 13, 3, 10, 11, 15])

    ws["A1"] = "Prelievi.xlsx"
    ws["A1"].font = TITOLO
    for c, t in zip("BCDEF", CLASSI + ["Prelievo"]):
        ws[f"{c}2"] = t
        ws[f"{c}2"].font = GRASSETTO
    ws["A3"] = "Quote"
    ws["B3"], ws["C3"], ws["D3"], ws["E3"] = 0.20, 0.10, 0.0, "=1-B3-C3-D3"
    ws["F3"] = 0.04
    for c in "BCDF":
        ws[f"{c}3"].fill = GIALLO
    for c in "BCDE":
        ws[f"{c}3"].number_format = "0%"
    ws["F3"].number_format = "0.00%"
    ws["A4"], ws["B4"] = "Capitale", 1000000
    ws["B4"].number_format = "#,##0"
    ws["A5"], ws["B5"] = "Inflazione", 0.0312
    ws["B5"].number_format = "0.00%"

    parametri(ws, 7)  # righe 7-10, intestazioni in riga 6

    # Correlazioni di Pearson in H12:K15 e loro decomposizione di Cholesky in B12:E15
    ws["A11"] = "Cholesky L"
    ws["A11"].font = GRASSETTO
    ws["G11"] = "Pearson"
    ws["G11"].font = GRASSETTO
    matrice(ws, 12, 7, PEARSON, solo_inferiore=True)  # H12:K15
    for k, nome in enumerate(CLASSI):
        ws.cell(11, 2 + k, nome).font = GRASSETTO
    R = lambda i, j: f"{'HIJK'[j]}{12 + i}"   # correlazione rho_ij (i >= j)
    L = lambda i, j: f"{COL[j]}{12 + i}"      # elemento L_ij
    for i in range(4):
        for j in range(4):
            cella = L(i, j)
            if j > i:
                ws[cella] = 0
            elif j == i:
                somma = "+".join(f"{L(i, k)}^2" for k in range(i)) or "0"
                ws[cella] = f"=SQRT(1-({somma}))"
            else:
                somma = "+".join(f"{L(i, k)}*{L(j, k)}" for k in range(j)) or "0"
                ws[cella] = f"=({R(i, j)}-({somma}))/{L(j, j)}"
            ws[cella].number_format = "0.0000"

    intest = ["Anno", "Z1", "Z2", "Z3", "Z4", "LCS", "SCS", "CB", "GB",
              "Inizio", "Prelievo", "Fine"]
    for k, t in enumerate(intest, start=1):
        ws.cell(17, k, t).font = GRASSETTO
        ws.cell(17, k).alignment = Alignment(horizontal="right")
    for t in range(1, 31):
        r = 17 + t
        ws[f"A{r}"] = t
        for c in COL:
            ws[f"{c}{r}"] = "=RiskNormal(0,1)"
            ws[f"{c}{r}"].fill = VERDE
            ws[f"{c}{r}"].number_format = "0.000"
        ws[f"F{r}"] = f"=MAX(0,B$7+B$8*SUMPRODUCT($B$12:$E$12,$B{r}:$E{r}))"
        ws[f"G{r}"] = f"=MAX(0,C$7+C$8*SUMPRODUCT($B$13:$E$13,$B{r}:$E{r}))"
        ws[f"H{r}"] = f"=EXP(D$9+D$10*SUMPRODUCT($B$14:$E$14,$B{r}:$E{r}))"
        ws[f"I{r}"] = f"=EXP(E$9+E$10*SUMPRODUCT($B$15:$E$15,$B{r}:$E{r}))"
        ws[f"J{r}"] = "=$B$4" if t == 1 else f"=L{r - 1}"
        ws[f"K{r}"] = f"=$F$3*$B$4*(1+$B$5)^A{r}"
        ws[f"L{r}"] = f"=MAX(0,J{r}*SUMPRODUCT($B$3:$E$3,F{r}:I{r})-K{r})"
        for c in "FGHI":
            ws[f"{c}{r}"].number_format = "0.000"
        for c in "JKL":
            ws[f"{c}{r}"].number_format = "#,##0"

    ws["A49"], ws["B49"] = "Solvibile", "=IF(L47>0,1,0)"
    ws["K49"], ws["L49"] = "Fine", "=L47"
    ws["B49"].fill = ws["L49"].fill = AZZURRO
    ws["L49"].number_format = "#,##0"

    # Tabella dati: tassi di prelievo in N3:N7, cella di input colonna F3
    ws["N1"], ws["O1"], ws["P1"] = "Tasso", "Solvibile", "Ricchezza finale"
    for c in "NOP":
        ws[f"{c}1"].font = GRASSETTO
    ws["O2"], ws["P2"] = "=B49", "=L49"
    for i, tasso in enumerate([0.030, 0.035, 0.040, 0.045, 0.050]):
        ws[f"N{3 + i}"] = tasso
        ws[f"N{3 + i}"].number_format = "0.0%"
        ws[f"O{3 + i}"].number_format = "0.0%"
        ws[f"P{3 + i}"].number_format = "#,##0"
    ws["O3"] = DataTableFormula(ref="O3:P7", r1="F3")
    for c in "OP":
        for r in range(3, 8):
            ws[f"{c}{r}"].fill = AZZURRO

    note = [
        "Legenda: verde = funzioni di XLRisk; giallo = variabili decisionali; azzurro = output.",
        NOTA_NOME,
        "Setup: spuntate «Calculate data tables during simulation».",
        "Add Output: B49 («Solvibile»), L49 («Ricchezza finale») e O3:P7.",
        "Iterations 10000 → Run. La media di «Solvibile» è la probabilità di solvibilità.",
    ]
    for i, t in enumerate(note):
        ws[f"N{10 + i}"] = t
        ws[f"N{10 + i}"].font = NOTA

    wb.save(CARTELLA / "Prelievi.xlsx")


if __name__ == "__main__":
    portafoglio()
    prelievi()
    print("Creati Portafoglio.xlsx e Prelievi.xlsx in", CARTELLA)
