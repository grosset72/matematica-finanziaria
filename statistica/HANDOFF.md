# Handoff — matematica-finanziaria (scritto il 26 novembre 2026, aggiornato l'11 dicembre 2026)

Repository git: `/Users/luca.grosset/Documents/matematica-finanziaria`, ramo `main`.
Dal 9/12/2026 la radice contiene due sottocartelle (più `.git` e `.gitignore`):
- `statistica/`: tutto il materiale precedente (presentazione, `domande/`, `strumenti/`, questo HANDOFF, l'anteprima). I percorsi relativi in questo file partono da qui;
- `economia/`: insegnamento di Matematica Finanziaria per la laurea magistrale MAFiB (vedi §6).
Remote: `https://github.com/grosset72/matematica-finanziaria.git` (pubblico).
Push con `GIT_TERMINAL_PROMPT=0 git push`; `gh` non è installato.

## 0. Regole di lavoro (richieste dell'autore)

- Si scrive in italiano.
- **Prima si mostrano i contenuti, poi si inseriscono.** Per le slide: testo proposto in chat, inserimento solo dopo il sì.
- **Controllare le regole sulle fonti**, soprattutto quelle fiscali e del 2026. L'autore aveva ragione sul limite di 5.300 € (Legge 199/2025).
- **Domande Moodle: correzione rigida**, cioè una sola risposta esatta, con la **virgola decimale**. Le alternative col punto sono state tolte su richiesta. Non c'è margine per gli studenti: ogni risultato va verificato in modo esatto (vedi §3). Nelle domande con risposta in euro il testo chiede di approssimare all'euro «senza utilizzare cifre decimali e senza separatore delle migliaia».
- **All'esame gli studenti possono usare un foglio di calcolo** (lo ha detto l'autore il 27/11/2026). Gli arrotondamenti nei calcoli intermedi non si controllano e non servono frasi come «usare almeno N cifre decimali nei calcoli intermedi».
- **Commit e push solo su richiesta**, con messaggio in italiano e la riga
  `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- I file cancellati vanno nel Cestino (`~/.Trash`), non si eliminano definitivamente.

## 1. Stato di git

Lo stato attuale si vede con `git status -sb` e `git log --oneline`. Commit fino al 4/12/2026, dal più recente:
- `f2c7821` (4/12) verifica indipendente delle domande su forward e Markowitz (`strumenti/verifica_forward_markowitz.py`);
- `5e88335` (30/11) anteprima HTML delle domande (`strumenti/anteprima_domande.py`, riga in `.gitignore`) e HANDOFF aggiornato;
- `6d16b4b` HANDOFF aggiornato; `fix_swap.py` si ferma se rilanciato;
- `99038c3` domande swap: revisione e 34 nuove domande (31-64);
- `2316e73` HANDOFF e script di generazione in `strumenti/`;
- `69781e6` 55 nuove domande su Markowitz (06-60);
- `17be689` Markowitz: solo virgola decimale e refusi;
- `e985c68` 50 nuove domande sui tassi forward (23-72);
- `6daa499` tassi forward: regime composto nel testo e refusi;
- `33c6dcc` presentazione e domande Moodle (primo commit).

`.gitignore` contiene `.DS_Store`, `*_backup_*.pptx` e `anteprima_domande.html`.

Il 9/12/2026 i file sono stati spostati in `statistica/` con `git mv`, quindi la storia si conserva (`git log --follow`). Commit del 9/12: `6659b6c` HANDOFF aggiornato, `aaf525d` spostamento in `statistica/`, `c4e7217` scheletro di `economia/`, `7c9a24d` HANDOFF con `economia/`, `085e2a2` struttura di `economia/` per argomenti e primi quiz; poi verifica dei quiz 2021-2022, refusi corretti in 02–05 e script in `economia/strumenti/`, correzioni del quiz 08 e slide di `01` in Beamer (§6).

Commit del 10/12, dal più vecchio, tutti pubblicati su `origin/main` (§6):
- `ce449f3` una sola categoria Moodle per i quiz 02–05 e 08;
- `a4c859b` nota uniforme sull'arrotondamento nei quiz 02–07 e 09;
- `89ec59d` slide delle leggi finanziarie (`02`);
- `a53e8de` slide sul BTP a cedola fissa in `02`;
- `c2c1ea3` slide delle rendite (`03`);
- infine `62f96c6`, l'HANDOFF.

Commit dell'11/12, tutti pubblicati su `origin/main`:
- `0cda5a4` guida a XLRisk, fogli Excel e script in `11-simulazione_montecarlo/` (§6); nello stesso commit la cartella `11-struttura_a_termine` è diventata `11-simulazione_montecarlo` (rinominata dall'autore);
- `07d5351` l'HANDOFF;
- infine questa correzione dell'HANDOFF.

Nella radice del repository c'è `XLRisk.xlam`, scaricato dall'autore l'11/12: non è su git e non va aggiunto senza chiedere.

## 2. Presentazione `EducazioneFinanziaria.pptx` (31 slide, 4:3)

**Slide aggiunte nella sessione del 26/11** (numero nella presentazione → file in `ppt/slides/`):
- 26 → `slide30.xml`: Fiscalità / Plusvalenze e minusvalenze (24 pt). Per gli ETF c'è un'asimmetria: le plusvalenze sono *redditi di capitale*, le minusvalenze *redditi diversi*.
- 27 → `slide31.xml`: Fiscalità / Compensazione (24 pt). Le minusvalenze si possono usare nell'anno e nei 4 successivi.
- 28 → `slide29.xml`: Investimento a lungo termine / Fondo pensione. Contiene la foto dell'orsetto (`IMG_6114.jpeg`, salvata come `media/image26.jpeg`).
- 29 → `slide27.xml`: Caratteristiche / Fondi pensione (18 pt):
  - fondi chiusi, aperti e PIP;
  - TFR e comparti;
  - capitale fino al 60%;
  - anticipazioni, e trasferimento dopo 2 anni;
  - adesione automatica dei neoassunti dal 1° luglio 2026;
  - COVIP e ISC, con link a https://www.covip.it/.
- 30 → `slide28.xml`: Fiscalità / Fondi pensione (20 pt):
  - deducibilità fino a 5.300 €, TFR escluso dal limite;
  - esempio con le aliquote IRPEF del 23%, 33% e 43%;
  - rendimenti tassati al 20% (12,5% sui titoli di Stato);
  - prestazioni tassate dal 15% al 9%;
  - anticipazioni al 23%;
  - niente imposta di bollo;
  - non entra nell'ISEE (la rendita sì, come reddito);
  - nessuna garanzia.

**Formato del deck:**
- intestazione con un rettangolo rosso `B3071B` e la casella "Text Box 8", che contiene il titolo (28 pt) e il sottotitolo (14 pt);
- corpo nella casella "CasellaDiTesto 1", in Google Sans, con elenco puntato `buChar •`.

**Come si modifica:**
- non c'è python-pptx: si scompatta lo zip, si modifica l'XML e si ricomprime con `zip -XrDq out.pptx '[Content_Types].xml' .`;
- non ci sono LibreOffice né pdftoppm: per vedere le slide si usa `qlmanage -p -o <dir> file.pptx`, si serve la cartella con `python3 -m http.server 8766 --bind 127.0.0.1` e la si apre nel browser integrato. La porta 8766 è consentita, la 8767 è stata negata;
- l'anteprima usa Times al posto di Google Sans, quindi è solo indicativa.

## 3. Domande Moodle (`domande/`)

| File | Domande | Stato |
|---|---|---|
| `…N0-11 Tassi Spot Forward-…0823.xml` | 01–08, 21, 22 | rivista: regime composto nel testo, refusi, colonne vuote tolte; risposte corrette |
| `domande-11 Tassi Spot Forward-nuove 23-72.xml` | 23_forward–72_forward | nuove, verificate |
| `…N0-12 Interest rate swap-…0824.xml` | 03_irs–10_irs, 23_irs–30_irs (16) | rivista: regime composto nel testo, refusi, testo di 08 e 28 riscritto, colonna vuota tolta, «senza separatore delle migliaia» nelle 11 in euro; risposte corrette |
| `domande-12 Interest rate swap-nuove 31-64.xml` | 31_irs–64_irs | nuove, verificate (50/50 insieme alle originali) |
| `…N0-13 Markowitz-…0824.xml` | 01–05 | rivista: solo virgola, refusi; risposte corrette |
| `domande-13 Markowitz-nuove 06-60.xml` | 06–60 Markowitz | nuove, verificate (60/60 senza errori) |

In tutto: 60 domande sui tassi forward, 50 sugli swap, 60 su Markowitz.

I PDF `* Revisione tentativo | Esami.pdf` sono anteprime del docente con le soluzioni. Contengono solo il nome dell'autore, nessun dato di studenti.

Categorie Moodle: `$course$/top/Esercizi_Esame_Luca_Grosset/<NN Nome>`. I file originali hanno fine riga CRLF: vanno modificati in Python con `open(..., newline='')`.

**Criteri per le domande nuove** (forward, swap, Markowitz):
- calcolo esatto con `Fraction`, oppure `Decimal` a 60 cifre;
- il valore esatto deve stare ad almeno 0,15 unità dell'ultima cifra dal confine di arrotondamento: 0,0015 punti percentuali per le risposte in %, 0,15 € per quelle in euro;
- nessuna risposta in % che finisce con 0, nessuna risposta in euro uguale a 0;
- stessa risposta con un calcolo in virgola mobile, come in un foglio di calcolo;
- gli arrotondamenti intermedi non si controllano più (vedi §0). `genera_forward.py` e `genera_markowitz.py` contengono ancora quei controlli (arrotondamenti intermedi a 4–8 decimali), che ora non servono;
- verifica finale indipendente: un secondo script rilegge l'XML, ricava i dati dal testo e ricalcola. Per gli swap è `strumenti/verifica_swap.py`, per forward e Markowitz `strumenti/verifica_forward_markowitz.py` (aggiunto il 4/12/2026: 170/170 risposte corrette su tutti e sei i file).

**Tassi forward:** (1+i_s)^s (1+f)^(t−s) = (1+i_t)^t. L'approssimazione lineare (t·i_t − s·i_s)/(t−s) sbaglia 17 delle 50 nuove domande, ed è voluto. Le curve sono crescenti, con tassi multipli di 0,05%; ogni coppia (s,t) compare 5 volte; una tabella per domanda.

**Interest rate swap** (5 anni; chi sottoscrive paga il fisso e riceve il variabile; flussi annui posticipati). Con v_k = (1+i_k)^(−k) e f_k = (1+i_k)^k/(1+i_(k−1))^(k−1) − 1 il valore alla sottoscrizione è V = Σ N_k (f_k − c_k) v_k. Poiché f_k v_k = v_(k−1) − v_k, con nozionale costante la gamba variabile vale N(1 − v_5). Sette tipi di domanda, circa 7 per tipo contando le originali (tra parentesi le nuove):
- nozionale costante: valore con tasso fisso costante (31–33) o crescente (34–38), tasso fisso di equilibrio (39–43), i(5) che annulla il valore (59–64);
- nozionale decrescente: valore con tasso fisso costante (44–48) o crescente (54–58), tasso fisso di equilibrio (49–53).

Tasso di equilibrio: c = Σ N_k f_k v_k / Σ N_k v_k. Per i(5): v_5 = (1 − c·S_4)/(1 + c), con S_4 = v_1 + … + v_4.

Nelle nuove le curve sono crescenti, con tassi multipli di 0,05% tra 1% e 6%, tutte diverse tra loro e dalle originali; 7 delle 18 risposte in euro sono negative. Nelle originali alcune tabelle servono per più domande (03 e 23; 04, 05, 06, 24 e 25; 07, 08 e 09; 27 e 28): sono rimaste così.

**Markowitz (portafoglio di minima varianza):** w = Σ⁻¹1/(1ᵀΣ⁻¹1). Dati:
- μ: interi tra 1% e 15%;
- σ: interi tra 5% e 30%;
- ρ: multipli di 5% tra −20% e 40%.

Ogni Σ è definita positiva; 22 domande su 55 hanno qualche peso negativo. Con i pesi ricopiati a soli 3 decimali l'ultima cifra può cambiare. Era stata proposta la frase «utilizzare almeno 4 cifre decimali nei calcoli intermedi», ma non serve: all'esame c'è il foglio di calcolo (§0).

## 4. Script in `strumenti/`

Si lanciano con `python3`. Vanno tenuti qui: lo scratchpad delle sessioni è temporaneo.

- `genera_forward.py out.json` (seme 20261126), poi `scrivi_forward.py out.json file.xml`.
- `genera_markowitz.py out.json` (seme 20261127), poi `scrivi_markowitz.py out.json file.xml`.
- `genera_swap.py out.json` (seme 20261128), poi `scrivi_swap.py out.json file.xml`, che numera da 31_irs. Rilanciati il 27/11, riproducono identico il file in `domande/`.
- `verifica_swap.py file.xml [altro.xml …]`: verifica indipendente delle domande sugli swap. Ricava i dati dal testo e ricalcola con `Decimal` a 60 cifre, con un procedimento diverso da quello di `genera_swap.py`; controlla anche gli elenchi tra parentesi, il formato delle risposte, «senza separatore delle migliaia» e le tabelle ripetute. Sui due file degli swap: 50/50 risposte corrette.
- `fix_forward.py file.xml`, `fix_swap.py file.xml`: correzioni di testo già applicate alle domande originali. Se si rilanciano si fermano per assert, senza toccare il file.
- `anteprima_domande.py out.html file1.xml [file2.xml …]`: crea una pagina HTML autonoma che mostra le domande come in Moodle, con una scheda per file, la casella di risposta e la soluzione in verde (casella «mostra soluzioni» per nasconderle). L'anteprima di tutte le 170 domande è salvata in `statistica/anteprima_domande.html`: si apre con un doppio clic e non serve un server. Non va su git perché contiene le soluzioni. Per rigenerarla, da `statistica/domande/`:
  `python3 ../strumenti/anteprima_domande.py ../anteprima_domande.html *N0-11*.xml "domande-11 "*.xml *N0-12*.xml "domande-12 "*.xml *N0-13*.xml "domande-13 "*.xml`
- `slide_fondi_pensione.py`, `slide_intro_fondo_pensione.py`, `slide_plus_minusvalenze.py`: costruiscono le slide aggiunte, partendo dal pptx scompattato. Sono già applicati e servono solo come riferimento.

## 5. Prossimi passi

**Alla ripresa (dopo il 10/12/2026):** il lavoro su `economia/` prosegue argomento per argomento. Le slide di `01`, `02` e `03` sono fatte, e in `11-simulazione_montecarlo` c'è la guida a XLRisk (11/12, §6); le prossime slide sono quelle di `04-ammortamenti`, sul quiz 03_Ammortamenti, con lo stesso preambolo (vedi «Come si fanno le slide» in §6). Resta aperta anche la revisione del quiz sulle obbligazioni (fine di §6). Chiedere all'autore da dove vuole ripartire.

**In corso (29/11):** l'autore rilegge con calma le 170 domande in `anteprima_domande.html`. Alla ripresa, chiedere le osservazioni emerse dalla lettura e correggere i file XML (fine riga CRLF negli originali, verifica esatta di ogni risposta modificata, vedi §3), poi rigenerare l'anteprima.

Le domande su forward, swap e Markowitz sono riviste e complete.

Da decidere, se l'autore vuole:
- swap 08 e 26: le risposte finiscono con 0 (2,90 e 3,20). Il testo chiede due cifre decimali, ma con la correzione rigida chi scrive «2,9» viene segnato sbagliato. Si possono lasciare così oppure cambiare leggermente i dati.

## 6. Insegnamento di Matematica Finanziaria (`economia/`)

Insegnamento di 42 ore per la laurea magistrale MAFiB (Dipartimento di Scienze Economiche, Padova), **erogato in italiano** (il curriculum è tutto in italiano, lo ha precisato l'autore il 10/12/2026): 21 lezioni da 1,5 ore effettive.

Le cartelle sono per **argomento**, non per lezione: un argomento può occupare più di una lezione da 1,5 ore. Ogni cartella ha le sottocartelle `slide/`, `esercizi/`, `appunti/` ed `excel/`; quelle vuote contengono un `.gitkeep`, che serve solo a farle registrare da git (va tolto quando la cartella si riempie).

| Cartella | Contenuto (9/12/2026) |
|---|---|
| `01-introduzione_al_corso` | `slide/`: `EducazioneFinanziaria.pptx` (copia della presentazione in `statistica/`) e la versione Beamer, `EducazioneFinanziaria.tex` con il PDF e le immagini in `img/` (33 slide, vedi sotto) |
| `02-leggi_finanziarie` | `esercizi/`: quiz 01_Leggi_capitalizzazione, 40 domande; `slide/`: `LeggiFinanziarie.tex` e PDF (15 slide, vedi sotto); `appunti/`: foglio informativo del conto deposito illimity e dati del BTP Strip Feb29 e del BTP 1/5/2031 6% |
| `03-rendite` | `esercizi/`: quiz 02_Rendite, 40 domande; `slide/`: `Rendite.tex` e PDF (16 slide, vedi sotto) |
| `04-ammortamenti` | `esercizi/`: quiz 03_Ammortamenti, 39 domande |
| `05-valutazione_investimenti` | `excel/`: quiz 04_Valutazione_investimenti, 40 domande (messo in `excel/`, non in `esercizi/`) |
| `06-tassi_forward` | `esercizi/`: forward nuove 23-72 (copia di `statistica/domande/`) |
| `07-interest_rate_swap` | `esercizi/`: swap nuove 31-64 (copia di `statistica/domande/`) |
| `08-obbligazioni` | `esercizi/`: quiz 07_Obbligazioni, 55 domande cloze, **da rivedere tutte** (vedi sotto) |
| `09-markowitz` | `esercizi/`: Markowitz nuove 06-60 (copia di `statistica/domande/`) |
| `10-fondo_pensione` | vuota |
| `11-simulazione_montecarlo` | `appunti/`: `GuidaXLRisk.tex` e PDF (guida a XLRisk, 10 pagine, vedi sotto); `excel/`: `Portafoglio.xlsx` e `Prelievi.xlsx`. Fino all'11/12 la cartella si chiamava `11-struttura_a_termine` |

Accanto alle cartelle degli argomenti c'è `economia/strumenti/` con gli script di verifica e correzione (si lanciano da `economia/`, con `python3 strumenti/<script> <file.xml>`) e `logo_unipd.py`, che ricolora il logo dell'Università per le slide.

**Slide di `01` in Beamer (9/12/2026).** `slide/EducazioneFinanziaria.tex` è la presentazione pptx rifatta in Beamer, con il PDF accanto. Si compila da `slide/` con `latexmk -lualatex EducazioneFinanziaria`. Le immagini sono in `slide/img/` e si chiamano `sNN-…`, dove NN è il numero della slide nel pptx.
- **Stile scelto dall'autore** fra quattro proposte, il «D minimale»:
  - 4:3, sfondo bianco;
  - titolo scuro a sinistra, sottotitolo rosso B3071B con un breve filo rosso;
  - testo in Source Sans 3, formule in Latin Modern Math;
  - piè di pagina con il sigillo, il link alla fonte e il numero.
- **Caratteri uniformi.** L'autore non vuole caratteri e dimensioni diversi: è il motivo per cui non gli piace PowerPoint. Il testo è a 11 punti in tutte le slide. Per altre presentazioni si parte da questo preambolo. Se una slide non entra, si chiede all'autore prima di rimpicciolirla o di dividerla.
- **Slide 29 e 30 divise.** Su richiesta dell'autore le slide 29 e 30 del pptx sono divise in due ciascuna, quindi le slide sono 33. Nei commenti del `.tex` i numeri sono quelli del pptx (29a, 29b, 30a, 30b).
- **Altre differenze dal pptx**, tutte di impaginazione:
  - in copertina ci sono il titolo e l'Università;
  - «E pur si muove!» non è più in grassetto;
  - le sottolineature sono diventate testo rosso, con il comando `\argomento`;
  - nella slide 8 ogni pilastro sta su una riga («Primo Pilastro: LIQUIDITÀ»);
  - la citazione di Petrolini (17) è in corsivo con il filo rosso;
  - i loghi dei broker (18) sono in una griglia;
  - «Accesso», «Costi fissi» e «Costi variabili» (19) sono in grassetto;
  - le righe vuote sono diventate uno stacco uniforme.
- **Note per chi presenta.** La nota della slide 3 c'è. Quella della slide 1, con nomi di persone, non è stata copiata.
- **Logo e sigillo.** Il logo rosso e il sigillo vengono da `img/logo-unipd.png`, il logo bianco del pptx, con `strumenti/logo_unipd.py`.
- **Controllo del testo.** Il testo è stato confrontato pagina per pagina con una conversione fedele al pptx, che ora è nel Cestino come `EducazioneFinanziaria-fedele-pptx.tex` e `.pdf`. Coincide, a parte le differenze elencate sopra.
- **Come guardare le pagine:** `/usr/local/bin/gs -sDEVICE=png16m -r150 -o p%02d.png EducazioneFinanziaria.pdf`. Il testo che Ghostscript estrae da un PDF di LuaLaTeX non ha spazi, quindi i confronti si fanno sui caratteri.

**Slide di `02` (10/12/2026).** `slide/LeggiFinanziarie.tex` ha lo stesso preambolo di `01`. Si compila da `slide/` con `latexmk -lualatex LeggiFinanziarie`; dopo, `latexmk -c` toglie i file ausiliari.
- **Contenuto:** interesse semplice e composto (formule dirette e inverse), tassi equivalenti, un BTP a cedola fissa (Btp-1mg31 6%: j₂ = 6%, cedola semestrale 3%; richiesto dall'autore per spiegare il significato di j), tasso annuo nominale convertibile, convenzione lineare e riepilogo. Coprono tutti i tipi di esercizio del quiz; nei commenti del `.tex` c'è il numero degli esercizi di ogni slide.
- **Esempio per l'interesse semplice:** il conto deposito illimity. Il foglio informativo dell'8/10/2026 è in `appunti/` e dice «non applica la capitalizzazione periodica», con divisore anno civile.
- **Esempio per l'interesse composto:** il BTP Strip Feb29 (IT0005367906). Al prezzo di 92,96 (9/12/2026), con regolamento a T+2 e 783 giorni alla scadenza, il rendimento composto è 3,46%, come quello lordo della scheda di Borsa Italiana; il netto è 3,04%. I dati sono in `appunti/`. I CTZ non vanno bene come esempio: non si emettono più da marzo 2021.
- **Differenza dal template:** le formule usano `Scale=MatchUppercase` al posto di `MatchLowercase`, perché altrimenti risultavano più grandi del testo.
- **Dati in tabella:** al posto delle immagini dei documenti ci sono tabelle con la fonte nel piè di pagina.

**Slide di `03` (10/12/2026).** `slide/Rendite.tex` ha lo stesso preambolo di `02`. Si compila da `slide/` con `latexmk -lualatex Rendite`.
- **Ordine voluto dall'autore:** tasso del periodo, linea del tempo, serie geometrica (slide richiesta dall'autore: «non è un'applicazione banale»), valore attuale, poi montante. Seguono rendita anticipata, perpetua, differite, tasso, foglio di calcolo e riepilogo. Nei commenti del `.tex` ci sono gli esercizi di ogni slide.
- **Esempi:** la definizione di rendita non ha esempi di prodotti, perché i prodotti saranno trattati più avanti. Negli esempi numerici le etichette restano, su richiesta dell'autore: pensione integrativa, PAC, borsa di studio.
- **Rendita anticipata differita:** la slide scrive la convenzione usata nelle risposte di 03/17 e 37, cioè prima rata alla fine del differimento.
- **Funzioni di Excel:** sono scritte in Source Sans, non in carattere a spaziatura fissa, per tenere i caratteri uniformi.

**Guida a XLRisk (11/12/2026).** Richiesta dell'autore: una guida in italiano al componente aggiuntivo XLRisk per Excel (https://github.com/pyscripter/XLRisk), con un PDF come modello. Il modello è il capitolo 9 («Portfolio Models») di Charnes, *Financial Modeling with Crystal Ball and Excel*, in `~/Library/CloudStorage/OneDrive-UniversitàdegliStudidiPadova/PortfolioRisk.pdf` (fuori dal repository).
- **Contenuto** (`appunti/GuidaXLRisk.tex`, documento `article` con Source Sans 3 come le slide; formule e comandi di Excel in rosso con `\xl`, niente spaziatura fissa): installazione su Windows e Mac, scheda e opzioni, funzioni di rischio, modello a un periodo con i dati di Charnes, soluzione analitica con il Risolutore, prelievi in pensione su 30 anni, errori frequenti, esercizi. Si compila da `appunti/` con `latexmk -lualatex GuidaXLRisk`.
- **Cose trovate nel codice di XLRisk** (`Source/*.bas`, `*.cls`), scritte nella guida:
  - `RiskLogNorm(m; s)` usa `LOGNORM.INV`: m e s sono media e dev. standard del logaritmo, anche se il wiki dice il contrario;
  - `RiskCorrmat` raggruppa le funzioni per indirizzo della matrice, quindi non serve per 30 anni indipendenti: nel modello pluriennale i rendimenti si correlano con Cholesky su `RiskNormal(0;1)`;
  - le correlazioni sono di rango (Iman-Conover); non ci sono distribuzioni troncate (si usa `MAX(0;…)`); la funzione esponenziale si chiama `RiskExpon`.
- **Niente OptQuest:** al suo posto il Risolutore (ottimo analitico circa 17%, 16%, 0%, 67%, rendimento 8,32%; il libro dice 18/16/0/66) e una tabella dati ricalcolata durante la simulazione (opzione «Calculate data tables during simulation»).
- **Valori di controllo** calcolati in Python puro, con lo stesso modello: allocazione uniforme media 10.986 e dev. standard 1.420 (Pearson); prelievi con quote 20/10/0/70 e 20.000 iterazioni: solvibilità 99,6% al 3%, 94,0% al 4%, 75,1% al 5%. Nella guida sono detti «indicativi».
- **Fogli Excel:** `excel/Portafoglio.xlsx` (fogli `Portafoglio` e `Analitica`) e `excel/Prelievi.xlsx` (Cholesky calcolato da formule, tabella dati `=TABELLA(;F3)` già costruita) sono generati da `economia/strumenti/crea_excel_xlrisk.py`. Lo script richiede openpyxl, che non è installato nel Python di sistema: l'11/12 è stato usato un ambiente virtuale nello scratchpad (`python3 -m venv venv && venv/bin/pip install openpyxl`). Le celle del foglio sono quelle delle Figure 1 e 2 della guida: se cambia la guida, va cambiato lo script.
- **Verifica:** i file sono stati aperti in Excel per Mac via AppleScript (`osascript`, chiusi senza salvare). Le formule senza XLRisk danno i valori attesi; **le celle con le funzioni di XLRisk non sono state provate**, perché XLRisk non è installato in Excel. Se all'apertura mostrano `#NOME?`, serve un ricalcolo completo (Ctrl/Cmd+Alt+F9).
- **Aperto:** provare i due fogli con XLRisk caricato; l'orizzonte aleatorio (tavola di mortalità con `RiskDiscrete`) è solo descritto, perché servirebbe una tavola ISTAT da scaricare (chiedere prima).
- **Strumenti:** pdftoppm non c'è, quindi per leggere un PDF si usa Ghostscript (`gs -sDEVICE=txtwrite` per il testo, `-sDEVICE=png16m` per le pagine).

I quiz 01–04 e 07 vengono dal corso 2021-2022 (categoria Moodle `$course$/top/Esercizi Matematica Finanziaria/<NN_Nome>`, fine riga LF).

**Una sola categoria per quiz (10/12/2026).** Su richiesta dell'autore le sottocategorie `NN_Esame` e `NN_Esercizi` dei quiz 02–05 e 08 sono state unite nella categoria principale, che tiene il nome di prima. Le domande sono in ordine di nome (01, 02, …) e il loro testo non è cambiato. Lo ha fatto `strumenti/unisci_categorie.py`, che si ferma per assert se lo si rilancia. Dopo l'unione le verifiche danno tutte risposte corrette: 40, 40, 39, 40 e 55.

**Nota uniforme sull'arrotondamento (10/12/2026).** Nei quiz 02–07 e 09 di `economia/` (08 escluso, va rifatto) le vecchie indicazioni di arrotondamento sono state tolte. Al loro posto c'è, alla fine del testo, una di tre note:
- EUR: «(Importi arrotondati all'euro come in Excel: 1234,32 € → 1234)»;
- PCT: «(Percentuali con due decimali, arrotondate come in Excel, senza %: 3,27% → 3,27)»;
- DEC: «(Due decimali, arrotondati come in Excel: 4,8333 → 4,83)».

I numeri:
- 288 domande cambiate: 115 EUR, 151 PCT, 22 DEC;
- 10 senza nota: in 03, 8 domande che chiedono il più piccolo intero; in 04, la 19 e la 39, che chiedono il numero di rate;
- le domande che prima non dicevano come arrotondare (02/19 e 39, tutte le 04, 05/05 08 09 12 13 25 29 32 33) ora hanno la nota;
- 05/28 è passata da «due cifre decimali» a PCT.

Lo script è `strumenti/nota_arrotondamento.py`, che si ferma per assert se lo si rilancia. Le risposte non sono cambiate e tutte le verifiche danno risposte corrette.

Due cose da sapere:
- `verifica_swap.py` (in `statistica/strumenti/`) segnala ancora «manca senza separatore delle migliaia» nelle 18 domande in euro del quiz 07. È un controllo sul vecchio testo; i valori sono tutti giusti.
- Le copie di forward, swap e Markowitz in `economia/` ora differiscono da quelle in `statistica/domande/`, che restano con il testo vecchio.

`controlla_testi.py` riconosce ora anche le nuove note.

**Verifica del 9/12/2026.** Ogni risposta è stata ricalcolata in modo esatto (`Decimal` a 60 cifre, `comune.py`):
- **02–05** (leggi, rendite, ammortamenti, valutazione investimenti): `verifica_02_leggi.py` … `verifica_05_investimenti.py` ricavano i dati dal testo. **159/159 risposte corrette.** I refusi sono stati corretti con `fix_refusi.py` (36 sostituzioni, solo nei testi; se rilanciato si ferma per assert); `controlla_testi.py` non ne trova altri.
- **08 obbligazioni** (cloze): in `verifica_08_obbligazioni.py` i dati sono ricopiati a mano; gli spazi nelle risposte sono segnalati a parte. All'inizio 44 domande su 55 senza differenze.
  **Corretto il 9/12/2026, ora 55/55.** Prima con `fix_obbligazioni.py` (solo risposte):
  - 36 (07_Obbligazioni): 31259 e 5,04 → **30944** e **3,89** (le vecchie risposte non erano compatibili con i dati);
  - Esame 06: 1,62 → **1,64** (Act/365, 197 giorni; 1,62 veniva dalla base 360, le altre quattro domande dello stesso tipo usano 365);
  - Esercizi 29: 14,67 → **14,68** (esatto 14,6765, margine 0,148).

  Poi, su proposta approvata dall'autore, con `fix_obbligazioni_proposte.py` (17 domande):
  - Esercizi 27: scarto 0,07% → **0,05%** (con 0,07% il rendimento esatto 4,37504 era a 0,004 dal confine); risposte **991** e **3,69**;
  - scadenza del secondo ZCB (Esercizi 31, 33, 35; Esame 32, 34): ora si arrotonda al giorno più vicino e il testo lo dice («Arrotondare il numero di giorni all'intero più vicino.»). Moodle prima troncava i giorni. I prezzi di 32 e 34 erano costruiti su 142 e 109 giorni, quindi le risposte sono ora **30/07/2017** e **14/05/2017**. In 31 il secondo prezzo è ora **1498,26** (8 giorni, risposta 11/02/2017 invariata). In 35 è **1741,34** (121 giorni, risposta 26/05/2017 invariata). In 33 non cambia nulla;
  - refusi: «mancavanO» (47); virgola decimale al posto del punto in 13 domande (36, 06, 07, 08, 09, 10, 22, 24, 31–35); tolto lo spazio iniziale in 5 risposte (46, 21, 27, 32, 35).

  Entrambi gli script si fermano per assert se rilanciati. `verifica_08_obbligazioni.py` controlla anche che i dati ricopiati compaiano nel testo delle domande cambiate.
- **Non toccato, da decidere con l'autore:**
  - 20 risposte che finiscono con 0 (02: 03 12 13 14 24 31 33 34; 03: 15 19 35; 05: 01 03 21 23 34; 08: 21 25 28 30);
  - domande che non dicono come arrotondare: 04 tutte; 05: 05 08 09 12 13 25 29 32 33; 02: 19 39; 08 quasi tutte;
  - convenzioni usate nelle risposte ma non scritte nel testo: 03/17 e 37 rendita differita anticipata con la prima rata alla fine del differimento (con l'altra regola 311 e 364); 05 periodo di recupero con interpolazione lineare tra le date dei flussi; 08/51–55 tassa del 12,5% pagata all'acquisto (aliquota e momento non scritti); 08 rendimenti composti annui e Act/365.

**Come si fanno le slide di un argomento** (metodo seguito per `02` e `03` il 10/12/2026):
1. leggere tutti gli esercizi del quiz della cartella (`python3 strumenti/stampa_domande.py <file.xml>`) e dividerli per tipo: le slide devono bastare per risolverli tutti;
2. proporre in chat lo schema e il testo di ogni slide, con esempi numerici ricalcolati che non ripetano i dati degli esercizi; scrivere il `.tex` solo dopo il sì;
3. partire dal preambolo di `03-rendite/slide/Rendite.tex`, copiare in `slide/img/` il logo e il sigillo, compilare con `latexmk -lualatex`, guardare ogni pagina in PNG (Ghostscript, §6) e correggere ciò che sborda senza cambiare la dimensione del testo;
4. alla fine `latexmk -c`, spostare nel Cestino `.nav` e `.snm` e togliere i `.gitkeep` delle cartelle riempite.

Preferenze emerse:
- l'autore vuole esempi tratti da prodotti veri, con il documento scaricato e messo in `appunti/`, ma chiede il permesso prima di ogni download;
- vuole anche le slide che preparano un passaggio non banale, come quella sulla serie geometrica prima del valore attuale;
- l'ordine degli argomenti lo decide lui;
- caratteri uniformi anche nelle funzioni di Excel, senza carattere a spaziatura fissa.

**Da fare: rivedere tutte le domande sulle obbligazioni** (quiz 07_Obbligazioni in `08-obbligazioni/esercizi/`). Lo ha chiesto l'autore il 9/12/2026: così come sono non gli piacciono. Le correzioni del 9/12 hanno reso giuste le risposte, ma non bastano. I punti ancora aperti sul quiz 08 elencati sopra (risposte che finiscono con 0, arrotondamenti non indicati, convenzioni non scritte) rientrano in questa revisione. Alla ripresa chiedere all'autore che cosa non va e come vuole le nuove domande, poi proporle in chat prima di inserirle (§0) e verificarle in modo esatto.

Scelte dell'autore:
- niente calendario né date: la struttura si riusa in più anni accademici;
- nomi delle cartelle in italiano, nella forma `NN-argomento`.

Lo scheletro iniziale (`lezione-01` … `lezione-21`) è stato sostituito il 9/12/2026 da queste 11 cartelle (l'11/12 `11-struttura_a_termine` è diventata `11-simulazione_montecarlo`); `lezione-12` … `lezione-21` sono nel Cestino.
