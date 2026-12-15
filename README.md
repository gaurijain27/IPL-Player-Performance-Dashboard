# IPL Player Performance Dashboard (2008–2024)

An end-to-end Indian Premier League (IPL) cricket analytics project covering raw data validation and cleaning, cricket-rule batting and bowling statistics, exploratory data analysis, Oracle SQL schema and analytical queries, automated `pytest` tests, and a Power BI star-schema dashboard.

---

## 1. Project Overview & Objectives

- **Goal:** Transform ball-by-ball IPL match data (`2008`–`2024`) into accurate, reproducible player and team performance metrics for exploratory analysis, relational querying, and interactive Power BI reporting.
- **Key Objectives:**
  - Validate raw match and delivery CSVs without altering source files or inventing missing values.
  - Standardize franchise renames, split-year season labels, city spelling, and verified player aliases.
  - Compute career batting and bowling leaderboards using cricket scoring rules (excluding Super Overs, crediting only bowler-earned wickets, and handling extras and zero denominators honestly).
  - Provide Oracle-compatible DDL, SQL\*Loader configs, views, and analytical queries.
  - Provide a Power BI star schema, Power Query M transformations, DAX measure library, and 3-page dashboard design.

---

## 2. Dataset Source & Scope

Raw input files reside unchanged in `data/raw/`:

| File | Rows | Columns | Coverage |
| --- | ---: | ---: | --- |
| [data/raw/matches.csv](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/data/raw/matches.csv) | 1,095 | 20 | `2008-04-18` to `2024-05-26` (17 seasons, 15 standardized franchises) |
| [data/raw/deliveries.csv](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/data/raw/deliveries.csv) | 260,920 | 17 | `260,759` regular-innings balls (`inning` 1–2) + `161` Super Over balls (`inning` 3–6 across 14 tied matches) |

---

## 3. Technologies Used

- **Python:** `pandas`, `numpy`, `matplotlib`, `seaborn`, `jupyter`, `ipykernel`, `pytest` (see [requirements.txt](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/requirements.txt); `plotly` and `openpyxl` are also listed for optional extensions)
- **Database / SQL:** Oracle Database SQL (12c / 19c / 21c / 23ai syntax) and Oracle SQL\*Loader
- **BI & Visualization:** Power BI Desktop, Power Query M, DAX

---

## 4. Project Structure

```text
IPL_Player_Performance_Dashboard/
├── IPL_Player_Performance_Dashboard.pbix
├── PROJECT_INVENTORY.md
├── README.md
├── requirements.txt
├── data/
│   ├── raw/
│   │   ├── deliveries.csv
│   │   └── matches.csv
│   └── clean/
│       ├── batting_stats.csv
│       ├── bowling_stats.csv
│       ├── deliveries_clean.csv
│       └── matches_clean.csv
├── docs/                                    (currently empty)
├── notebooks/
│   └── ipl_analysis.ipynb
├── powerbi/
│   ├── dax_measures.dax
│   ├── power_query_m.pq
│   └── README.md
├── reports/
│   ├── data_quality_report.md
│   └── player_statistics_verification.md
├── sql/
│   ├── 01_schema_ddl.sql
│   ├── 02_load_data.sql
│   ├── 03_views.sql
│   ├── 04_analytical_queries.sql
│   ├── README.md
│   └── loader/
│       ├── ipl_batting_stats.ctl
│       ├── ipl_bowling_stats.ctl
│       ├── ipl_deliveries.ctl
│       └── ipl_matches.ctl
├── src/
│   ├── analysis.py
│   └── clean_data.py
└── tests/
    ├── conftest.py
    ├── test_analysis.py
    ├── test_clean_data.py
    └── test_datasets.py
```

---

## 5. Data Cleaning Workflow

Implemented in [src/clean_data.py](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/src/clean_data.py):

