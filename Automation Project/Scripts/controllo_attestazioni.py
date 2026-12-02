from pathlib import Path
import hashlib
import mimetypes
import fitz
from docx import Document
from asn1crypto import cms
from classificatore import classifica_documento


# ============================================================
# CONFIGURAZIONE
# ============================================================

# SOSTITUISCI questo percorso con quello della tua cartella
CARTELLA_DOCUMENTI = Path(
    r"C:\Users\gbernabe\OneDrive - KPMG\Desktop\Automation Project\References\Attestazioni di gara"
)


# ============================================================
# FUNZIONI
# ============================================================

def calcola_sha256(percorso_file):
    """
    Calcola l'hash SHA-256 del file.
    Ci servirà più avanti per riconoscere eventuali duplicati
    senza basarci semplicemente sul nome.
    """
    sha256 = hashlib.sha256()

    with open(percorso_file, "rb") as file:
        while True:
            blocco = file.read(1024 * 1024)

            if not blocco:
                break

            sha256.update(blocco)

    return sha256.hexdigest()


def identifica_categoria(percorso_file):
    """
    Prima classificazione basata sull'estensione.

    ATTENZIONE:
    per ora stiamo classificando solo tecnicamente il file.
    In uno step successivo controlleremo il contenuto reale.
    """

    nome_lower = percorso_file.name.lower()

    # Controllare P7M prima di suffix perché potremmo avere:
    # documento.pdf.p7m
    # documento.docx.p7m
    if nome_lower.endswith(".p7m"):
        return "P7M"

    estensione = percorso_file.suffix.lower()

    categorie = {
        ".pdf": "PDF",
        ".docx": "WORD",
        ".doc": "WORD_LEGACY",
        ".xlsx": "EXCEL",
        ".xls": "EXCEL_LEGACY",
    }

    return categorie.get(estensione, "ALTRO")

def estrai_testo_pdf(percorso_file):
    """
    Estrae il testo da un PDF utilizzando PyMuPDF.
    Restituisce anche il numero di pagine.
    """

    documento = fitz.open(percorso_file)

    testi_pagine = []

    try:
        for numero_pagina, pagina in enumerate(documento, start=1):

            testo = pagina.get_text("text")

            testi_pagine.append(
                {
                    "pagina": numero_pagina,
                    "testo": testo
                }
            )

    finally:
        documento.close()

    testo_completo = "\n".join(
        pagina["testo"] for pagina in testi_pagine
    )

    return testo_completo, len(testi_pagine)


def estrai_testo_docx(percorso_file):
    """
    Estrae testo sia dai paragrafi sia dalle tabelle Word.
    Le tabelle sono importanti per i nostri format PNRR.
    """

    documento = Document(percorso_file)

    blocchi_testo = []

    # Paragrafi
    for paragrafo in documento.paragraphs:

        testo = paragrafo.text.strip()

        if testo:
            blocchi_testo.append(testo)

    # Tabelle
    for tabella in documento.tables:

        for riga in tabella.rows:

            valori = []

            for cella in riga.cells:

                testo_cella = cella.text.strip()

                if testo_cella:
                    valori.append(testo_cella)

            if valori:
                blocchi_testo.append(" | ".join(valori))

    return "\n".join(blocchi_testo)

def estrai_payload_p7m(percorso_file):
    """
    Gestisce un file con estensione P7M.

    Se il contenuto è già un PDF, lo restituisce direttamente.

    Se è una busta CMS/CAdES, ne estrae il payload.

    NON verifica la validità della firma digitale.
    """

    dati = percorso_file.read_bytes()

    # Caso 1: file PDF rinominato come P7M
    if dati.startswith(b"%PDF"):
        return dati

    # Caso 2: vera busta CAdES
    content_info = cms.ContentInfo.load(dati)

    if content_info["content_type"].native != "signed_data":
        raise ValueError(
            "Il file non contiene una busta CMS signed_data"
        )

    signed_data = content_info["content"]

    contenuto = signed_data["encap_content_info"]["content"]

    payload = contenuto.native

    if not isinstance(payload, bytes):
        raise ValueError(
            "Payload non disponibile o non valido"
        )

    return payload

