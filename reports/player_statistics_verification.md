# Player Statistics Verification Report

## 1. Scope and Verification Method

- **Inputs Verified:**
  - [deliveries_clean.csv](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/data/clean/deliveries_clean.csv) (`260,920` rows: `260,759` regular-innings rows `inning <= 2`, `161` Super Over rows `inning > 2`)
  - [batting_stats.csv](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/data/clean/batting_stats.csv) (`677` players)
  - [bowling_stats.csv](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/data/clean/bowling_stats.csv) (`529` players)
  - Project logic inspected in [src/analysis.py](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/src/analysis.py), [sql/03_views.sql](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/sql/03_views.sql), and [powerbi/dax_measures.dax](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/powerbi/dax_measures.dax)
- **Method:** An independent pure-Python accumulator (`csv.DictReader`, avoiding Pandas and `src/analysis.py`) recalculated all batting and bowling metrics directly from `deliveries_clean.csv` for all `677` batters and `529` bowlers and compared every player-metric pair against `batting_stats.csv` and `bowling_stats.csv`. No files, scripts, datasets, SQL scripts, or DAX measures were modified.

---

## 2. Population-Level Reconciliation

| Check | Result |
| --- | --- |
| Batter coverage (`batting_stats.csv` vs. `deliveries_clean.csv` regular innings) | **677 / 677** exact match |
| Bowler coverage (`bowling_stats.csv` vs. `deliveries_clean.csv` regular innings) | **529 / 529** exact match |
| Exact integer metric matches (`innings`, `not_outs`, `dismissals`, `runs`, `balls_faced`, `highest_score`, `fours`, `sixes`) | **100% match (0 mismatches)** across 677 batters; total `runs` = `329,798` |
| Exact integer metric matches (`innings`, `wickets`, `legal_balls`, `runs_conceded`) | **100% match (0 mismatches)** across 529 bowlers; total `wickets` = `11,795` |
| Zero-denominator `NaN` handling | `48` batters with `0` dismissals have blank `average`; `4` non-striker-only batters with `0` `balls_faced` have blank `strike_rate`; `78` bowlers with `0` wickets have blank `bowling_average` and `bowling_strike_rate` |
| Floating-point rounding matches (`average`, `strike_rate`, `economy`, `bowling_average`, `bowling_strike_rate`) | Matches `np.round(..., 2)` (half-to-even); **2** `.xx5` ties differ under `ROUND_HALF_UP` and **1** differs under Python built-in `round()` (see Section 5) |

---

## 3. Independent Validation of Selected Players

### Selected Batters (High-Volume & Edge-Case Players)

| Player | Innings | Not Outs | Dismissals | Runs | Balls Faced | HS | Avg | SR | 4s | 6s | Status vs. `batting_stats.csv` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `V Kohli` | 244 | 37 | 207 | 8,004 | 6,065 | 113 | 38.67 | 131.97 | 706 | 273 | Exact match (10 SO runs excluded) |
| `S Dhawan` | 221 | 29 | 192 | 6,769 | 5,324 | 106 | 35.26 | 127.14 | 768 | 153 | Exact match |
| `RG Sharma` | 252 | 29 | 223 | 6,628 | 5,054 | 109 | 29.72 | 131.14 | 599 | 281 | Exact match |
| `DA Warner` | 184 | 22 | 162 | 6,565 | 4,697 | 126 | 40.52 | 139.77 | 663 | 236 | Exact match |
| `MS Dhoni` | 229 | 95 | 134 | 5,243 | 3,812 | 84 | 39.13 | 137.54 | 363 | 252 | Exact match |
| `AB de Villiers` | 170 | 40 | 130 | 5,162 | 3,403 | 133 | 39.71 | 151.69 | 413 | 251 | Exact match |
| `CH Gayle` | 141 | 16 | 125 | 4,965 | 3,333 | 175 | 39.72 | 148.96 | 405 | 357 | Exact match (32 SO runs excluded) |
| `KL Rahul` | 123 | 20 | 103 | 4,683 | 3,479 | 132 | 45.47 | 134.61 | 400 | 187 | Exact match (6 SO runs excluded) |
| `SR Tendulkar` | 78 | 11 | 67 | 2,334 | 1,948 | 100 | 34.84 | 119.82 | 296 | 29 | Exact match (2 `retired hurt` not counted as outs) |
| `YK Pathan` | 154 | 44 | 110 | 3,204 | 2,241 | 100 | 29.13 | 142.97 | 262 | 159 | Exact match (`obstructing the field` counted as out) |
| `R Ashwin` | 94 | 34 | 60 | 800 | 675 | 50 | 13.33 | 118.52 | 61 | 28 | Exact match (`retired out` counted as out) |
| `N Saini` | 10 | 0 | 10 | 140 | 141 | 50 | 14.00 | 99.29 | 16 | 0 | Exact match (kept distinct from `Navdeep Saini`) |
| `Navdeep Saini` | 7 | 3 | 4 | 33 | 37 | 12 | 8.25 | 89.19 | 3 | 0 | Exact match |
| `A Nel` | 1 | 0 | 1 | 0 | 0 | 0 | 0.00 | `NaN` | 0 | 0 | Exact match (non-striker diamond duck; `0` balls) |
| `BW Hilfenhaus` | 1 | 1 | 0 | 0 | 0 | 0 | `NaN` | `NaN` | 0 | 0 | Exact match (non-striker only, `0` dismissals) |

