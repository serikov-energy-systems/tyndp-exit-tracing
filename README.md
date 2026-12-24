# What happens to a transmission line after it leaves the TYNDP?

A planning panel can record that an investment left Europe's Ten-Year Network Development Plan. It cannot
see what happened next. This small study follows every German-only investment coded as cancelled in the open
panel of Alessi, Zakeri and Surana (2026), "A delivery gap in electricity grid expansion"
(Research Square preprint, doi:10.21203/rs.3.rs-10550866/v1), into the German regulator's register of grid
projects (https://www.netzausbau.de/Vorhaben/uebersicht/report/de.html, read in November 2026).

## Result

55 investments, hand-coded in `data/mapping.csv` and counted by code.

| Outcome in the national register | Investments |
|---|---|
| In operation | 9 |
| Partly built, under construction or approved | 17 |
| In or before permitting | 7 |
| Removed from the federal law | 2 |
| No matching register entry | 3 |
| Offshore link, register reports these only in aggregate | 16 |
| Not a German asset (Latvia to Sweden, German label in the panel) | 1 |

Of the 38 onshore investments that can be traced, **33 are alive in the national process and 26 are in
operation or at an advanced stage**. Only 2 are recorded as removed by law, and 3 could not be found. Wahle
to Mecklar is the clearest case: the register states "Die Leitung ist seit 2024 in Betrieb", while the panel
codes both of its investment IDs as cancelled, because the investment left the plan with an expected date
after the next report.

Five lines appear under two investment IDs, both coded as cancelled, so the 33 investments are 28 distinct
lines. Ranking only the mappings of high confidence gives 27 investments alive.

## How to read it

This does not show that the panel is wrong. Within the TYNDP, these investments did leave the plan, and the
authors' rule measures exactly that. It shows that leaving the European plan and abandoning the line are
different events, at least in Germany. Exit from the plan is therefore not, on its own, evidence that a
promoter let an option expire.

Limits:
- Germany only, and German federal law gives lines a legal basis of their own, so other countries can differ.
- One person's coding from project names and nodes. Register entries are often larger than a TYNDP investment.
  Six mappings are of medium or low confidence, mainly early HVDC concepts linked to later projects.
- The reasons for each exit from the plan were not examined.
- The register shows the state in 2026. It does not show whether a line came late or changed its scope.

## Run

`python scripts/run.py`, `pytest`. Inputs in `data/`: `de_cancelled.csv` from the panel at
https://github.com/damianoalessi/transmission-timeline (MIT License, `Results/07.xlsx`), `registry.csv` parsed
from the register pages and `mapping.csv` with the coding.

Code: MIT licence. Data keep the licences of their sources.