def estrai_testo_pdf_bytes(payload):
    """
    Legge un PDF direttamente dai bytes estratti dal P7M,
    senza creare file temporanei.
    """

    documento = fitz.open(
        stream=payload,
        filetype="pdf"
    )

    try:
        testi = []

        for pagina in documento:
            testi.append(pagina.get_text("text"))

        return "\n".join(testi), len(documento)

    finally:
        documento.close()

def estrai_contenuto(percorso_file, categoria):
    """
    Decide quale lettore utilizzare in base
    alla categoria tecnica del documento.
    """

    risultato = {
        "testo_estratto": "",
        "caratteri_estratti": 0,
        "metodo_estrazione": None,
        "pagine": None,
        "stato_lettura": "NON_ANALIZZATO",
        "errore_estrazione": None,
    }

    try:

        if categoria == "PDF":

            testo, pagine = estrai_testo_pdf(percorso_file)

            risultato["testo_estratto"] = testo
            risultato["caratteri_estratti"] = len(testo.strip())
            risultato["metodo_estrazione"] = "PyMuPDF"
            risultato["pagine"] = pagine

        elif categoria == "WORD":

            testo = estrai_testo_docx(percorso_file)

            risultato["testo_estratto"] = testo
            risultato["caratteri_estratti"] = len(testo.strip())
            risultato["metodo_estrazione"] = "python-docx"

        elif categoria == "P7M":

            payload = estrai_payload_p7m(percorso_file)

            # Verifica preliminare del formato interno
            if payload.startswith(b"%PDF"):

                testo, pagine = estrai_testo_pdf_bytes(payload)

                risultato["testo_estratto"] = testo
                risultato["caratteri_estratti"] = len(testo.strip())
                risultato["metodo_estrazione"] = "asn1crypto + PyMuPDF"
                risultato["pagine"] = pagine

            else:

                risultato["stato_lettura"] = "P7M_FORMATO_INTERNO_NON_SUPPORTATO"
                risultato["metodo_estrazione"] = "asn1crypto"

                return risultato
            
        else:

            risultato["stato_lettura"] = "FORMATO_NON_GESTITO"

            return risultato


        # --------------------------------------------
        # VALUTAZIONE PRELIMINARE DEL TESTO
        # --------------------------------------------

        n_caratteri = risultato["caratteri_estratti"]

        if n_caratteri == 0:

            risultato["stato_lettura"] = "NESSUN_TESTO"

        elif n_caratteri < 100:

            risultato["stato_lettura"] = "TESTO_INSUFFICIENTE"

        else:

            risultato["stato_lettura"] = "TESTO_ESTRATTO"


    except Exception as errore:

        risultato["stato_lettura"] = "ERRORE_ESTRAZIONE"
        risultato["errore_estrazione"] = str(errore)


    return risultato

def analizza_file(percorso_file):
    """
    Raccoglie le prime informazioni tecniche relative al file.
    """

    stat = percorso_file.stat()

    categoria = identifica_categoria(percorso_file)

    tipo_mime, _ = mimetypes.guess_type(percorso_file.name)

    hash_file = calcola_sha256(percorso_file)
    estrazione = estrai_contenuto(
    percorso_file,
    categoria
    )
    classificazione = classifica_documento(
    estrazione["testo_estratto"]
    )

    return {
    "nome": percorso_file.name,
    "percorso": str(percorso_file),
    "categoria": categoria,
    "estensione": percorso_file.suffix.lower(),
    "mime_stimato": tipo_mime or "non determinato",
    "dimensione_byte": stat.st_size,
    "sha256": hash_file,

    # Informazioni sull'estrazione
    "stato_lettura": estrazione["stato_lettura"],
    "metodo_estrazione": estrazione["metodo_estrazione"],
    "caratteri_estratti": estrazione["caratteri_estratti"],
    "pagine": estrazione["pagine"],
    "errore_estrazione": estrazione["errore_estrazione"],

    # Per ora conserviamo il testo in memoria.
    # NON lo stampiamo integralmente nel terminale.
    "testo_estratto": estrazione["testo_estratto"],

    # Informazioni sulla classificazione
    "tipologia": classificazione["tipologia"],
    "stato_classificazione": classificazione["stato"],
    "confidenza": classificazione["confidenza"],
    "elementi_trovati": classificazione["elementi_trovati"],
    }


