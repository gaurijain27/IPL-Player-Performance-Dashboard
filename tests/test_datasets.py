"""Integration tests validating the cleaned datasets in data/clean/."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

CLEAN_DIR = Path(__file__).resolve().parent.parent / "data" / "clean"


def test_cleaned_files_exist() -> None:
    for fname in (
        "matches_clean.csv",
        "deliveries_clean.csv",
        "batting_stats.csv",
        "bowling_stats.csv",
    ):
        assert (CLEAN_DIR / fname).is_file(), f"Missing {fname}"


def test_matches_clean_schema_and_quality() -> None:
    m = pd.read_csv(CLEAN_DIR / "matches_clean.csv")
    expected_cols = [
        "id", "season", "city", "date", "match_type", "player_of_match",
        "venue", "team1", "team2", "toss_winner", "toss_decision", "winner",
        "result", "result_margin", "target_runs", "target_overs", "super_over",
        "method", "umpire1", "umpire2",
    ]
    assert list(m.columns) == expected_cols
    assert len(m) == 1095
    assert m["id"].is_unique
    assert pd.api.types.is_integer_dtype(m["season"])
    assert m["season"].nunique() == 17
    assert m["season"].min() == 2008 and m["season"].max() == 2024
    assert pd.to_datetime(m["date"], format="%Y-%m-%d", errors="raise").notna().all()
    assert m[["id", "season", "date", "team1", "team2", "super_over"]].notna().all().all()
    assert len(set(m["team1"]) | set(m["team2"])) == 15


def test_deliveries_clean_schema_and_integrity() -> None:
    m = pd.read_csv(CLEAN_DIR / "matches_clean.csv")
    d = pd.read_csv(CLEAN_DIR / "deliveries_clean.csv")
    expected_cols = [
        "match_id", "inning", "batting_team", "bowling_team", "over", "ball",
        "batter", "bowler", "non_striker", "batsman_runs", "extra_runs",
        "total_runs", "extras_type", "is_wicket", "player_dismissed",
        "dismissal_kind", "fielder",
    ]
    assert list(d.columns) == expected_cols
    assert len(d) == 260920
    assert set(d["match_id"]).issubset(set(m["id"]))
    assert ((d["batsman_runs"] + d["extra_runs"]) == d["total_runs"]).all()
    assert "NA Saini" not in set(d["bowler"])
    assert "Navdeep Saini" in set(d["bowler"])
    assert "N Saini" in set(d["batter"])


def test_batting_stats_values_and_invariants() -> None:
    bat = pd.read_csv(CLEAN_DIR / "batting_stats.csv")
    expected_cols = [
        "player", "innings", "not_outs", "dismissals", "runs", "balls_faced",
        "highest_score", "average", "strike_rate", "fours", "sixes",
    ]
    assert list(bat.columns) == expected_cols
    assert len(bat) == 677
    assert bat["player"].is_unique
    assert int(bat["runs"].sum()) == 329798
    assert (bat["not_outs"] >= 0).all()
    assert (bat["average"].isna() == (bat["dismissals"] == 0)).all()
    assert (bat["strike_rate"].isna() == (bat["balls_faced"] == 0)).all()

    by_p = bat.set_index("player")
    assert by_p.loc["V Kohli", "runs"] == 8004
    assert by_p.loc["V Kohli", "innings"] == 244
    assert by_p.loc["A Nel", "dismissals"] == 1
    assert pd.isna(by_p.loc["A Nel", "strike_rate"])
    assert pd.isna(by_p.loc["BW Hilfenhaus", "average"])


def test_bowling_stats_values_and_invariants() -> None:
    bowl = pd.read_csv(CLEAN_DIR / "bowling_stats.csv")
    expected_cols = [
        "player", "innings", "wickets", "legal_balls", "runs_conceded",
        "economy", "bowling_average", "bowling_strike_rate",
    ]
    assert list(bowl.columns) == expected_cols
    assert len(bowl) == 529
    assert bowl["player"].is_unique
    assert int(bowl["wickets"].sum()) == 11795
    assert bowl["economy"].notna().all()
    assert (bowl["bowling_average"].isna() == (bowl["wickets"] == 0)).all()
    assert (bowl["bowling_strike_rate"].isna() == (bowl["wickets"] == 0)).all()

    by_p = bowl.set_index("player")
    assert by_p.loc["YS Chahal", "wickets"] == 205
    assert by_p.loc["SL Malinga", "runs_conceded"] == 3362
    assert by_p.loc["JJ Bumrah", "runs_conceded"] == 3714
    assert by_p.loc["Navdeep Saini", "wickets"] == 23
