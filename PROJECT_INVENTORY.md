# Project Inventory — IPL Player Performance Dashboard

**Workspace Root:** `C:\Users\Neeraj_pc\Desktop\IPL_Player_Performance_Dashboard`

---

## 1. Folder Structure and Filenames

```text
IPL_Player_Performance_Dashboard/
├── requirements.txt                         (73 bytes)
├── data/
│   ├── raw/
│   │   ├── deliveries.csv                   (27,019,953 bytes)
│   │   └── matches.csv                      (225,266 bytes)
│   └── clean/
│       ├── batting_stats.csv                (30,511 bytes)
│       ├── bowling_stats.csv                (21,012 bytes)
│       ├── deliveries_clean.csv             (25,311,412 bytes)
│       └── matches_clean.csv                (227,199 bytes)
├── docs/                                    (empty)
├── notebooks/
│   └── ipl_analysis.ipynb                   (827,550 bytes)
├── powerbi/
│   ├── dax_measures.dax                     (12,955 bytes)
│   ├── power_query_m.pq                     (9,462 bytes)
│   └── README.md                            (10,906 bytes)
├── reports/
│   └── data_quality_report.md               (5,601 bytes)
├── sql/
│   ├── 01_schema_ddl.sql                    (4,614 bytes)
│   ├── 02_load_data.sql                     (2,662 bytes)
│   ├── 03_views.sql                         (7,676 bytes)
│   ├── 04_analytical_queries.sql            (8,509 bytes)
│   ├── README.md                            (2,823 bytes)
│   └── loader/
│       ├── ipl_batting_stats.ctl            (463 bytes)
│       ├── ipl_bowling_stats.ctl            (443 bytes)
│       ├── ipl_deliveries.ctl               (567 bytes)
│       └── ipl_matches.ctl                  (600 bytes)
├── src/
│   ├── analysis.py                          (8,085 bytes)
│   └── clean_data.py                        (17,741 bytes)
└── tests/                                   (empty)
```

*(Note: [requirements.txt](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/requirements.txt) lists 9 packages: `pandas`, `numpy`, `matplotlib`, `seaborn`, `plotly`, `jupyter`, `ipykernel`, `openpyxl`, `pytest`.)*

---

## 2. Existing Python Scripts and Their Functionality

### [src/clean_data.py](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/src/clean_data.py) (401 lines)
- **Purpose:** Validates and cleans raw CSVs from `data/raw/` without mutating source files or imputing missing values, writes cleaned CSVs to `data/clean/`, and generates [reports/data_quality_report.md](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/reports/data_quality_report.md).
- **Key Components:**
  - Mapping dictionaries: `TEAM_NAME_MAP` (4 franchise renames/spellings), `PLAYER_NAME_MAP` (`NA Saini` → `Navdeep Saini`), `CITY_NAME_MAP` (`Bangalore` → `Bengaluru`), `SEASON_MAP` (`2007/08`→`2008`, `2009/10`→`2010`, `2020/21`→`2020`).
  - `ValidationSummary` dataclass + `validate_raw_data()`: checks exact/key duplicates, ISO date parsing, `match_id` referential integrity, team consistency, run arithmetic, over/ball bounds, `is_wicket` consistency, extras flags, and Super Over counts.
  - `strip_string_columns()`, `apply_mapping()`, `clean_datasets()`: trims whitespace, drops exact duplicates (0 found), normalizes dates/seasons/teams/city/verified player aliases, drops orphaned deliveries (0 found).
  - `missing_summary()`, `format_missing_table()`, `build_quality_report()`, `main()`: generates `matches_clean.csv`, `deliveries_clean.csv`, and `data_quality_report.md`.

