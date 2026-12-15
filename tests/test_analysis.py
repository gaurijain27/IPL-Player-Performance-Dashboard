"""Unit tests for src/analysis.py cricket scoring and aggregation rules."""

from __future__ import annotations

import math

import pandas as pd

from src.analysis import (
    compute_batting_stats,
    compute_bowling_stats,
    filter_regular_innings,
)


def test_filter_regular_innings_excludes_super_overs(
    sample_cricket_rules_deliveries: pd.DataFrame,
) -> None:
    reg = filter_regular_innings(sample_cricket_rules_deliveries)
    assert len(reg) == 10
    assert set(reg["inning"]) == {1}


def test_compute_batting_stats_rules(
    sample_cricket_rules_deliveries: pd.DataFrame,
) -> None:
    bat = compute_batting_stats(sample_cricket_rules_deliveries).set_index("player")

    # Batter A: 10 runs (4 + 6 off noball), 4 balls faced (wide excluded, noball/legbye/penalty included),
    # retired hurt -> 0 dismissals, 1 not-out, average=NaN, SR=250.0, 1 four, 1 six; SO 6 runs excluded
    a = bat.loc["Batter A"]
    assert a["innings"] == 1
    assert a["dismissals"] == 0
    assert a["not_outs"] == 1
    assert a["runs"] == 10
    assert a["balls_faced"] == 4
    assert a["highest_score"] == 10
    assert a["fours"] == 1
    assert a["sixes"] == 1
    assert math.isnan(a["average"])
    assert a["strike_rate"] == 250.0

    # Batter B: non-striker run out with 0 balls faced -> innings=1, dismissals=1, average=0.0, SR=NaN
    b = bat.loc["Batter B"]
    assert b["innings"] == 1
    assert b["dismissals"] == 1
    assert b["not_outs"] == 0
    assert b["runs"] == 0
    assert b["balls_faced"] == 0
    assert b["average"] == 0.0
    assert math.isnan(b["strike_rate"])

    # Batter D (retired out) & Batter E (obstructing the field) count as dismissals
    assert bat.loc["Batter D", "dismissals"] == 1
    assert bat.loc["Batter E", "dismissals"] == 1
    # Batter F appeared only as non-striker and was not dismissed -> 1 innings, 1 not out
    assert bat.loc["Batter F", "innings"] == 1
    assert bat.loc["Batter F", "not_outs"] == 1


def test_compute_bowling_stats_rules(
    sample_cricket_rules_deliveries: pd.DataFrame,
) -> None:
    bowl = compute_bowling_stats(sample_cricket_rules_deliveries).set_index("player")

    # Bowler X: 4 legal balls (wide and noball excluded; legbye and penalty included)
    # Runs conceded: 4 (legal) + 2 (wide) + 7 (6 bat + 1 nb cap) + 0 (legbye) + 0 (penalty) + 0 = 13
    # Wickets: 0 (retired hurt excluded; Super Over caught excluded) -> avg & SR are NaN
    x = bowl.loc["Bowler X"]
    assert x["innings"] == 1
    assert x["legal_balls"] == 4
    assert x["runs_conceded"] == 13
    assert x["wickets"] == 0
    assert x["economy"] == round(13 / (4 / 6), 2)
    assert math.isnan(x["bowling_average"])
    assert math.isnan(x["bowling_strike_rate"])

    # Bowler Y: 4 legal balls, 1 run conceded, 1 wicket (bowled only; run out, retired out, obstructing excluded)
    y = bowl.loc["Bowler Y"]
    assert y["innings"] == 1
    assert y["legal_balls"] == 4
    assert y["runs_conceded"] == 1
    assert y["wickets"] == 1
    assert y["bowling_average"] == 1.0
    assert y["bowling_strike_rate"] == 4.0