def analizza_cartella(cartella):
    """
    Analizza ricorsivamente tutti i file presenti nella cartella
    e nelle eventuali sottocartelle.
    """

    if not cartella.exists():
        raise FileNotFoundError(
            f"La cartella non esiste:\n{cartella}"
        )

    if not cartella.is_dir():
        raise NotADirectoryError(
            f"Il percorso indicato non è una cartella:\n{cartella}"
        )

    risultati = []

    for percorso in sorted(cartella.rglob("*")):

        if not percorso.is_file():
            continue

        try:
            risultato = analizza_file(percorso)
            risultati.append(risultato)

        except Exception as errore:
            risultati.append(
                {
                    "nome": percorso.name,
                    "percorso": str(percorso),
                    "errore": str(errore),
                }
            )

    return risultati


def stampa_risultati(risultati):

    print()
    print("=" * 70)
    print("INVENTARIO TECNICO DOCUMENTI")
    print("=" * 70)

    for numero, risultato in enumerate(risultati, start=1):

        print()
        print(f"[{numero}] {risultato['nome']}")

        if "errore" in risultato:
            print(f"    ERRORE: {risultato['errore']}")
            continue

        print(f"    Categoria:  {risultato['categoria']}")
        print(f"    Estensione: {risultato['estensione']}")
        print(f"    MIME:       {risultato['mime_stimato']}")
        print(
            f"    Dimensione: "
            f"{risultato['dimensione_byte'] / 1024:.1f} KB"
        )

        # Stampiamo solo i primi 16 caratteri,
        # l'hash completo rimane comunque disponibile nei dati.
        print(
            f"    SHA-256:    "
            f"{risultato['sha256'][:16]}..."
        )

        print(
        f"    Lettura:    "
        f"{risultato['stato_lettura']}"
        )

        print(
            f"    Metodo:     "
            f"{risultato['metodo_estrazione'] or '-'}"
        )

        print(
            f"    Caratteri:  "
            f"{risultato['caratteri_estratti']}"
        )

        if risultato["pagine"] is not None:
            print(
                f"    Pagine:     "
                f"{risultato['pagine']}"
            )

        if risultato["errore_estrazione"]:
            print(
                f"    Errore:     "
                f"{risultato['errore_estrazione']}"
            )

        print(
            f"    Tipologia:  "
            f"{risultato['tipologia']}"
        )

        print(
            f"    Classific.: "
            f"{risultato['stato_classificazione']}"
        )

        print(
            f"    Confidenza: "
            f"{risultato['confidenza']:.0%}"
        )

        print(
            f"    Indizi:     "
            f"{', '.join(risultato['elementi_trovati']) or '-'}"
        )

    print()
    print("=" * 70)
    print(f"TOTALE FILE: {len(risultati)}")
    print("=" * 70)

def salva_anteprime_testo(risultati, cartella_output, caratteri=1500):
    """
    Salva le anteprime del testo estratto in un unico file TXT.
    """

    percorso_output = cartella_output / "anteprime_documenti.txt"

    with open(percorso_output, "w", encoding="utf-8") as file:

        file.write("ANTEPRIMA CONTENUTO DOCUMENTI\n")
        file.write("=" * 70 + "\n\n")

        for risultato in risultati:

            if "errore" in risultato:
                continue

            testo = risultato.get("testo_estratto", "")

            file.write("-" * 70 + "\n")
            file.write(f"FILE: {risultato['nome']}\n")
            file.write("-" * 70 + "\n")

            if not testo.strip():
                file.write("Nessun testo disponibile.\n\n")
                continue

            file.write(testo[:caratteri])

            if len(testo) > caratteri:
                file.write("\n\n[... TESTO TRONCATO ...]")

            file.write("\n\n")

    print(f"\nAnteprime salvate in: {percorso_output}")


# ============================================================
# AVVIO
# ============================================================

if __name__ == "__main__":

    try:
        risultati = analizza_cartella(CARTELLA_DOCUMENTI)

        stampa_risultati(risultati)
        salva_anteprime_testo(risultati, CARTELLA_DOCUMENTI, caratteri=2500)

    except Exception as errore:

        print()
        print("ERRORE DURANTE L'ANALISI")
        print(errore)