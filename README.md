Governments have been cutting the tax they charge on company profits. The average headline corporate tax rate across 137 countries and territories fell from 29% in 2000 to 21% in 2025, and 11 places, mostly island financial centres, have a standard rate of 0%. This dataset gives the headline (statutory) corporate income tax rate for 146 countries and territories every year since 2000, from the OECD's Corporate Tax Statistics, with a yearly average.

## What stands out

- **Most of the cut came before 2010.** The average fell from 28.9% in 2000 to 22.8% in 2010, then drifted down to about 21% by 2020 and has stayed there. Of 139 jurisdictions with a rate in both 2000 and 2025, 114 cut it and 9 raised it.
- **Big economies cut sharply.** Germany went from 52% to 30%, India from 52% to 25% (partly because it abolished a separate tax on dividends), the United States from 39% to 26% (after its 2018 tax reform) and Japan from 41% to 30%. France is among the highest at 36%, including a temporary surcharge on large companies; its ordinary rate is 25%.
- **Zero-rate places changed.** Guernsey, Jersey, the Isle of Man, the British Virgin Islands and Belize moved to a 0% standard rate in 2005-2009, joining Bermuda, the Cayman Islands and others, while Andorra, the Maldives and the United Arab Emirates introduced corporate tax. Ireland has charged 12.5% since 2003, Hungary 9% since 2017.

## Data

- `data/rates.csv`: one row per jurisdiction and year: the combined headline rate (central plus regional and local government) and the central government rate alone.
- `data/summary.csv`: per year, the average and median rate across a fixed panel of 137 jurisdictions, and how many have a 0% or below-15% standard rate.

## Method

The rates are statutory: the headline rate on company profits, not what companies actually pay after allowances and incentives. Lower rates targeted at small businesses, and special rates for particular sectors, are left out; a 0% standard rate does not mean no company is taxed (Jersey, for example, taxes some sectors at 10% or 20%), and since 2024 many places apply a 15% minimum tax to large multinational groups, which headline rates do not show. The average is simple, not weighted by the size of each economy, and uses the 137 jurisdictions with a rate in every year from 2000 to 2025.

OECD's file records 0% in early years for some jurisdictions that did tax company profits then (IMF country reports give, for example, 38% for Benin in 2004 and 37-40% for Togo in 2007). These spells are treated as missing and left blank: Benin 2000-2010, Togo 2000-2014, Saint Kitts and Nevis 2000-2009, the Cook Islands 2000-2018, Haiti 2003-2010, Mauritania 2000-2003, Antigua and Barbuda 2002-2006 and Moldova 2007. Zeros that are real stay: Andorra had no corporate tax until 2012, the Maldives until 2011 and the United Arab Emirates until its 9% tax began for financial years from June 2023 (2024 in OECD's series), and Moldova taxed retained profits at 0% in 2008-2011. Rows with only a central government rate (Türkiye in 2026) are kept with the combined rate blank. The latest year (2026) holds rates already legislated and is incomplete.

## Source and licence

OECD, [Corporate Tax Statistics](https://www.oecd.org/en/data/datasets/corporate-tax-statistics-database.html), "Corporate income tax (CIT) - statutory and targeted small business rates" (dataflow `OECD.CTP.TPS:DSD_TAX_CIT@DF_CIT`, version 2.0), from the OECD SDMX API, retrieved 12 December 2026; the raw download is in `archive/`. Jurisdiction names from [country-codes](https://datahub.io/core/country-codes), in `archive/jurisdiction-names.csv`.

Licence: we offer this package under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), as for [oecd-personal-income-tax](https://datahub.io/core/oecd-personal-income-tax); that is our choice, not an OECD designation for these tables. The source terms are the OECD [Terms & Conditions](https://www.oecd.org/en/about/terms-conditions.html), section 3 (Data), as read on 5 December 2026 for [tax-revenue-by-country](https://datahub.io/core/tax-revenue-by-country) (the OECD site refuses our scripted requests): "you can extract from, download, copy, adapt, print, distribute, share and embed Data for any purpose, even for commercial use. You must give appropriate credit to the OECD by using the citation associated with the relevant Data, or, if no specific citation is available, you must cite the source information using the following format: OECD (year), (dataset name),(data source) DOI or URL (accessed on (date))." They also ask that the same credit requirement be passed on to anyone you share the data with. Cite as: OECD (2026), Corporate Tax Statistics: statutory corporate income tax rates, https://www.oecd.org/en/data/datasets/corporate-tax-statistics-database.html (accessed on 12 December 2026).

## Upkeep

Living, updated annually. The OECD updates Corporate Tax Statistics once a year; a GitHub Action (`.github/workflows/update.yml`) checks every week, rebuilds the CSVs with `scripts/build.py` when the figures change, checks them against the published version and commits them.