- **Validation Checks:** Checks exact/key duplicates (`0` found), ISO `YYYY-MM-DD` dates (`0` invalid), `match_id` referential integrity (`0` orphans), team consistency, run arithmetic (`batsman_runs + extra_runs == total_runs`), over/ball bounds, `is_wicket` vs. dismissal fields, and Super Over counts.
- **Standardizations Applied:**
  - **Seasons (`str` → `int`):** `2007/08` → `2008`, `2009/10` → `2010`, `2020/21` → `2020` (verified against match `date` years).
  - **Teams:** `Rising Pune Supergiants` → `Rising Pune Supergiant`, `Delhi Daredevils` → `Delhi Capitals`, `Kings XI Punjab` → `Punjab Kings`, `Royal Challengers Bangalore` → `Royal Challengers Bengaluru`.
  - **City:** `Bangalore` → `Bengaluru`.
  - **Players:** Verified alias `NA Saini` → `Navdeep Saini` (15 deliveries in 2023 RR); distinct homonyms such as `N Saini` (2012 KXIP) are preserved separately.
- **Preserved Nulls:** Structural nulls (`51` UAE matches missing `city`, `5` `no result` matches missing `winner`/`player_of_match`, `19` missing `result_margin`, `3` missing `target_runs`/`target_overs`, `1,074` missing `method`) are preserved without imputation.
- **Outputs:** [data/clean/matches_clean.csv](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/data/clean/matches_clean.csv) (`1,095` rows), [data/clean/deliveries_clean.csv](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/data/clean/deliveries_clean.csv) (`260,920` rows), and [reports/data_quality_report.md](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/reports/data_quality_report.md).

---

## 6. Python Analysis & Verification

- **[src/analysis.py](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/src/analysis.py):**
  - Filters regular innings (`inning <= 2`, excluding 161 Super Over balls).
  - **Batting ([data/clean/batting_stats.csv](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/data/clean/batting_stats.csv), `677` players):** `innings` (distinct `(match_id, inning)` across `batter`, `non_striker`, `player_dismissed`), `not_outs`, `dismissals` (excludes `retired hurt`), `runs`, `balls_faced` (excludes `wides`, includes `noballs`), `highest_score`, `average` (`NaN` if `dismissals == 0`), `strike_rate` (`NaN` if `balls_faced == 0`), `fours`, `sixes`.
  - **Bowling ([data/clean/bowling_stats.csv](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/data/clean/bowling_stats.csv), `529` players):** `innings`, `wickets` (`caught`, `bowled`, `lbw`, `caught and bowled`, `stumped`, `hit wicket`; excludes `run out`, `retired hurt`, `retired out`, `obstructing the field`), `legal_balls` (excludes `wides`, `noballs`), `runs_conceded` (`batsman_runs` + `wides` extras + `min(extra_runs, 1)` on `noballs`), `economy`, `bowling_average`, `bowling_strike_rate` (`NaN` on zero denominators).
- **[notebooks/ipl_analysis.ipynb](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/notebooks/ipl_analysis.ipynb):** Executed notebook (`13` code cells, `0` errors, `5` Matplotlib/Seaborn charts) covering dataset overview, cleaning summary, top 10 batsmen/bowlers, season-wise Orange/Purple Cap leaders (`2008`–`2024`), team win rates, and player comparisons.
- **[reports/player_statistics_verification.md](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/reports/player_statistics_verification.md):** Independent pure-Python verification reconciling all `677` batters (`329,798` runs) and `529` bowlers (`11,795` wickets) against `deliveries_clean.csv`.
- **Tests (`tests/`):** Unit and integration tests in [conftest.py](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/tests/conftest.py), [test_clean_data.py](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/tests/test_clean_data.py), [test_analysis.py](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/tests/test_analysis.py), and [test_datasets.py](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/tests/test_datasets.py). *(Syntax-checked with `py_compile`; `pytest` was not installed in the workspace Python environment during verification, so the suite has not yet been executed via `pytest`.)*

---

## 7. Oracle SQL Implementation

Located in `sql/` (see [sql/README.md](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/sql/README.md)):

- **[sql/01_schema_ddl.sql](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/sql/01_schema_ddl.sql):** Creates `ipl_matches` (PK: `match_id`, `date` mapped to `match_date`), `ipl_deliveries` (PK: `(match_id, inning, over_no, ball)`, FK: `match_id` → `ipl_matches(match_id)`, `over` mapped to `over_no`), `ipl_batting_stats` (PK: `player`), `ipl_bowling_stats` (PK: `player`), `CHECK` constraints, and indexes.
- **[sql/02_load_data.sql](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/sql/02_load_data.sql) & `sql/loader/*.ctl`:** SQL\*Loader control files and post-load row/FK validation queries.
- **[sql/03_views.sql](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/sql/03_views.sql):** Views `vw_regular_deliveries`, `vw_season_batting_summary`, `vw_season_bowling_summary`, and `vw_team_performance` using `JOIN`, `GROUP BY`, `CASE`, `RANK()`, and `DENSE_RANK()`.
- **[sql/04_analytical_queries.sql](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/sql/04_analytical_queries.sql):** Top 10 batsmen/bowlers, season-wise rankings, `FULL OUTER JOIN` + `CASE` player comparisons, and team-wise aggregates.

