"""Pool-level metrics: par, CCC excess, WARF, WAS, WAL, concentrations."""
import pandas as pd


def compute_pool_metrics(loans: pd.DataFrame, factors: pd.DataFrame, ccc_limit: float = 0.075) -> dict:
    performing = loans[loans['defaulted'] == 0]
    defaulted  = loans[loans['defaulted'] == 1]
    performing_par = performing["par_usd"].sum()
    defaulted_par  = defaulted["par_usd"].sum()

    merged = loans.merge(factors, on="moodys_rating", how="left")
    performing_merged = merged[merged['defaulted'] == 0]
    performing_par = performing_merged["par_usd"].sum()
    
    warf = sum(performing_merged["par_usd"] * performing_merged["rating_factor"]) / performing_par 
    was_bps  = sum(performing_merged["par_usd"] * performing_merged["spread_bps"]) / performing_par
    wal_years = sum(performing_merged["par_usd"] * performing_merged["maturity_years"]) / performing_par
    #
    # TODO 4: ccc_par = par of performing loans with is_ccc == 1
    #         ccc_excess_par = max(0, ccc_par - ccc_limit * performing_par)
    #         ccc_wavg_price = sum(par * price) / ccc_par   (0 or 100 if no CCC loans)
    #
    # TODO 5: adjusted_par_ex_cash = performing_par - ccc_excess_par
    #           + ccc_excess_par * ccc_wavg_price / 100
    #           + sum(defaulted par * recovery_rate)
    #
    # TODO 6: top_obligor_pct   = largest single performing loan par / performing_par
    #         top_industry_pct  = largest industry total par / performing_par
    #         num_obligors      = number of performing loans
    #         num_industries    = number of distinct industries among performing loans
    #
    return {
        "performing_par": performing_par,
        "defaulted_par": defaulted_par,
        "warf": warf,
        "was_bps": was_bps,
        "wal_years": wal_years}
        # "ccc_excess_par": ccc_excess_par,}
    raise NotImplementedError
