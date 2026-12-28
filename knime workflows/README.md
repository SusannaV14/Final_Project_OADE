# KNIME workflows

These workflows are ready to run: each `.knwf` file contains both the workflow and the input files it reads, so nothing else has to be downloaded and no file path has to be changed.

| File | Mashup | Input files included |
|---|---|---|
| [OADE_Italia_M1_2015_2024.knwf](OADE_Italia_M1_2015_2024.knwf) | M1 – To another region or abroad? | D1, D2, D4, D5, D6, D12, `codici_regioni.csv` |
| [OADE_Italia_M2_2015_2024.knwf](OADE_Italia_M2_2015_2024.knwf) | M2 – Do they already leave to study? | D7, the result of M1, `codici_regioni.csv` |

## How to run them

1. Install [KNIME Analytics Platform](https://www.knime.com/downloads) (free). The workflows were made with version 5.12, so use this version or a later one.
2. Download the `.knwf` file: open it on GitHub and click **Download raw file**.
3. In KNIME, open **Local space** from the Home page, click **Import workflow** and select the file. If your space already contains a workflow with the same name, close it first and keep both when KNIME asks.
4. Open the workflow and click **Execute all**. If KNIME says that an extension is missing, accept its offer to install it (the workflows use KNIME Views, KNIME Math Expression (JEP) and, for M2, KNIME Javasnippet).

The result is written as a CSV file in the `data` folder of the workflow, inside your KNIME workspace:

- M1: `OADE_Italia_M1_2015_2024/data/M1_saldi_giovani_regioni_2015_2024.csv`
- M2: `OADE_Italia_M2_2015_2024/data/M2_studiare_fuori_2015_2024.csv`

They should match the files in the [mashup](../mashup) folder.

## How to use other data

The workflows read the files from their own `data` folder. To update them, replace a file in that folder with a new one that has the same name and the same columns. M2 uses the result of M1: if M1 changes, copy its new CSV file into the `data` folder of M2.

## Sources and licences of the data included

- D1, D2, D4, D5, D6: ISTAT, CC BY 4.0
- D7: Ministry of University and Research (USTAT), IODL 2.0; students summed over degree classes by the project group
- D12: Wikidata, CC0 1.0
- `codici_regioni.csv` and the result of M1: produced by the project group, CC BY 4.0

The full metadata are in the [serialization](../serialization) folder.
