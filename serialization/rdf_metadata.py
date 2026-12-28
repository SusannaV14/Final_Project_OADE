from datetime import date
from pathlib import Path

from rdflib import BNode, Graph, Literal, Namespace, URIRef
from rdflib.namespace import DCAT, DCTERMS, FOAF, PROV, RDF, RDFS, XSD

# Namespace e indirizzi
REPO = "https://github.com/SusannaV14/Final_Project_OADE"
RAW = "https://raw.githubusercontent.com/SusannaV14/Final_Project_OADE/main"

OADE = Namespace(REPO + "#")                                   
DCATAPIT = Namespace("http://dati.gov.it/onto/dcatapit#")     
CC = Namespace("http://creativecommons.org/ns#")               
EU = "http://publications.europa.eu/resource/authority/"       
WD = "http://www.wikidata.org/entity/"

CATALOG_ISSUED = "2026-12-28"                 
CATALOG_MODIFIED = date.today().isoformat()  

# Enti e autrici
agents = {
    "ISTAT": (WD + "Q214195", "Istituto nazionale di statistica (ISTAT)"),
    "MUR": (WD + "Q3858483", "Ministero dell'Università e della Ricerca - Ufficio statistica (USTAT)"),
    "MEF": (WD + "Q1116000", "Ministero dell'Economia e delle Finanze - Dipartimento delle Finanze"),
    "EUROSTAT": (EU + "corporate-body/ESTAT", "Eurostat"),
    "EC": (EU + "corporate-body/COMM", "European Commission"),
    "WIKIMEDIA": (WD + "Q180", "Wikimedia Foundation"),
    "SUSANNA": ("https://github.com/SusannaV14", "SusannaV14"),
    "ADRIANA": ("https://github.com/AdrianaMonte", "AdrianaMonte"),
    "ALICE": ("https://github.com/alicesgarlata", "Alice Sgarlata"),
    "TEAM": (str(OADE["team"]), "Youth mobility in Italy - OADE project group"),
}
TEAM_MEMBERS = ["SUSANNA", "ADRIANA", "ALICE"]

# Licenze: indirizzo, nome, che cosa permettono, che cosa chiedono
PERMITS = [CC.Reproduction, CC.Distribution, CC.DerivativeWorks]
licenses = {
    "CC BY 4.0": {
        "uri": "https://creativecommons.org/licenses/by/4.0/",
        "label": "Creative Commons Attribution 4.0 International (CC BY 4.0)",
        "legalcode": "https://creativecommons.org/licenses/by/4.0/legalcode",
        "requires": [CC.Attribution, CC.Notice],
    },
    "CC BY 3.0 IT": {
        "uri": "https://creativecommons.org/licenses/by/3.0/it/",
        "label": "Creative Commons Attribution 3.0 Italy (CC BY 3.0 IT)",
        "legalcode": "https://creativecommons.org/licenses/by/3.0/it/legalcode",
        "requires": [CC.Attribution, CC.Notice],
    },
    "IODL 2.0": {
        "uri": "https://www.dati.gov.it/iodl/2.0/",
        "label": "Italian Open Data License 2.0 (IODL 2.0)",
        "legalcode": "https://www.dati.gov.it/content/italian-open-data-license-v20",
        "requires": [CC.Attribution],
    },
    "CC0 1.0": {
        "uri": "https://creativecommons.org/publicdomain/zero/1.0/",
        "label": "Creative Commons Zero 1.0 Universal (CC0 1.0)",
        "legalcode": "https://creativecommons.org/publicdomain/zero/1.0/legalcode",
        "requires": [],
    },
}

# Lista dei dataset
ISTAT_API = "https://esploradati.istat.it/SDMXWS/rest/data/IT1,"
ISTAT_PAGE = "https://esploradati.istat.it/databrowser/"

