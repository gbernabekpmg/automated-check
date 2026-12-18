# Stato del progetto automated-check

Ultimo aggiornamento: 2026-12-18. Ultima patch funzionale: DTV-P4, classificazione e applicabilità della dichiarazione/attestazione DNSH (commit «DTV-P4 Improve DNSH declaration classification and applicability», sezione D), collaudo in Edge ed Excel desktop da eseguire. Patch precedente: DTV-P3, riconoscimento delle motivazioni NA per riga (`ae0970b` «DTV-P3 Recognize DNSH NA justifications per row», sezione D), collaudo mirato in Edge positivo secondo l'utente (caso misto P3f); apertura in Excel desktop non riferita. Patch precedente: DTV-P2, separazione delle varianti della stessa scheda DNSH nella compilazione preliminare (commit «DTV-P2 Separate DNSH checklist variants in compilation checks», sezione D), collaudo in Edge positivo secondo l'utente sui casi T5 e T6 (Scheda 6 con una sola sezione compilata); apertura in Excel desktop non riferita. Patch precedente: DTV-P1, esclusione delle intestazioni delle tabelle DNSH dal rilevamento delle risposte e delle motivazioni (`1bfd19d` «DTV-P1 Exclude DNSH table headers from response detection», sezione D), collaudo in Edge positivo secondo l'utente; apertura in Excel desktop non riferita. Patch precedente: note brevi dell'export Excel generate dai dati strutturati, con foglio «Dettaglio note» (commit «Generate concise Excel notes from structured data», sezione D-sexies), collaudo in Edge ed Excel desktop da eseguire. Prima versione di «Compact Excel Notes»: `e1a9f19` «Improve Excel export notes readability», collaudo in Edge ed Excel desktop non soddisfacente secondo l'utente. Patch precedente: riconoscimento della dichiarazione sugli obblighi PNRR distinta dalle dichiarazioni di conflitto di interessi (`e00aa9a`, sezione D-quinquies), con collaudo positivo in Edge riferito dall'utente. Patch precedente sui Giustificativi: pre-controllo Fattura + Allegato 12, sul branch `feature/giustificativi-mode` (`7d59ac0`, `5df3321`, `aaf56e8`, sezione D-quater), con collaudo positivo in Edge riferito dall'utente. Patch precedente sull'export: allineamento dell'export Excel alla checklist manuale, sul branch `uniform-layout`: `5b37bf0` «Align Excel export with manual checklist layout», `2ae738a` «Match manual checklist outcome styling», `71dbb88` «Render checklist outcomes with Marlett symbols». Ultima patch DNSH: M7d, commit `8332bc7` «Add DNSH per-row comment association». M7c: `ee212bd` «Add DNSH question-answer cell association». M7b: `f5ce14a` «Add structural DNSH checklist table reconstruction». M6b3: `8c9d5b4` «Add per-file signature details for DNSH checklists». M6b2: `1921e4a` «Add per-file CUP and CIG notes for DNSH checklists». M6b1: `dbdd69f` «Extend CIG extraction and flag uncertain TE sources», con la correzione `ce61426` «Preserve relevant TE fallback with discordant communications». La correzione M7a è il commit `a073d53`.

Questo documento riassume lo stato operativo. Il codice e la cronologia Git sono la fonte definitiva: prima di ogni modifica verificare branch, HEAD e `git status --short`.

Legenda stati di test:
- **Auto**: test automatici (headless, in memoria, fixture sintetiche).
- **Manuale**: prova in Edge/Chrome con file reali.
- **Da verificare**: test non eseguito o esito non documentato.

## A. Obiettivo del progetto

Applicazione HTML/JavaScript offline per il pre-controllo della documentazione delle procedure di gara PNRR (Missione 6 Salute). L'app propone esiti ed evidenze a supporto della revisione umana e non sostituisce il giudizio del controllore.

## B. Architettura

- **App principale:** `app/Checklist_procedura_gara.html`. File unico con HTML, CSS e JavaScript, usato offline da `file://` in Edge o Chrome. Nessun server, CDN o API esterna.
- **Librerie incorporate:** JSZip (lettura e scrittura Excel) e pdf.js (estrazione del testo PDF, con worker interno). Non vanno modificate.
- **Elaborazione locale:** i file vengono letti nel browser. La scelta del parser si basa sui byte: PDF diretti, buste CMS/CAdES (`.p7m`) con PDF interno, firme PAdES.
- **Output Excel:** generato da `sheetXml` e `refXml` (JSZip, nessun file modello letto a runtime). Dal branch `uniform-layout` il layout segue la checklist manuale `Checklist_pulita.xlsx`, non versionata nel repository: una sezione per documento e una riga per verifica, esito in F, integrazioni manuali in G, note automatiche in H, riepilogo sotto la tabella, foglio Riferimenti invariato (sezione D-ter). `app/Checklist_procedura_pulita.xlsx` corrisponde al layout precedente e non è stato aggiornato.
- **Configurazione dei controlli:** oggetto `CL` nell'HTML, con le voci di verifica e le tipologie documentali.
- **Dati di riferimento CUP/CIG/RUP:** oggetto `REF` incorporato nell'HTML, derivato dall'elenco Excel in `app/`. È un dato aggiornabile, non una fonte definitiva sul RUP in carica. Va modificato solo con una patch dedicata.
- **Prototipo Python:** `python-prototype/Scripts/` è un banco di prova per lettura e classificazione. Non è una dipendenza dell'app.
- **Documentazione utente:** `app/LEGGIMI.txt` e `docs/Controlli_app_checklist_gara.pdf`.

## C. Stato delle funzionalità

