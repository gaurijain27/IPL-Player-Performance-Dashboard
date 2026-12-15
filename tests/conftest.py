"""Shared pytest configuration and small fixtures for IPL dashboard tests."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


@pytest.fixture()
def sample_matches_raw() -> pd.DataFrame:
    """Small raw matches DataFrame exercising normalization, nulls, and duplicates."""
    row_1 = {
        "id": 1001,
        "season": "2007/08",
        "city": "Bangalore",
        "date": "2008-04-18",
        "match_type": "League",
        "player_of_match": "NA Saini",
        "venue": "M Chinnaswamy Stadium",
        "team1": "Royal Challengers Bangalore",
        "team2": "Delhi Daredevils",
        "toss_winner": "Delhi Daredevils",
        "toss_decision": "field",
        "winner": "Royal Challengers Bangalore",
        "result": "runs",
        "result_margin": 10.0,
        "target_runs": 180.0,
        "target_overs": 20.0,
        "super_over": "N",
        "method": np.nan,
        "umpire1": "Umpire A",
        "umpire2": "Umpire B",
    }
    row_2 = {
        "id": 1002,
        "season": "2020/21",
        "city": np.nan,
        "date": "2020-10-10",
        "match_type": "League",
        "player_of_match": np.nan,
        "venue": "Dubai International Cricket Stadium",
        "team1": "Kings XI Punjab",
        "team2": "Rising Pune Supergiants",
        "toss_winner": "Kings XI Punjab",
        "toss_decision": "bat",
        "winner": np.nan,
        "result": "no result",
        "result_margin": np.nan,
        "target_runs": np.nan,
        "target_overs": np.nan,
        "super_over": "N",
        "method": np.nan,
        "umpire1": "Umpire C",
        "umpire2": "Umpire D",
    }
    # Include an exact duplicate of row_1 to test deduplication
    return pd.DataFrame([row_1, row_2, row_1.copy()])


@pytest.fixture()
def sample_deliveries_raw() -> pd.DataFrame:
    """Small raw deliveries DataFrame exercising team/player aliases, whitespace, and orphans."""
    base = {
        "match_id": 1001,
        "inning": 1,
        "batting_team": " Royal Challengers Bangalore ",
        "bowling_team": "Delhi Daredevils",
        "over": 0,
        "ball": 1,
        "batter": "V Kohli",
        "bowler": "NA Saini",
        "non_striker": "N Saini",
        "batsman_runs": 4,
        "extra_runs": 0,
        "total_runs": 4,
        "extras_type": np.nan,
        "is_wicket": 0,
        "player_dismissed": np.nan,
        "dismissal_kind": np.nan,
        "fielder": np.nan,
    }
    orphan = dict(base, match_id=9999, over=0, ball=2)
    return pd.DataFrame([base, base.copy(), orphan])


@pytest.fixture()
def sample_cricket_rules_deliveries() -> pd.DataFrame:
    """Fixture covering Super Overs, extras, and dismissal exclusions."""
    rows = [
        # 1. Legal ball, 4 runs
        {
            "match_id": 1, "inning": 1, "batting_team": "T1", "bowling_team": "T2",
            "over": 0, "ball": 1, "batter": "Batter A", "bowler": "Bowler X",
            "non_striker": "Batter B", "batsman_runs": 4, "extra_runs": 0,
            "total_runs": 4, "extras_type": np.nan, "is_wicket": 0,
            "player_dismissed": np.nan, "dismissal_kind": np.nan, "fielder": np.nan,
        },
        # 2. Wide (2 runs): excluded from balls_faced & legal_balls, 2 runs charged to Bowler X
        {
            "match_id": 1, "inning": 1, "batting_team": "T1", "bowling_team": "T2",
            "over": 0, "ball": 2, "batter": "Batter A", "bowler": "Bowler X",
            "non_striker": "Batter B", "batsman_runs": 0, "extra_runs": 2,
            "total_runs": 2, "extras_type": "wides", "is_wicket": 0,
            "player_dismissed": np.nan, "dismissal_kind": np.nan, "fielder": np.nan,
        },
        # 3. No-ball with extra_runs=5 (1 nb + 4 byes) and 6 batsman_runs:
        #    batter gets 6 runs, 1 ball_faced, 1 six; bowler gets 0 legal_balls, 6+1=7 runs
        {
            "match_id": 1, "inning": 1, "batting_team": "T1", "bowling_team": "T2",
            "over": 0, "ball": 3, "batter": "Batter A", "bowler": "Bowler X",
            "non_striker": "Batter B", "batsman_runs": 6, "extra_runs": 5,
            "total_runs": 11, "extras_type": "noballs", "is_wicket": 0,
            "player_dismissed": np.nan, "dismissal_kind": np.nan, "fielder": np.nan,
        },
        # 4. Leg-bye (1 run): legal ball, 1 ball faced, 0 bowler runs
        {
            "match_id": 1, "inning": 1, "batting_team": "T1", "bowling_team": "T2",
            "over": 0, "ball": 4, "batter": "Batter A", "bowler": "Bowler X",
            "non_striker": "Batter B", "batsman_runs": 0, "extra_runs": 1,
            "total_runs": 1, "extras_type": "legbyes", "is_wicket": 0,
            "player_dismissed": np.nan, "dismissal_kind": np.nan, "fielder": np.nan,
        },
        # 5. Penalty (5 runs): legal ball, 1 ball faced, 0 bowler runs
        {
            "match_id": 1, "inning": 1, "batting_team": "T1", "bowling_team": "T2",
            "over": 0, "ball": 5, "batter": "Batter A", "bowler": "Bowler X",
            "non_striker": "Batter B", "batsman_runs": 0, "extra_runs": 5,
            "total_runs": 5, "extras_type": "penalty", "is_wicket": 0,
            "player_dismissed": np.nan, "dismissal_kind": np.nan, "fielder": np.nan,
        },
        # 6. Retired hurt on Batter A: NOT a dismissal for batter or bowler
        {
            "match_id": 1, "inning": 1, "batting_team": "T1", "bowling_team": "T2",
            "over": 0, "ball": 6, "batter": "Batter A", "bowler": "Bowler X",
            "non_striker": "Batter B", "batsman_runs": 0, "extra_runs": 0,
            "total_runs": 0, "extras_type": np.nan, "is_wicket": 1,
            "player_dismissed": "Batter A", "dismissal_kind": "retired hurt", "fielder": np.nan,
        },
        # 7. Non-striker run-out on Batter B (never faced a ball -> 0 balls_faced, strike_rate=NaN)
        #    Counts as dismissal for Batter B, NOT a wicket for Bowler Y
        {
            "match_id": 1, "inning": 1, "batting_team": "T1", "bowling_team": "T2",
            "over": 1, "ball": 1, "batter": "Batter C", "bowler": "Bowler Y",
            "non_striker": "Batter B", "batsman_runs": 1, "extra_runs": 0,
            "total_runs": 1, "extras_type": np.nan, "is_wicket": 1,
            "player_dismissed": "Batter B", "dismissal_kind": "run out", "fielder": "F1",
        },
        # 8. Bowled on Batter C: counts for both batter dismissal and Bowler Y wicket
        {
            "match_id": 1, "inning": 1, "batting_team": "T1", "bowling_team": "T2",
            "over": 1, "ball": 2, "batter": "Batter C", "bowler": "Bowler Y",
            "non_striker": "Batter D", "batsman_runs": 0, "extra_runs": 0,
            "total_runs": 0, "extras_type": np.nan, "is_wicket": 1,
            "player_dismissed": "Batter C", "dismissal_kind": "bowled", "fielder": np.nan,
        },
        # 9. Retired out on Batter D (non-striker): batter dismissal=1, bowler wicket=0
        {
            "match_id": 1, "inning": 1, "batting_team": "T1", "bowling_team": "T2",
            "over": 1, "ball": 3, "batter": "Batter E", "bowler": "Bowler Y",
            "non_striker": "Batter D", "batsman_runs": 0, "extra_runs": 0,
            "total_runs": 0, "extras_type": np.nan, "is_wicket": 1,
            "player_dismissed": "Batter D", "dismissal_kind": "retired out", "fielder": np.nan,
        },
        # 10. Obstructing the field on Batter E: batter dismissal=1, bowler wicket=0
        {
            "match_id": 1, "inning": 1, "batting_team": "T1", "bowling_team": "T2",
            "over": 1, "ball": 4, "batter": "Batter E", "bowler": "Bowler Y",
            "non_striker": "Batter F", "batsman_runs": 0, "extra_runs": 0,
            "total_runs": 0, "extras_type": np.nan, "is_wicket": 1,
            "player_dismissed": "Batter E", "dismissal_kind": "obstructing the field", "fielder": np.nan,
        },
        # 11. Super Over (inning=3): MUST be excluded from batting & bowling stats
        {
            "match_id": 1, "inning": 3, "batting_team": "T1", "bowling_team": "T2",
            "over": 0, "ball": 1, "batter": "Batter A", "bowler": "Bowler X",
            "non_striker": "Batter F", "batsman_runs": 6, "extra_runs": 0,
            "total_runs": 6, "extras_type": np.nan, "is_wicket": 1,
            "player_dismissed": "Batter A", "dismissal_kind": "caught", "fielder": "F1",
        },
    ]
    return pd.DataFrame(rows)