### Selected Bowlers (High-Volume & Edge-Case Players)

| Player | Innings | Wickets | Legal Balls | Runs Conceded | Economy | Bowl Avg | Bowl SR | Status vs. `bowling_stats.csv` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `YS Chahal` | 159 | 205 | 3,521 | 4,602 | 7.84 | 22.45 | 17.18 | Exact match |
| `PP Chawla` | 191 | 192 | 3,850 | 5,108 | 7.96 | 26.60 | 20.05 | Exact match |
| `DJ Bravo` | 158 | 183 | 3,120 | 4,360 | 8.38 | 23.83 | 17.05 | Exact match |
| `B Kumar` | 176 | 181 | 3,910 | 4,929 | 7.56 | 27.23 | 21.60 | Exact match |
| `SP Narine` | 175 | 180 | 4,075 | 4,571 | 6.73 | 25.39 | 22.64 | Exact match (11 SO runs excluded) |
| `R Ashwin` | 208 | 180 | 4,524 | 5,369 | 7.12 | 29.83 | 25.13 | Exact match |
| `SL Malinga` | 122 | 170 | 2,828 | 3,362 | 7.13 | 19.78 | 16.64 | Exact match (2 excess `noballs` extra runs excluded) |
| `JJ Bumrah` | 133 | 165 | 3,053 | 3,714 | 7.30 | 22.51 | 18.50 | Exact match (3 SO wkts & 1 excess `noballs` run excluded) |
| `Navdeep Saini` | 32 | 23 | 658 | 974 | 8.88 | 42.35 | 28.61 | Exact match (includes `NA Saini` from match `1359478`) |
| `Avesh Khan` | 63 | 74 | 1,354 | 2,010 | 8.91 | 27.16 | 18.30 | Exact match (7 non-bowler wickets excluded incl. `retired out` & `obstructing the field`) |
| `WD Parnell` | 26 | 35 | 573 | 702 | 7.35 | 20.06 | 16.37 | Exact match (`YK Pathan` obstructing-the-field excluded) |
| `KK Ahmed` | 57 | 74 | 1,245 | 1,833 | 8.83 | 24.77 | 16.82 | Exact match (`A Mishra` obstructing-the-field excluded) |
| `Mukesh Kumar` | 20 | 24 | 412 | 693 | 10.09 | 28.88 | 17.17 | Exact match (`Atharva Taide` retired-out excluded) |
| `Akash Madhwal` | 13 | 19 | 271 | 440 | 9.74 | 23.16 | 14.26 | Exact match (`B Sai Sudharsan` retired-out excluded) |

---