### [src/analysis.py](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/src/analysis.py) (252 lines)
- **Purpose:** Computes career IPL batting and bowling statistics from `data/clean/deliveries_clean.csv` and writes `data/clean/batting_stats.csv` and `data/clean/bowling_stats.csv`.
- **Key Components:**
  - `BOWLER_WICKET_KINDS` (`caught`, `bowled`, `lbw`, `caught and bowled`, `stumped`, `hit wicket`) and `ILLEGAL_EXTRA_TYPES` (`wides`, `noballs`).
  - `filter_regular_innings()`: filters `inning` in `{1, 2}` (excludes 161 Super Over deliveries).
  - `compute_batting_stats()`: counts distinct `(match_id, inning)` appearances across `batter`, `non_striker`, and `player_dismissed`; excludes `wides` from `balls_faced`; excludes `retired hurt` from `dismissals`; computes `not_outs`, `highest_score`, `fours`, `sixes`, `average` (`NaN` when `dismissals == 0`), and `strike_rate` (`NaN` when `balls_faced == 0`).
  - `compute_bowling_stats()`: excludes `wides` and `noballs` from `legal_balls`; charges `batsman_runs` + `wides` extras + `min(extra_runs, 1)` on `noballs`; excludes `run out`, `retired hurt`, `retired out`, and `obstructing the field` from `wickets`; sets `economy`, `bowling_average`, and `bowling_strike_rate` to `NaN` on zero denominators.
  - `main()`: reads `deliveries_clean.csv` and exports `batting_stats.csv` and `bowling_stats.csv`.

### Executed Notebook: [notebooks/ipl_analysis.ipynb](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/notebooks/ipl_analysis.ipynb)
- Contains 13 executed code cells (`execution_count` `1`–`13`, 0 errors) and 5 embedded Matplotlib/Seaborn charts covering dataset overview, cleaning summary, top 10 batsmen/bowlers, season-wise Orange/Purple Cap leaders (`2008`–`2024`), team-wise performance, player comparisons, and verified insights.

---

## 3. Dataset Filenames, Columns, and Row Counts

| File | Rows | Columns | Column Names |
| --- | ---: | ---: | --- |
| [data/raw/matches.csv](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/data/raw/matches.csv) | 1,095 | 20 | `id`, `season`, `city`, `date`, `match_type`, `player_of_match`, `venue`, `team1`, `team2`, `toss_winner`, `toss_decision`, `winner`, `result`, `result_margin`, `target_runs`, `target_overs`, `super_over`, `method`, `umpire1`, `umpire2` |
| [data/raw/deliveries.csv](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/data/raw/deliveries.csv) | 260,920 | 17 | `match_id`, `inning`, `batting_team`, `bowling_team`, `over`, `ball`, `batter`, `bowler`, `non_striker`, `batsman_runs`, `extra_runs`, `total_runs`, `extras_type`, `is_wicket`, `player_dismissed`, `dismissal_kind`, `fielder` |
| [data/clean/matches_clean.csv](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/data/clean/matches_clean.csv) | 1,095 | 20 | Same 20 columns as `matches.csv` (`season` normalized to `int` `2008`–`2024`; standardized `team1`, `team2`, `toss_winner`, `winner`, `city`) |
| [data/clean/deliveries_clean.csv](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/data/clean/deliveries_clean.csv) | 260,920 | 17 | Same 17 columns as `deliveries.csv` (standardized `batting_team`, `bowling_team`, and `NA Saini` → `Navdeep Saini`) |
| [data/clean/batting_stats.csv](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/data/clean/batting_stats.csv) | 677 | 11 | `player`, `innings`, `not_outs`, `dismissals`, `runs`, `balls_faced`, `highest_score`, `average`, `strike_rate`, `fours`, `sixes` |
| [data/clean/bowling_stats.csv](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/data/clean/bowling_stats.csv) | 529 | 8 | `player`, `innings`, `wickets`, `legal_balls`, `runs_conceded`, `economy`, `bowling_average`, `bowling_strike_rate` |

---

## 4. SQL Files and Database Schema

### SQL Files (`sql/`)
- [sql/01_schema_ddl.sql](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/sql/01_schema_ddl.sql) — Oracle 12c+ DDL (`VARCHAR2`, `NUMBER`, `DATE`, `CHAR(1)`), constraints, and 4 indexes (`idx_matches_season`, `idx_deliveries_batter`, `idx_deliveries_bowler`, `idx_deliveries_dismissed`).
- [sql/02_load_data.sql](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/sql/02_load_data.sql) — SQL\*Loader / SQLcl load instructions and post-load row-count, season-range, and FK integrity checks.
- `sql/loader/` — 4 SQL\*Loader control files: [ipl_matches.ctl](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/sql/loader/ipl_matches.ctl), [ipl_deliveries.ctl](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/sql/loader/ipl_deliveries.ctl), [ipl_batting_stats.ctl](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/sql/loader/ipl_batting_stats.ctl), [ipl_bowling_stats.ctl](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/sql/loader/ipl_bowling_stats.ctl).
- [sql/03_views.sql](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/sql/03_views.sql) — 4 analytical views (`CREATE OR REPLACE VIEW`).
- [sql/04_analytical_queries.sql](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/sql/04_analytical_queries.sql) — Queries for Top 10 batsmen/bowlers, season-wise `RANK`/`DENSE_RANK` rankings, `FULL OUTER JOIN` + `CASE` player comparisons, and team-wise aggregates.
- [sql/README.md](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/sql/README.md) — Step-by-step execution guide.