datasets = [
    # dataset di partenza
    {
        "id": "D1_EMIGRANTS",
        "title": "Emigrants by province of origin",
        "title_it": "Emigrati - province di origine",
        "description": "Transfers of residence of Italian citizens out of each region and province, "
                       "to other regions and abroad, by age class. Values for 2025 are included in the "
                       "file but not used in the project.",
        "publisher": "ISTAT", "license": "CC BY 4.0", "theme": ["SOCI"], "language": ["ENG"],
        "keywords": ["internal migration", "emigration", "transfer of residence", "young people"],
        "start": "2015", "end": "2025", "frequency": "ANNUAL",
        "issued": "2026-12-09", "modified": "2026-12-09",
        "files": [("dataset/D1_ISTAT_emigrati.csv", None)],
        "page": ISTAT_PAGE,
        "source": [ISTAT_API + "28_185_DF_DCIS_MIGRAZIONI_7,1.0/A...DRS+FREIGN.IT.9...../ALL/"
                               "?startPeriod=2015&endPeriod=2024&format=csv"],
        "provenance": "Downloaded from the ISTAT SDMX API on 2026-12-09; values not modified.",
    },
    {
        "id": "D2_IMMIGRANTS",
        "title": "Immigrants by province of destination",
        "title_it": "Immigrati - province di destinazione",
        "description": "Transfers of residence of Italian citizens into each region and province, from "
                       "other regions and from abroad, by age class. Values for 2025 are included in "
                       "the file but not used in the project.",
        "publisher": "ISTAT", "license": "CC BY 4.0", "theme": ["SOCI"], "language": ["ENG"],
        "keywords": ["internal migration", "return migration", "transfer of residence", "young people"],
        "start": "2015", "end": "2025", "frequency": "ANNUAL",
        "issued": "2026-12-09", "modified": "2026-12-09",
        "files": [("dataset/D2_ISTAT_immigrati.csv", None)],
        "page": ISTAT_PAGE,
        "source": [ISTAT_API + "28_185_DF_DCIS_MIGRAZIONI_4,1.0/A...DRS+FREIGN.IT.9...../ALL/"
                               "?startPeriod=2015&endPeriod=2024&format=csv"],
        "provenance": "Downloaded from the ISTAT SDMX API on 2026-12-09; values not modified.",
    },
    {
        "id": "D3_EMIGRANTS_BY_COUNTRY",
        "title": "Emigrants aged 18-39 by country of destination",
        "title_it": "Emigrati - paesi di destinazione (18-39 anni)",
        "description": "Transfers of residence abroad of Italian citizens aged 18-39, by country of "
                       "destination, for Italy as a whole. Values for 2025 are included in the file but "
                       "not used in the project.",
        "publisher": "ISTAT", "license": "CC BY 4.0", "theme": ["SOCI"], "language": ["ENG"],
        "keywords": ["emigration", "country of destination", "young people"],
        "start": "2015", "end": "2025", "frequency": "ANNUAL",
        "issued": "2026-12-01", "modified": "2026-12-01",
        "files": [("dataset/D3_ISTAT_emigrati_paesi_destinazione_18-39.csv", None)],
        "page": ISTAT_PAGE,
        "source": [ISTAT_API + "28_185_DF_DCIS_MIGRAZIONI_6,1.0/A.IT...IT.9.Y18-39..../ALL/"
                               "?startPeriod=2015&endPeriod=2024&format=csv"],
        "provenance": "Downloaded from the ISTAT SDMX API on 2026-11-26; values not modified.",
    },
    {
        "id": "D4_RECONSTRUCTED_POPULATION",
        "title": "Reconstructed resident population on 1 January, 2015-2019",
        "title_it": "Popolazione residente ricostruita al 1° gennaio, 2015-2019",
        "description": "Residents on 1 January by territory and single year of age, for Italian citizens "
                       "and for the total population, reconstructed by ISTAT after the census.",
        "publisher": "ISTAT", "license": "CC BY 4.0", "theme": ["SOCI"], "language": ["ENG"],
        "keywords": ["resident population", "citizenship", "age"],
        "start": "2015", "end": "2019", "frequency": "ANNUAL",
        "issued": "2026-12-09", "modified": "2026-12-09",
        "files": [("dataset/D4_ISTAT_popolazione_ricostruita.csv", None)],
        "page": ISTAT_PAGE,
        "source": [ISTAT_API + "164_164_DF_DCIS_RICPOPRES2011_1,1.0/A..JAN..9.ITL+TOTAL/ALL/"
                               "?startPeriod=2015&endPeriod=2019&format=csv"],
        "provenance": "Downloaded from the ISTAT SDMX API on 2026-12-09; values not modified.",
    },
    {
        "id": "D5_RESIDENT_POPULATION",
        "title": "Resident population on 1 January",
        "title_it": "Popolazione residente al 1° gennaio",
        "description": "Residents on 1 January by territory and single year of age, from 2019. The "
                       "project uses the years up to 2024.",
        "publisher": "ISTAT", "license": "CC BY 4.0", "theme": ["SOCI"], "language": ["ENG"],
        "keywords": ["resident population", "age"],
        "start": "2019", "end": "2026", "frequency": "ANNUAL",
        "issued": "2026-12-09", "modified": "2026-12-09",
        "files": [("dataset/D5_ISTAT_popolazione_residente.csv", None)],
        "page": ISTAT_PAGE,
        "source": [ISTAT_API + "22_289_DF_DCIS_POPRES1_1,1.0/A..JAN.9..99/ALL/"
                               "?startPeriod=2019&format=csv"],
        "provenance": "Downloaded from the ISTAT SDMX API on 2026-12-09; values not modified.",
    },
    {
        "id": "D6_FOREIGN_RESIDENTS",
        "title": "Foreign residents on 1 January",
        "title_it": "Stranieri residenti al 1° gennaio",
        "description": "Foreign residents on 1 January by territory and single year of age, from 2019. "
                       "Subtracted from D5, they give the number of Italian residents. The project uses "
                       "the years up to 2024.",
        "publisher": "ISTAT", "license": "CC BY 4.0", "theme": ["SOCI"], "language": ["ENG"],
        "keywords": ["resident population", "foreign residents", "age"],
        "start": "2019", "end": "2026", "frequency": "ANNUAL",
        "issued": "2026-12-09", "modified": "2026-12-09",
        "files": [("dataset/D6_ISTAT_stranieri_residenti.csv", None)],
        "page": ISTAT_PAGE,
        "source": [ISTAT_API + "29_7_DF_DCIS_POPSTRRES1_1,1.0/A..JAN.9./ALL/"
                               "?startPeriod=2019&format=csv"],
        "provenance": "Downloaded from the ISTAT SDMX API on 2026-12-09; values not modified.",
    },
    {
        "id": "D7_UNIVERSITY_STUDENTS",
        "title": "University students by region of residence and region of study",
        "title_it": "Iscritti per regione di residenza e regione della sede didattica",
        "description": "Students enrolled at Italian universities by region of residence and region of "
                       "the university, academic years 2015/16 to 2024/25. Online universities are not "
                       "included.",
        "publisher": "MUR", "license": "IODL 2.0", "theme": ["EDUC"], "language": ["ITA"],
        "keywords": ["university students", "student mobility", "higher education"],
        "start": "2015", "end": "2025", "frequency": "ANNUAL",
        "issued": "2026-12-01", "modified": "2026-12-01",
        "files": [("dataset/D7_iscritti_residenza_sede_2015-2024.csv", None)],
        "page": "https://dati-ustat.mur.gov.it/dataset/iscritti",
        "source": ["https://dati-ustat.mur.gov.it/dataset/3dd9ca7f-9cc9-4a1a-915c-e569b181dbd5/"
                   "resource/42446e78-9baa-4c82-9c56-251ce43654f4/download/"
                   "14b_iscrittixresidenzasedecorsoclasse.csv"],
        "provenance": "Extract made by the project group from USTAT file 14b: academic years 2015/16 to "
                      "2024/25, students summed over degree classes.",
    },
    {
        "id": "D8_EMPLOYMENT_RATE",
        "title": "Employment rate of people aged 25-34 by region",
        "title_it": "Tasso di occupazione 25-34 anni per regione",
        "description": "Employment rate of people aged 25-34 in Italy and in its NUTS 2 regions, from "
                       "Eurostat table lfst_r_lfe2emprt.",
        "publisher": "EUROSTAT", "license": "CC BY 4.0", "theme": ["SOCI", "ECON"], "language": ["ITA"],
        "keywords": ["employment rate", "young people", "NUTS 2 regions"],
        "start": "2015", "end": "2024", "frequency": "ANNUAL",
        "issued": "2026-12-02", "modified": "2026-12-02",
        "files": [("dataset/D8_occupazione_25-34_regioni_2015-2024.csv", None)],
        "page": "https://ec.europa.eu/eurostat/databrowser/view/lfst_r_lfe2emprt/default/table",
        "source": ["https://ec.europa.eu/eurostat/databrowser/view/lfst_r_lfe2emprt/default/table"],
        "provenance": "Extract made by the project group: Italy and Italian regions, ages 25-34, "
                      "2015-2024, columns renamed.",
    },
    {
        "id": "D9_POVERTY_RISK",
        "title": "At-risk-of-poverty rate by region",
        "title_it": "Tasso di rischio di povertà per regione",
        "description": "Share of people with an income below 60% of the national median, in Italy and in "
                       "its NUTS 2 regions, all ages, from Eurostat table ilc_li41.",
        "publisher": "EUROSTAT", "license": "CC BY 4.0", "theme": ["SOCI", "ECON"], "language": ["ITA"],
        "keywords": ["poverty", "income", "NUTS 2 regions"],
        "start": "2015", "end": "2024", "frequency": "ANNUAL",
        "issued": "2026-12-02", "modified": "2026-12-06",
        "files": [("dataset/D9_rischio_poverta_regioni_2015-2024.csv", None)],
        "page": "https://ec.europa.eu/eurostat/databrowser/view/ilc_li41/default/table",
        "source": ["https://ec.europa.eu/eurostat/databrowser/view/ilc_li41/default/table"],
        "provenance": "Extract made by the project group: Italy and Italian regions, 2015-2024, columns "
                      "renamed.",
    },
    {
        "id": "D10_EMPLOYEE_INCOME",
        "title": "Income from employment declared for tax purposes, by region",
        "title_it": "Dichiarazioni IRPEF per regione: redditi da lavoro dipendente",
        "description": "Number of taxpayers, number and amount of incomes from employment and average "
                       "income from employment, by region, tax years 2016-2024.",
        "publisher": "MEF", "license": "CC BY 3.0 IT", "theme": ["ECON"], "language": ["ITA"],
        "keywords": ["income", "employment", "tax returns", "IRPEF"],
        "start": "2016", "end": "2024", "frequency": "ANNUAL",
        "issued": "2026-12-02", "modified": "2026-12-02",
        "files": [("dataset/D10_reddito_lavoro_dipendente_regioni_2016-2024.csv", None)],
        "page": "https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?opendata=yes",
        "source": ["https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?opendata=yes"],
        "provenance": "Extract made by the project group from the yearly files on type of income by "
                      "region; the average income is the amount divided by the number of incomes.",
    },
    {
        "id": "D12_WIKIDATA_REGIONS",
        "title": "Italian regions on Wikidata: URI, ISTAT code and NUTS 2 code",
        "title_it": "Regioni italiane su Wikidata: URI, codice ISTAT e codice NUTS 2",
        "description": "Wikidata URI, Italian name, NUTS 2 code (P605) and ISTAT code (P635) of the 20 "
                       "Italian regions. It links the mashups to the web of data.",
        "publisher": "WIKIMEDIA", "license": "CC0 1.0", "theme": ["REGI"], "language": ["ITA"],
        "keywords": ["Italian regions", "linked open data", "Wikidata"],
        "frequency": "CONT",
        "issued": "2026-12-01", "modified": "2026-12-01",
        "files": [("dataset/D12_risultato_query.csv", None)],
        "page": "https://www.wikidata.org/wiki/Wikidata:Main_Page",
        "source": ["https://query.wikidata.org/"],
        "documentation": "dataset/D12_query_regioni.rq",
        "provenance": "Result of the SPARQL query D12_query_regioni.rq, run on 2026-11-26; values not "
                      "modified.",
    },
    {
        "id": "D13_EUROBAROMETER_528",
        "title": "Special Eurobarometer 528: Intra-EU labour mobility after the pandemic",
        "description": "Survey of 2022 on working abroad: who would consider it, the preferred "
                       "destinations, the reasons for leaving and the reasons for staying. Results by "
                       "country, not by region.",
        "publisher": "EC", "license": "CC BY 4.0", "theme": ["SOCI"], "language": ["ENG"],
        "keywords": ["Eurobarometer", "labour mobility", "survey", "working abroad"],
        "start": "2022", "end": "2022", "frequency": "NEVER", "spatial": "continent/EUROPE",
        "issued": "2026-12-01", "modified": "2026-12-01",
        "files": [
            ("dataset/d13_eurobarometer.csv", "Would consider working abroad, by EU country"),
            ("dataset/D13_eurobarometer528_QB11B_IT_completo.csv",
             "QB11B: reasons for not working abroad, Italy and EU-27"),
            ("dataset/D13_eurobarometer528_QB12_IT_completo.csv",
             "QB12: preferred destinations, Italy and EU-27"),
            ("dataset/D13_eurobarometer528_QB13_IT_completo.csv",
             "QB13: reasons for the preferred destination, Italy and EU-27"),
        ],
        "page": "https://europa.eu/eurobarometer/surveys/detail/2671",
        "source": ["https://data.europa.eu/data/datasets/s2671_97_4_sp528_eng"],
        "provenance": "Extract made by the project group from the published result tables.",
    },
    {
        "id": "REGION_CODES",
        "title": "Lookup table of Italian region codes and names",
        "title_it": "Tabella di corrispondenza dei codici e dei nomi delle regioni italiane",
        "description": "For each source, the code or name used for every Italian region and the "
                       "corresponding ISTAT region code (1-20), used as the common key of the regional mashups.",
        "publisher": "TEAM", "creator": ["SUSANNA", "ADRIANA"],
        "license": "CC BY 4.0", "theme": ["REGI"], "language": ["ITA"],
        "keywords": ["Italian regions", "region codes", "lookup table"],
        "frequency": "IRREG",
        "issued": "2026-12-09", "modified": "2026-12-28",
        "files": [("dataset/codici_regioni.csv", None)],
        "source": ["https://www.istat.it/storage/codici-unita-amministrative/Elenco-comuni-italiani.csv",
                   "https://esploradati.istat.it/SDMXWS/rest/codelist/IT1/CL_ITTER107/latest"],
        "derived_from": ["D7_UNIVERSITY_STUDENTS", "D10_EMPLOYEE_INCOME"],
        "provenance": "Built from two official ISTAT code lists (CC BY 4.0) and from the region names "
                      "used in D7 and D10.",
    },
    # ---------------------------------------------------- mashup
    {
        "id": "M1_YOUTH_BALANCES",
        "title": "To another region or abroad? Migration balances of young Italians by region",
        "title_it": "Partenze e arrivi per regione: i saldi dei giovani italiani",
        "description": "For each Italian region and for 2015-2019 and 2020-2024: Italians aged 18-39 who "
                       "moved to and from other regions and abroad, Italian residents of the same age, "
                       "and net balances per 1,000 young residents per year.",
        "publisher": "TEAM", "creator": ["SUSANNA"],
        "license": "CC BY 4.0", "theme": ["SOCI"], "language": ["ITA"],
        "keywords": ["youth mobility", "migration balance", "Italian regions"],
        "start": "2015", "end": "2024", "frequency": "IRREG",
        "issued": "2026-12-01", "modified": "2026-12-09", "generated": "2026-12-09T17:31:40+01:00",
        "files": [("mashup/M1_saldi_giovani_regioni_2015_2024.csv", None)],
        "derived_from": ["D1_EMIGRANTS", "D2_IMMIGRANTS", "D4_RECONSTRUCTED_POPULATION",
                         "D5_RESIDENT_POPULATION", "D6_FOREIGN_RESIDENTS", "D12_WIKIDATA_REGIONS",
                         "REGION_CODES"],
    },
    {
        "id": "M2_STUDYING_ELSEWHERE",
        "title": "Do they already leave to study? Students enrolled in another region",
        "title_it": "Studiare fuori: studenti iscritti in un'altra regione",
        "description": "For each Italian region and for two five-year periods: share of resident "
                       "university students enrolled in another region, next to the balance of young "
                       "people from M1.",
        "publisher": "TEAM", "creator": ["SUSANNA"],
        "license": "CC BY 4.0", "theme": ["EDUC", "SOCI"], "language": ["ITA"],
        "keywords": ["student mobility", "youth mobility", "Italian regions"],
        "start": "2015", "end": "2025", "frequency": "IRREG",
        "issued": "2026-12-07", "modified": "2026-12-09", "generated": "2026-12-09T17:31:40+01:00",
        "files": [("mashup/M2_studiare_fuori_2015_2024.csv", None)],
        "derived_from": ["D7_UNIVERSITY_STUDENTS", "M1_YOUTH_BALANCES", "REGION_CODES"],
    },
    {
        "id": "M3_WORK_INCOME_POVERTY",
        "title": "Work, income and poverty next to the balance of young people",
        "title_it": "Lavoro, redditi e povertà accanto al saldo dei giovani",
        "description": "For each Italian region and for two five-year periods: employment rate at ages "
                       "25-34, at-risk-of-poverty rate and average income from employment (from 2016), "
                       "next to the balance of young people from M1.",
        "publisher": "TEAM", "creator": ["ADRIANA"],
        "license": "CC BY 4.0", "theme": ["ECON", "SOCI"], "language": ["ITA"],
        "keywords": ["employment", "income", "poverty", "youth mobility", "Italian regions"],
        "start": "2015", "end": "2024", "frequency": "IRREG",
        "issued": "2026-12-06", "modified": "2026-12-06", "generated": "2026-12-06T20:23:27+01:00",
        "files": [("mashup/M3_lavoro_redditi_poverta_regioni.csv", None)],
        "derived_from": ["D8_EMPLOYMENT_RATE", "D9_POVERTY_RISK", "D10_EMPLOYEE_INCOME",
                         "M1_YOUTH_BALANCES", "REGION_CODES"],
    },
    {
        "id": "M4_STUDENT_ROUTES",
        "title": "The routes of university students between Italian regions",
        "title_it": "Le rotte degli studenti tra le regioni italiane",
        "description": "For each Italian region and for two five-year periods: students who leave, "
                       "students who arrive and their balance per 100 resident students, next to the "
                       "balance of young people from M1; and the ten largest routes between regions.",
        "publisher": "TEAM", "creator": ["ADRIANA"],
        "license": "CC BY 4.0", "theme": ["EDUC", "SOCI"], "language": ["ITA"],
        "keywords": ["student mobility", "university students", "Italian regions"],
        "start": "2015", "end": "2025", "frequency": "IRREG",
        "issued": "2026-12-06", "modified": "2026-12-06", "generated": "2026-12-06T20:23:27+01:00",
        "files": [
            ("mashup/M4_rotte_studenti_regioni.csv", "Student balance by region and period"),
            ("mashup/M4_corridoi_top10.csv", "The ten largest routes between regions"),
        ],
        "derived_from": ["D7_UNIVERSITY_STUDENTS", "M1_YOUTH_BALANCES", "REGION_CODES"],
    },
    {
        "id": "M5_AGE_OF_DEPARTURES",
        "title": "Young people are leaving: age of departures and of residents",
        "title_it": "Chi parte è giovane: l'età di chi parte e di chi risiede",
        "description": "For each Italian region and for two five-year periods: share of people aged 18-39 "
                       "among Italians who move to another region or abroad, compared with their share "
                       "among Italian residents.",
        "publisher": "TEAM", "creator": ["ALICE"],
        "license": "CC BY 4.0", "theme": ["SOCI"], "language": ["ITA"],
        "keywords": ["youth mobility", "age structure", "Italian regions"],
        "start": "2015", "end": "2024", "frequency": "IRREG",
        "issued": "2026-12-22", "modified": "2026-12-22", "generated": "2026-12-22T12:07:25+01:00",
        "files": [("mashup/M5_eta_partenze_2015_2024.csv", None)],
        "derived_from": ["D1_EMIGRANTS", "D4_RECONSTRUCTED_POPULATION", "D5_RESIDENT_POPULATION",
                         "D6_FOREIGN_RESIDENTS", "D12_WIKIDATA_REGIONS", "REGION_CODES"],
    },
    {
        "id": "M6_INTENTIONS_AND_DESTINATIONS",
        "title": "Where do they want to go, and where do they actually go?",
        "title_it": "Dove vorrebbero andare, dove vanno",
        "description": "For 13 categories of foreign destinations: share of Italians who prefer them in "
                       "Special Eurobarometer 528 (2022) and share of Italians aged 18-39 who actually "
                       "moved there in 2015-2024.",
        "publisher": "TEAM", "creator": ["ALICE"],
        "license": "CC BY 4.0", "theme": ["SOCI"], "language": ["ITA", "ENG"],
        "keywords": ["emigration", "country of destination", "Eurobarometer", "young people"],
        "start": "2015", "end": "2024", "frequency": "IRREG",
        "issued": "2026-12-22", "modified": "2026-12-22", "generated": "2026-12-22T12:06:27+01:00",
        "files": [("mashup/M6_intenzioni_vs_destinazione_2015_2024.csv", None)],
        "derived_from": ["D3_EMIGRANTS_BY_COUNTRY", "D13_EUROBAROMETER_528"],
    },
]


