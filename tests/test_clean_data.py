"""Unit tests for src/clean_data.py data validation and standardization."""

from __future__ import annotations

import pandas as pd

from src.clean_data import (
    CITY_NAME_MAP,
    PLAYER_NAME_MAP,
    TEAM_NAME_MAP,
    apply_mapping,
    clean_datasets,
    strip_string_columns,
    validate_raw_data,
)


def test_strip_string_columns_preserves_nans() -> None:
    df = pd.DataFrame({"name": ["  V Kohli ", None, "MS Dhoni"], "runs": [10, 20, 30]})
    modified = strip_string_columns(df)
    assert modified == 1
    assert df.loc[0, "name"] == "V Kohli"
    assert pd.isna(df.loc[1, "name"])


def test_apply_mapping_updates_multiple_columns() -> None:
    df = pd.DataFrame(
        {
            "team1": ["Delhi Daredevils", "Mumbai Indians"],
            "winner": ["Kings XI Punjab", "Delhi Daredevils"],
        }
    )
    counts = apply_mapping(df, ["team1", "winner"], TEAM_NAME_MAP)
    assert counts["Delhi Daredevils"] == 2
    assert counts["Kings XI Punjab"] == 1
    assert df["team1"].tolist() == ["Delhi Capitals", "Mumbai Indians"]
    assert df["winner"].tolist() == ["Punjab Kings", "Delhi Capitals"]


def test_validate_raw_data_detects_duplicates_and_orphans(
    sample_matches_raw: pd.DataFrame, sample_deliveries_raw: pd.DataFrame
) -> None:
    summary = validate_raw_data(sample_matches_raw, sample_deliveries_raw)
    assert summary.matches_exact_dups == 1
    assert summary.deliveries_exact_dups == 1
    assert summary.orphan_delivery_match_ids == 1
    assert summary.unparsed_dates == 0


def test_clean_datasets_standardizes_and_preserves_valid_nulls(
    sample_matches_raw: pd.DataFrame, sample_deliveries_raw: pd.DataFrame
) -> None:
    matches_clean, deliveries_clean, stats = clean_datasets(
        sample_matches_raw, sample_deliveries_raw
    )

    # Exact duplicates and orphan deliveries dropped
    assert stats["matches_dups_dropped"] == 1
    assert stats["deliveries_dups_dropped"] == 1
    assert stats["orphan_deliveries_dropped"] == 1
    assert len(matches_clean) == 2
    assert len(deliveries_clean) == 1

    # Season normalization to calendar int year
    assert matches_clean["season"].tolist() == [2008, 2020]
    assert pd.api.types.is_integer_dtype(matches_clean["season"])

    # Team, city, and verified player alias standardization
    assert set(matches_clean["team1"]) == {"Royal Challengers Bengaluru", "Punjab Kings"}
    assert set(matches_clean["team2"]) == {"Delhi Capitals", "Rising Pune Supergiant"}
    assert matches_clean.loc[0, "city"] == CITY_NAME_MAP["Bangalore"]
    assert matches_clean.loc[0, "player_of_match"] == PLAYER_NAME_MAP["NA Saini"]
    assert deliveries_clean.loc[0, "batting_team"] == "Royal Challengers Bengaluru"
    assert deliveries_clean.loc[0, "bowler"] == "Navdeep Saini"
    # Distinct homonym N Saini must remain unmerged
    assert deliveries_clean.loc[0, "non_striker"] == "N Saini"

    # Structural nulls are NOT invented
    assert pd.isna(matches_clean.loc[1, "city"])
    assert pd.isna(matches_clean.loc[1, "winner"])
    assert pd.isna(matches_clean.loc[1, "player_of_match"])