## 4. Verification of Super Overs, Extras, and Dismissals

1. **Super Overs (`inning > 2`):**
   - `deliveries_clean.csv` contains `161` Super Over deliveries (`266` `batsman_runs`, `286` `total_runs`, `27` `is_wicket`) across `14` tied matches.
   - `src/analysis.py`, `sql/03_views.sql` (`vw_regular_deliveries`), and `powerbi/dax_measures.dax` (`IsRegularInning = 1`) all exclude `inning > 2` consistently. Verified directly: `V Kohli` (`10` SO runs), `KL Rahul` (`6` SO runs), `CH Gayle` (`32` SO runs), `JJ Bumrah` (`3` SO wickets), and `K Rabada` (`3` SO wickets) are excluded from `batting_stats.csv` and `bowling_stats.csv`.

2. **Extras Handling (`260,759` Regular-Innings Deliveries):**
   - `wides` (`8,375` rows, `10,059` `extra_runs`): excluded from `balls_faced` and `legal_balls`; all `extra_runs` charged to `runs_conceded`.
   - `noballs` (`1,065` rows): included in `balls_faced`, excluded from `legal_balls`; `min(extra_runs, 1)` charged to `runs_conceded`. Across `16` deliveries where `extras_type == 'noballs'` and `extra_runs > 1`, `35` excess runs (`51` total `extra_runs` minus `16` 1-run penalties) are excluded from `runs_conceded`.
   - `byes` (`671` rows), `legbyes` (`3,993` rows), and `penalty` (`2` rows = `12` runs): counted as `balls_faced` and `legal_balls`; `0` `extra_runs` charged to `runs_conceded`.

3. **Dismissal Types (`12,923` Regular-Innings `is_wicket == 1` Rows):**
   - **Bowler-Credited (`11,795`):** `caught` (`8,053`), `bowled` (`2,204`), `lbw` (`798`), `caught and bowled` (`367`), `stumped` (`358`), `hit wicket` (`15`). Sum matches `bowling_stats['wickets'].sum() == 11,795`.
   - **Excluded from Bowler Wickets (`1,128`):** `run out` (`1,107`), `retired hurt` (`15`), `retired out` (`3`), `obstructing the field` (`3`).
   - **Batting Dismissals (`12,908`):** Includes all `12,923` wickets except `retired hurt` (`15` events; verified `0` cases where the retired-hurt batter resumed batting later in the same `(match_id, inning)`).

---

## 5. Recorded Discrepancies

Under `src/analysis.py`'s exact definitions (including `np.round(..., 2)` and `min(extra_runs, 1)` on no-balls), **0 calculation errors** were found against `batting_stats.csv` and `bowling_stats.csv`. The only numeric differences arise under **alternative rounding conventions** or **alternative no-ball extra-run attribution**:

### A. Rounding Tie Discrepancies (`.xx5` Half-to-Even vs. Half-Up / Python `round()`)

| Player | Dataset / Metric | Exact Fraction | Expected (Alternative Rule) | Actual (`*.csv`, `np.round`) | Cause |
| --- | --- | --- | --- | --- | --- |
| `SO Hetmyer` | `batting_stats.csv` / `average` | `1243 / 40 = 31.075` | `31.07` (Python built-in `round(1243/40, 2)`) | `31.08` (`ROUND_HALF_UP` & `ROUND_HALF_EVEN`) | IEEE-754 float `31.075` rounds down in CPython `round()`, whereas `np.round` produces `31.08`. |
| `LRPL Taylor` | `batting_stats.csv` / `average` | `1017 / 40 = 25.425` | `25.43` (`Decimal` `ROUND_HALF_UP`) | `25.42` (`ROUND_HALF_EVEN`) | `np.round` uses round-half-to-even (`.425` → `.42`). |
| `Iqbal Abdulla` | `bowling_stats.csv` / `bowling_average` | `1109 / 40 = 27.725` | `27.73` (`Decimal` `ROUND_HALF_UP`) | `27.72` (`ROUND_HALF_EVEN`) | `np.round` uses round-half-to-even (`.725` → `.72`). |