# ----------------------------------------------------------------------------
# Funzioni
# ----------------------------------------------------------------------------
def new_graph():
    """Un grafo vuoto con i prefissi da usare nel file Turtle."""
    graph = Graph()
    for prefix, namespace in [("oade", OADE), ("dcat", DCAT), ("dct", DCTERMS), ("prov", PROV),
                              ("foaf", FOAF), ("cc", CC), ("dcatapit", DCATAPIT), ("xsd", XSD)]:
        graph.bind(prefix, namespace)
    return graph


def add_agent(graph, key):
    """Descrive un ente o una persona."""
    uri, name = agents[key]
    uri = URIRef(uri)
    graph.add((uri, RDF.type, FOAF.Agent))
    graph.add((uri, FOAF.name, Literal(name)))
    if key == "TEAM":
        graph.add((uri, RDF.type, FOAF.Group))
        graph.add((uri, FOAF.homepage, URIRef(REPO)))
        for member in TEAM_MEMBERS:
            graph.add((uri, FOAF.member, add_agent(graph, member)))
    return uri


def add_license(graph, name):
    """Descrive una licenza: che cosa permette e che cosa chiede (ccREL)."""
    data = licenses[name]
    uri = URIRef(data["uri"])
    graph.add((uri, RDF.type, CC.License))
    graph.add((uri, RDF.type, DCTERMS.LicenseDocument))
    graph.add((uri, RDFS.label, Literal(data["label"], lang="en")))
    graph.add((uri, CC.legalcode, URIRef(data["legalcode"])))
    for permission in PERMITS:
        graph.add((uri, CC.permits, permission))
    for requirement in data["requires"]:
        graph.add((uri, CC.requires, requirement))