### Oracle Schema Objects
- **Tables:**
  1. `ipl_matches` — PK: `match_id` (mapped from CSV `id`; CSV `date` mapped to `match_date`); CHECKs on `super_over` and `toss_decision`.
  2. `ipl_deliveries` — PK: `(match_id, inning, over_no, ball)` (CSV `over` mapped to `over_no`); FK: `match_id` → `ipl_matches(match_id)`; CHECKs on `inning`, `over_no`, `ball`, `is_wicket`.
  3. `ipl_batting_stats` — PK: `player`.
  4. `ipl_bowling_stats` — PK: `player`.
- **Views:**
  1. `vw_regular_deliveries` — Joins `ipl_deliveries` and `ipl_matches` (`inning IN (1, 2)`), adding `is_ball_faced`, `is_legal_ball`, `bowler_runs_conceded`, and `is_bowler_wicket`.
  2. `vw_season_batting_summary` — Per-season batting metrics with `season_run_rank` (`RANK`) and `season_run_dense_rank` (`DENSE_RANK`).
  3. `vw_season_bowling_summary` — Per-season bowling metrics with `season_wicket_rank` (`RANK`) and `season_wicket_dense_rank` (`DENSE_RANK`).
  4. `vw_team_performance` — Franchise matches, wins, no-results, losses, `win_pct_completed`, and `avg_inning_score`.

*(Execution status: Verified by syntax inspection against Oracle 12c+ SQL rules; not executed against a live Oracle database.)*

---

## 5. Power BI Files, Queries, DAX Measures, and Documentation

### [powerbi/power_query_m.pq](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/powerbi/power_query_m.pq)
- **Parameter:** `ProjectRootPath` (Text).
- **6 Separate Queries (in dependency order):**
  1. `DimMatch` (from `matches_clean.csv`, `id` → `match_id`)
  2. `DimSeason` (distinct sorted `season` from `DimMatch`)
  3. `DimTeam` (distinct sorted `Team` union of `team1`/`team2` from `DimMatch`)
  4. `FactDeliveries` (from `deliveries_clean.csv` + `MatchInningKey`, `IsRegularInning`, `IsBallFaced`, `IsLegalBall`, `BowlerRunsConceded`, `IsBowlerWicket`, `IsDismissalCounted`, `IsFour`, `IsSix`, `OverNumber`)
  5. `DimPlayer` (distinct sorted `Player` union across `batter`, `bowler`, `non_striker`, `player_dismissed`, `fielder`, `player_of_match`)
  6. `DimPlayerCompare` (disconnected copy of `DimPlayer` as `ComparePlayer`)

### [powerbi/dax_measures.dax](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/powerbi/dax_measures.dax) (42 DAX Measures)
- **A. Overview & Match KPIs (6):** `Total Matches`, `Total Deliveries (Regular)`, `Total League Runs`, `Total Dismissals (All Kinds)`, `League Legal Balls`, `League Run Rate`.
- **B. Batting Measures (14):** `Batting Runs`, `Balls Faced`, `Batting Innings` (uses `CROSSFILTER(..., NONE)` + `USERELATIONSHIP`), `Dismissals`, `Not Outs`, `Batting Average`, `Batting Strike Rate`, `Fours`, `Sixes`, `Boundary Runs %`, `Highest Score`, `Fifties`, `Hundreds`, `Batting Runs Rank`.
- **C. Bowling Measures (9):** `Bowling Innings`, `Bowler Wickets`, `Legal Balls Bowled`, `Overs Bowled (Decimal)`, `Runs Conceded` (all isolate active `batter`/`batting_team` via `CROSSFILTER(..., NONE)` + `USERELATIONSHIP`), `Bowling Economy`, `Bowling Average`, `Bowling Strike Rate`, `Bowling Wickets Rank`.
- **D. Team Performance (6):** `Team Match Appearances`, `Team Completed Appearances`, `Team Unique Matches`, `Team Unique Completed Matches`, `Team Wins`, `Team Win %` (uses `TREATAS` on `DimMatch`).
- **E. Player Comparison (7):** `Player 2 Batting Runs`, `Player 2 Batting Average`, `Player 2 Batting Strike Rate`, `Player 2 Bowler Wickets`, `Player 2 Bowling Economy`, `Runs Diff (P1 - P2)`, `Wickets Diff (P1 - P2)`.

