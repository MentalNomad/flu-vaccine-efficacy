# U.S. influenza vaccination coverage and hospitalizations

A retrospective reference for 13 seasons, 2010-11 through 2022-23.
The [coverage table](data/coverage.csv) gives national survey estimates
through May for people aged six months and older. The [hospitalization
table](data/hospitalizations.csv) gives rates in FluSurv-NET surveillance
areas. Both include the published 95% confidence intervals.

**This snapshot does not estimate vaccine efficacy.** The two series
describe different populations. They cannot tell us whether a hospitalized
person was vaccinated or establish the cause of changes between seasons.

## Read the report

From this directory, use Python 3.10 or later with no additional packages.

```sh
python -I -S -B report.py
python -I -S -B test_snapshot.py
```

The first command prints two separate tables. The second checks the fixed
data, reporting windows and command output. Both work offline. Neither
updates the observations. The [file list](MANIFEST.txt) includes itself.

**Source and attribution.** The Centers for Disease Control and Prevention
(CDC) developed the source materials and makes them available at no charge.
Use of the materials and links implies no endorsement by CDC, ATSDR, HHS
or the U.S. Government. See [sources and reuse terms](SOURCES.md).
The coverage database extract is available under the
[Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/).