def add_distribution(graph, dataset, number, path, title):
    """Descrive un file CSV del repository e lo collega al suo dataset."""
    suffix = f"_CSV_{number}" if len(dataset["files"]) > 1 else "_CSV"
    uri = OADE[dataset["id"] + suffix]
    title = title or dataset["title"]
    graph.add((OADE[dataset["id"]], DCAT.distribution, uri))
    graph.add((uri, RDF.type, DCAT.Distribution))
    graph.add((uri, RDF.type, DCATAPIT.Distribution))
    graph.add((uri, DCTERMS.title, Literal(title, lang="en")))
    graph.add((uri, DCTERMS.description, Literal(f"CSV file: {title}", lang="en")))
    graph.add((uri, DCAT.accessURL, URIRef(f"{REPO}/blob/main/{path}")))
    graph.add((uri, DCAT.downloadURL, URIRef(f"{RAW}/{path}")))
    graph.add((uri, DCTERMS.format, URIRef(EU + "file-type/CSV")))
    graph.add((uri, DCAT.mediaType, URIRef("https://www.iana.org/assignments/media-types/text/csv")))
    graph.add((uri, DCTERMS.license, URIRef(licenses[dataset["license"]]["uri"])))


def add_dataset(graph, dataset):
    """Descrive un dataset di partenza o un mashup."""
    uri = OADE[dataset["id"]]
    publisher = add_agent(graph, dataset["publisher"])

    graph.add((uri, RDF.type, DCAT.Dataset))
    graph.add((uri, RDF.type, DCATAPIT.Dataset))
    graph.add((uri, RDF.type, PROV.Entity))
    graph.add((uri, DCTERMS.identifier, Literal(dataset["id"])))
    graph.add((uri, DCTERMS.title, Literal(dataset["title"], lang="en")))
    if "title_it" in dataset:
        graph.add((uri, DCTERMS.title, Literal(dataset["title_it"], lang="it")))
    graph.add((uri, DCTERMS.description, Literal(dataset["description"], lang="en")))
    for keyword in dataset["keywords"]:
        graph.add((uri, DCAT.keyword, Literal(keyword, lang="en")))
    for theme in dataset["theme"]:
        graph.add((uri, DCAT.theme, URIRef(EU + "data-theme/" + theme)))
    for language in dataset["language"]:
        graph.add((uri, DCTERMS.language, URIRef(EU + "language/" + language)))

    # Chi lo pubblica, chi ne ha i diritti, chi lo ha prodotto
    graph.add((uri, DCTERMS.publisher, publisher))
    graph.add((uri, DCTERMS.rightsHolder, publisher))
    if "creator" in dataset:
        for person in dataset["creator"]:
            creator = add_agent(graph, person)
            graph.add((uri, DCTERMS.creator, creator))
            graph.add((uri, PROV.wasAttributedTo, creator))
    else:
        graph.add((uri, PROV.wasAttributedTo, publisher))

    # Licenza e accesso
    graph.add((uri, DCTERMS.license, URIRef(licenses[dataset["license"]]["uri"])))
    graph.add((uri, DCTERMS.accessRights, URIRef(EU + "access-right/PUBLIC")))

    # Tempo, territorio, aggiornamento
    graph.add((uri, DCTERMS.issued, Literal(dataset["issued"], datatype=XSD.date)))
    graph.add((uri, DCTERMS.modified, Literal(dataset["modified"], datatype=XSD.date)))
    graph.add((uri, DCTERMS.accrualPeriodicity, URIRef(EU + "frequency/" + dataset["frequency"])))
    graph.add((uri, DCTERMS.spatial, URIRef(EU + dataset.get("spatial", "country/ITA"))))
    if "start" in dataset:
        period = BNode(dataset["id"] + "_period")
        graph.add((uri, DCTERMS.temporal, period))
        graph.add((period, RDF.type, DCTERMS.PeriodOfTime))
        graph.add((period, DCAT.startDate, Literal(dataset["start"], datatype=XSD.gYear)))
        graph.add((period, DCAT.endDate, Literal(dataset["end"], datatype=XSD.gYear)))

    # Provenienza: fonte originale, dataset da cui deriva, modifiche fatte
    if "page" in dataset:
        graph.add((uri, DCAT.landingPage, URIRef(dataset["page"])))
    if "documentation" in dataset:
        graph.add((uri, FOAF.page, URIRef(f"{REPO}/blob/main/{dataset['documentation']}")))
    for source in dataset.get("source", []):
        graph.add((uri, PROV.wasDerivedFrom, URIRef(source)))
    for origin in dataset.get("derived_from", []):
        graph.add((uri, PROV.wasDerivedFrom, OADE[origin]))
    if "generated" in dataset:
        graph.add((uri, PROV.generatedAtTime, Literal(dataset["generated"], datatype=XSD.dateTime)))
    if "provenance" in dataset:
        statement = BNode(dataset["id"] + "_provenance")
        graph.add((uri, DCTERMS.provenance, statement))
        graph.add((statement, RDF.type, DCTERMS.ProvenanceStatement))
        graph.add((statement, RDFS.label, Literal(dataset["provenance"], lang="en")))

    # I file CSV
    for number, (path, title) in enumerate(dataset["files"], start=1):
        add_distribution(graph, dataset, number, path, title)


