# Automation Project | Controllo documentale PNRR

## Obiettivo e struttura

- Supportare il pre-controllo delle attestazioni e checklist delle procedure di gara PNRR Missione 6 Salute. L'app propone esiti ed evidenze, non sostituisce il controllo umano.
- `app/Checklist_procedura_gara.html` è la base operativa: un unico HTML con CSS, JavaScript e librerie incorporate, utilizzabile offline in Edge/Chrome da `file://`. L'Excel esistente è il riferimento per l'output.
- `python-prototype/` è il banco di prova per lettura e classificazione, non una dipendenza dell'app. Non portare in Python ciò che funziona già nell'HTML. Il progetto è distinto da altri lavori multi-agente.
- L'elenco CUP/CIG/RUP è un dato di riferimento aggiornabile, non una fonte definitiva per stabilire il RUP in carica. Non modificare `REF` o gli elenchi in una patch non dedicata.

## Come lavorare nel repository

- Prima di intervenire, verifica branch, HEAD e `git status --short`. Il branch di integrazione atteso è `integrazione-html`; se il branch è diverso o ci sono modifiche estranee, fermati e segnalalo. Verifica sempre lo stato nel codice: questa guida non è un changelog.
- Una patch, un obiettivo. Tocca solo i frammenti applicativi necessari. Non riformattare l'HTML, non modificare i blocchi vendor e non separare HTML/CSS/JS senza richiesta. Nessun nuovo server, CDN, API o dipendenza in produzione; preserva l'uso offline.
- Non modificare report, layout Excel, firme, classificazione o regole adiacenti se la patch non lo prevede. Se una richiesta è solo diagnostica, non modificare o creare file nel repository.
- Mostra il diff circoscritto, i test effettivamente eseguiti e lo stato Git finale. Commit e push solo quando autorizzati dalla richiesta corrente e solo sul branch autorizzato; mai merge verso `main`, force push o riscrittura della storia senza autorizzazione separata. Prima dello staging verifica i file specifici; evita `git add .`.
- Non inserire in Git fascicoli, anteprime, output, `.venv` o test con dati reali. Non riportare nei log di test nominativi, percorsi personali o identificativi reali. Usa campioni autorizzati in locale e fixture sintetiche. Non recuperare documenti reali dalla cronologia Git senza autorizzazione; `.gitignore` non bonifica la cronologia. Non caricare codice o dati aziendali su servizi non autorizzati; verifica anche se HTML ed elenchi incorporano dati interni prima di pubblicarli.

## Regole trasversali

- **Formato, leggibilità, tipologia, presenza e conformità sono distinti.** Un file selezionato ma non leggibile non è automaticamente assente. Se non si può attribuirgli una tipologia, non confermare la presenza di una specifica attestazione e non trattare come certa la sua assenza se il file potrebbe corrisponderle.
- Usa i byte per scegliere il parser. PDF e buste CMS/CAdES con PDF sono il flusso automatico. Un PDF con estensione `.p7m` resta un PDF: analizzalo, segnala l'incongruenza e lascia separata l'eventuale verifica PAdES. Preserva le firme CAdES e PAdES interne nei casi misti.
- Immagini/scansioni o formati non riconoscibili: verifica manuale, non rifiuto automatico. Formati Office non ammessi: richiedi integrazione in PDF/P7M. Non tentare OCR o parser incompatibili. Un errore di accesso da OneDrive richiede riselezione se il riferimento al file non è più utilizzabile; non promettere un recupero automatico con lo stesso riferimento. Preserva drag & drop, Sfoglia e il flusso comune di acquisizione salvo patch mirata.
- La lettura del testo, il rilevamento di una firma, il controllo di integrità e la validazione completa della firma non sono equivalenti. Non dichiarare valida una firma sulla sola base del digest o di una dicitura. Se il PDF è leggibile ma il controllo PAdES fallisce, conserva il contenuto e indica firma da verificare.
- Non deduplicare solo per estensione o nome. Una busta CMS o una firma rilevata è un indizio, non prova che due documenti siano lo stesso file; non scartare un PDF PAdES perché un omonimo termina in `.p7m`.

## Riconoscimento e controlli documentali

