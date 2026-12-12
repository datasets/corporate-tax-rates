Governments have been cutting the tax they charge on company profits. The average headline corporate tax rate across 134 countries and territories fell from 30% in 2000 to 21% in 2025, and 11 places, mostly island financial centres, charge nothing at all. This dataset gives the headline (statutory) corporate income tax rate for about 145 countries and territories every year since 2000, from the OECD's Corporate Tax Statistics, with a yearly average.

## What stands out

- **Most of the cut came before 2010.** The average fell from 29.5% in 2000 to 23% by 2010, then drifted down to 21% by 2020 and has stayed there. Of 144 jurisdictions with rates in both 2000 and 2025, 114 cut their rate and 14 raised it.
- **Big economies cut hardest.** Germany went from 52% to 30%, India from 52% to 25%, the United States from 39% to 26% (after its 2018 tax reform) and Japan from 41% to 30%. France is now among the highest at 36%.
- **Zero-tax places multiplied.** Among the 134, the number with a 0% rate rose from 6 in 2000 to 11 in 2025 as Guernsey, Jersey, the Isle of Man, the British Virgin Islands and Belize joined Bermuda, the Cayman Islands and others. Ireland has charged 12.5% since 2003, Hungary 9% since 2017.

## Data

- `data/rates.csv`: one row per jurisdiction and year: the combined headline rate (central plus regional and local government) and the central government rate alone.
- `data/summary.csv`: per year, the average and median rate across a fixed panel of 134 jurisdictions, and how many charge 0% or less than 15%.

## Method

The rates are statutory: the headline rate on company profits, not what companies actually pay after allowances and incentives, and they ignore lower rates targeted at small businesses (in the OECD source but left out here). The average is simple, not weighted by the size of each economy. OECD's file records 0% for some jurisdictions in early years and a positive rate later: for some that is real (Andorra had no corporate tax until 2012), but for others (Benin and Togo, for example) it means the rate was not collected. Averages therefore use the 134 jurisdictions that have a rate in every year from 2000 to 2025 and never move from 0% to a positive rate; the 11 that do (Andorra, Antigua and Barbuda, Benin, the Cook Islands, Haiti, the Maldives, Mauritania, Moldova, Saint Kitts and Nevis, Togo and the United Arab Emirates) are in `rates.csv` but not in the averages. A 0% headline rate does not mean large multinationals pay nothing: since 2024 many places, including some zero-rate ones, apply a 15% minimum tax to big groups, which these headline rates do not show. The latest year (2026) holds rates already legislated and is not yet complete.

## Source and licence

OECD, [Corporate Tax Statistics](https://www.oecd.org/en/data/datasets/corporate-tax-statistics-database.html), "Corporate income tax (CIT) - statutory and targeted small business rates" (dataflow `OECD.CTP.TPS:DSD_TAX_CIT@DF_CIT`, version 2.0), from the OECD SDMX API, retrieved 12 December 2026; the raw download is in `archive/`. Jurisdiction names from [country-codes](https://datahub.io/core/country-codes), in `archive/jurisdiction-names.csv`.

Licence: we offer this package under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), as for [oecd-personal-income-tax](https://datahub.io/core/oecd-personal-income-tax); that is our choice, not an OECD designation for these tables. The source terms are the OECD [Terms & Conditions](https://www.oecd.org/en/about/terms-conditions.html), section 3 (Data), as read on 5 December 2026 for [tax-revenue-by-country](https://datahub.io/core/tax-revenue-by-country) (the OECD site refuses our scripted requests): "you can extract from, download, copy, adapt, print, distribute, share and embed Data for any purpose, even for commercial use. You must give appropriate credit to the OECD by using the citation associated with the relevant Data, or, if no specific citation is available, you must cite the source information using the following format: OECD (year), (dataset name),(data source) DOI or URL (accessed on (date))." They also ask that the same credit requirement be passed on to anyone you share the data with. Cite as: OECD (2026), Corporate Tax Statistics: statutory corporate income tax rates, https://www.oecd.org/en/data/datasets/corporate-tax-statistics-database.html (accessed on 12 December 2026).

## Upkeep

Living, updated annually. The OECD updates Corporate Tax Statistics once a year; a GitHub Action (`.github/workflows/update.yml`) checks every week, rebuilds the CSVs with `scripts/build.py` when the figures change, checks them against the published version and commits them.
