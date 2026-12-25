"""Print the two fixed CDC series independently, without network or file writes."""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"


def report():
    lines = ["CDC historical observations (95% confidence intervals)",
             "Source: CDC. No agency endorsement implied. See SOURCES.md.",
             "", "U.S. vaccination coverage through May, ages 6 months and older (%)"]
    with (DATA / "coverage.csv").open(encoding="utf-8", newline="") as stream:
        for season, value, low, high in list(csv.reader(stream))[1:]:
            lines.append(f"{season}  {value:>5}  [{low}, {high}]")

    lines.extend(["", "FluSurv-NET hospitalizations per 100,000 catchment residents",
                  "Season   Surveillance dates"])
    with (DATA / "hospitalizations.csv").open(encoding="utf-8", newline="") as stream:
        for season, start, end, value, low, high in list(csv.reader(stream))[1:]:
            lines.append(f"{season}  {start} to {end}  {value:>5}  [{low}, {high}]")
    return "\n".join(lines)


if __name__ == "__main__":
    print(report())