- Dai priorità a titolo e struttura del documento. Il filename è un indizio, non una prova. Usa le denominazioni documentali e ricava dal codice gli identificatori già esistenti; non basarti sulla numerazione degli allegati, che può essere ambigua. Lascia incerti i match insufficienti e preserva la correzione manuale.
- Distingui **Comunicazione del dato sulla titolarità effettiva** (titolo specifico e criteri dell'assetto proprietario, del controllo o residuale) da **Dichiarazione di assenza di conflitti di interessi del titolare effettivo/rappresentante legale**. La sola espressione «titolare effettivo» non discrimina i modelli. Mantieni distinta anche la dichiarazione di assenza di conflitti del personale della procedura.
- Titolari effettivi: usa prioritariamente la Comunicazione, se leggibile e pertinente all'operatore. Se manca, usa solo nominativi esplicitamente dichiarati in fonti pertinenti, secondo il fallback implementato e i requisiti della patch. Non inferire un titolare dal firmatario. Se le dichiarazioni RUP/DEC sono l'unica evidenza, riporta ciò che dichiarano senza usarle come fonte indipendente per validare se stesse. Non confrontare operatori diversi. In assenza di fonte verificabile, rinvia il confronto alla verifica manuale.
- Tieni separati RUP dichiarato nei documenti, firmatario e RUP dell'elenco. La sola discrepanza con l'elenco non giustifica un esito negativo certo. RUP e DEC vanno ricavati dal contenuto, non richiesti come input obbligatorio. Requisito da implementare/verificare in patch separata: due dichiarazioni distinte, ciascuna sottoscritta dal proprio dichiarante; due firme sullo stesso documento non bastano. Mantieni per ora una riga Excel con evidenza separata per ruolo.
- Mantieni l'identificazione CUP/CIG e il confronto con i valori di riferimento. Distingui codice assente, diverso e non verificabile; non usare codici di un documento estraneo come prova della sua tipologia.
- Se la Checklist di procedura di gara è riconosciuta, non cercare quella di Accordo Quadro. Se la prima non è rilevata, chiedi di verificare la presenza della seconda, senza inventare una classificazione.

## DNSH | decisioni operative e prossima patch

- Documento fonte: **Dichiarazione di applicabilità/non applicabilità del principio DNSH**. Riconoscere il documento e leggere l'esito selezionato sono due operazioni diverse. Non basta la stringa «non applicabile» nel testo o nel modello. Usa affermazioni esplicite o selezioni affidabili; niente default «applicabile».
- Prima patch concordata **M1–M3**: distinguere `APPLICABILE`, `NON_APPLICABILE`, `ASSENTE`, `ILLEGGIBILE`, `AMBIGUO`, `DISCORDANTE`; riportare stato, fonte, incertezza ed eventuale selezione manuale nel riquadro verifiche e nelle note pertinenti, senza cambiare il layout. Un intervento manuale deve restare distinguibile dall'esito documentale e non nascondere una discordanza.
- Riga 10: se la dichiarazione manca, segnalare l'assenza e richiedere integrazione; se presente ma l'esito non è determinabile, non confondere il documento presente con un documento mancante.
- Riga 11: **almeno una checklist è sempre richiesta** nel workflow del team. Se nessuna è rilevata e non ci sono file candidati illeggibili che rendono incerta la presenza, segnala la mancanza anche se la dichiarazione è assente. Se almeno una checklist è rilevata, registra la presenza fisica senza attestare che il set sia completo. Se manca la dichiarazione, annota che completezza e compilazione vanno verificate dopo la sua integrazione. Se l'esito è ambiguo, illeggibile o discordante, sospendi i controlli che dipendono dall'applicabilità e spiega perché.
- **M4–M7 non fanno parte della prima patch.** Non ridefinire ancora la regola preesistente delle quattro checklist nel ramo `NON_APPLICABILE`: distingui nel risultato presenza fisica e completezza. Non assumere che il numero quattro sia un requisito universale. Firma, CUP e CIG restano controlli indipendenti e non si disattivano in base alla sola applicabilità; eventuali variazioni richiedono una decisione dedicata.
- Obiettivo successivo: identificare le schede pertinenti dalla dichiarazione quando esplicitate, distinguere file da schede ed evitare conteggi doppi. Se applicabile, ogni scheda indicata deve contenere almeno una **risposta effettiva** Sì/No. Se non applicabile, ogni riga pertinente deve riportare «Non applicabile» e una motivazione nella cella adiacente. Le intestazioni prestampate non contano come risposte. Per verificare righe e celle, usa struttura, coordinate PDF o campi modulo se affidabili; altrimenti indica verifica manuale. Non approvare una scheda sulla sola ricerca di parole nel testo lineare.

## Test e criterio di chiusura

- Confronta prima/dopo sullo stesso input, con risultato atteso ricavato dal contenuto, non dal nome del file. Includi casi positivi, assenti, ambigui e illeggibili. Per DNSH controlla le righe 10/11, note e riquadro verifiche: esiti espliciti, modello non compilato, checkbox selezionata, dichiarazioni discordanti, dichiarazione assente con e senza checklist.
- Test di non regressione secondo l'area toccata: formati e firme PAdES/CAdES, scansioni, Office, classificazione, identificazione procedura, RUP e titolari effettivi, Excel. Per l'acquisizione distingui test in memoria o headless da prove in Edge con file locali/OneDrive e drag & drop reale. Per l'Excel distingui la lettura automatica dall'apertura in Excel desktop.
- Riporta `PASS`, `FAIL` o `NON TESTATO`, con differenze attese e inattese. Non dare per risolto un caso non riprodotto. Se un test critico fallisce, se la regola non è determinata o se ci sono modifiche fuori perimetro, fermati prima di commit/push e chiedi una decisione.

## Stato corrente del progetto

- Prima di ogni modifica, leggere `docs/PROJECT_STATUS.md` e verificare lo stato effettivo del repository tramite Git.
- `PROJECT_STATUS.md` contiene lo stato operativo delle patch, ma il codice e i commit sono la fonte definitiva per stabilire cosa sia realmente implementato.
- Al termine di ogni patch completata e verificata, aggiornare `PROJECT_STATUS.md` con: funzionalità implementata, commit, test, limiti, prossimi interventi.
- Aggiornare `CLAUDE.md` soltanto quando cambiano regole permanenti o vincoli progettuali. Non duplicare la cronologia delle patch in `CLAUDE.md`.