> **Verification Status:** The Oracle SQL scripts were validated by syntax inspection against Oracle 12c+ SQL rules and cleaned CSV schemas; they have **not** been executed against a live Oracle Database instance in this environment.

---

## 8. Power BI Data Model & Dashboard Features

Files in `powerbi/` (plus [IPL_Player_Performance_Dashboard.pbix](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/IPL_Player_Performance_Dashboard.pbix)):

- **Power Query M ([powerbi/power_query_m.pq](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/powerbi/power_query_m.pq)):** Uses a `ProjectRootPath` Text parameter and 6 separate queries in dependency order:
  1. `DimMatch` (from `matches_clean.csv`, `id` → `match_id`)
  2. `DimSeason` (distinct sorted `season` from `DimMatch`)
  3. `DimTeam` (distinct sorted `Team` union of `team1`/`team2`)
  4. `FactDeliveries` (from `deliveries_clean.csv` + `MatchInningKey`, `IsRegularInning`, `IsBallFaced`, `IsLegalBall`, `BowlerRunsConceded`, `IsBowlerWicket`, `IsDismissalCounted`, `IsFour`, `IsSix`, `OverNumber`)
  5. `DimPlayer` (distinct sorted `Player` union across `batter`, `bowler`, `non_striker`, `player_dismissed`, `fielder`, `player_of_match`)
  6. `DimPlayerCompare` (disconnected copy of `DimPlayer` as `ComparePlayer`)
- **Star Schema Relationships ([powerbi/README.md](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/powerbi/README.md)):**
  - Active (`1:*`, Single): `DimSeason[season] → DimMatch[season]`, `DimMatch[match_id] → FactDeliveries[match_id]`, `DimTeam[Team] → FactDeliveries[batting_team]`, `DimPlayer[Player] → FactDeliveries[batter]`.
  - Inactive (`1:*`, Single): `DimTeam[Team] → FactDeliveries[bowling_team]`, `DimPlayer[Player] → FactDeliveries[bowler]`, `DimPlayer[Player] → FactDeliveries[player_dismissed]`, `DimPlayer[Player] → FactDeliveries[non_striker]`.
  - Hierarchies: **Tournament** (`season → match_type → venue → match_id`) and **Innings Phase** (`inning → OverNumber → ball`).
- **DAX Measures ([powerbi/dax_measures.dax](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/powerbi/dax_measures.dax), 42 measures across 5 groups):**
  - *Overview & Match KPIs (6):* `Total Matches`, `Total Deliveries (Regular)`, `Total League Runs`, `Total Dismissals (All Kinds)`, `League Legal Balls`, `League Run Rate`.
  - *Batting (14):* `Batting Runs`, `Balls Faced`, `Batting Innings` (uses `CROSSFILTER(..., NONE)` + `USERELATIONSHIP`), `Dismissals`, `Not Outs`, `Batting Average`, `Batting Strike Rate`, `Fours`, `Sixes`, `Boundary Runs %`, `Highest Score`, `Fifties`, `Hundreds`, `Batting Runs Rank`.
  - *Bowling (9):* `Bowling Innings`, `Bowler Wickets`, `Legal Balls Bowled`, `Overs Bowled (Decimal)`, `Runs Conceded` (all isolate active `batter`/`batting_team` via `CROSSFILTER(..., NONE)` + `USERELATIONSHIP`), `Bowling Economy`, `Bowling Average`, `Bowling Strike Rate`, `Bowling Wickets Rank`.
  - *Team Performance (6):* `Team Match Appearances`, `Team Completed Appearances`, `Team Unique Matches`, `Team Unique Completed Matches`, `Team Wins`, `Team Win %` (via `TREATAS` on `DimMatch`).
  - *Player Comparison (7):* `Player 2 Batting Runs`, `Player 2 Batting Average`, `Player 2 Batting Strike Rate`, `Player 2 Bowler Wickets`, `Player 2 Bowling Economy`, `Runs Diff (P1 - P2)`, `Wickets Diff (P1 - P2)` (guarded by `ISFILTERED`).
