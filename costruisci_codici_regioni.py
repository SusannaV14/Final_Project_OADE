"""Costruisce dati/codici_regioni.csv: la tabella che porta il codice della regione di ogni fonte
al codice ISTAT della regione (codice_istat, da 1 a 20).

La tabella non è scritta a mano: è ricavata da due elenchi ufficiali ISTAT (CC BY 4.0)
che stanno in dati/originali/istat:
  - Elenco-comuni-italiani.csv: per ogni comune il codice della regione (01-20), il nome
    ufficiale della regione, la provincia autonoma (Bolzano, Trento) e il codice NUTS 2021;
  - CL_ITTER107_codici_territoriali.xml: l'elenco dei codici territoriali usati dall'API
    ISTAT nei dati D1-D6 (per esempio ITD3 = Veneto, ITDA = Trentino Alto Adige).

Per le fonti che scrivono le regioni per nome (USTAT, MEF) il nome viene confrontato con
quello ufficiale dopo una normalizzazione (funzione norma, qui sotto).

Uso, dalla cartella FinalProjectOADE:
    python script/costruisci_codici_regioni.py [tabella_da_confrontare.csv]
Il file facoltativo è una tabella costruita a mano (colonne chiave, codice_istat): lo script
controlla che, per le chiavi comuni, il codice coincida.
Serve solo la libreria standard di Python.
"""
import csv
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
ISTAT = RADICE / "dati" / "originali" / "istat"
ELENCO = ISTAT / "Elenco-comuni-italiani.csv"
CODICI_API = ISTAT / "CL_ITTER107_codici_territoriali.xml"
DATI_API = [ISTAT / "D1_ISTAT_emigrati.csv", ISTAT / "D2_ISTAT_immigrati.csv"]
D7 = RADICE / "dati" / "originali" / "ustat" / "D7_USTAT_14b_iscritti_residenza_sede_classe.csv"
# D10 (MEF): quando il file sarà scaricato, indicare qui il percorso e la colonna con i nomi delle regioni.
D10, D10_COLONNA = None, None
USCITA = RADICE / "dati" / "codici_regioni.csv"
NON_REGIONI = {"REGIONE ESTERA", "REGIONE NON FORNITA"}  # valori di USTAT che non sono regioni


def norma(nome):
    """Riduce un nome di regione a sole lettere maiuscole, per confrontare fonti diverse.
    Esempi: "Emilia-Romagna" e "EMILIA ROMAGNA" -> EMILIAROMAGNA;
    "Valle d'Aosta/Vallée d'Aoste" -> VALLEDAOSTA; "Provincia autonoma di BOLZANO" -> BOLZANO;
    "Trentino Alto Adige(P.A.Bolzano)" (MEF) -> BOLZANO."""
    s = nome.upper()
    m = re.search(r"\(P\.\s*A\.\s*([^)]*)\)", s)       # MEF: provincia autonoma tra parentesi
    if m:
        s = m.group(1)
    s = re.sub(r"PROVINCIA AUTONOMA( DI)?", "", s)      # USTAT e codici ISTAT delle province autonome
    s = s.split("/")[0]                                  # nomi bilingui: si tiene la parte italiana
    s = "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))
    return re.sub(r"[^A-Z]", "", s)


def colonna(intestazione, inizio):
    trovate = [i for i, h in enumerate(intestazione) if " ".join(h.split()).startswith(inizio)]
    if len(trovate) != 1:
        sys.exit(f"Nell'elenco dei comuni non trovo una sola colonna che inizia con: {inizio}")
    return trovate[0]


# ---------------------------------------------------------------- 1. elenco ufficiale dei comuni
with open(ELENCO, encoding="cp1252", newline="") as f:
    righe = list(csv.reader(f, delimiter=";"))
h = righe[0]
I_REG, I_NOME = colonna(h, "Codice Regione"), colonna(h, "Denominazione Regione")
I_UTS, I_NUTS = colonna(h, "Denominazione dell'Unità territoriale sovracomunale"), colonna(h, "Codice NUTS2 2021")

regioni = {}        # codice_istat -> nome ufficiale
riferimento = {}    # nome normalizzato -> (codice_istat, livello)
nuts = {}           # (codice_istat, provincia autonoma o "") -> Counter dei codici NUTS2 2021
for r in righe[1:]:
    if len(r) <= max(I_REG, I_NOME, I_UTS, I_NUTS) or not r[I_REG].strip():
        continue
    cod = int(r[I_REG])
    regioni[cod] = r[I_NOME]
    riferimento[norma(r[I_NOME])] = (cod, "regione")
    provincia = ""
    if cod == 4:  # il Trentino-Alto Adige è formato da due province autonome, che alcune fonti tengono separate
        provincia = r[I_UTS]
        riferimento[norma(provincia)] = (cod, "provincia autonoma")
    nuts.setdefault((cod, provincia), Counter())[r[I_NUTS]] += 1
if sorted(regioni) != list(range(1, 21)):
    sys.exit("L'elenco dei comuni non contiene le 20 regioni")
if len({v for v in riferimento if riferimento[v][1] == "regione"}) != 20:
    sys.exit("Due regioni hanno lo stesso nome normalizzato")

