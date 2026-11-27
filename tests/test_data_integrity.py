from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data"


def test_loans_load_and_have_30_rows():
    loans = pd.read_csv(DATA / "loans.csv")
    assert len(loans) == 30
    assert loans["loan_id"].is_unique


def test_all_ratings_have_a_rating_factor():
    loans = pd.read_csv(DATA / "loans.csv")
    factors = pd.read_csv(DATA / "rating_factors.csv")
    assert set(loans["moodys_rating"]) <= set(factors["moodys_rating"])


def test_liabilities_equal_total_collateral_par():
    loans = pd.read_csv(DATA / "loans.csv")
    tranches = pd.read_csv(DATA / "tranches.csv")
    assert tranches["balance_usd"].sum() == loans["par_usd"].sum()
