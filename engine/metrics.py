"""Pool-level metrics: par, CCC excess, WARF, WAS, WAL, concentrations."""

import pandas as pd


def compute_pool_metrics(
    loans: pd.DataFrame, factors: pd.DataFrame, ccc_limit: float = 0.075
) -> dict:
    performing = loans[loans["defaulted"] == 0]
    defaulted = loans[loans["defaulted"] == 1]
    performing_par = performing["par_usd"].sum()
    defaulted_par = defaulted["par_usd"].sum()

    merged = loans.merge(factors, on="moodys_rating", how="left")
    performing_merged = merged[merged["defaulted"] == 0]
    performing_par_merged = performing_merged["par_usd"].sum()

    warf = (
        sum(performing_merged["par_usd"] * performing_merged["rating_factor"])
        / performing_par_merged
    )
    was_bps = (
        sum(performing_merged["par_usd"] * performing_merged["spread_bps"]) / performing_par_merged
    )
    wal_years = (
        sum(performing_merged["par_usd"] * performing_merged["maturity_years"])
        / performing_par_merged
    )

    ccc = performing_merged[performing_merged["is_ccc"] == 1]
    ccc_par = ccc["par_usd"].sum()
    ccc_excess_par = max(0, ccc_par - ccc_limit * performing_par_merged)

    if ccc_par == 0:
        ccc_wavg_price = 100
    else:
        ccc_wavg_price = (ccc["par_usd"] * ccc["price"]).sum() / ccc_par

    adjusted_par_ex_cash = (
        performing_par_merged
        - ccc_excess_par
        + ccc_excess_par * ccc_wavg_price / 100
        + sum(defaulted["par_usd"] * defaulted["recovery_rate"])
    )

    top_obligor_pct = performing_merged.groupby("obligor")["par_usd"].sum().max() / performing_par
    top_industry_pct = performing_merged.groupby("industry")["par_usd"].sum().max() / performing_par
    num_obligors = performing[
        "obligor"
    ].nunique()  # number of distinct obligors among performing loans
    num_industries = performing[
        "industry"
    ].nunique()  # number of distinct industries among performing loans

    return {
        "performing_par": performing_par_merged,
        "defaulted_par": defaulted_par,
        "warf": warf,
        "was_bps": was_bps,
        "wal_years": wal_years,
        "ccc_par": ccc_par,
        "ccc_excess_par": ccc_excess_par,
        "ccc_wavg_price": ccc_wavg_price,
        "adjusted_par_ex_cash": adjusted_par_ex_cash,
        "top_obligor_pct": top_obligor_pct,
        "top_industry_pct": top_industry_pct,
        "num_obligors": num_obligors,
        "num_industries": num_industries,
    }