### [powerbi/README.md](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/powerbi/README.md)
- Documents the star schema (4 active and 4 inactive `1:*` single-direction relationships), 2 drill-down hierarchies (`season → match_type → venue → match_id` and `inning → OverNumber → ball`), scoring assumptions/exclusions, manual build steps, and the 3-page layout (**Overview**, **Player Analysis**, **Player Comparison**).

*(Execution status: No `.pbix` file exists; M queries and DAX measures were reviewed by inspection and not runtime-tested in Power BI Desktop.)*

---

## 6. Completed Tasks vs. Pending / Unimplemented Work

### Completed
1. Raw dataset inspection (`data/raw/matches.csv`, `data/raw/deliveries.csv`) — raw files preserved unchanged.
2. Project directory scaffolding and `requirements.txt`.
3. Data cleaning script ([src/clean_data.py](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/src/clean_data.py)), cleaned CSVs in `data/clean/`, and [reports/data_quality_report.md](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/reports/data_quality_report.md).
4. Cricket-rule career statistics script ([src/analysis.py](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/src/analysis.py)) producing `batting_stats.csv` and `bowling_stats.csv`.
5. Executed EDA notebook ([notebooks/ipl_analysis.ipynb](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/notebooks/ipl_analysis.ipynb)) with 5 embedded charts.
6. Oracle SQL DDL, SQL\*Loader configs, views, analytical queries, and guide (`sql/`).
7. Power BI star schema specification, Power Query M, DAX measures, and post-review corrections (`powerbi/`).

### Pending / Not Yet Implemented
- `tests/` is empty — no automated `pytest` suite exists for `src/clean_data.py` or `src/analysis.py`.
- `docs/` is empty — no project-level data dictionary, architecture doc, or root `README.md` exists.
- `powerbi/*.pbix` has not been built in Power BI Desktop; M and DAX logic is unverified at runtime.
- `sql/*.sql` scripts have not been executed against an Oracle Database instance.

---

## 7. Missing Files and Implementation Differences

- **Missing Files:**
  - `powerbi/*.pbix` (not created because Power BI Desktop GUI cannot be operated headlessly).
  - `tests/*.py` (empty directory despite `pytest` in `requirements.txt`).
  - `docs/*.md` and root `README.md`.
  - No standalone seasonal player stats CSV in `data/clean/` (seasonal player breakdowns are computed on the fly in `notebooks/ipl_analysis.ipynb` and `sql/03_views.sql`, while `data/clean/` stores career `batting_stats.csv` and `bowling_stats.csv`).
- **Unused Dependencies in `requirements.txt`:** `plotly`, `openpyxl`, and `pytest` are declared in [requirements.txt](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/requirements.txt) but not imported in current scripts or notebooks.
- **Data & Rule Implementation Details:**
  - **Boundary Approximation:** Source `deliveries.csv` has no `non_boundary` flag; `src/analysis.py`, `sql/03_views.sql`, and `powerbi/` treat `batsman_runs == 4` / `6` as fours/sixes.
  - **No-Ball Bowler Extras Cap:** `src/analysis.py`, `sql/03_views.sql`, and `powerbi/` charge `min(extra_runs, 1)` on `noballs` to the bowler (assuming excess runs on the 16 `noballs` rows with `extra_runs > 1` are byes/legbyes).
  - **Super Overs:** Preserved in `deliveries_clean.csv` (`161` rows, `inning` 3–6), excluded from career/seasonal batting and bowling stats (`inning <= 2`).
  - **Oracle Column Renames:** `id` → `match_id`, `date` → `match_date`, and `over` → `over_no` in `sql/` to avoid Oracle reserved/analytic keywords.
  - **Preserved Variants & Nulls:** Raw `venue` string variants and structural nulls (`51` UAE `city` nulls, `5` `no result` `winner`/`player_of_match` nulls, `19` `result_margin` nulls, `3` `target_runs`/`target_overs` nulls, `1,074` `method` nulls) are intentionally preserved without imputation.