| Funzionalità | Implementato | Auto | Manuale |
|---|---|---|---|
| Acquisizione PDF/P7M | sì | sì | da verificare |
| Identificazione del formato effettivo (byte, non estensione) | sì (`e788e34`) | sì | da verificare |
| Firme PAdES/CAdES (rilevamento, non validazione completa) | sì | sì (fixture sintetiche) | da verificare |
| Scansioni e immagini → verifica manuale; Office → richiesta PDF/P7M | sì | sì | da verificare |
| Accesso OneDrive con nuovi tentativi e richiesta di riselezione | sì (`b9a8c46`, `61cce05`) | sì (headless) | da verificare |
| Drag & drop | sì (`62c9b1c`) | sì (headless) | da verificare |
| Classificazione documentale per contenuto | sì (`e474b10`) | sì | da verificare |
| Estrazione CUP/CIG e confronto con `REF` (estrazione CIG estesa in M6b1) | sì (`dbdd69f`) | sì | parziale (collaudo M6a; nuove forme del CIG coperte solo da test automatici) |
| Avviso CUP/CIG per fascicoli misti (M6a) | sì (`c6b1db6`) | sì | sì, in Edge: riga Excel «Verifiche automatiche» (dettaglio espandibile HTML da verificare) |
| RUP: verifica a cascata dal RUP dichiarato | sì (`2ad36da`) | sì | da verificare |
| Titolari effettivi: controlli incrociati per contenuto | sì (`3aa798c`) | sì | da verificare |
| Titolari effettivi: fonti con CIG discordante e precedenza delle fonti (M6b1) | sì (`dbdd69f`, `ce61426`) | sì | sì, in Edge: A/B con fixture sintetiche; CIG discordante anche su attestazioni reali |
| DNSH: applicabilità, schede, compilazione preliminare | sì (M1–M5) | sì | da verificare |
| DNSH: riconoscimento posizionale delle intestazioni delle schede | sì (M7a) | sì | da verificare |
| DNSH: ricostruzione strutturale delle tabelle delle checklist (M7b, uso interno) | sì (`f5ce14a`) | sì | da verificare |
| DNSH: associazione interna domanda-risposta per riga (M7c, uso interno) | sì (`ee212bd`) | sì | da verificare |
| DNSH: associazione interna della cella Commento per riga (M7d, uso interno) | sì (`8332bc7`) | sì | da verificare |
| DNSH: intestazioni «Esito (Sì/No/Non applicabile)» escluse da risposte e motivazioni (DTV-P1) | sì (`1bfd19d`) | sì | positivo in Edge (riferito dall'utente); Excel desktop non riferito |
| DNSH: varianti della stessa scheda (R1/R2, sottovarianti, sezioni ripetute) valutate separatamente nella compilazione preliminare (DTV-P2) | sì (DTV-P2) | sì | sì in Edge sui casi T5/T6 secondo l'utente; Excel desktop non riferito |
| DNSH: non applicabilità motivata per riga: risposta «Non applicabile» associata alla cella Commento della stessa riga, prestampati e segnaposto esclusi, associazione incerta in verifica manuale (DTV-P3) | sì (DTV-P3) | sì | sì in Edge sul caso misto secondo l'utente; Excel desktop non riferito |
| DNSH: dichiarazione/attestazione riconosciuta dal contenuto (attestazione ministeriale «garantisce il rispetto del principio DNSH» con contesto del modello; non applicabilità «non siano/risulti applicabili o pertinenti» senza titolo), negazioni riferite ad altri obblighi escluse, conflitto con il titolo delle condizionalità in scelta manuale (DTV-P4) | sì (DTV-P4) | sì | Edge ed Excel desktop da eseguire |
| DNSH: note CUP/CIG per singolo file di checklist (M6b2) | sì (`1921e4a`) | sì | rinviato (vedi sezione E) |
| DNSH: dettaglio delle firme per singolo file di checklist (M6b3) | sì (`8c9d5b4`) | sì | non verificato (vedi sezione E) |
| Interfaccia ridisegnata e tab per CIG nelle Attestazioni (`feature/ui-multi-tab`) | sì (`37c1b7c`) | sì | parziale: prova delle tab in Edge riferita dall'utente, senza esiti puntuali |
| Export cumulativo per CIG dello stesso CUP | sì (`e28b56c`, `624b0dc`) | sì | da verificare (Edge ed Excel desktop) |
| Giustificativi: estrazione di CIG e numero di mandato corretta | sì (`80c2a34`) | sì (16/16, fixture sintetiche) | sì, in Edge: esito positivo riferito dall'utente per CIG e numero di mandato |
| Export Excel: note automatiche in forma sintetica (singolo e cumulativo) | sì (`e1a9f19`, poi «Generate concise Excel notes from structured data») | sì (fixture e dati sintetici) | `e1a9f19`: non soddisfacente (Edge ed Excel desktop, riferito dall'utente); nuova versione: NON TESTATO |
| Export Excel: foglio «Dettaglio note» con le note originali (singolo e cumulativo) | sì («Generate concise Excel notes from structured data») | sì (fixture e dati sintetici) | NON TESTATO (Edge ed Excel desktop) |
| Classificazione: dichiarazione sugli obblighi PNRR distinta dai conflitti RUP/DEC | sì (`e00aa9a`) | sì (fixture sintetiche) | sì, in Edge: esito positivo riferito dall'utente |
| Giustificativi: pre-controllo Fattura + Allegato 12, data ISO, interfaccia semplificata | sì (`7d59ac0`, `5df3321`, `aaf56e8`) | sì (fixture sintetiche) | sì, in Edge: esito positivo riferito dall'utente sul fascicolo S3K (firma da verificare) |
| Giustificativi: inventario per tipologia, «Esente IVA», mandato principale | sì (`db01211`) | sì (fixture sintetiche) | NON TESTATO (fascicoli reali in Edge) |
| Modalità Giustificativi separata, con tab per mandato (`feature/giustificativi-mode`) | sì (`9d9a975`, `068245d`, `c537390`) | sì | parziale: schermata dell'utente sul riquadro messaggi (difetto corretto in `068245d`, correzione non ancora provata in Edge) |
| Export Excel con il layout della checklist manuale ed esiti in Marlett (branch `uniform-layout`) | sì (`5b37bf0`, `2ae738a`, `71dbb88`) | sì | parziale: esempio sintetico aperto in Excel desktop dall'utente con esito positivo; prova in Edge da verificare (vedi sezione E) |

Per «Manuale», i collaudi in Edge documentati sono quelli di M6a e M6b1 (sezione E); per l'export Excel uniforme è documentata solo la prova dell'esempio sintetico in Excel desktop. Le altre voci sono da confermare.

## D. Patch DNSH

| Patch | Commit | Contenuto |
|---|---|---|
| M1–M3 | `3a42781` Improve DNSH applicability state handling | Esito della Dichiarazione DNSH con stati `APPLICABILE`, `NON_APPLICABILE`, `ASSENTE`, `ILLEGGIBILE`, `AMBIGUO`, `DISCORDANTE`. Tracciabilità di fonte e incertezza. La selezione manuale vale solo con esito ambiguo o illeggibile e resta distinguibile. I controlli dipendenti dall'applicabilità vengono sospesi quando l'esito non è determinato. |
| M4 | `6b4f1b5` Improve DNSH checklist identification and counting | Riconoscimento delle schede tramite intestazioni «Scheda N – Nome», con deduplicazione e conteggio delle schede distinte. Nella riga 11, la presenza fisica (Presente) è separata dalla completezza numerica (voce in «Altre verifiche»). La regola delle 4 schede vale solo con DNSH non applicabile ed è una regola configurata, non normativa. |
| M5 | `d987e02` Add preliminary DNSH checklist response validation | Controllo preliminare delle risposte per scheda e per documento. Esiti possibili: requisito minimo rilevato, possibile incoerenza, da verificare, non eseguibile. La voce «Compilazione preliminare» in «Altre verifiche» resta sempre «da verificare», mai ✓ o ✗. Dettagli nelle note. Nessuna riga, colonna o foglio Excel aggiunto. |
| M7a | `d35c74b` Add positional DNSH checklist header recognition | Lettore posizionale dedicato alle checklist DNSH (`dnshPos`, `dnshPosHd`, `dnshPosLoad`, `dnshMerge`). Rilegge con pdf.js i byte già in memoria (`d.blob`, PDF diretto o estratto da P7M), solo per i documenti classificati come checklist DNSH. Ricostruisce righe visive e celle da coordinate normalizzate rispetto alla rotazione. Riconosce intestazioni su più righe, numero nella riga o cella successiva, prefissi «DNSH», «Regime N», «Checklist N – Nome». Esclude riferimenti nel corpo del testo e frasi. Integra M4 (`dnshCount`, `dnshSum`): conferma, aggiunge pagina e metodo, aggiunge schede non lette nel testo. Identificativi incompatibili o intestazioni testuali collocate nel corpo del testo: ambiguità, verifica manuale. `readPdf`, `d.text`, regola delle 4 schede e compilazione M5 invariati. |
| M7a, correzione | «Fix DNSH checklist header recognition on real PDFs» | Problema reale: due checklist DNSH reali (Checklist 3 e 4) restavano «identificativo della scheda non determinabile». Causa comune: un paragrafo descrittivo con la stessa linea di base dell'intestazione, che inizia più a sinistra e la copre orizzontalmente. M4 scartava la riga di testo lineare risultante (oltre 200 caratteri); in `dnshPos` lo scarto negativo tra i frammenti li fondeva in un'unica cella che non iniziava con «Scheda». Correzione in `dnshPos`: un frammento sovrapposto al segmento corrente per più di un'altezza di carattere apre una nuova cella. Nessuna eccezione per numero, nome o file. |
| M7b | `f5ce14a` Add structural DNSH checklist table reconstruction | Ricostruzione delle tabelle delle checklist DNSH da griglie PDF e frammenti testuali, solo come struttura interna `d.dpos.tab`. `dnshPos` (estesa) legge nella stessa lettura anche le linee grafiche della pagina (`getOperatorList`), senza rileggere il PDF. Nuove funzioni: `dnshGrid` (linee orizzontali e verticali da tratti e rettangoli sottili, con trasformazioni, save/restore e rotazione; nessun bordo inventato; cornici e riquadri di una sola cella esclusi), `dnshCells` (celle chiuse sui quattro lati, celle unite solo con bordi determinabili; testo assegnato per singolo frammento interamente contenuto in una cella; righe in ordine visivo), `dnshTab` (risultato per pagina e griglia). Stati delle celle: ricostruita, senza testo estratto (non prova che la cella sia vuota), ambigua (frammento oltre il bordo, blocchi sovrapposti, bordo parziale), non leggibile, non ricostruita (cella non chiusa, ad esempio riga aperta a inizio o fine pagina). Riga di intestazione e intestazioni ripetute riconosciute. Scheda attribuita solo dall'intestazione M7a con lo stesso numero sulla pagina, mai dal nome del file; altrimenti nulla. Nessuna modifica a esiti, note, riquadro HTML o Excel; `readPdf`, `dnshPosHd`, M4, M5 e regola delle 4 schede invariati. |
| M7c | `ee212bd` Add DNSH question-answer cell association | Associazione interna tra domanda e cella della risposta della stessa riga, a partire dalle celle M7b; risultato in `d.dpos.risp` (righe e tabelle). Nuove funzioni: `dnshCols` (ruoli delle colonne solo dall'intestazione della stessa tabella: domanda «Elemento di controllo»/«Domanda», risposta «Esito»/«Risposta», «Verifica» esclusa; una sola colonna per tipo; nessuna posizione fissa, nessuna eredità da altre pagine), `dnshAnsCell` (classificazione della cella della risposta; nome distinto dalla funzione `dnshAns` di M5, invariata), `dnshRisp` (associazione per riga); in `dnshPos` solo la chiamata finale, senza riletture. Stati: `estratta_da_confermare` (opzione unica scritta come testo: non distinguibile da un modello precompilato), `selezione_rilevata` (una sola casella Unicode ☒ con l'opzione), `non_determinabile` (opzioni prestampate, caselle vuote, testo non riconducibile a un'opzione), `ambigua` (più caselle selezionate, opzione seguita da testo, cella ambigua), `senza_testo` (nessun testo estratto: non equivale a risposta mancante), `non_ricostruita` (riga aperta), `non_associata` (cella della risposta unita su più domande o più celle per una domanda), `riga_descrittiva`. Nessuno stato certifica la corretta compilazione. Nessuna modifica a M5, note, esiti, HTML o Excel. |
| M7d | `8332bc7` Add DNSH per-row comment association | Associazione interna della cella Commento alla domanda della stessa riga, a partire dalle strutture M7b (`d.dpos.tab`) e M7c (`d.dpos.risp`); risultato in `d.dpos.comm`. Nessuna rilettura dei PDF. Nuove funzioni: `dnshCommCol` (colonna «Commento», «Note» o «Motivazione» solo da un'intestazione univoca della stessa tabella, su una sola colonna; con più colonne candidate nessuna scelta) e `dnshCommRisp` (una voce per riga di M7c, righe descrittive escluse; testo associato solo tramite pagina, tabella e riga della domanda, mai spostato da altre righe o dalla cella della risposta); in `dnshPos` una chiamata isolata dopo M7c, il cui errore non invalida M7a–M7c. Risposta e stato della risposta copiati da M7c senza modifiche, separati dallo stato del commento. Stati: `testo_associato` (testo letto nella cella corretta: non significa che la motivazione sia stata fornita o verificata; può includere istruzioni prestampate non riconosciute), `istruzione_riconoscibile` (solo cella di soli puntini, trattini o linee, o formula esplicita di richiesta della motivazione), `nessun_testo_estratto` (non significa motivazione assente), `associazione_ambigua` (testo conservato ma non attribuito), `testo_non_leggibile`, `struttura_non_disponibile`. Nessuna valutazione della sufficienza, nessun «motivazione mancante», ✓ o ✗. Nessuna modifica a M5, note, esiti, interfaccia o Excel. |
| DTV-P4 | «DTV-P4 Improve DNSH declaration classification and applicability» | Causa (criticità T1 e T2 della diagnosi T2a): `byText` riconosceva la dichiarazione DNSH solo dal titolo «Dichiarazione di (non) applicabilità del principio DNSH»; senza titolo decidevano le regole su nome file e intestazione, dove `dnc` (`ex ante`) e `con` (`condizionalit`) precedono `dna`. T1, attestazione ministeriale applicabile → checklist, esito ambiguo («garantisce il rispetto del principio DNSH» non riconosciuta); T2, dichiarazione regionale di non applicabilità senza titolo → Condizionalità, esito ambiguo (`DNSH_VB` senza «siano»). Correzione: in `byText`, prima delle regole su nome file e intestazione, riconoscimento per contenuto della dichiarazione DNSH: attestazione (`dnshAtt`: formula «accerta e attesta … garantisce/assicura il rispetto del principio DNSH» più almeno 2 elementi del contesto del modello: schede indicate, check-list ex ante, risultanze DL/DEC, circolare RGS/MEF; la frase isolata non basta) oppure non applicabilità (dichiarante, soggetto DNSH e «non siano/sia/è/sono/risulti/risultano applicabili o pertinenti», «non si applica» nella stessa frase; abbreviazioni come «n. 22» non spezzano la frase; formule condizionali e negazioni riferite ad altri obblighi escluse). Esclusi: struttura di checklist («Elemento di controllo»/«Esito», «verifiche e controlli da condurre», titolo di checklist), documento obblighi PNRR, titolo di un'altra famiglia documentale nelle prime righe (`oth`: restano le regole preesistenti); titolo «Attestazione del rispetto delle condizionalità» con formula DNSH → scelta manuale. `DNSH_VB` con ausiliari «siano», «sia», «risulti», «risultino»; in `dnshText` la non applicabilità richiede che tra il riferimento DNSH e il verbo non compaiano altri obblighi (`DNSH_OTH`); l'attestazione ministeriale vale come evidenza di applicabilità con fonte «attestazione di rispetto del principio DNSH» (nota Excel «desunto dall'attestazione di rispetto del principio»), senza attestare la conformità. Invariati: array `RX`, `special()`, ordine di `classify()`, stati e sospensioni DNSH, P1, P2, P3, M7a–M7d, CUP/CIG, firme, Giustificativi, layout Excel, regola delle 4 schede. |
| DTV-P3 | `ae0970b` DTV-P3 Recognize DNSH NA justifications per row | Causa: `naMotivata` cercava parole chiave di motivazione (`MOT_RX`) in un punto qualsiasi del testo lineare vicino a una dicitura NA: motivazioni reali senza parole chiave non riconosciute (T7b); parole nella domanda, nei segnaposto, nei commenti di altre righe o nella sezione compilata di un'altra variante accettate come motivazione; il commento prestampato della scheda 3 («Specificare il tipo di etichetta ambientale di tipo I») classificato da M7d come testo compilato (T4). Correzione: `dnshNaMot` associa le righe con risposta «Non applicabile» nella cella Esito (M7c) alla cella Commento della stessa riga (M7d), mai ad altre righe, schede, sezioni o documenti, con righe raggruppate per scheda e sezione (P2); nessuna parola chiave richiesta. Cella Commento: testo → commento rilevato; prestampato con testo aggiunto → commento rilevato (parte aggiunta separata, stato M7d `testo_aggiunto`); solo prestampato (`commento_prestampato`), istruzione o segnaposto, cella vuota, sola ripetizione di «Non applicabile» → motivazione non rilevata; cella unita, colonna Commento assente o doppia, «Non applicabile» con altro testo nella cella Esito, riga non chiusa, pagine con NA senza colonne riconoscibili → associazione incerta. Esito: ✗ se almeno una riga NA è senza motivazione accertata; vuoto con «Verifica manuale» se restano solo associazioni incerte; ✓ con «Adeguatezza da verificare» se tutte le righe NA hanno un commento (nessuna valutazione di merito). Senza struttura utilizzabile resta la riserva testuale `naMotivata` con prestampato noto (`DC_PRE`) e formule di richiesta della motivazione (`DC_REQ`) esclusi. Note: generatore `xlNaMot` per la riga «Non applicabilità indicata e motivata» con righe NA distinte dalle occorrenze; «Dettaglio note» per file; riquadro «motivazione NA da verificare a mano». Frase P2 per sezione ricavata dall'associazione per riga. Invariati: classificatore, applicabilità, `dnshAns` e conteggi, P1, P2, M7a–M7c, CUP/CIG, firme, Giustificativi, layout Excel, regola delle 4 schede. |
| DTV-P2 | «DTV-P2 Separate DNSH checklist variants in compilation checks» | Causa: `dnshComp` univa le sezioni con la stessa etichetta di scheda e contava le risposte sul testo unito, quindi R1 e R2 stampate nello stesso PDF (stesso titolo nei modelli) diventavano una voce sola e una variante compilata mascherava quella vuota. Correzione: `dnshOcc` tratta ogni sezione con intestazione come occorrenza distinta; una sezione successiva della stessa scheda è prosecuzione della stessa variante solo se la numerazione delle domande prosegue o se contiene la sola intestazione ripetuta; altrimenti resta distinta (sezioni non identificate unite come prima; pagine da `d.pgl`). `dnshReg` ricava il regime solo da evidenze esplicite accanto all'intestazione (Regime 1, Regime 2, scheda valida per entrambi i regimi, sottovarianti R1 MCC/EC/RI), mai dall'ordine delle pagine; altrimenti «sezione n, regime non determinabile». `dnshComp` valuta ogni occorrenza separatamente (nessuna somma di Sì/No/NA); una sezione vuota accanto ad altre è «da verificare, può non essere pertinente», mai negativa; con DNSH non applicabile `naMotivata` (invariata) è applicata anche alla singola sezione e l'eventuale mancanza è annotata senza cambiare ✓/✗. `dnshCount`: conteggio invariato; campi informativi `reg`, `rnd`, `vd`; varianti con regimi espliciti diversi in file distinti non più elencate come duplicati. Note: nota sintetica per variante o sezione con frase di sintesi (es. «S6: R1 compilato, R2 non compilato. Regime applicabile da verificare.»); «Dettaglio note» con scheda, variante o sezione, pagine e file; riquadro con «Duplicati o varianti (regime non determinabile)» e «Varianti in file distinti». `dnshSchede`: solo campi aggiuntivi (`o`, `h`). Invariati classificatore, applicabilità, riconoscimento delle motivazioni, P1, M7a–M7d, CUP/CIG, firme, Giustificativi, layout Excel. |
| DTV-P1 | `1bfd19d` DTV-P1 Exclude DNSH table headers from response detection | Causa: l'elenco prestampato «Esito (Sì/No/Non applicabile)» della colonna Esito, spezzato su più righe dall'estrazione, veniva contato da `dnshAns` come risposta «Non applicabile» (una per pagina); `naMotivata` trovava «Non applicabile» nell'intestazione e una parola vicina come «esclusione» bastava per dare la motivazione presente anche su checklist vuote. Correzione: `DNSH_OPT` e `dnshHdrMask(text)` riconoscono l'elenco completo delle opzioni («Sì/No/Non applicabile», «Sì/No/N.A.», «SI/NO/N/A»), con parentesi facoltative e su più righe, e lo sostituiscono con spazi solo in una copia di lavoro (a capo preservati); nessun mascheramento se nell'elenco o subito prima c'è una casella o un marcatore. `naMotivata` e `dnshAns` usano la copia; `dnshAns` conta l'elenco tra le etichette escluse. `d.text`, classificatore, applicabilità, `dnshSchede`, `dnshCount`, M7a–M7d, CUP/CIG, firme, layout Excel e Giustificativi invariati. |

## D-bis. Patch CUP/CIG

| Patch | Commit | Contenuto |
|---|---|---|
| M6a | `c6b1db6` Add CUP/CIG mismatch warnings for mixed dossiers | Avviso preventivo, non bloccante, su documenti di fascicoli diversi. Nuova funzione `codeCheck(C,G)`, chiamata da `verify()`: per ogni documento confronta i codici già estratti (`found`/`has`, nessuna rilettura dei PDF) con CUP e CIG di riferimento e con l'elenco. Distingue: codice diverso (CUP diverso, oppure CIG associato nell'elenco solo a un altro CUP: «possibile altro fascicolo»); codice diverso o aggiuntivo da verificare (CIG dello stesso CUP, CIG non in elenco, codici aggiuntivi oltre al riferimento); codice non rilevato (solo per i tipi che prevedono CUP/CIG); non verificabile (scansione o lettura non riuscita). Documenti non classificati inclusi solo per i codici diversi. Indicatore accordo quadro dell'elenco solo informativo. Avvertenza quando il riferimento è compilato automaticamente. Nel riquadro «Verifiche»: sintesi con dettaglio espandibile; stesso testo nella riga Excel «Verifiche automatiche». In `verify()` i conteggi «CUP/CIG letto in n su N» sono limitati ai tipi che prevedono il codice e sostituiscono le righe «N documenti riportano un altro CUP/CIG». Invariati: `found`, `has`, `CUPRX`, `CIGRX`, `identify`, celle CUP/CIG dell'Excel, classificazione, firme, RUP/DEC, titolari effettivi, DNSH, struttura Excel. |
| M6b1 | `dbdd69f` Extend CIG extraction and flag uncertain TE sources | Estrazione CIG estesa, solo dopo un'etichetta CIG riconosciuta e con validazione del formato (10 caratteri esadecimali, oppure X/Y/Z seguito da 9, con almeno una cifra): etichetta «Codice identificativo (della/di) gara», qualificatori accordo quadro/derivato/attuativo/lotto (solo informativi), elenchi di codici separati da virgola, punto e virgola, barra o «e», codici spezzati da spazi. Nessuna inferenza dal nome del file o da campi modulo isolati. `CIGRX`, `has()` e M6a invariati; M6a usa i codici estratti. Titolari effettivi: un CIG discordante non esclude il documento; i suoi dati restano visibili con «pertinenza al fascicolo da verificare», ma una fonte incerta non produce da sola ✓ o ✗. Vale anche per la Comunicazione e per le dichiarazioni RUP/DEC, senza eccezioni per accordi quadro. |
| M6b3 | `8c9d5b4` Add per-file signature details for DNSH checklists | Nella voce «Checklist DNSH» (riga 11, note) un dettaglio delle firme per singolo file, costruito in `propose()` con i dati PAdES/CAdES già in memoria (nessuna rilettura, parser invariati). Per ogni file: firma rilevata, nessuna firma digitale rilevata (non esclude una firma autografa) o verifica non eseguibile; firmatari identificati, contando una volta la stessa persona, firme con firmatario non identificato indicate a parte, marche temporali non conteggiate come firme; controllo dell'impronta (coincidente, difformità rilevata o non determinabile) separato dalla validazione della firma: certificato, revoca e catena non verificati; RUP riconosciuto solo dal firmatario identificato (un nome nel testo non dimostra la firma), altrimenti da verificare; ruolo dell'operatore economico sempre da verificare. Un PDF con più schede resta una sola voce; le firme non si sommano tra checklist. Nella nota aggregata della sola voce DNSH sono sostituite le diciture «Firme digitali integre» e «Solo N firma su M attese» ed è escluso «?» dall'elenco dei firmatari. Esiti delle celle invariati, G20 compresa. |
| M6b2 | `1921e4a` Add per-file CUP and CIG notes for DNSH checklists | Nella voce «Checklist DNSH» (riga 11, note) un dettaglio CUP/CIG per singolo file, costruito in `propose()` con i codici già estratti (`found`/`has`, nessuna rilettura). Per ogni file anomalo: codice diverso (atteso e rilevato), riferimento presente con codici aggiuntivi (da verificare, nessun collegamento dedotto), codice non rilevato in un file leggibile, file scansionato o non leggibile non verificabile automaticamente. Un campo senza riferimento impostato non è valutato. Nessuna nota per i file coerenti; un PDF con più schede resta una sola voce; con un solo file non si ripete ciò che dice già la nota di categoria. Esiti delle celle CUP/CIG e di categoria invariati: un ✓ di categoria può convivere con un file discordante. Invariati `found`, `has`, `codeCheck`, `verify`, `teCheck`, C7, struttura Excel e controlli DNSH. |
| M6b1, correzione | `ce61426` Preserve relevant TE fallback with discordant communications | In `teCheck()` una Comunicazione con CIG discordante non è più fonte principale. Restano principali le Comunicazioni leggibili con il CIG atteso o senza CIG rilevabile; altrimenti si usa il fallback sulle attestazioni pertinenti, che resta fonte non certa. I TE della Comunicazione discordante si aggiungono solo se non già presenti, come dati da verificare; la Comunicazione non è usata come termine di confronto per le attestazioni e non è descritta come «assente». |

Il merge `679ae6b` ha solo integrato il commit remoto `9a3d484`, che ha aggiunto `CLAUDE.md`.

**M5 e M7a non sono validate manualmente in Edge.** Dopo la correzione, le Checklist 3 e 4 reali sono state verificate con test automatici headless sui file autorizzati, tenuti fuori dal repository. Manca il collaudo in Edge.

## D-ter. Export Excel uniforme

Branch `uniform-layout`, creato da `009ccf4`. Le modifiche riguardano solo la rappresentazione dell'Excel (`STY`, `cellsXml`, `sheetXml`, definizione dei titoli di stampa in `buildXlsx`). `propose()`, gli esiti interni, i lettori, la classificazione, CUP/CIG, firme, RUP/DEC, titolari effettivi, DNSH (M1–M7d) e `REF` sono invariati.

| Patch | Commit | Contenuto |
|---|---|---|
| Layout | `5b37bf0` Align Excel export with manual checklist layout | Foglio della checklist ricostruito sul modello manuale `Checklist_pulita.xlsx`: una sezione per documento e una riga per verifica, con le diciture del modello («Verifica formale (Doc presente/assente)», «- Correttezza CUP», «- Correttezza CIG», «- Correttezza firma», opzioni barrate, titolari effettivi). Esiti automatici in F; colonna G «Integrazioni/Modifiche necessarie» sempre vuota, da compilare a cura del controllore; note automatiche per singola verifica in una nuova colonna H, distinte dalle richieste di integrazione. CUP e CIG in F1–F2. Intestazione, conteggi e «Verifiche automatiche» nel blocco «Riepilogo del controllo» sotto la tabella. Intestazioni, colori di sezione, unioni, riquadri bloccati, A4 orizzontale e righe 1–2 ripetute in stampa come nel modello. Tutti i controlli sono conservati. Senza corrispondenza nel modello e mantenuti: la sezione «Attestazione della verifica delle procedure di gara nella sezione Procedure di aggiudicazione» (ultima) e le righe DNSH su completezza numerica, compilazione preliminare e non applicabilità motivata (dopo la firma). Foglio Riferimenti invariato. |
| Stile degli esiti | `2ae738a` Match manual checklist outcome styling | Rimossi i riempimenti verdi, rossi e grigi legati agli esiti, anche nella formattazione condizionale, che ora cambia solo il colore del testo. Le celle esito conservano lo sfondo della propria riga o sezione; bordi, allineamenti e colori del testo invariati. Rimossa la riga della legenda sotto la tabella. Riepilogo invariato. |
| Simboli Marlett | `71dbb88` Render checklist outcomes with Marlett symbols | Solo in esportazione, ✓ e ✗ sono scritti come «b» e «r» in Marlett, come nel modello; le celle esito vuote usano Marlett e un menu con soli b e r. NA e «–» restano in Arial con il menu ✓/✗/NA. Lo stile è scelto in base all'esito, non all'etichetta della riga (vale anche per «Verifica formale»). Formattazione condizionale per b/r, ✓/✗ e NA solo sul colore del testo, senza riempimenti. Non sono stati introdotti nuovi NA. F1–F2, `propose()`, esiti interni, conteggi del riepilogo e logica dei controlli invariati. |

## D-quater. Interfaccia, tab e modalità Giustificativi

Branch `feature/ui-multi-tab` (da `d79f3ed`) e, a seguire, `feature/giustificativi-mode` (da `624b0dc`). Nessuna modifica a `propose()`, classificazione delle attestazioni, DNSH, CUP/CIG, firme, RUP/DEC, titolari effettivi, `REF` o layout del foglio singolo.

| Patch | Commit | Contenuto |
|---|---|---|
| Interfaccia e tab per CIG | `37c1b7c` Refresh checklist UI and add per-CIG tabs | Nuova grafica della pagina. Tab per CIG nell'intestazione: ogni tab conserva file, campi, indicazione DNSH manuale e stato; controlli ed export lavorano sulla tab attiva. Cambio o aggiunta di tab bloccati durante la lettura dei file, la creazione dell'Excel e il drag & drop. |
| Export cumulativo | `e28b56c` Add cumulative checklist export by CIG; `624b0dc` Highlight cumulative checklist download button | Pulsante «Scarica checklist cumulativa»: un foglio per lo stesso CUP con una colonna di esiti per ogni tab con documenti, nell'ordine delle tab, allineata per verifica; note automatiche con il CIG di riferimento; «Integrazioni/Modifiche» a destra. Si ferma con un messaggio se manca un CIG, se un CIG è ripetuto o se i CUP indicati nei campi sono assenti o diversi (controllo sui campi, non sui documenti). Export singolo invariato. Pulsante cumulativo in evidenza (blu), singolo in bianco. |
| Modalità Giustificativi | `9d9a975` Add separate expense supporting documents mode; `068245d` Remove redundant title, enlarge mode selector and fix verification panel scrolling | Intestazione «PNRR Missione 6 \| Controllo documentale» e menu «Checklist Attestazioni Rendiconti» (predefinita) / «Checklist Giustificativi Spese»; titolo grande rimosso. In Giustificativi: Azienda/ente, CUP, CIG e «Numero di mandato» (testo); niente Oggetto gara, DNSH, export. Elenco dei file senza classificazione. CUP, CIG e mandato precompilati solo se il campo non è manuale e il valore è univoco. File e campi dei due flussi separati; cambio modalità bloccato durante letture ed export. Il riquadro messaggi della sezione 1 non viene più schiacciato (anche in Attestazioni). |
| Inventario, esenzione IVA, mandato principale | `db01211` Add expense inventory, VAT exemption and mandate extraction | Tipologia proposta per ogni file (15 voci, da «Mandato imponibile» a «Ordine NSO» e «Altro/da verificare») dal titolo e dalla struttura dell'inizio del documento, sempre correggibile a mano; il nome del file è solo un indizio mostrato a parte; un file senza testo resta da verificare, né assente né validato. Inventario per voce (file proposti, non rilevato, non rilevato con file da verificare, NA), senza validazioni. «Esente IVA» per la tab corrente, non selezionata di default: NA su mandato IVA, quietanza IVA, F24, quietanza F24 e split payment, senza togliere i file; togliendola tornano gli stati precedenti. Mandato principale solo dai mandati imponibili (non NSO, mandato IVA o quietanza): numero testuale, anno, data dell'ordinativo, data di invio esplicita, importo da pagare, lordo e ritenuta IVA, con file e pagina; con più candidati scelta manuale, mai sovrascritta; numero predisposto per l'intestazione «N. <numero>», senza export. `readPdf` registra la lunghezza delle pagine, senza cambiare il testo letto. |
| Correzione CIG e mandato | `80c2a34` Fix CIG and payment order extraction for expense documents | Il CIG si precompila solo da valori con etichetta esplicita nelle fatture e nel mandato imponibile pertinente; i CIG di mandato IVA, NSO, quietanze e altri documenti sono elencati come non usati. Valori uguali accorpati con tutte le fonti; più CIG mostrati con la fonte, senza sceglierne uno. Il numero di mandato è letto anche con un codice ufficio (una parola con almeno una cifra) tra «di pagamento» e «n.», con gli zeri iniziali. Campi manuali, classificazione, inventario e Attestazioni invariati. |
| Pre-controllo Fattura + Allegato 12 | `7d59ac0` Add invoice and Annex 12 pre-checks for expense documents | Per ogni fattura: numero, data, CUP, CIG e dicitura UE/NextGenerationEU (varianti tolleranti), con pagina. Se la fattura leggibile ha tutti e tre i dati: «Allegato 12: NA — non necessario», allegato non cercato né usato, ma visibile nell'elenco dei documenti. Altrimenti l'Allegato 12 è collegato per numero e data della fattura e integra solo i dati mancanti («Integrato da Allegato 12», file e pagina); le discordanze restano segnalate e non sanate; firma sempre da verificare. CIG dell'allegato solo dopo l'etichetta «CIG» nella riga collegata (anche a capo); «CIG vari», codici senza etichetta o di altre righe non usati: «CIG da verificare». Fattura illeggibile: «Da verificare». Classificazione: un titolo esplicito «Ordinativo di pagamento» prevale su «Rif. fattura n.»; Allegato 12 riconosciuto anche dal titolo «Dichiarazione attestante la piena riconducibilità delle fatture». Nessun export; Attestazioni invariate. |
| Riepilogo per fattura ed estremi | `5df3321` Simplify invoice pre-check display and fix invoice reference extraction | Riquadro autonomo del pre-controllo eliminato: sotto ogni fattura un solo riepilogo (NA, integrazione, discordanza o verifica manuale; Allegato 12 non caricato distinto da presente ma non abbinato) e «Dettagli pre-controllo» chiusi di default, senza scroll proprio, con estremi, CUP, CIG, dicitura, fonti e motivi. Numero e data della fattura letti prima nel blocco «Dati generali», se identificabile; il numero deve contenere una cifra; con estremi discordanti nel blocco l'abbinamento non è forzato. |
| Data ISO, template dell'Allegato 12, elenco semplificato | `aaf56e8` Fix invoice date matching and simplify expense document list | «Data documento» accettata in formato aaaa-mm-gg e gg/mm/aaaa, confrontata normalizzata con le righe dell'allegato; data in lettere tra parentesi non contata; date diverse nel campo: abbinamento da verificare; date di ordine, scadenza o quietanza mai usate come ripiego. Dopo un abbinamento univoco per numero e data, la dicitura del paragrafo dell'allegato è integrata solo se la stessa frase si riferisce alle fatture elencate (es. «la/e seguente/i fattura/e … risulta/risultano integralmente finanziata/e»); altrimenti «non attribuita». CUP e CIG etichettati sopra il prospetto usati solo per segnalare discordanze, mai per integrare. Dicitura: NextGenerationEU, Next Generation EU, NextGenEU, NextGen EU, Next Gen EU, anche maiuscoli, con trattini o a capo; «UE» o «PNRR» da soli non bastano. Griglia riepilogativa dell'inventario eliminata dall'interfaccia (dati ancora calcolati); restano l'elenco dei documenti con la tendina della tipologia modificabile e la logica «Esente IVA», ora indicata con «NA · esente IVA» sulla riga del file. |
| Tab per mandato | `c537390` Add per-mandate tabs for expense supporting documents | In Giustificativi una tab per mandato, con file, campi e messaggi propri; mandati con lo stesso CIG o con CIG diversi ammessi. Segnalati, senza bloccare, CUP diversi tra le tab e numeri di mandato ripetuti nei campi. |

## D-quinquies. Classificazione: dichiarazione sugli obblighi PNRR

Branch `feature/giustificativi-mode`. Solo `byText()`: nessuna modifica a `propose()`, DNSH, firme, RUP/DEC, titolari effettivi, export o all'ordine del riconoscimento per nome del file e intestazione.

| Patch | Commit | Contenuto |
|---|---|---|
| Obblighi PNRR distinti dai conflitti RUP/DEC | `e00aa9a` Recognize PNRR obligations declaration separately from conflict of interest declarations | Causa: la dichiarazione sugli obblighi PNRR ai fini della rendicontazione (template ministeriale, RUP dichiarante, conflitti di interessi al punto 3 tra gli obblighi) era classificata come attestazione di conflitto di interessi RUP/DEC, sia dalla regola del contenuto (citazione dei conflitti + ruolo RUP nell'intestazione), sia dal riconoscimento di riserva sull'intestazione (voce conflitti prima della voce obblighi). Ora: titolo forte («dichiarazione/attestazione … obblighi PNRR … ai fini della rendicontazione» o «da allegare al rendiconto di progetto quale attestazione dei controlli») o debole («… rispetto degli obblighi PNRR») nelle prime righe; in mancanza di titolo, riconoscimento per struttura con tutte le condizioni insieme (intestazione senza temi di altre voci, dichiarante che «dichiara», elenco numerato di più dichiarazioni in prima persona «di aver/avere/assicurare/garantire», finalità di rendicontazione, temi di più voci della checklist). Le citazioni di RUP, conflitti o DNSH nel corpo non determinano il tipo. Un titolo esplicito di assenza di conflitto prevale sul titolo debole e sulla struttura; con titolo forte di entrambe le tipologie il tipo resta da scegliere a mano. |

## D-sexies. Export Excel: note sintetiche (Compact Excel Notes)

Branch `feature/giustificativi-mode`. Solo rappresentazione delle note nell'export: nessuna modifica a `propose()`, `verify()`, controlli, esiti, classificazione, Giustificativi, layout, stili, menu, riepilogo o colonna «Integrazioni/Modifiche»; la seconda versione aggiunge soltanto il foglio «Dettaglio note» e campi informativi in `teCheck()`. Il riquadro delle verifiche nell'app è invariato.

| Patch | Commit | Contenuto |
|---|---|---|
| Note sintetiche, prima versione | `e1a9f19` «Improve Excel export notes readability» | `xlNote(id, esito, nota, ctx)`, usata solo da `curRow()` sulla copia delle note, per l'export singolo e il cumulativo. Riscrive soltanto le frasi fisse note prodotte da `propose()` (catalogo ricavato dalle regressioni sintetiche); le frasi non riconosciute restano invariate. Le note originali restano in `nraw`. Criteri: forma più breve a parità di contenuto; conservati CUP/CIG attesi e rilevati, nominativi e ruoli dichiarati, file, pagine, conteggi, fonti (es. fonte secondaria dei TE), anomalie, limiti tecnici e verifiche manuali. Firme: «certificato, revoca e catena non verificati» resta su ogni riga per file; integrità dell'impronta e validità del certificato restano distinte; nessun ruolo attribuito ai firmatari. Firmatari previsti tolti dalla nota solo se identici a quelli dello stesso documento (rimando alla colonna C); nessun RTI dato per accertato. Deduplicazione: file con dettaglio identico raggruppati in una riga; coda RUP/OE uguale per tutti i file riportata una volta; schede DNSH dello stesso file con la stessa rilevazione raggruppate con conteggio «per scheda», mai sommato; nel cumulativo, CIG con nota identica sia sintetica sia originale raggruppati con elenco esplicito («CIG A, B: …»). DNSH: l'esito DNSH è tolto dalla nota della riga Checklist solo se la riga della Dichiarazione dello stesso CIG lo riporta identico; altrimenti resta. Occorrenze nel testo non diventano righe verificate: restano «da confermare», «non su righe» e «non attesta la conformità». Nessuna nota positiva viene svuotata; esito non usato per cambiare il contenuto. Altezze di riga ricalcolate sul testo più breve. |
| Note brevi da dati strutturati e foglio «Dettaglio note» | «Generate concise Excel notes from structured data» | Motivo: nel collaudo manuale di `e1a9f19` (Edge ed Excel desktop) note ancora lunghe e ripetitive (firmatari, discrepanza RUP, nomi file e titoli delle schede DNSH, avvisi di compilazione, note TE, note positive ridondanti), righe fino a 364 pt. Architettura: `curRow()` genera la nota operativa con `xlBrief(id, esito, nota, X, ctx)` a partire dai dati strutturati già usati da `propose()` (`xlFacts()`: documenti e firme di `live()`, `rupOf`, `rupDecl`, `dnshState`, `dnshCount`, `dnshComp`, `teCheck`); generatori per famiglia: firme (`xlFirma`, `xlFirmaDnc`, `xlInteg`), CUP/CIG delle checklist DNSH (`xlCodeDnc`), presenza e compilazione DNSH (`xlDncPres`, `xlDncComp`), completezza, motivazione e compilazione sospese (`xlDncAlt`), dichiarazione DNSH (`xlDna`), Comunicazione TE (`xlTes`), attestazioni TE/RL (`xlTea`), TE nelle dichiarazioni RUP/DEC (`xlCoiTe`). Se il generatore non si applica o fallisce resta `xlNote()` sulla nota originale. `teCheck()`: solo campi informativi aggiunti (`cmp`, `cmpSt`, `KD`, `C`, `A`, `why0`, `prim`, `Cd`, `nC`), note ed esiti invariati. Regole: informazioni operative, niente ripetizioni di nominativi, enti, file o spiegazioni tecniche; nominativi dei firmatari solo in presenza di anomalie di identità (RUP non tra i firmatari, firmatario diverso dal dichiarante, firma non valida); firme di più documenti indicate per documento, mai sommate; schede DNSH dello stesso file raggruppate («Schede 3, 4, 5 e 6 in un unico file»), sigla S*n* senza titolo, nome file solo per schede duplicate o non identificate; occorrenze DNSH distinte dalle righe verificate («Righe e motivazioni da verificare; conformità non attestata»); note positive senza informazioni operative svuotate; anomalie, incertezze e verifiche manuali sempre presenti; nessun troncamento automatico. Foglio «Dettaglio note» dopo «Riferimenti», nell'export singolo e nel cumulativo (`detXml`): colonne CIG, Documento, Controllo, Esito, Dettaglio diagnostico; filtro automatico, prima riga bloccata, testo a capo, stili dei fogli esistenti; nota originale di `propose()` invariata; righe solo per le voci con nota breve generata dai dati strutturati e diversa dall'originale, comprese le note positive svuotate. Cumulativo: CIG raggruppati quando la nota operativa coincide, anche con nomi file diversi; le associazioni a CIG e documenti restano nel dettaglio. Invariati: `propose()`, esiti, classificazione, Giustificativi, interfaccia HTML, layout del foglio checklist salvo le altezze di riga, foglio «Riferimenti». |

## E. Test

### Export Excel: note brevi da dati strutturati e «Dettaglio note» («Generate concise Excel notes from structured data»)

Solo dati e fixture sintetici (CUP e CIG fittizi, nominativi inventati, elenco di riferimento sintetico iniettato nelle sole copie di test); fixture ed export generati fuori dal repository.

| Prova | Esito |
|---|---|
| Regressione delle Attestazioni (14 json, 227 xlsx) rispetto a `e1a9f19` | PASS: struttura, esiti, stili, menu, celle unite e celle diverse dalle note identici; cambiano solo 1145 note e 684 altezze di riga; foglio «Dettaglio note» presente in 227/227 |
| Lunghezza delle note nella regressione (righe dei controlli) | `e00aa9a` → `e1a9f19` → nuova versione: media 106 → 72 → 44 caratteri; massimo 1547 → 839 → 374; note oltre 250 caratteri 442 → 312 → 5; righe oltre 100 pt 108 → 28 → 0 (riga massima 76 pt) |
| Fixture sintetiche su 4 CIG dello stesso CUP (DNSH non applicabile con schede in un unico file; DNSH applicabile con scheda duplicata e risposta Sì; dichiarazioni discordanti e checklist non compilata; firme PAdES/CAdES integre, alterate e assenti; RUP dichiarato diverso; firmatario diverso dal dichiarante; Comunicazione senza opzione selezionata; Comunicazione assente; scansione e file Office) | PASS: classificazione corretta, nessun errore JavaScript né richiesta di rete; esiti, stili e celle non-nota identici a `e1a9f19` nei 6 Excel; note originali identiche su 240 voci |
| Criteri di accettazione delle note brevi (testi attesi, anomalie conservate, nessun titolo di scheda, nessun nome file ripetuto, firme non sommate tra documenti, nessun ruolo attribuito) | PASS 32/32 |
| Statistiche su fixture: export singoli / cumulativo 2 CIG / cumulativo 4 CIG | singoli: massimo 319 caratteri, righe ≤ 66 pt; cumulativo 2 CIG: media 350 → 109, massimo 1523 → 195, righe > 100 pt 3 → 0; cumulativo 4 CIG: media 532 → 214, massimo 2463 → 665, righe > 100 pt 11 → 3 (massimo 556 → 148 pt; per blocco CIG media 109, massimo 335 caratteri) |
| Foglio «Dettaglio note»: righe = voci con nota breve diversa dall'originale, testo = nota originale esatta, note positive svuotate incluse | PASS (4 CIG) |
| `teCheck()`: note originali ed esiti prima/dopo sulla suite dei titolari effettivi | PASS: identici su 21 casi (1260 voci) |
| Test unitari di `xlNote` (atteso del raggruppamento nel cumulativo aggiornato alla regola approvata: CIG raggruppati per nota operativa) | PASS 59/59 |
| Export cumulativo, tab per CIG, drag & drop simulato, M6b1 | PASS 29/29, 18/18, 16/16, 32/32 |
| Giustificativi (11 suite) e classificazione (16/16, 16/16) | PASS, invariati |
| Offline: nessun riferimento di rete o script esterno aggiunto; `git diff --check` | PASS |
| Collaudo in Edge ed Excel desktop (export singolo e cumulativo, foglio «Dettaglio note») | NON TESTATO |

### Export Excel: note sintetiche, prima versione (`e1a9f19`)

Solo dati e fixture sintetici; esempi Excel generati fuori dal repository.

| Prova | Esito |
|---|---|
| Regressione delle Attestazioni (14 json, 227 xlsx) rispetto a `e00aa9a` | PASS: esiti, stili, menu, celle unite e celle diverse dalle note identici; cambiano solo 3916 note e 588 altezze di riga |
| Conservazione del contenuto sulle 3916 note cambiate: nessuna nota svuotata; file, codici CUP/CIG e numeri conservati; diciture di limite e verifica manuale conservate | PASS; differenze attese: «da richiedere» tolto da «Documento non caricato», firmatari previsti rinviati alla colonna C, esito DNSH tolto dalla riga Checklist (146/146 presente identico nella riga Dichiarazione dello stesso CIG) |
| Test unitari di `xlNote` (frasi note, 30 note non riconosciute invariate, firmatari di altro documento non toccati, raggruppamenti, conteggi non sommati, regola DNSH, cumulativo con nota sintetica uguale e originale diversa non raggruppato) | PASS 59/59 |
| Export cumulativo (atteso aggiornato al raggruppamento dei CIG), tab per CIG, drag & drop | PASS 29/29, 18/18, 16/16 |
| Giustificativi (11 suite) e classificazione (16/16, 18/18) | PASS, invariati |
| Lunghezza delle note (227 export, 4461 note non vuote) | media 106 → 72 caratteri; massimo 1547 → 839; totale −32%. Esempio cumulativo sintetico su 3 CIG: −38% |
| Collaudo in Edge ed Excel desktop | NON TESTATO |


### Classificazione: dichiarazione sugli obblighi PNRR (`e00aa9a`)

Fixture sintetiche; il template ministeriale vuoto fornito dall'utente usato solo in locale, non nel repository.

| Prova | Esito |
|---|---|
| Titolo e varianti: template vuoto, template compilato (8 punti), titolo «relativa al» e titolo breve, punto 3 in prima e in seconda pagina, nomi file fuorvianti, dichiarazione di conflitti RUP e DEC, dichiarazione di conflitti che cita gli obblighi PNRR, documento con entrambi i titoli (scelta manuale), caricamento contemporaneo (16 casi; 4/16 sul codice precedente) | PASS 16/16 |
| Riconoscimento per struttura: titolo completo e abbreviato, senza titolo, titolo non estratto, punti mancanti con e senza titolo, conflitti RUP e DEC con elenco numerato, conflitti che citano altri obblighi con e senza titolo, nota informativa, verbale, guida e attestazione di regolarità con più temi (non classificati come obblighi, invariati), documento ambiguo, caricamento contemporaneo: ciascun documento alimenta solo la propria voce (18 casi) | PASS 18/18 |
| Regressione delle Attestazioni (14 json, 227 xlsx), unit 32/32, export cumulativo 29/29, tab per CIG 18/18, drag & drop 16/16, test dei Giustificativi | nessuna differenza; PASS |
| Collaudo in Edge | positivo, riferito dall'utente |

### Interfaccia, export cumulativo e Giustificativi (`37c1b7c` → `c537390`)

Test automatici headless con fixture sintetiche; codici sintetici, non presenti in `REF`.

| Prova | Esito |
|---|---|
| Regressione delle Attestazioni (letture, classificazione, RUP/DEC, titolari effettivi, DNSH, OneDrive/drag & drop, 227 export) rispetto alla base di ciascun passaggio | nessuna differenza |
| Export cumulativo: 2 e 3 CIG con esiti diversi, tab vuota, CIG mancante o ripetuto, CUP mancante o diverso, confronto colonna per colonna con l'export singolo | PASS 29/29 |
| Tab per CIG (18 casi) e drag & drop di cartella con blocco del cambio tab (16 casi) | PASS |
| Modalità Giustificativi: menu, campi, precompilazione univoca/discordante/illeggibile, campi manuali, separazione e blocco (46 casi); tab per mandato (30 casi); riquadro messaggi a diverse altezze (16 casi) | PASS |
| Inventario, Esente IVA e mandato principale (`db01211`): 15 tipologie, NSO + mandato imponibile + mandato IVA nello stesso caricamento, due mandati candidati, zero iniziale, importi e date distinti, pagina di origine, scansione non leggibile, correzione manuale, separazione tra tab e modalità (50 casi); test precedenti dei Giustificativi aggiornati alle nuove diciture | PASS |
| Correzione CIG e mandato (`80c2a34`): fattura + mandato con codice ufficio + mandato IVA cumulativo, due CIG pertinenti, CIG concordanti, nessun valore esplicito, solo mandato IVA, mandato scelto tra due, valori manuali (16 casi; 9/16 sul codice precedente) | PASS 16/16 |
| Pre-controllo Fattura + Allegato 12 (`7d59ac0`): fattura completa con e senza allegato (NA), due fatture nello stesso mandato (una NA, una integrata), fattura illeggibile, CIG etichettato anche a capo, riferimento di 10 caratteri senza etichetta, «CIG vari», CIG di un'altra fattura (16 casi; 7/16 sul codice precedente); test della fase precedente aggiornati alle nuove regole (29 casi); CIG etichettato discordante con dicitura mancante: allegato necessario, discordanza visibile, CIG della fattura invariato (7 casi); CIG/mandato, inventario, flusso, tab e scroll dei Giustificativi; regressione Attestazioni, export cumulativo, tab per CIG e drag & drop senza differenze | PASS |
| Riepilogo per fattura ed estremi (`5df3321`): estremi in «Dati generali» in riga, ordine di acquisto con le stesse etichette, estremi discordanti, tabella con valori sulla riga sotto, un solo riepilogo per fattura, dettagli chiusi, nessuno scroll proprio, nessun avviso ripetuto, finestra alta 620 e 480 px (16 casi); test Fattura + Allegato 12 adattati alla nuova interfaccia (31, 16 e 7 casi); CIG/mandato (16 casi); inventario, flusso, tab e scroll dei Giustificativi; regressione Attestazioni ed export senza differenze | PASS |
| Data ISO e template dell'Allegato 12 (`aaf56e8`): data ISO con data in lettere, gg/mm/aaaa, date discordanti, allegato riferito a un'altra fattura, dicitura del paragrafo attribuita e non attribuibile, CIG sopra il prospetto discordante, fattura completa (NA), allegato assente, griglia non mostrata con inventario ancora calcolato, Esente IVA sul file, varianti della dicitura, finestra bassa (24 casi; 12/24 sul codice precedente); formulazione «la/e seguente/i fattura/e … risulta/risultano integralmente finanziata/e» con controprove senza riga corrispondente e con menzione generica (5 casi); test Fattura + Allegato 12 e CIG/mandato rieseguiti; regressione Attestazioni ed export senza differenze | PASS |
| Collaudo in Edge del pre-controllo Fattura + Allegato 12 (`aaf56e8`), fascicolo S3K | positivo, riferito dall'utente: numero fattura 6009900582 e data 2026-02-28 rilevati, CUP e CIG riconosciuti, Allegato 12 abbinato, dicitura UE integrata, firma ancora da verificare (non validata automaticamente) |
| Collaudo in Edge della correzione CIG e mandato | positivo per CIG e numero di mandato, riferito dall'utente; non estende l'esito ad altri controlli |
| Prova manuale delle tab per CIG in Edge | riferita dall'utente prima di `37c1b7c`, senza esiti puntuali |
| Schermata dell'utente della modalità Giustificativi | ha mostrato il riquadro messaggi schiacciato; corretto in `068245d` |

NON TESTATO: pre-controllo Fattura + Allegato 12 in Edge su fascicoli diversi da S3K (formati e modelli di Allegato 12 diversi, discordanze reali); export cumulativo in Edge ed Excel desktop; modalità Giustificativi, tab per mandato, inventario, Esente IVA e mandato principale con fascicoli reali in Edge (file locali, OneDrive, drag & drop reale); correzione della barra di scorrimento in Edge.


### Export Excel uniforme (`5b37bf0`, `2ae738a`, `71dbb88`)

Confronti per significato, non per indirizzo di cella, sugli stessi input sintetici; i comparatori sono stati controllati con alterazioni volute.

| Prova | Esito |
|---|---|
| `5b37bf0` rispetto a `009ccf4`: 227 export di regressione e 40 casi sintetici casuali (esiti per documento e verifica, note ricomposte, intestazione, conteggi, «Verifiche automatiche», CUP/CIG, colonna G vuota) | nessuna differenza semantica |
| `2ae738a` rispetto a `5b37bf0`: stessi 227 export e 40 casi | nessuna differenza oltre ai ritocchi previsti (sfondo delle celle esito uguale a quello della riga, formattazione condizionale senza riempimento, legenda rimossa) |
| `71dbb88` rispetto a `2ae738a`: 227 export di regressione e 40 casi sintetici, con b/r normalizzati in ✓/✗ nelle sole celle esito | nessuna differenza semantica; note e riepilogo invariati; font, valori e menu come previsto (Marlett e menu b/r su ✓, ✗ e celle vuote; Arial e menu ✓/✗/NA su NA e «–»; F1–F2 in Arial) |
| Risultati delle suite (M1–M3, M4, M5, M6a, M6b1–M6b3, M7a e correzione, titolari effettivi, RUP/DEC, classificazione, OneDrive/drag & drop) in ciascun passaggio | identici, salvo i percorsi dei file di output; nessun errore JavaScript né richiesta di rete |
| Struttura dei file (XML valido, apertura con openpyxl, unioni, riquadri bloccati, convalida dati, formattazione condizionale, titoli di stampa) | PASS |
| Resa con LibreOffice, per `5b37bf0` e `2ae738a` | coerente con il modello; Marlett non disponibile nell'ambiente di test, quindi resa dei simboli di `71dbb88` non osservabile |
| Prova manuale: esempio sintetico di `71dbb88` aperto dall'utente in Excel desktop | esito positivo riferito dall'utente, che ha autorizzato il push; non sono stati riportati esiti per singole verifiche dei simboli o del menu |

NON TESTATO per l'export Excel uniforme: prova in Edge con download reale; esiti puntuali in Excel desktop della resa Marlett e della selezione dal menu; stampa.

### M7d (`8332bc7`)

| Prova | Esito |
|---|---|
| 18 fixture sintetiche: commento su più righe; intestazioni «Note» e «Motivazione», doppia colonna e colonna assente; segnaposto espliciti e testo legittimo tra parentesi o con verbo iniziale; cella senza testo; testo verticale o oltre il bordo; commento unito su più domande o alla risposta; righe descrittive e riga aperta; testo in un'altra riga o nella cella Esito non spostato; stato della risposta (da confermare, selezione rilevata, ambigua) invariato | 18/18 PASS; strutture M7a–M7c identiche alla base |
| Isolamento di un guasto simulato in M7d | PASS: risultati M7a–M7c invariati, errore registrato solo in `d.dpos.comm` |
| Checklist 3 e 4 reali (sola lettura, fuori dal repository) | colonna Commento riconosciuta; associazione per riga eseguita; M7a–M7c identici alla base |
| Regressioni prima/dopo rispetto a `bed470c`: M1–M3 24/24, M4 25/26 (caso 12 preesistente, invariato), M5 27/27, M6a 50/50, M6b1 32/32 e 20/20, M6b2, M6b3 e A/B titolari effettivi invariati, M7a 30/30, correzione M7a 24/24, titolari effettivi 21/21, RUP/DEC e classificazione invariati, OneDrive/drag & drop 12/12 | nessuna nuova regressione; nessun errore JavaScript né richiesta di rete |
| Excel (227 file) | identici alla base `bed470c` |

NON TESTATO per M7d: collaudo manuale in Edge.

### M7c (`ee212bd`)

| Prova | Esito |
|---|---|
| 29 fixture sintetiche: Sì, No, Non applicabile come testo e varianti; caselle ☒ e ☐, doppia ☒; opzioni prestampate; opzione con testo aggiuntivo; cella senza testo; celle ambigue; tabelle a 4 e 5 colonne e colonne in ordine diverso; intestazione «Verifica» e doppia colonna Esito; righe descrittive, «Ex-ante» unita, sottopunti; cella della risposta unita su più domande e domanda con più celle; pagina di continuazione senza intestazione; riga a cavallo di pagina; tabella senza griglia; più schede | 29/29 PASS; strutture M7a/M7b identiche alla base |
| Checklist 3 e 4 reali (sola lettura, fuori dal repository) | 10 e 9 risposte «estratta_da_confermare», 3 righe descrittive nella prima; risposte sempre nella colonna Esito; scheda attribuita |
| Regressioni prima/dopo rispetto a `7586fc0`: M1–M3 24/24, M4 25/26 (caso 12 preesistente, identico alla base), M5 27/27, M6a 50/50, M6b1 32/32 e 20/20, M6b2, M6b3 e A/B titolari effettivi invariati, M7a 30/30, correzione M7a 24/24, titolari effettivi 21/21, RUP/DEC e classificazione invariati, OneDrive/drag & drop 12/12 | nessun nuovo fallimento; nessun errore JavaScript né richiesta di rete |
| Excel (227 file) | nessuna differenza |

NON TESTATO per M7c: collaudo manuale in Edge.

### M7b (`f5ce14a`)

| Prova | Esito |
|---|---|
| 20 casi sintetici (griglia a 5 colonne, testo multilinea, celle unite verticali e orizzontali, cella senza testo, intestazione ripetuta, riga aperta a fine e a inizio pagina, frammento oltre il bordo, segmento M7a su due colonne, blocchi sovrapposti, tabella senza bordi, sole linee orizzontali, pagina orizzontale e ruotata, più schede, quattro schede, celle unite con testo lungo, grafica non pertinente, griglia parziale): righe, colonne, stati, unioni, assegnazione dei frammenti, assenza di duplicati, scheda | PASS |
| Checklist 3 e 4 reali (sola lettura, fuori dal repository) | struttura riconosciuta: 5 colonne, celle multilinea e unite, «Non applicabile» solo nella colonna dell'esito, scheda attribuita; intestazioni M7a identiche alla versione precedente |
| Regressioni prima/dopo rispetto a `7fe6c98`: M1–M3 24/24, M4 25/26 (caso 12 preesistente, identico alla base), M5 27/27, M6a 50/50, M6b1 32/32 e 20/20, M6b2, M6b3 e A/B titolari effettivi invariati, M7a 30/30, correzione M7a 24/24, titolari effettivi 21/21, RUP/DEC e classificazione invariati, OneDrive/drag & drop 12/12 | nessun nuovo fallimento; nessun errore JavaScript né richiesta di rete |
| Excel (227 file) | nessuna differenza |
| Prestazioni (lettura strutturale delle checklist) | incremento contenuto: alcune decine di ms per checklist reale; circa +26% su un PDF sintetico di 60 pagine |

NON TESTATO per M7b: collaudo manuale in Edge.

### M6b3 (`8c9d5b4`)

| Prova | Esito |
|---|---|
| Test automatici M6b3 (fixture e certificati sintetici): file firmato e file non firmato; RUP nel certificato e RUP solo nel testo; stessa persona due volte, marca temporale PAdES, firmatario non identificato; difformità PAdES; CAdES con impronta coincidente, integrità non determinabile e difformità; file non analizzabile; PDF con più schede; nessuna checklist; riferimento RUP non disponibile | 31/31 PASS |
| Regressioni prima/dopo rispetto a `1921e4a`: M1–M3 24/24, M4 25/26 (caso 12 preesistente, identico alla base), M5 27/27, M6a 50/50, M6b2 invariata, M7a 30/30, correzione M7a 24/24, titolari effettivi 21/21, OneDrive/drag & drop 12/12, estrazione CIG 32/32 e 20/20, classificazione identica | nessuna nuova regressione |
| Excel (194 file) | 137 differenze, tutte nella sola parte firma della nota I20; C7, G20 e note CUP/CIG di M6b2 invariati |

NON VERIFICATO per M6b3: collaudo in Edge; leggibilità della nota I20 in Excel desktop.

Casi automatici non coperti (né PASS né FAIL): firmatario coerente con il RUP dichiarato ma diverso dall'elenco; errore di lettura PAdES (`sigChk`); marca temporale CAdES.

### M6b2 (`1921e4a`)

| Prova | Esito |
|---|---|
| Test automatici M6b2 (fixture sintetiche): checklist tutte coerenti; coerente più discordante; file senza codice e scansione; codice aggiuntivo; riferimento CUP o CIG non impostato; PDF con più schede; nessuna checklist; file unico discordante o scansionato; dichiarazione DNSH assente | 42/42 PASS |
| Regressioni prima/dopo rispetto a `ce61426`: M1–M3 24/24, M4 25/26 (caso 12 preesistente, identico alla base), M5 27/27, M6a 50/50, M7a 30/30, correzione M7a 24/24, titolari effettivi 21/21, OneDrive/drag & drop 12/12, estrazione CIG 32/32 e 20/20, classificazione identica | nessuna nuova regressione |
| Excel (181 file) | differenze solo in tre note I20 attese (checklist DNSH reali confrontate con riferimenti sintetici: codici non rilevati per file); celle invariate |
| Collaudo manuale in Edge | rinviato per difficoltà nel reperire checklist idonee: né PASS né FAIL |

NON TESTATO per M6b2: collaudo in Edge; casi con solo CIG o senza riferimenti nell'Excel (l'app richiede il CUP per il download; verificati sulle note calcolate); apertura dell'Excel in Excel desktop.

### M6b1 (`dbdd69f`, `ce61426`)

| Prova | Esito |
|---|---|
| Estrazione CIG, casi su stringhe (etichette, qualificatori, elenchi, codici spezzati, falsi positivi) | 32/32 PASS |
| Estrazione CIG, fixture PDF e P7M sintetiche | 20/20 PASS |
| Titolari effettivi, casi mirati su fonti con CIG discordante (attestazioni, Comunicazione, dichiarazioni RUP/DEC, accordo quadro e derivato) | 31/31 PASS, con l'attesa del caso «Comunicazione discordante + attestazione pertinente» aggiornata dopo `ce61426`: l'attestazione non è più confrontata con la Comunicazione discordante |
| Suite titolari effettivi | 21/21 PASS |
| Test A/B automatico (fixture sintetiche): attestazione pertinente con e senza una Comunicazione con CIG discordante e TE diverso | PASS su `ce61426` (FAIL su `dbdd69f`, che sostituiva la fonte) |
| Regressioni prima/dopo `ce61426` rispetto a `dbdd69f`: M1–M3 24/24, M4 25/26 (caso 12 preesistente, identico alla base), M5 27/27, M6a 50/50, M7a 30/30, correzione M7a 24/24, OneDrive/drag & drop 12/12, classificazione identica | nessuna nuova regressione |
| Excel (181 file) | nessuna differenza nel confronto finale |
| Collaudo A/B in Edge con fixture sintetiche | PASS: aggiungendo una Comunicazione con CIG discordante e TE diverso, l'attestazione pertinente resta la fonte del confronto; nominativo ed esito restano invariati; il TE della Comunicazione resta visibile come dato incerto, senza determinare ✓ o ✗ |
| Gestione del CIG discordante su attestazioni reali | verificata |

L'A/B in Edge non prova quale forma del CIG fosse presente nel PDF: le nuove forme di estrazione sono coperte solo dai test automatici.

NON TESTATO per M6b1: nuove forme del CIG su documenti reali; fascicolo reale con Comunicazione discordante e Comunicazione pertinente insieme; apertura dell'Excel in Excel desktop.

### M6a (`c6b1db6`)

| Prova | Esito |
|---|---|
| Test automatici M6a (fixture e codici sintetici, elenco CSV sintetico): fascicolo coerente, CUP estraneo, CIG dello stesso CUP, CIG di altro CUP, CIG fuori elenco, riferimento più codici estranei, documento estraneo nella stessa categoria di uno coerente, assenza per tipi pertinenti e non, scansioni, codice solo nel nome del file, accordo quadro, riferimento automatico e manuale, non classificato, aggiornamento dopo cambio tipo, modifica del CIG e rimozione, download non bloccato | 50/50 PASS |
| Regressioni prima/dopo (`a073d53` → M6a): M1–M3 24/24, M4 25/26 (caso 12 preesistente, identico), M5 27/27, M7a 30/30, correzione M7a 24/24, titolari effettivi 21/21, OneDrive/drag & drop 12/12, classificazione identica | nessun nuovo fallimento |
| Excel (181 file, celle, stili e unioni) | differenze solo nella cella «Verifiche automatiche» |
| Collaudo manuale in Edge, fascicolo reale coerente (13 documenti) | PASS: nessun CIG discordante, CIG rilevato in 13 documenti su 13, nessuna segnalazione di fascicolo misto |
| Collaudo manuale in Edge, stesso fascicolo con un documento che riporta un CIG aggiuntivo associato allo stesso CUP nell'elenco | PASS: 1 documento segnalato come informazione da verificare, senza errore automatico; 12 documenti su 13 con il CIG di riferimento; documento identificato nella riga Excel «Verifiche automatiche» |
| Confronto dei due Excel del collaudo | C7 aggiornata come previsto; I15 diverso solo per l'ordine dei firmatari, senza differenze sostanziali; altre celle identiche |

NON TESTATO per M6a: dettaglio espandibile nel riquadro HTML in Edge (verificato solo headless); fascicolo con CUP estraneo o CIG di altro CUP su documenti reali; apertura dell'Excel in Excel desktop.

### Correzione M7a (`a073d53`)

Risultati della sessione della correzione M7a, versione precedente (`d35c74b`) e nuova sugli stessi input. Fixture sintetiche, salvo i 5 casi reali indicati.

| Suite (fixture sintetiche) | Esito |
|---|---|
| Correzione M7a, documenti reali (Checklist 3, Checklist 4, insieme, con due schede sintetiche 5 e 6, senza dichiarazione DNSH) | 5/5 PASS: Schede 3 e 4 riconosciute con numero, denominazione e pagina; 4 schede distinte con le 5 e 6; completezza sospesa senza dichiarazione. Versione precedente: 0/5 |
| Correzione M7a, sintetici (spazi multipli, trattino, lineetta, intestazione lunga, descrizione sovrapposta o adiacente, più righe, orizzontale, ruotato, più schede, ripetuta, copie, riferimenti, punti di controllo, pagine, ambigua) | 19/19 PASS (versione precedente 17/19) |
| Confronto prima/dopo la correzione su tutte le suite (142 Excel) | nessuna differenza |
| M7a (30 casi: intestazioni su una o più righe, numero sulla riga successiva, prefissi, riga lunga, senza numero o nome, ambigue, ripetute, più schede, copie, riferimenti nel corpo, punti di controllo, numeri di pagina, orizzontale, ruotato, celle unite, PAdES, P7M, scansione, non identificabile) | 30/30 PASS |
| M7a, regole di fusione testo/struttura (in memoria) | 8/8 come previsto |
| M5 | 27/27 PASS |
| M1–M3 | 24/24 PASS |
| M4 | 25/26 PASS; il caso 12 differisce solo per la nuova dicitura «checklist presente, ma identificativo della scheda non determinabile» (attesa) |
| Titolari effettivi | 21/21 PASS |
| OneDrive / drag & drop (headless) | 12/12 PASS |
| RUP, formati e firme, classificazione (casi sintetici) | nessuna differenza inattesa prima/dopo |
| Excel (112 file) | nessuna differenza fuori dalla riga 11; riga 11: colonne A–G e «Altre verifiche» invariate; note con identificazione aggiunta e pagina nelle ambiguità |

NON TESTATO:
- Checklist DNSH 3 e 4 reali in Edge (verificate solo headless);
- prove in Edge con file locali o OneDrive e drag & drop reale;
- apertura dell'output in Excel desktop;
- classificazione su documenti reali.

Le fixture e gli script di test non sono nel repository: erano temporanei di sessione.

### DTV-P1 (`1bfd19d`)

Solo fixture sintetiche, generate fuori dal repository; copie di prova dell'HTML con il solo hook di lettura dei documenti. Confronto prima (`778c824`) / dopo sullo stesso input.

| Prova | Esito |
|---|---|
| Checklist vuota, intestazione su una riga (contesto non applicabile) | PASS: motivazione da presente ad assente; nessuna risposta; «da verificare» |
| Checklist vuota, intestazione su due e su tre righe, istruzioni con «esclusione» | PASS: motivazione da presente ad assente; NA da 1 a 0; compilazione da «requisito minimo rilevato» a «da verificare» |
| Intestazioni ripetute su PDF multipagina (3 pagine vuote; scheda 6 su 2 pagine) | PASS: NA da 3 a 0 sulle pagine vuote («da verificare»); scheda 6: da 6 Sì, 3 No, 2 NA a 6 Sì, 3 No; caso non applicabile da 11 a 9 NA (= righe compilate) |
| Risposte NA effettivamente compilate (4 fixture) | PASS: NA pari alle righe compilate; esito della motivazione invariato |
| Risposte Sì e No effettivamente compilate | PASS: invariate |
| Prove in memoria (11 stringhe: intestazioni su 1–3 righe, «SI/NO/N/A», caselle selezionate, marcatore prima dell'elenco, coppia Sì/No, NA reali con e senza motivazione) | PASS |
| Regressione DNSH su 108 PDF sintetici (suite M5, M7a, M7b, M7c, M7d, M7fix), contesto applicabile e non applicabile, con export Excel (24 caricamenti) | PASS: nessun errore né richiesta di rete; stato DNSH, conteggio schede, M7a–M7d invariati; M7a e M7fix identici anche in Excel; Sì/No invariati ovunque; NA ridotte solo per le intestazioni e mai sotto il conteggio per riga di M7c; un esito cambiato per effetto atteso (caselle tutte vuote: da «requisito minimo rilevato» a «da verificare»); una motivazione da presente ad assente su un documento senza NA reali |
| Excel: struttura | PASS: fogli, dimensioni e celle unite identici; cambiano solo note sintetiche, «Verifiche automatiche» e «Dettaglio note», coerenti con i conteggi corretti, e le altezze di riga conseguenti |
| Offline: nessun riferimento di rete o script esterno aggiunto; `git diff --check` | PASS |
| Collaudo manuale in Edge | Positivo (riferito dall'utente, 2026-12-18) |
| Apertura dell'export in Excel desktop | Esito non riferito |

### DTV-P2 («DTV-P2 Separate DNSH checklist variants in compilation checks»)

Solo fixture sintetiche, fuori dal repository; baseline P1 (`1bfd19d`) contro P2 sullo stesso input, con export Excel.

| Prova | Esito |
|---|---|
| 18 scenari mirati: R1 compilata/R2 vuota e viceversa, entrambe compilate, entrambe vuote, ordine invertito con regime esplicito (contesto applicabile e non applicabile), varianti in file diversi, duplicato dello stesso regime, duplicato con regime non determinabile, più schede nello stesso file, stessa variante su due pagine con intestazione ripetuta, scheda unica per entrambi i regimi, sottovarianti, NA motivata solo in una sezione, fixture P1 | PASS: risposte non sommate tra sezioni; sezione vuota «da verificare», mai negativa; numero di schede distinte ed esito DNSH invariati; nessun errore né richiesta di rete |
| Riconoscimento del regime in memoria (13 stringhe) | PASS |
| Test P1 (17 scenari T2a/P1) | PASS: risposte, motivazioni, conteggi e strutture M7 identici; cambia solo la suddivisione in sezioni attesa |
| Regressione su 108 PDF sintetici (M5, M7a–M7d, M7fix), contesti applicabile e non applicabile, 24 export | PASS: conteggio schede, duplicati, stato DNSH, motivazioni, M7a–M7d e totali Sì/No/NA per scheda e file invariati; suddivisi solo due documenti con la stessa scheda ripetuta e numerazione che riparte; Excel con struttura identica (cambiano riquadro, nota di compilazione e Dettaglio note) |
| Offline: nessun riferimento di rete aggiunto; `git diff --check` | PASS |
| Collaudo manuale in Edge, casi T5 (sez. 1 compilata 6 Sì/3 No, sez. 2 non compilata) e T6 (sez. 1 non compilata, sez. 2 compilata 7 Sì/3 No) | PASS secondo l'utente: una sola scheda distinta, regime non determinabile segnalato, nessuna attestazione automatica di conformità, sospensione senza dichiarazione DNSH preservata |
| Collaudo in Edge dei casi T8, T13, T12 | Esito non riferito |
| Apertura dell'export in Excel desktop | Esito non riferito |

### DTV-P3 (`ae0970b`)

Solo fixture sintetiche, fuori dal repository; baseline P2 (`f73f283`) contro P3 sullo stesso input, con export Excel.

| Prova | Esito |
|---|---|
| 18 scenari mirati: NA con Commento vuoto, sola istruzione prestampata, segnaposto, motivazione con «in quanto», motivazione senza parole chiave, prestampato con testo aggiunto, commento nella riga sbagliata, cella Commento unita (associazione ambigua), checklist vuote con intestazioni ripetute, due sezioni con commenti differenti, caso misto, due file, contesti applicabile e dichiarazione assente | PASS: falso negativo T7b corretto (✓); falsi positivi su domanda, segnaposto, riga sbagliata, sezione non motivata e caso misto corretti (✗); cella unita in verifica manuale; nessuna aggregazione tra sezioni; contesti applicabile e assente invariati; nessun errore né richiesta di rete |
| Scenari P2 (21) | PASS: conteggi, sezioni, regimi e compilazione identici; cambia solo la riga della motivazione nei casi attesi; Excel con struttura del foglio principale identica (una riga in più nel «Dettaglio note» quando la motivazione ha una nota) |
| Test T2a/P1 (17) | PASS: risposte, conteggi e strutture M7 identici; cambiano solo gli esiti attesi (P1e, T4, T7b) e gli stati M7d del prestampato |
| Regressione su 108 PDF sintetici (M5, M7a–M7d, M7fix), contesti applicabile e non applicabile | PASS: conteggio schede, duplicati, stato DNSH, risposte M7c, totali Sì/No/NA, compilazione e struttura Excel invariati; cambia solo la motivazione, nella direzione attesa (segnaposto e commenti in altre righe ✗; colonna «Note» con commento ✓; celle unite, colonne Commento assenti o doppie, righe a cavallo di pagina in verifica manuale) |
| Offline: nessun riferimento di rete aggiunto; `git diff --check` | PASS |
| Collaudo manuale in Edge su `ae0970b`: `DNSH_NA_contesto.pdf` + `P3f_NA_motivazioni_miste.pdf` | PASS secondo l'utente: 6 righe NA effettive, 2 commenti rilevati, 3 motivazioni non rilevate, 1 associazione incerta, adeguatezza da verificare manualmente; 7 occorrenze testuali NA (limite già in backlog) |
| Collaudo in Edge degli altri casi (T7b, T4) | Esito non riferito |
| Apertura dell'export in Excel desktop | Esito non riferito |

### DTV-P4 («DTV-P4 Improve DNSH declaration classification and applicability»)

Solo fixture sintetiche, fuori dal repository; baseline P3 (`ae0970b`) contro P4 sullo stesso input, classificazione automatica senza forzature, con export Excel.

| Prova | Esito |
|---|---|
| 20 scenari mirati: attestazione ministeriale applicabile con e senza titolo; dichiarazione regionale NA con titolo; «non siano applicabili» senza titolo; «non risulti applicabile / non siano pertinenti»; dichiarazioni discordanti (2 casi); dichiarazione ambigua; dichiarazione assente; checklist con ex ante/ex post; checklist che cita la formula di rispetto DNSH; condizionalità con riferimenti DNSH; titolo condizionalità con formula NA; negazione riferita ad altri obblighi; formula condizionale; frase ministeriale isolata; nomi file generici o fuorvianti (2 casi); applicabile con scheda (P2); NA con motivazioni miste (P3) | PASS: T1 → dichiarazione DNSH, APPLICABILE; T2 → dichiarazione DNSH, NON APPLICABILE; discordanze prima nascoste ora segnalate; falso NA su negazione di altri obblighi → non determinabile; titolo condizionalità con formula NA → scelta manuale; frase isolata, condizionale e modello non compilato restano non determinabili; checklist e condizionalità invariate; decide il contenuto, non il nome del file; nessun errore né richiesta di rete |
| Regressione su 108 PDF sintetici (12 scenari), scenari P2 (19), scenari P3 (18), con export Excel | PASS: nessuna differenza oltre all'etichetta della fonte della dichiarazione NA regionale («titolo del documento» → «dichiarazione testuale», nota Excel senza «(dal solo titolo)») |
| Test T2a/P1 (17) | PASS: cambiano solo T1 e T2 (attesi) |
| Suite di classificazione (16 casi obblighi/conflitti; 16 file di riconoscimento strutturale con caricamento contemporaneo) | PASS: risultati identici prima/dopo |
| Classificazione in memoria di 16 testi sintetici di altre famiglie, anche con negazioni DNSH | 13 PASS; 3 FAIL preesistenti, identici prima/dopo (vedi backlog); una regressione emersa in sviluppo (doppio finanziamento con negazione DNSH) corretta prima del commit |
| Offline: URL esterni invariati (32); `git diff --check` | PASS |
| Collaudo in Edge e apertura dell'export in Excel desktop | Da eseguire |

## F. Limiti aperti

- **Note brevi dell'Excel:** le famiglie senza generatore strutturato usano ancora `xlNote()`, che riconosce solo le frasi del catalogo; i generatori dipendono dai campi dei dati strutturati e da alcune frasi di `propose()` (per i casi sospesi): una modifica di queste frasi riporta la nota alla forma di `xlNote()`. Restano note oltre 250 caratteri nei casi con più anomalie insieme (5 nella regressione: firme delle checklist DNSH con integrità non determinabile, impronta diversa e RUP non tra i firmatari; compilazione con schede non identificate). Nel cumulativo le celle con più CIG ad anomalie diverse possono superare 100 pt (fino a 148 pt con 3 blocchi CIG nelle fixture). Alcune righe del «Dettaglio note» differiscono dalla nota breve solo nella forma. I nominativi sono riportati come scritti nei documenti (anche in maiuscolo). Edge ed Excel desktop non collaudati.
- **Classificazione per intestazione (preesistente):** se il contenuto non basta, il riconoscimento di riserva sull'intestazione assegna la prima voce che corrisponde e la voce conflitti precede le altre; un documento generico che cita più obblighi PNRR (nota, verbale, guida) o un'attestazione di un'altra voce che cita i conflitti può ancora risultare «conflitti RUP/DEC». Il riconoscimento degli obblighi PNRR per struttura richiede un dichiarante e un elenco di dichiarazioni in prima persona; scansioni e titoli molto diversi restano al riconoscimento di riserva.
- **M6b1, limiti dell'estrazione:** non estratti i valori isolati dei campi modulo (richiederebbe di modificare `readPdf`), i qualificatori fuori dall'elenco previsto e gli elenchi che proseguono a capo. Resta un rischio residuo di falso positivo per una parola di aspetto esadecimale subito dopo un'etichetta CIG. I qualificatori estratti sono solo informativi.
- **M6b2, presentazione:** il dettaglio per file è agganciato alla nota CUP (o CIG se il CUP non è impostato), quindi nell'Excel compare con il prefisso «CUP:» anche quando riguarda il CIG. Il pre-controllo non sostituisce la verifica manuale.
- **XLSX in busta P7M:** fuori perimetro, nessuna estensione prevista in M6b.
- **M6b3, firme:** il controllo disponibile è il solo riscontro dell'impronta; non sono verificati certificato, revoca e catena. Il dettaglio è per file, non per scheda.
- **M6b1, titolari effettivi in fallback:** i dati delle attestazioni non producono mai ✓ (scelta preesistente). Con sole fonti discordanti l'esito resta da verificare.
- **M6a, celle Excel:** la cella CUP/CIG di una categoria resta ✓ se almeno un documento contiene il riferimento; il documento estraneo è segnalato solo nel riquadro e nella riga «Verifiche automatiche».
- **M6a, presentazione:** il riquadro «Verifiche» ha altezza limitata e scorre; con molti documenti il testo della cella «Verifiche automatiche» può essere lungo.
- **Ordine dei firmatari nelle note:** può variare tra due esportazioni dello stesso fascicolo (osservato nel collaudo M6a, cella I15), senza differenze sostanziali.
- **Checklist DNSH 3 e 4 reali:** identificate dopo la correzione (test headless); manca la conferma in Edge. Sono riconosciute solo dalla struttura del PDF, non dal testo lineare di M4.
- **Denominazioni lunghe:** troncate a 90 caratteri (comportamento preesistente di M4).
- **M7a e compilazione M5:** la compilazione preliminare (M5) usa ancora le sezioni del testo lineare; una scheda riconosciuta solo dalla struttura del PDF può comparire nella compilazione come «scheda non identificata».
- **M7a, limiti del lettore:** intestazioni in immagine, numeri romani o lettere spaziate non riconosciute; testo verticale ignorato; lette al massimo 60 pagine per checklist.
- **M5 usa solo testo lineare:** non usa le coordinate PDF. `readPdf` (preesistente) aggiunge in fondo al testo della pagina i valori dei campi modulo di testo, senza posizione, e scarta lo stato delle caselle (Yes/Off/On); M5 li tratta come etichette, quindi l'esito è «da verificare».
- **Risposte non associate alle celle:** le risposte Sì/No/Non applicabile non sono ancora associabili con certezza alle singole righe o celle. I conteggi sono per occorrenza.
- **DTV-P2, regime:** nei modelli ufficiali il regime è quasi sempre solo nel nome del foglio Excel, quindi di norma il risultato è «sezione n, regime non determinabile»; il riconoscimento dall'impronta delle domande richiede il catalogo strutturale (non implementato). Regime cercato solo nel testo lineare vicino all'intestazione. Copie identiche della stessa scheda nello stesso PDF con numerazione che riparte appaiono come più sezioni; con numerazione non leggibile le sezioni con intestazione ripetuta restano distinte. La riga «Non applicabilità indicata e motivata» resta per file (P3). Nel riquadro, ogni scheda presente in più file senza regime esplicito è indicata come «Duplicati o varianti (regime non determinabile)».
- **DTV-P1, intestazioni non riconosciute:** elenchi di opzioni in forme diverse (es. «Sì o No o N.A.», opzioni separate da altro testo nell'ordine di estrazione) non sono esclusi; resta solo la regola preesistente sulle righe con «Esito».
- **Parole nelle note:** possono essere contate anche le parole presenti nelle note o nei commenti, ad esempio «Non applicabile in quanto…», oppure un «No» o «Sì» a fine riga seguito da testo minuscolo.
- **DTV-P3, motivazioni NA per riga:** riserva testuale ancora basata su parole chiave quando la tabella non è ricostruibile (una parola come «esclusione» nella domanda può dare ✓); righe a cavallo di pagina e pagine di continuazione senza intestazione delle colonne in verifica manuale; riconosciuto un solo commento prestampato (scheda 3, punto 2, testo esatto del modello); un commento rilevato non è valutato nel merito; il conteggio delle occorrenze della compilazione conta come NA anche un commento «Non applicabile…» (la nota della motivazione riporta le righe reali); campi modulo e caselle grafiche non supportati.
- **DTV-P4, classificazione DNSH per contenuto:** l'attestazione ministeriale è riconosciuta solo con la formula «accerta e attesta … garantisce/assicura il rispetto del principio» e almeno 2 elementi di contesto: varianti molto diverse restano non determinabili o da classificare a mano. Elenchi chiusi degli altri obblighi (`DNSH_OTH`) e dei titoli di altre famiglie (`oth`). Con titolo delle condizionalità e formula DNSH la classificazione è manuale; se il titolo non è estratto prevale il contenuto. Riconoscere l'applicabilità non attesta la conformità. Edge ed Excel desktop non collaudati.
- **M7b, limiti della ricostruzione:** tabelle senza griglia (senza bordi o con sole linee orizzontali) non ricostruite; righe a cavallo di pagina non unite (restano «non ricostruita»); celle ambigue non interpretate; nessun uso dei campi modulo; nessuna interpretazione delle risposte; scheda non attribuita sulle pagine di continuazione senza intestazione. La struttura non è ancora usata da M5 né riportata nell'Excel.
- **M7c, limiti dell'associazione:** campi modulo e caselle grafiche non letti; righe a cavallo di pagina non unite; pagine di continuazione senza intestazione non associate (ruoli non ereditati); tabella riconosciuta solo se M7b ne individua la riga di intestazione. L'opzione unica come testo resta da confermare. Il risultato non è ancora usato da M5 né riportato nelle note o nell'Excel.
- **M7d, limiti dell'associazione dei commenti:** campi modulo, note fuori tabella, righe a cavallo di pagina e pagine di continuazione senza intestazione non supportati. Il riconoscimento delle istruzioni è conservativo: un'istruzione prestampata senza formula esplicita resta «testo associato» (il PDF non consente di distinguerla da un testo compilato). Nessuna valutazione della sufficienza delle motivazioni; nessuna regola nuova sulle schede pertinenti o sulle risposte che richiedono una motivazione. Il risultato non è usato da M5 né riportato nelle note o nell'Excel.
- **Export Excel uniforme, scelte manuali:** il font di una cella non cambia dopo una scelta manuale e non sono previste macro. Nelle celle Marlett il menu offre solo b e r, quindi non si può scegliere NA; nelle celle Arial (NA e «–») ✓ e ✗ scelti dal menu restano simboli Unicode.
- **Export Excel uniforme, altri aspetti:** stampa su più pagine (adattamento alla sola larghezza), mentre `app/LEGGIMI.txt` indica ancora «una pagina A4»; commento del modello manuale non riprodotto; bordi sottili al posto di quelli «hair» del modello. I riferimenti di cella nelle sezioni precedenti (C7, I15, I20, G20, riga 11, prefisso «CUP:» nelle note) descrivono il layout precedente: nel nuovo layout le note sono nella colonna H della riga della verifica e «Verifiche automatiche» è nel riepilogo.
- **Giustificativi:** nessun export; tipologie riconosciute con diciture tarate solo su fixture sintetiche (mandato e quietanza IVA distinti dagli imponibili solo per indicazioni nelle prime righe); date dei mandati solo gg/mm/aaaa (la data della fattura anche aaaa-mm-gg) e importi solo nel formato 1.234,56; inventario senza controllo di completezza né di coerenza con l'esenzione IVA; una scansione classificata a mano non fornisce dati; nessun abbinamento mandato-CIG con più CIG; il numero di mandato si riconosce solo dopo «mandato» o «ordinativo» con indicazione esplicita del numero; i controlli tra tab riguardano i campi, non i documenti; una tab non si può eliminare. Fattura + Allegato 12: collegamento solo con un unico numero fattura e la data presenti nella fattura; «Dati generali» impaginati come tabella (valori sulla riga sotto le intestazioni) non letti, abbinamento da verificare; righe dell'allegato lette dal testo lineare, senza struttura della tabella; attribuzione della dicitura del paragrafo basata sulla stessa frase; diciture tarate su fixture sintetiche e su un solo fascicolo reale. Firme digitali e copie conformi da distinguere: la firma dell'allegato non è mai validata automaticamente. Documenti scansionati non leggibili: nessun dato estratto, verifica manuale. Controlli sostanziali sui giustificativi ancora incompleti (DURC, non inadempienza, liquidazione, quietanze, IVA/F24/split payment).
- **Export cumulativo:** il CUP compare nel riepilogo e non nell'intestazione; colonna Note in più rispetto al modello «Attestazioni Rendiconto».
- **Checklist in documenti illeggibili:** la gestione di checklist potenzialmente presenti in documenti illeggibili o non classificati è da perfezionare. Va resa incerta l'assenza, come previsto dalla regola della riga 11 in `CLAUDE.md`.

## G. Backlog

- **DTV, micro-patch DNSH approvate in sequenza** (diagnosi T2a; P1 completata, P2–P4 da autorizzare singolarmente):
  - **P2** – completata (DTV-P2, collaudo in Edge positivo sui casi T5/T6 secondo l'utente; baseline stabile con P1). Residuo: regime dall'impronta delle domande con il catalogo strutturale (decisione T1b n. 3); motivazione per sezione nella riga «Non applicabilità indicata e motivata» con P3.
  - **P3** – completata (DTV-P3, `ae0970b`, collaudo mirato in Edge positivo secondo l'utente; baseline stabile con P1 e P2). Residui registrati, da non correggere senza autorizzazione:
    - conteggio delle occorrenze NA nella colonna Commento: `dnshAns` conta come risposta NA anche un commento «Non applicabile…» (es. 7 occorrenze contro 6 righe reali);
    - ampliamento dei commenti prestampati riconosciuti (oggi solo scheda 3, punto 2, testo esatto), in prospettiva dal catalogo strutturale;
    - affidabilità della riserva testuale quando la struttura tabellare non è ricostruibile (parole chiave anche nella domanda o fuori dalla riga).
  - **P4** – completata (DTV-P4, criticità T1 e T2 risolte; P1, P2 e P3 preservate; collaudo in Edge ed Excel desktop da eseguire). Problemi di classificazione preesistenti, presenti anche prima della P4 e non corretti, da affrontare durante la futura analisi del riconoscimento strutturale:
    - attestazione dei principi trasversali con riferimenti al DNSH: classificata come dichiarazione DNSH (regole su intestazione e nome file);
    - attestazione delle verifiche della procedura di aggiudicazione con riferimenti al DNSH: classificata come dichiarazione DNSH;
    - checklist Allegato 5.1 contenente una riga DNSH: classificata come checklist DNSH (`special()`).
  - Intestazioni in forme non riconosciute da P1 (vedi sezione F): da valutare con P3.

- **M6b** (diagnostica del 2026-12-14, da autorizzare), suddivisa in interventi indipendenti:
  - M6b1: completata (`dbdd69f`, `ce61426`);
  - M6b2: completata (`1921e4a`), collaudo in Edge rinviato;
  - M6b3: completata (`8c9d5b4`), collaudo in Edge non verificato.
- **M7b–M7d:** sul lettore posizionale di M7a: M7b individuazione di tabella, colonne e righe di controllo (completata, `f5ce14a`); M7c risposte per riga (completata per testo nella cella e caselle Unicode, `ee212bd`; caselle grafiche e campi modulo non supportati); M7d associazione dei commenti per riga (completata in forma minima, `8332bc7`, solo risultato interno). Da decidere prima di usare M7b–M7d in note, esiti o Excel: criterio di motivazione sufficiente, righe pertinenti nel caso non applicabile, eventuale uso di ✓/✗.
- **DNSH, riconoscimento delle motivazioni:** affrontato con DTV-P3 (associazione per riga); residui nelle voci DTV-P3 del backlog.
- Distinzione delle attestazioni RUP/DEC: due dichiarazioni distinte, ciascuna firmata dal proprio dichiarante.
- Eventuali miglioramenti della gestione manuale dei documenti non accessibili.
- **Giustificativi, prossime attività** (in quest'ordine):
  1. DURC: validità rispetto alla data del mandato;
  2. verifica di non inadempienza ex art. 48-bis: applicabilità, beneficiario, importo ed esito;
  3. documentazione di liquidazione e firme;
  4. quietanze e riconciliazione dei pagamenti;
  5. IVA, F24 e split payment;
  6. export Excel Giustificativi.
- Export Excel uniforme: decidere l'integrazione di `uniform-layout` in `integrazione-html`; allineare `app/LEGGIMI.txt`, la documentazione utente e il modello `app/Checklist_procedura_pulita.xlsx` al nuovo layout.

## H. Prossimo passaggio

DTV-P1 pubblicata su `feature/giustificativi-mode` (`1bfd19d`), non integrata: collaudo in Edge positivo secondo l'utente, baseline stabile per le patch successive; esito dell'apertura in Excel desktop non riferito. DTV-P2 (varianti R1/R2) pubblicata sullo stesso branch (`f73f283`): collaudo in Edge positivo sui casi T5 e T6 secondo l'utente, baseline stabile insieme a P1; esiti in Edge degli altri casi e apertura in Excel desktop non riferiti. DTV-P3 (motivazioni NA per riga) pubblicata sullo stesso branch (`ae0970b`): collaudo mirato in Edge positivo secondo l'utente (caso misto), baseline stabile insieme a P1 e P2; apertura in Excel desktop non riferita. DTV-P4 (classificazione e applicabilità della dichiarazione DNSH) pubblicata sullo stesso branch: collaudo operativo in Edge ed esito dell'apertura in Excel desktop da eseguire. Nessuna ulteriore implementazione avviata.

Branch `feature/giustificativi-mode` pubblicato fino alla nuova versione di «Compact Excel Notes» (commit «Generate concise Excel notes from structured data», sezione D-sexies), non integrato. La prima versione (`e1a9f19`) non ha superato il collaudo manuale. Da eseguire il collaudo in Edge e l'apertura in Excel desktop dell'export singolo e cumulativo, con verifica del foglio «Dettaglio note». La correzione della classificazione della dichiarazione sugli obblighi PNRR (`e00aa9a`) ha avuto collaudo positivo in Edge riferito dall'utente. Il pre-controllo Fattura + Allegato 12 è pubblicato fino a `aaf56e8`. Il pre-controllo ha avuto esito positivo in Edge sul fascicolo S3K, secondo l'utente, con firma ancora da verificare; la correzione di CIG e mandato (`80c2a34`) ha avuto esito positivo in Edge per i due campi. Il flusso Giustificativi resta separato dalle Attestazioni: le regressioni automatiche delle Attestazioni e dell'export non mostrano differenze. Restano NON TESTATI in Edge con fascicoli reali le tab per mandato, l'inventario, «Esente IVA» e l'export cumulativo. Prossima attività proposta: DURC (vedi sezione G). Nessuna patch successiva avviata.

Il branch `uniform-layout` (fino a `71dbb88` e al commit di documentazione) è pubblicato sul remoto ma non è integrato in `integrazione-html` né in `main`: l'integrazione richiede una decisione separata. Resta da eseguire la prova in Edge dell'export Excel uniforme.

Nessuna patch avviata. Prima di usare i risultati interni M7b–M7d in note, esiti o Excel servono decisioni funzionali: quali risposte richiedono una motivazione, quali schede sono pertinenti, eventuale uso di ✓/✗. Collaudo in Edge di M7b, M7c e M7d da eseguire. Restano da eseguire il collaudo in Edge di M6b2 (rinviato) e di M6b3. Restano da collaudare in Edge M5 e M7a corretta sui documenti DNSH reali, Checklist 3 e 4 comprese, e il dettaglio espandibile di M6a.

## Come aggiornare questo file

Dopo ogni patch completata e verificata, aggiornare:
- data e ultimo commit;
- la riga nelle sezioni C e D;
- i test in E, distinguendo automatici, manuali e NON TESTATO;
- limiti, backlog e prossimo passaggio.

Non inserire dati personali, CUP/CIG reali, percorsi personali o contenuti di documenti PNRR.
