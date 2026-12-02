import re
import unicodedata


# ============================================================
# NORMALIZZAZIONE
# ============================================================

def normalizza_testo(testo):
    """
    Normalizza il testo per rendere più robusto il confronto.

    - converte in minuscolo
    - elimina gli accenti
    - uniforma gli spazi
    - conserva lettere e numeri
    """

    testo = unicodedata.normalize("NFKD", testo.lower())

    testo = "".join(
        carattere
        for carattere in testo
        if not unicodedata.combining(carattere)
    )

    testo = re.sub(r"[^a-z0-9]+", " ", testo)

    return re.sub(r"\s+", " ", testo).strip()


# ============================================================
# REGOLE DI CLASSIFICAZIONE
# ============================================================

REGOLE = {

    "ALLEGATO_2": [
        ("comunicazione del dato sulla titolarita effettiva", 5),
        ("allegato 2", 3),
        ("titolarita effettiva", 1),
    ],

    "ALLEGATO_5_1": [
        ("check list di verifica degli affidamenti", 5),
        ("ricorso a procedura di gara", 4),
        ("check list procedura di gara", 3),
    ],

    "CONFLITTO_PERSONALE": [
        ("assenza di conflitti di interessi del personale", 5),
        ("assenza di conflitto di interessi", 3),
        ("personale impegnato", 2),
    ],

    "CONFLITTO_TITOLARE": [
        ("assenza di conflitti di interessi del titolare effettivo", 5),
        ("assenza di conflitti di interessi del rappresentante legale", 5),
        ("titolare effettivo", 1),
    ],

    "TITOLARE_EFFETTIVO": [
        ("dichiarazione titolare effettivo", 5),
        ("dichiarazione del titolare effettivo", 5),
        ("titolare effettivo", 2),
    ],

    "CONDIZIONALITA_PNRR": [
        ("attestazione del rispetto delle condizionalita pnrr", 6),
        ("rispetto delle condizionalita pnrr", 4),
    ],

    "PRINCIPI_TRASVERSALI": [
        ("attestazione del rispetto dei principi trasversali", 6),
        ("rispetto dei principi trasversali", 4),
    ],

    "ULTERIORI_REQUISITI": [
        ("attestazione del rispetto degli ulteriori requisiti", 6),
        ("rispetto degli ulteriori requisiti", 4),
    ],

    "DICHIARAZIONE_DNSH": [
        ("dichiarazione di non applicabilita", 5),
        ("applicabilita del principio dnsh", 5),
        ("principio dnsh", 2),
    ],

    "CHECKLIST_DNSH": [
        ("check list dnsh", 5),
        ("checklist dnsh", 5),
        ("scheda", 2),
        ("verifica ex ante", 2),
    ],

    "NON_PERTINENTE": [
        ("verbale di riunione", 6),
        ("verbale riunione", 5),
    ],
}


# ============================================================
# CALCOLO PUNTEGGI
# ============================================================

def calcola_punteggi(testo_normalizzato):
    """
    Calcola un punteggio per ogni categoria.
    """

    risultati = {}

    for categoria, regole in REGOLE.items():

        punteggio = 0
        elementi_trovati = []

        for espressione, peso in regole:

            espressione_norm = normalizza_testo(espressione)

            if espressione_norm in testo_normalizzato:

                punteggio += peso
                elementi_trovati.append(espressione)

        risultati[categoria] = {
            "punteggio": punteggio,
            "elementi_trovati": elementi_trovati,
        }

    return risultati


# ============================================================
# RICONOSCIMENTO RUP / DEC
# ============================================================

def identifica_ruolo(testo_normalizzato):
    """
    Cerca il ruolo dichiarato nel documento.
    """

    pattern_rup = [
        r"\bruolo di rup\b",
        r"\bin qualita di rup\b",
        r"\bresponsabile unico del procedimento\b",
        r"\bresponsabile unico del progetto\b",
    ]

    pattern_dec = [
        r"\bruolo di dec\b",
        r"\bin qualita di dec\b",
        r"\bdirettore dell esecuzione\b",
    ]

    rup = any(
        re.search(pattern, testo_normalizzato)
        for pattern in pattern_rup
    )

    dec = any(
        re.search(pattern, testo_normalizzato)
        for pattern in pattern_dec
    )

    if rup and not dec:
        return "RUP"

    if dec and not rup:
        return "DEC"

    if rup and dec:
        return "RUOLO_AMBIGUO"

    return "RUOLO_NON_DETERMINATO"


# ============================================================
# RICONOSCIMENTO CHECKLIST DNSH
# ============================================================

def identifica_checklist_dnsh(testo_normalizzato):
    """
    Riconosce una checklist DNSH attraverso
    intestazioni e caratteristiche strutturali.

    Non verifica ancora la compilazione delle celle.
    """

    indicatori_forti = [
        "elemento di controllo",
        "tempo di svolgimento delle verifiche",
        "esito si no non applicabile",
    ]

    indicatori_secondari = [
        "ex ante",
        "ex post",
        "verifiche e controlli da condurre",
        "principio dnsh",
    ]

    forti_trovati = [
        elemento
        for elemento in indicatori_forti
        if elemento in testo_normalizzato
    ]

    secondari_trovati = [
        elemento
        for elemento in indicatori_secondari
        if elemento in testo_normalizzato
    ]

    # Richiediamo almeno due elementi strutturali forti
    # e un indicatore secondario.

    riconosciuta = (
        len(forti_trovati) >= 2
        and len(secondari_trovati) >= 1
    )

    return {
        "riconosciuta": riconosciuta,
        "indicatori": forti_trovati + secondari_trovati,
    }


# ============================================================
# NUOVO: RICONOSCIMENTO PRIORITARIO DEI FORMAT
# ============================================================