### B. Alternative No-Ball `extra_runs > 1` Attribution (`13` Bowlers)

`src/analysis.py`, `sql/03_views.sql`, and `powerbi/power_query_m.pq` all charge `min(extra_runs, 1)` on `noballs`, assuming extra runs beyond `1` (`35` runs across `16` deliveries) are byes/legbyes off the no-ball. Under an alternative rule charging *all* `extra_runs` on `noballs` to the bowler, the following `13` bowlers differ in `runs_conceded`:

| Player | Metric | Expected (Full `extra_runs` on `noballs`) | Actual (`bowling_stats.csv`, capped at `1`) | Difference |
| --- | --- | ---: | ---: | ---: |
| `SL Malinga` | `runs_conceded` | 3,364 | 3,362 | -2 |
| `JJ Bumrah` | `runs_conceded` | 3,715 | 3,714 | -1 |
| `UT Yadav` | `runs_conceded` | 4,316 | 4,315 | -1 |
| `MM Sharma` | `runs_conceded` | 3,256 | 3,255 | -1 |
| `JA Morkel` | `runs_conceded` | 2,359 | 2,354 | -5 |
| `MA Starc` | `runs_conceded` | 1,137 | 1,136 | -1 |
| `S Sreesanth` | `runs_conceded` | 1,194 | 1,190 | -4 |
| `P Awana` | `runs_conceded` | 1,029 | 1,027 | -2 |
| `SW Tait` | `runs_conceded` | 640 | 635 | -5 |
| `BB Sran` | `runs_conceded` | 757 | 753 | -4 |
| `CRD Fernando` | `runs_conceded` | 298 | 294 | -4 |
| `CR Brathwaite` | `runs_conceded` | 379 | 375 | -4 |
| `B Akhil` | `runs_conceded` | 242 | 241 | -1 |

---

## 6. Documented Ambiguities & Scope Notes

1. **Boundary Approximation (`4`s and `6`s):** `deliveries_clean.csv` has no `non_boundary` indicator column, so `fours` and `sixes` count all deliveries with `batsman_runs == 4` or `6`. Rare all-run fours or overthrow fours/sixes cannot be separated from boundaries.
2. **Non-Striker-Only Appearances (`327` Innings):** `deliveries_clean.csv` has `16,515` striker `(match_id, inning, player)` appearances and `327` additional appearances where a player appeared only as `non_striker` (`0` balls faced in that innings). Project rules count all `16,842` appearances in `innings` and `not_outs`, leaving `4` career-non-striker-only players (`A Nel`, `BW Hilfenhaus`, `C Ganapathy`, `TP Sudhindra`) with `balls_faced == 0` and `strike_rate == NaN`.
3. **No-Ball Extra Runs > 1 (`16` Deliveries):** Because flat Cricsheet CSVs combine no-ball penalties and byes/legbyes off a no-ball into `extra_runs`, capping `noballs` bowler extras at `1` assumes no multi-run no-ball penalties occurred.
4. **Penalty Deliveries (`2` Rows):** Match `335988` (`extra_runs == 5`) and match `729309` (`extra_runs == 7`) are counted as legal balls faced/bowled with `0` runs charged to the bowler, consistent with cricket penalty-run scoring.
5. **Player Name Disambiguation:** `NA Saini` (`15` deliveries in `2023` RR match `1359478`) was standardized to `Navdeep Saini` during cleaning, while `N Saini` (`2012` KXIP) was kept separate.
6. **SQL & Power BI Verification Boundary:** [sql/03_views.sql](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/sql/03_views.sql) and [powerbi/dax_measures.dax](file:///c:/Users/Neeraj_pc/Desktop/IPL_Player_Performance_Dashboard/powerbi/dax_measures.dax) implement the same cricket rules by inspection (`inning <= 2`, `retired hurt` exclusion, `BOWLER_WICKET_KINDS`, `min(extra_runs, 1)`), but neither Oracle SQL nor Power BI DAX was executed against a live database/model in this verification.