righe_uscita = []


def aggiungi(fonte, chiave, nome_nella_fonte):
    trovato = riferimento.get(norma(nome_nella_fonte))
    if trovato is None:
        sys.exit(f"{fonte}: '{nome_nella_fonte}' non corrisponde a nessuna regione dell'elenco ISTAT")
    righe_uscita.append({"chiave": chiave, "fonte": fonte, "codice_istat": trovato[0],
                         "regione": regioni[trovato[0]], "nome_nella_fonte": nome_nella_fonte})


# ---------------------------------------------------------------- 2. D1-D6: codici territoriali dell'API ISTAT
usati = set()
for p in DATI_API:  # i codici che compaiono davvero nei dati (D1: zona di partenza, D2: zona di arrivo)
    with open(p, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            usati.add(r["REF_AREA"]); usati.add(r["TERRITORY_NEXT_RESID"])
NS = {"s": "http://www.sdmx.org/resources/sdmxml/schemas/v2_1/structure",
      "c": "http://www.sdmx.org/resources/sdmxml/schemas/v2_1/common"}
for codice in ET.parse(CODICI_API).getroot().iter("{%s}Code" % NS["s"]):
    cid = codice.get("id")
    nome = codice.find("c:Name[@{http://www.w3.org/XML/1998/namespace}lang='it']", NS)
    # solo i codici regionali, di 4 caratteri: ITC20 (provincia di Aosta) ha lo stesso nome della regione,
    # e ITD1 e ITD2 (province autonome) farebbero contare il Trentino-Alto Adige due volte
    if cid in usati and len(cid) == 4 and nome is not None:
        trovato = riferimento.get(norma(nome.text))
        if trovato and trovato[1] == "regione":
            aggiungi("D1-D6", cid, nome.text)

# ---------------------------------------------------------------- 3. D7: nomi delle regioni scritti da USTAT
with open(D7, encoding="latin-1", newline="") as f:
    nomi_ustat = set()
    for r in csv.DictReader(f, delimiter=";"):
        nomi_ustat.update([r["SedeR"], r["ResidenzaR"]])
for nome in sorted(nomi_ustat - NON_REGIONI):
    aggiungi("D7", nome, nome)

# ---------------------------------------------------------------- 4. D8-D9: codici NUTS 2021 usati da Eurostat
for (cod, provincia), conteggio in sorted(nuts.items()):
    codice, _ = conteggio.most_common(1)[0]  # il codice della quasi totalità dei comuni (scarta valori anomali)
    righe_uscita.append({"chiave": codice, "fonte": "D8-D9", "codice_istat": cod, "regione": regioni[cod],
                         "nome_nella_fonte": f"NUTS2 2021 dell'elenco dei comuni ({provincia or regioni[cod]})"})

# ---------------------------------------------------------------- 5. D10: nomi delle regioni scritti dal MEF
if D10:
    with open(D10, encoding="utf-8", newline="") as f:
        for nome in sorted({r[D10_COLONNA] for r in csv.DictReader(f, delimiter=";")}):
            aggiungi("D10", nome, nome)

# ---------------------------------------------------------------- 6. controlli e scrittura
for fonte in sorted({r["fonte"] for r in righe_uscita}):
    chiavi = [r["chiave"] for r in righe_uscita if r["fonte"] == fonte]
    per_regione = Counter(r["codice_istat"] for r in righe_uscita if r["fonte"] == fonte)
    # ogni regione una sola volta; solo il Trentino-Alto Adige (4) può avere due chiavi, le province
    # autonome, nelle fonti che lo dividono (D7, D8-D9, D10)
    attese = {c: 1 for c in range(1, 21)}
    if fonte != "D1-D6" and per_regione[4] == 2:
        attese[4] = 2
    if dict(per_regione) != attese or len(chiavi) != len(set(chiavi)):
        sys.exit(f"{fonte}: le chiavi non coprono le 20 regioni una volta ciascuna: {dict(per_regione)}")
    print(f"{fonte}: {len(chiavi)} chiavi, tutte le 20 regioni")
righe_uscita.sort(key=lambda r: (r["fonte"], r["codice_istat"], r["chiave"]))
with open(USCITA, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["chiave", "fonte", "codice_istat", "regione", "nome_nella_fonte"])
    w.writeheader(); w.writerows(righe_uscita)
print("scritto", USCITA.relative_to(RADICE), "con", len(righe_uscita), "righe")

if len(sys.argv) > 1:  # confronto con una tabella costruita a mano
    with open(sys.argv[1], encoding="utf-8", newline="") as f:
        a_mano = {r["chiave"]: int(r["codice_istat"]) for r in csv.DictReader(f)}
    nostre = {r["chiave"]: r["codice_istat"] for r in righe_uscita}
    comuni = sorted(set(a_mano) & set(nostre))
    diversi = [k for k in comuni if a_mano[k] != nostre[k]]
    print(f"confronto: {len(comuni)} chiavi in comune, {len(diversi)} con codice diverso {diversi}")
    print("  solo nella tabella a mano:", sorted(set(a_mano) - set(nostre)))