def riconosci_format_prioritario(testo_normalizzato):
    """
    Riconosce alcuni format attraverso intestazioni
    particolarmente caratteristiche.

    Restituisce None se non trova una corrispondenza
    sufficientemente specifica.

    I punteggi sono euristici, non probabilità statistiche.
    """

    # Analizziamo prioritariamente l'inizio del documento.
    intestazione = testo_normalizzato[:1200]

    # --------------------------------------------------------
    # ALLEGATO 2
    # --------------------------------------------------------

    indicatori_allegato_2 = [
        "comunicazione del dato sulla titolarita effettiva",
        "criterio dell assetto proprietario",
        "criterio del controllo",
        "criterio residuale",
    ]

    trovati = [
        indicatore
        for indicatore in indicatori_allegato_2
        if indicatore in testo_normalizzato
    ]

    if (
        "comunicazione del dato sulla titolarita effettiva"
        in intestazione
        and len(trovati) >= 2
    ):
        return {
            "tipologia": "ALLEGATO_2",
            "stato": "RICONOSCIUTO",
            "confidenza": 0.95,
            "elementi_trovati": trovati,
        }

    # --------------------------------------------------------
    # CONFLITTO DEL TITOLARE EFFETTIVO
    # --------------------------------------------------------

    if (
        "dichiarazione di assenza di conflitti di interessi"
        in intestazione
        and (
            "del titolare effettivo" in intestazione
            or "del rappresentante legale" in intestazione
            or "effettivo rappresentante legale" in intestazione
        )
    ):
        return {
            "tipologia": "CONFLITTO_TITOLARE",
            "stato": "RICONOSCIUTO",
            "confidenza": 0.95,
            "elementi_trovati": [
                "intestazione assenza conflitti",
                "riferimento titolare effettivo/rappresentante legale",
            ],
        }

    # --------------------------------------------------------
    # CONFLITTO DEL PERSONALE RUP / DEC
    # --------------------------------------------------------

    if (
        "dichiarazione di assenza di conflitti di interessi"
        in intestazione
        and "del personale impegnato" in intestazione
    ):

        ruolo = identifica_ruolo(intestazione)

        if ruolo in ("RUP", "DEC"):

            return {
                "tipologia": f"CONFLITTO_{ruolo}",
                "stato": "RICONOSCIUTO",
                "confidenza": 0.95,
                "elementi_trovati": [
                    "intestazione conflitto personale",
                    f"ruolo dichiarato: {ruolo}",
                ],
            }

        return {
            "tipologia": "CONFLITTO_PERSONALE_RUOLO_NON_DETERMINATO",
            "stato": "DA_VERIFICARE",
            "confidenza": 0.60,
            "elementi_trovati": [
                "intestazione conflitto personale",
                "ruolo non determinato",
            ],
        }

    return None


# ============================================================
# CLASSIFICATORE PRINCIPALE
# ============================================================

def classifica_documento(testo):
    """
    Classifica un documento sulla base del testo estratto.

    Restituisce:
    - tipologia
    - stato
    - confidenza euristica
    - elementi identificativi
    """

    testo_norm = normalizza_testo(testo)

    if not testo_norm:
        return {
            "tipologia": "NON_RICONOSCIUTO",
            "stato": "TESTO_ASSENTE",
            "confidenza": 0,
            "elementi_trovati": [],
        }

    # ========================================================
    # RICONOSCIMENTO PRIORITARIO CHECKLIST DNSH
    # ========================================================

    checklist_dnsh = identifica_checklist_dnsh(testo_norm)

    if checklist_dnsh["riconosciuta"]:

        return {
            "tipologia": "CHECKLIST_DNSH",
            "stato": "RICONOSCIUTO",
            "confidenza": 0.90,
            "elementi_trovati": checklist_dnsh["indicatori"],
        }

    # ========================================================
    # NUOVO: RICONOSCIMENTO PRIORITARIO DEI FORMAT
    # ========================================================

    riconoscimento = riconosci_format_prioritario(testo_norm)

    if riconoscimento is not None:
        return riconoscimento

    # ========================================================
    # CLASSIFICAZIONE GENERALE A PUNTEGGI
    # ========================================================

    punteggi = calcola_punteggi(testo_norm)

    categoria_migliore = max(
        punteggi,
        key=lambda categoria: punteggi[categoria]["punteggio"]
    )

    punteggio = punteggi[categoria_migliore]["punteggio"]

    elementi = punteggi[categoria_migliore]["elementi_trovati"]

    if punteggio == 0:
        return {
            "tipologia": "NON_RICONOSCIUTO",
            "stato": "NESSUN_MATCH",
            "confidenza": 0,
            "elementi_trovati": [],
        }

    # Confidenza euristica, non probabilità statistica
    confidenza = min(punteggio / 10, 1.0)

    if confidenza >= 0.85:
        stato = "RICONOSCIUTO"

    elif confidenza >= 0.65:
        stato = "DA_VERIFICARE"

    else:
        stato = "MATCH_DEBOLE"

    tipologia = categoria_migliore

    # Classificazione specifica RUP/DEC
    if categoria_migliore == "CONFLITTO_PERSONALE":

        ruolo = identifica_ruolo(testo_norm)

        if ruolo == "RUP":
            tipologia = "CONFLITTO_RUP"

        elif ruolo == "DEC":
            tipologia = "CONFLITTO_DEC"

        else:
            tipologia = "CONFLITTO_PERSONALE_RUOLO_NON_DETERMINATO"

            stato = "DA_VERIFICARE"

    return {
        "tipologia": tipologia,
        "stato": stato,
        "confidenza": round(confidenza, 2),
        "elementi_trovati": elementi,
    }