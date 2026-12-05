from pathlib import Path

import pandas as pd


def load_loans(path: Path) -> pd.DataFrame:
    return pd.read_csv(path)


def load_rating_factors(path: Path) -> pd.DataFrame:
    return pd.read_csv(path)


def apply_defaults(loans: pd.DataFrame, ids: list[str]) -> pd.DataFrame:
    loans_copy = loans.copy()
    loans_copy.loc[loans_copy["loan_id"].isin(ids), "defaulted"] = 1
    return loans_copy
