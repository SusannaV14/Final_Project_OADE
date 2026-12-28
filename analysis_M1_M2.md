# M1 and M2: quality, technical, legal and ethical analysis

*Youth mobility in Italy*

This analysis covers the datasets used in the two mashups ([D1](dataset/D1_ISTAT_emigrati.csv), [D2](dataset/D2_ISTAT_immigrati.csv), [D4](dataset/D4_ISTAT_popolazione_ricostruita.csv), [D5](dataset/D5_ISTAT_popolazione_residente.csv), [D6](dataset/D6_ISTAT_stranieri_residenti.csv), [D12](dataset/D12_risultato_query.csv) and [D14](https://www.istat.it/classificazione/codici-dei-comuni-delle-province-e-delle-regioni/) for [M1](mashup/M1_saldi_giovani_regioni_2015_2024.csv); [D7](dataset/D7_iscritti_residenza_sede_2015-2024.csv), D14 and the result of M1 for [M2](mashup/M2_studiare_fuori_2015_2024.csv)) and the mashups themselves.

## 1. Quality analysis

The source data are official statistics from ISTAT and from the Statistics Office of the Ministry of University and Research (MUR-USTAT), complete for all 20 regions and for every year considered. We checked that they are consistent with each other, and they are: in Italy arrivals from other regions match departures to other regions, in 2019 the two population sources give the same value, and the results of the KNIME workflows match an independent recalculation.

These data, however, do not see everything. They only count people who change their residence, and many students living away from home or young people abroad do not: departures are therefore underestimated, especially departures abroad. In the same way, the file of university students excludes online universities, which had 16% of all students in 2024/25. Age is also a compromise: we use the 18–39 age group because it is the only one ISTAT publishes by region.

Each source also identifies regions in its own way, and Wikidata gives Trentino-Alto Adige the code of the province of Trento alone: this is why region codes come from the official ISTAT lists, while Wikidata is used only for URIs.

## 2. Technical analysis

All the data are downloaded from official sources in open formats: the ISTAT SDMX API, the MUR open data portal and a SPARQL query on Wikidata return CSV and XML files. The URLs we used are documented, so the download can be repeated at any time.

The processing is done in KNIME. The workflows filter years, ages and citizenship, sum the values, join the tables on the ISTAT region code and compute rates and shares; they use relative paths and are shared on GitHub, so anyone can rerun them from the original files.

## 3. Legal analysis

The data are public and belong to the bodies that produce them, ISTAT and the MUR Statistics Office, both part of the Italian National Statistical System; Wikidata, on the other hand, is written by its community and has no rights reserved. Italian law treats data published by public administrations as open by default (Digital Administration Code, art. 52) and regulates their reuse (Legislative Decree 36/2006).

There are three licences: CC BY 4.0 for ISTAT, IODL 2.0 for MUR and CC0 for Wikidata. All of them allow reuse and at most require attribution, so the results of the mashups can be published under CC BY 4.0, crediting ISTAT and MUR-USTAT. The only inconsistency concerns the MUR dataset, labelled IODL 2.0 on the ministry's portal and "public domain" on dati.gov.it: in cases like this we apply the more restrictive licence.

As for privacy, all the datasets contain counts aggregated by region, year and age, with no information about individual people. The GDPR does not apply to anonymous data (recital 26), so there is no need to anonymise them: the sources already apply statistical confidentiality before publishing, and the mashups aggregate even further, summing five years and all ages from 18 to 39.

## 4. Ethical analysis

The main risk is reinforcing a stereotype. The negative balances of the Mezzogiorno can feed the image of an "emptying South"; this is why we also show who arrives and who returns, and the fact that every region loses young people abroad.

Care is also needed when interpreting the results. The mashups compare regions and do not explain the choices of individual people, and a correlation does not prove a cause. So as not to see only what we expected, we also report the cases in which the hypotheses are not confirmed.

Finally, some people remain invisible: those who do not change residence, those who study online, young foreign residents, and possible differences between men and women, whom the data count together. Small regions with few universities inevitably have high shares of students studying elsewhere, and this says nothing about the quality of their universities.