- **3-Page Dashboard Design:**
  1. **Overview:** League KPIs, Top 10 Run Scorers, Top 10 Wicket Takers, Season Scoring & Run Rate trend (with Tournament drill-down), Team Win % leaderboard.
  2. **Player Analysis:** Individual batting & bowling KPIs, season-wise batting/bowling trajectories, over-by-over drill-down, season breakdown matrix.
  3. **Player Comparison:** Multi-player matrix, batting/bowling efficiency scatter plots, season-by-season comparison line chart, and 2-player Head-to-Head KPI delta cards.

> **Verification Status:** `powerbi/power_query_m.pq` and `powerbi/dax_measures.dax` were reviewed by inspection only and have **not** been runtime-tested inside Power BI Desktop or DAX Studio from this environment.

---

## 9. Setup & Execution Instructions

Run all commands from the project root (`IPL_Player_Performance_Dashboard`):

### Python Environment
```powershell
pip install -r requirements.txt
```

### Data Cleaning & Statistics
```powershell
python src/clean_data.py
python src/analysis.py
```

### Jupyter Notebook
```powershell
python -m nbconvert --to notebook --execute --inplace notebooks/ipl_analysis.ipynb
```

### Automated Tests
```powershell
python -m pytest -v
```

### Oracle SQL Scripts
```sql
@sql/01_schema_ddl.sql
```
Load CSVs in order (`ipl_matches` before `ipl_deliveries` for the foreign key):
```bash
sqlldr userid=<user>/<password>@<tns_alias> control=sql/loader/ipl_matches.ctl       log=sql/loader/ipl_matches.log
sqlldr userid=<user>/<password>@<tns_alias> control=sql/loader/ipl_deliveries.ctl    log=sql/loader/ipl_deliveries.log
sqlldr userid=<user>/<password>@<tns_alias> control=sql/loader/ipl_batting_stats.ctl log=sql/loader/ipl_batting_stats.log
sqlldr userid=<user>/<password>@<tns_alias> control=sql/loader/ipl_bowling_stats.ctl log=sql/loader/ipl_bowling_stats.log
```
Then run verification, views, and analytical queries:
```sql
@sql/02_load_data.sql
@sql/03_views.sql
@sql/04_analytical_queries.sql
```

---

## 10. Known Limitations & Future Improvements

### Known Limitations
- **Boundary Approximation:** `deliveries.csv` lacks an explicit `non_boundary` flag, so `Fours` and `Sixes` treat all `batsman_runs == 4` or `6` as boundaries.
- **No-Ball Extra Runs > 1:** `16` regular-innings `noballs` rows have `extra_runs > 1` (`35` excess runs); `src/analysis.py`, `sql/03_views.sql`, and `powerbi/power_query_m.pq` cap bowler no-ball penalties at `1` (`min(extra_runs, 1)`), assuming excess runs are byes/legbyes.
- **Rounding Ties:** `src/analysis.py` uses `np.round(..., 2)` (half-to-even), producing `0.01` differences vs. `ROUND_HALF_UP` on `.xx5` ties (`LRPL Taylor` `25.42` vs. `25.43`; `Iqbal Abdulla` `27.72` vs. `27.73`).
- **Untested Runtimes:** Oracle SQL scripts, Power BI M/DAX measures, and `pytest` execution (due to missing `pytest` in the local Python environment) have not been executed end-to-end against their respective runtimes.
- **Empty `docs/` Directory:** No supplementary documentation files exist in `docs/`.

### Possible Future Improvements
- Install `pytest` and run `python -m pytest -v` in CI to validate code and data invariants automatically.
- Execute `sql/` scripts against an Oracle Database instance and `powerbi/` measures inside `IPL_Player_Performance_Dashboard.pbix` / DAX Studio to verify runtime behavior.
- Export a pre-aggregated `season_player_stats.csv` in `data/clean/` if lightweight BI/API consumption without ball-level aggregation is needed.
- Canonicalize raw `venue` string variants (e.g., `M Chinnaswamy Stadium` vs. `M.Chinnaswamy Stadium`) in `src/clean_data.py` if venue-level reporting is added.
