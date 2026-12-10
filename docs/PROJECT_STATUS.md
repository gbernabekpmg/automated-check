# Stato del progetto automated-check

Ultimo aggiornamento: 2026-12-10. Ultimo commit funzionale verificato: `d987e02`.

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
- **Output Excel:** generato dal modello incorporato. Il riferimento di formato è `app/Checklist_procedura_pulita.xlsx`. Le colonne Presente, Altre verifiche e Note riportano esiti ed evidenze.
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
| Estrazione CUP/CIG e confronto con `REF` | sì | sì | da verificare |
| RUP: verifica a cascata dal RUP dichiarato | sì (`2ad36da`) | sì | da verificare |
| Titolari effettivi: controlli incrociati per contenuto | sì (`3aa798c`) | sì | da verificare |
| DNSH: applicabilità, schede, compilazione preliminare | sì (M1–M5) | sì | da verificare |

Per «Manuale» nessuna sessione ha documentato collaudi in Edge con file reali. Sono quindi tutti da confermare.

## D. Patch DNSH

| Patch | Commit | Contenuto |
|---|---|---|
| M1–M3 | `3a42781` Improve DNSH applicability state handling | Esito della Dichiarazione DNSH con stati `APPLICABILE`, `NON_APPLICABILE`, `ASSENTE`, `ILLEGGIBILE`, `AMBIGUO`, `DISCORDANTE`. Tracciabilità di fonte e incertezza. La selezione manuale vale solo con esito ambiguo o illeggibile e resta distinguibile. I controlli dipendenti dall'applicabilità vengono sospesi quando l'esito non è determinato. |
| M4 | `6b4f1b5` Improve DNSH checklist identification and counting | Riconoscimento delle schede tramite intestazioni «Scheda N – Nome», con deduplicazione e conteggio delle schede distinte. Nella riga 11, la presenza fisica (Presente) è separata dalla completezza numerica (voce in «Altre verifiche»). La regola delle 4 schede vale solo con DNSH non applicabile ed è una regola configurata, non normativa. |
| M5 | `d987e02` Add preliminary DNSH checklist response validation | Controllo preliminare delle risposte per scheda e per documento. Esiti possibili: requisito minimo rilevato, possibile incoerenza, da verificare, non eseguibile. La voce «Compilazione preliminare» in «Altre verifiche» resta sempre «da verificare», mai ✓ o ✗. Dettagli nelle note. Nessuna riga, colonna o foglio Excel aggiunto. |

Il merge `679ae6b` ha solo integrato il commit remoto `9a3d484`, che ha aggiunto `CLAUDE.md`.

**M5 non è validata manualmente.** Ci sono solo test automatici su fixture sintetiche. Manca il collaudo in Edge sui documenti DNSH reali.

## E. Test

I risultati seguenti sono riportati dalla sessione di sviluppo di M5. Non sono stati rieseguiti durante la stesura di questo documento.

| Suite (fixture sintetiche) | Esito |
|---|---|
| M5 | 27/27 PASS |
| M1–M3 | 24/24 PASS |
| M4 | 26/26 PASS |
| Titolari effettivi | 21/21 PASS |
| OneDrive / drag & drop (headless) | 12/12 PASS |
| RUP, formati e firme, classificazione (casi sintetici) | nessuna differenza inattesa prima/dopo |

NON TESTATO:
- Checklist DNSH 3 e 4 reali (casi M5 17–18);
- prove in Edge con file locali o OneDrive e drag & drop reale;
- apertura dell'output in Excel desktop;
- classificazione su documenti reali.

Le fixture e gli script di test non sono nel repository: erano temporanei di sessione.

## F. Limiti aperti

- **Checklist DNSH 3 e 4 reali:** il riconoscimento delle intestazioni non le identifica. La causa non è stata analizzata perché il testo non era disponibile; per ora risultano «scheda non identificata».
- **M5 usa solo testo lineare:** non legge le coordinate PDF né i valori dei campi modulo, che risultano «da verificare».
- **Risposte non associate alle celle:** le risposte Sì/No/Non applicabile non sono ancora associabili con certezza alle singole righe o celle. I conteggi sono per occorrenza.
- **Parole nelle note:** possono essere contate anche le parole presenti nelle note o nei commenti, ad esempio «Non applicabile in quanto…», oppure un «No» o «Sì» a fine riga seguito da testo minuscolo.
- **Motivazioni per riga:** il controllo delle motivazioni riga per riga non è implementato.
- **Checklist in documenti illeggibili:** la gestione di checklist potenzialmente presenti in documenti illeggibili o non classificati è da perfezionare. Va resa incerta l'assenza, come previsto dalla regola della riga 11 in `CLAUDE.md`.

## G. Backlog

- **M6:** revisione dei controlli CUP, CIG e firma delle checklist DNSH. Il contenuto puntuale va definito nella richiesta di patch.
- **M7:** controllo strutturale delle checklist DNSH, verificando ogni risposta e la motivazione nella cella adiacente. Richiede una decisione sull'uso di coordinate PDF o campi modulo, che comporta modifiche alla lettura PDF.
- Miglioramento del riconoscimento delle Checklist 3 e 4. Serve il testo dell'intestazione, anche anonimizzato, oppure l'autorizzazione all'uso locale dei file.
- Distinzione delle attestazioni RUP/DEC: due dichiarazioni distinte, ciascuna firmata dal proprio dichiarante.
- Eventuali miglioramenti della gestione manuale dei documenti non accessibili.

## H. Prossimo passaggio

Collaudo manuale di M5 in Edge sui documenti DNSH reali.

## Come aggiornare questo file

Dopo ogni patch completata e verificata, aggiornare:
- data e ultimo commit;
- la riga nelle sezioni C e D;
- i test in E, distinguendo automatici, manuali e NON TESTATO;
- limiti, backlog e prossimo passaggio.

Non inserire dati personali, CUP/CIG reali, percorsi personali o contenuti di documenti PNRR.
