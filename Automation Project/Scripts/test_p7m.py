from pathlib import Path
from asn1crypto import cms


# ============================================================
# CONFIGURAZIONE
# ============================================================

# Inserisci qui il percorso della cartella campione
CARTELLA_DOCUMENTI = Path(
    r"C:\Users\gbernabe\OneDrive - KPMG\Desktop\Automation Project\References\Attestazioni di gara"
)


# ============================================================
# ESTRAZIONE P7M
# ============================================================

def estrai_payload_p7m(percorso_p7m):
    """
    Tenta di leggere una busta CMS/CAdES (.p7m)
    ed estrarre il documento originale contenuto.

    NOTA:
    questa funzione NON verifica la validità della firma digitale.
    Estrae solamente il contenuto firmato.
    """

    with open(percorso_p7m, "rb") as file:
        dati_p7m = file.read()

    # Parsing della struttura CMS
    content_info = cms.ContentInfo.load(dati_p7m)

    tipo_contenuto = content_info["content_type"].native

    if tipo_contenuto != "signed_data":
        raise ValueError(
            f"Il P7M non contiene signed_data "
            f"(tipo trovato: {tipo_contenuto})"
        )

    signed_data = content_info["content"]

    encap_content_info = signed_data["encap_content_info"]

    contenuto = encap_content_info["content"]

    if contenuto.native is None:
        raise ValueError(
            "La busta contiene una firma detached: "
            "payload non incorporato nel P7M."
        )

    payload = contenuto.native

    if not isinstance(payload, bytes):
        raise TypeError(
            f"Payload inatteso: {type(payload).__name__}"
        )

    return payload


# ============================================================
# IDENTIFICAZIONE DEL PAYLOAD
# ============================================================

def identifica_payload(payload):
    """
    Identifica alcuni formati comuni tramite la firma iniziale
    (magic bytes), senza fidarsi del nome del file.
    """

    # PDF
    if payload.startswith(b"%PDF"):
        return "PDF", ".pdf"

    # DOCX/XLSX sono ZIP internamente
    if payload.startswith(b"PK\x03\x04"):
        return "ZIP_OFFICE_O_ALTRO", ".zip"

    # Vecchi DOC/XLS
    if payload.startswith(b"\xd0\xcf\x11\xe0"):
        return "OLE_OFFICE_LEGACY", ".bin"

    # XML
    inizio = payload[:500].lstrip()

    if inizio.startswith(b"<?xml") or inizio.startswith(b"<"):
        return "XML", ".xml"

    return "SCONOSCIUTO", ".bin"


# ============================================================
# TEST
# ============================================================

def test_p7m(cartella):

    p7m_trovati = sorted(cartella.rglob("*.p7m"))

    print()
    print("=" * 70)
    print("TEST ESTRAZIONE P7M")
    print("=" * 70)

    if not p7m_trovati:
        print("Nessun file P7M trovato.")
        return

    for percorso in p7m_trovati:

        print()
        print(f"FILE: {percorso.name}")

        try:
            payload = estrai_payload_p7m(percorso)

            formato, estensione = identifica_payload(payload)

            print("    Busta CMS:       OK")
            print("    Payload:         ESTRATTO")
            print(f"    Dimensione:      {len(payload) / 1024:.1f} KB")
            print(f"    Formato interno: {formato}")
            print(f"    Estensione:      {estensione}")
            print("    Firma digitale:  NON VERIFICATA")

        except Exception as errore:

            print("    Payload:         NON ESTRATTO")
            print(
                f"    Errore:          "
                f"{type(errore).__name__}: {errore}"
            )
            print("    Azione:          VERIFICA MANUALE / ARUBASIGN")

    print()
    print("=" * 70)
    print(f"P7M TROVATI: {len(p7m_trovati)}")
    print("=" * 70)

def diagnostica_p7m(percorso_file):
    """
    Analizza i primi byte del file per identificare
    possibili anomalie nella struttura.
    Non modifica il documento.
    """

    dati = percorso_file.read_bytes()

    print("\nDIAGNOSTICA P7M")
    print("-" * 50)

    print(f"File: {percorso_file.name}")
    print(f"Dimensione: {len(dati)} byte")

    print("\nPrimi 32 byte (esadecimale):")
    print(dati[:32].hex(" "))

    print("\nPrimi 32 byte (rappresentazione):")
    print(repr(dati[:32]))

    if dati.startswith(b"\x30"):
        print("\nPossibile struttura ASN.1 SEQUENCE")

    elif dati.startswith(b"%PDF"):
        print("\nATTENZIONE: il contenuto sembra un PDF!")

    elif dati.startswith(b"-----BEGIN"):
        print("\nPossibile contenuto PEM")

    else:
        print("\nFormato iniziale non riconosciuto")


if __name__ == "__main__":

    #test_p7m(CARTELLA_DOCUMENTI)
    percorso = (
        CARTELLA_DOCUMENTI
        / "ALLEGATO 2 Attestazione titolare effettivo_esempio_compilato.p7m"
    )

    diagnostica_p7m(percorso)