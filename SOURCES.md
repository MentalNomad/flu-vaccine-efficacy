# Sources and interpretation

## National vaccination coverage

[coverage.csv](data/coverage.csv) is a selection from the CDC
[Influenza Vaccination Coverage for All Ages (6+ Months) database](https://data.cdc.gov/d/vh55-3he6).
The [federal catalog entry](https://catalog.data.gov/dataset/influenza-vaccination-coverage-for-all-ages-6-months)
lists the [Open Database License](https://opendatacommons.org/licenses/odbl/1-0/).
The coverage extract is made available under that same license. The
machine-readable CSV contains the complete selected extract.

The observations combine NIS-Flu and BRFSS survey estimates. Select Seasonal
Influenza, HHS Regions/National, United States (100), Age, `>=6 Months`,
month 5 for 2010-11 through 2022-23. Each row retains the season, cumulative
estimate in percent and the two endpoints of the 95% confidence interval
in separate columns. May is the end of the cumulative period. A value of
43.0 means 43.0 percent, not 43 vaccinations per 100 survey responses.
Survey methods and response patterns can change. Live data may be revised.

## Hospitalizations in surveillance areas

[hospitalizations.csv](data/hospitalizations.csv) transcribes the overall
row of [CDC, MMWR Surveillance Summaries, 2024, Table 1](https://www.cdc.gov/mmwr/volumes/73/ss/ss7306a1.htm#T1_down).
The [MMWR series is public domain](https://www.cdc.gov/mmwr/about.html).
Rates and both confidence limits are per 100,000 catchment residents for
laboratory-confirmed influenza-associated hospitalizations across all ages.

The inclusive windows start October 1 and end April 30, except for
2021-22, which extends through June 11. The population denominator series
changes from bridged to unbridged estimates starting in 2020-21. This
retrospective publication can differ from earlier seasonal reports.
Do not extrapolate these rates to national counts.

CDC makes these materials available free of charge. Use of the sources
or links implies no endorsement by CDC, ATSDR, HHS or the U.S. Government.
See [CDC reuse guidance](https://www.cdc.gov/other/agencymaterials.html).