def build_datasets():
    graph = new_graph()
    for dataset in datasets:
        add_dataset(graph, dataset)
    return graph


def build_catalog():
    graph = new_graph()
    uri = OADE["catalog"]
    team = add_agent(graph, "TEAM")
    graph.add((uri, RDF.type, DCAT.Catalog))
    graph.add((uri, RDF.type, DCATAPIT.Catalog))
    graph.add((uri, DCTERMS.identifier, Literal("OADE-YouthMobility-Catalog")))
    graph.add((uri, DCTERMS.title, Literal("Youth mobility in Italy - Dataset catalogue", lang="en")))
    graph.add((uri, DCTERMS.title, Literal("Mobilità giovanile in Italia - Catalogo dei dataset", lang="it")))
    graph.add((uri, DCTERMS.description, Literal(
        "Source datasets and mashups of a project on the mobility of young Italians (aged 18-39) "
        "between Italian regions and abroad, 2015-2024. Open Access and Digital Ethics, DHDK, "
        "University of Bologna, 2026/27.", lang="en")))
    graph.add((uri, DCTERMS.publisher, team))
    graph.add((uri, PROV.wasAttributedTo, team))
    graph.add((uri, FOAF.homepage, URIRef(REPO)))
    graph.add((uri, DCTERMS.issued, Literal(CATALOG_ISSUED, datatype=XSD.date)))
    graph.add((uri, DCTERMS.modified, Literal(CATALOG_MODIFIED, datatype=XSD.date)))
    graph.add((uri, DCTERMS.language, URIRef(EU + "language/ENG")))
    graph.add((uri, DCTERMS.spatial, URIRef(EU + "country/ITA")))
    graph.add((uri, DCTERMS.license, URIRef(licenses["CC BY 4.0"]["uri"])))
    for dataset in datasets:
        graph.add((uri, DCAT.dataset, OADE[dataset["id"]]))
    for name in licenses:
        add_license(graph, name)
    return graph


