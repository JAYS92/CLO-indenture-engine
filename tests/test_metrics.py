from pathlib import Path

import pandas as pd
import pytest

from engine import metrics, pool

DATA = Path(__file__).resolve().parents[1] / "data"
EXP = pd.read_csv(DATA / "expected_results.csv")
SC = pd.read_csv(DATA / "scenarios.csv")
METRICS = [
    "performing_par",
    "defaulted_par",
    "ccc_par",
    "ccc_excess_par",
    "ccc_wavg_price",
    "adjusted_par_ex_cash",
    "warf",
    "was_bps",
    "wal_years",
    "top_obligor_pct",
    "top_industry_pct",
    "num_obligors",
    "num_industries",
]


@pytest.mark.parametrize("scn", SC.scenario_id)
@pytest.mark.parametrize("metric", METRICS)
def test_pool_metric(scn, metric):
    loans = pool.load_loans(DATA / "loans.csv")
    factors = pool.load_rating_factors(DATA / "rating_factors.csv")
    ids = SC.loc[SC.scenario_id == scn, "defaulted_loan_ids"].iloc[0]
    loans = pool.apply_defaults(loans, [] if pd.isna(ids) else ids.split(";"))
    row = EXP[(EXP.scenario_id == scn) & (EXP.metric == metric)].iloc[0]
    got = metrics.compute_pool_metrics(loans, factors)[metric]
    assert got == pytest.approx(float(row.expected_value), abs=max(float(row.tolerance), 1e-9))
