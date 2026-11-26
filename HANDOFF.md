# Handoff — matematica-finanziaria (scritto il 26 novembre 2026)

Cartella: `/Users/luca.grosset/Documents/matematica-finanziaria`, repository git, ramo `main`.
Remote: `https://github.com/grosset72/matematica-finanziaria.git` (pubblico).
Push con `GIT_TERMINAL_PROMPT=0 git push`; `gh` non è installato.

## 0. Regole di lavoro (richieste dell'autore)

- Si scrive in italiano.
- **Prima si mostrano i contenuti, poi si inseriscono.** Per le slide: testo proposto in chat, inserimento solo dopo il sì.
- **Controllare le regole sulle fonti**, soprattutto quelle fiscali e del 2026. L'autore aveva ragione sul limite di 5.300 € (Legge 199/2025).
- **Domande Moodle: correzione rigida**, cioè una sola risposta esatta, con la **virgola decimale**. Le alternative col punto sono state tolte su richiesta. Non c'è margine per gli studenti: ogni risultato va verificato in modo esatto (vedi §3).
- **Commit e push solo su richiesta**, con messaggio in italiano e la riga
  `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- I file cancellati vanno nel Cestino (`~/.Trash`), non si eliminano definitivamente.

## 1. Stato di git

Ultimo commit pubblicato: `69781e6`, "55 nuove domande su Markowitz (06-60)". Prima di questo:
- `17be689` Markowitz: solo virgola decimale e refusi;
- `e985c68` 50 nuove domande sui tassi forward (23-72);
- `6daa499` tassi forward: regime composto nel testo e refusi;
- `33c6dcc` presentazione e domande Moodle (primo commit).

Ancora da committare: questo `HANDOFF.md` e la cartella `strumenti/`.

`.gitignore` contiene `.DS_Store` e `*_backup_*.pptx`.

## 2. Presentazione `EducazioneFinanziaria.pptx` (31 slide, 4:3)

**Slide aggiunte in questa sessione** (numero nella presentazione → file in `ppt/slides/`):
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
| `…N0-13 Markowitz-…0824.xml` | 01–05 | rivista: solo virgola, refusi; risposte corrette |
| `domande-13 Markowitz-nuove 06-60.xml` | 06–60 Markowitz | nuove, verificate (60/60 senza errori) |
| `…N0-12 Interest rate swap-…0824.xml` | 16 domande (03_irs, …) | **da rivedere: prossimo passo** |

I PDF `* Revisione tentativo | Esami.pdf` sono anteprime del docente con le soluzioni. Contengono solo il nome dell'autore, nessun dato di studenti.

Categorie Moodle: `$course$/top/Esercizi_Esame_Luca_Grosset/<NN Nome>`. I file originali hanno fine riga CRLF: vanno modificati in Python con `open(..., newline='')`.

**Criteri di precisione** (applicati a forward e Markowitz, da riusare per gli swap):
- calcolo esatto con `Fraction`, oppure `Decimal` a 60 cifre;
- il valore esatto deve stare ad almeno 0,0015 punti percentuali dal confine di arrotondamento x,xx5;
- nessuna risposta che finisce con 0;
- stessa risposta anche con i calcoli intermedi di uno studente: arrotondamenti a 4–8 decimali, procedure diverse, virgola mobile;
- verifica finale indipendente: un secondo script rilegge l'XML, ricava i dati dal testo e ricalcola.

**Tassi forward:** (1+i_s)^s (1+f)^(t−s) = (1+i_t)^t. L'approssimazione lineare (t·i_t − s·i_s)/(t−s) sbaglia 17 delle 50 nuove domande, ed è voluto. Le curve sono crescenti, con tassi multipli di 0,05%; ogni coppia (s,t) compare 5 volte; una tabella per domanda.

**Markowitz (portafoglio di minima varianza):** w = Σ⁻¹1/(1ᵀΣ⁻¹1). Dati:
- μ: interi tra 1% e 15%;
- σ: interi tra 5% e 30%;
- ρ: multipli di 5% tra −20% e 40%.

Ogni Σ è definita positiva; 22 domande su 55 hanno qualche peso negativo. Con i pesi ricopiati a soli 3 decimali l'ultima cifra può cambiare. Era stato proposto di aggiungere «utilizzare almeno 4 cifre decimali nei calcoli intermedi», ma l'autore non ha deciso.

## 4. Script in `strumenti/`

Erano nello scratchpad della sessione, che è temporaneo; ora sono copiati qui. Si lanciano con `python3`.

- `genera_forward.py out.json` (seme 20261126), poi `scrivi_forward.py out.json file.xml`.
- `genera_markowitz.py out.json` (seme 20261127), poi `scrivi_markowitz.py out.json file.xml`.
- `fix_forward.py file.xml`: correzioni di testo già applicate alle domande forward originali; la riesecuzione fallisce per assert.
- `slide_fondi_pensione.py`, `slide_intro_fondo_pensione.py`, `slide_plus_minusvalenze.py`: costruiscono le slide aggiunte, partendo dal pptx scompattato. Sono già applicati e servono solo come riferimento.

## 5. Prossimi passi

1. **Rivedere le 16 domande sugli interest rate swap**, come per forward e Markowitz: capirle, verificare ogni risposta in modo esatto e segnalare testo, refusi e formato decimale. Poi, se l'autore lo chiede, generarne di nuove.
2. Eventualmente, aggiungere a Markowitz la frase sulle 4 cifre decimali (da decidere).