def check(root):
    """Si ferma se la lista e le cartelle del repository non corrispondono."""
    ids = [dataset["id"] for dataset in datasets]
    described = {path for dataset in datasets for path, _ in dataset["files"]}
    present = {f"{folder}/{file.name}" for folder in ("dataset", "mashup")
               for file in (root / folder).glob("*.csv")}
    errors = [f"id ripetuto: {i}" for i in sorted(set(ids)) if ids.count(i) > 1]
    errors += [f"file descritto ma non presente: {p}" for p in sorted(described - present)]
    errors += [f"file presente ma non descritto: {p}" for p in sorted(present - described)]
    errors += [f"{dataset['id']} deriva da un dataset sconosciuto: {origin}" for dataset in datasets
               for origin in dataset.get("derived_from", []) if origin not in ids]
    if errors:
        raise SystemExit("Correggere la lista dei dataset:\n  " + "\n  ".join(errors))


if __name__ == "__main__":
    folder = Path(__file__).resolve().parent      # la cartella serialization/
    check(folder.parent)
    for name, graph in [("serial_datasets.ttl", build_datasets()), ("serial_catalog.ttl", build_catalog())]:
        graph.serialize(destination=folder / name, format="turtle", encoding="utf-8")
        print(f"{name}: {len(graph)} triple")
    print(f"Descritti {len(datasets)} dataset.")
