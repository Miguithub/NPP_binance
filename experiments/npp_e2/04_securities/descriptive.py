"""June 2026. Descriptive gold and bStock paths in the selected Binance panel."""
from pathlib import Path
import numpy as np
import pandas as pd


def run_descriptive(frame, outdir):
    """Use the E2 daily inputs. Keep inactive names outside the active roster."""
    dt, names, y, C, buy, sell = frame
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    # Official launch dates in UTC. ETF certificates are explicitly marked.
    launches = {
        11: "CRCLB MUB NVDAB SNDKB TSLAB",
        12: "SPCXB",
        23: "AMDB EWYB INTCB MSTRB",
        30: "LITEB METAB MSFTB PLTRB QQQB",
    }
    first = {ticker: day for day, group in launches.items() for ticker in group.split()}
    etfs = ["EWYB", "QQQB"]
    stocks = [a for a in first if a not in etfs]
    symbols = ["PAXG", *first]
    if len(names) != len(set(names)) or not set(symbols).issubset(names):
        raise ValueError("Expected unique base symbols including the 15 verified bStocks and PAXG.")
    window = (dt >= "2026-06-11") & (dt <= "2026-06-30")
    days = dt[window]
    if not days.equals(pd.date_range("2026-06-11", "2026-06-30")):
        raise ValueError("Expected 20 consecutive UTC dates.")
    idx = [names.index(a) for a in symbols]
    x = pd.DataFrame(y[window][:, idx], index=days, columns=symbols)
    for a in symbols:
        if not np.array_equal(x[a].gt(0).to_numpy(), days.day >= first.get(a, 1)):
            raise ValueError(f"Activity and listing history disagree for {a}.")
    panel = y[window].sum(1)
    pooled = x.sum(axis=1)
    by_class = pd.DataFrame(dict(
        panel_y=panel, pool_y=pooled, gold_y=x.PAXG,
        stock_cert_y=x[stocks].sum(axis=1), etf_cert_y=x[etfs].sum(axis=1),
        certificates=(x.iloc[:, 1:] > 0).sum(axis=1),
        first_day_in_pool=days.day.isin(launches),
        rewards_overlap=(days.day >= 12) & (days.day <= 18),
    ), index=days)
    for k in ("gold", "stock_cert", "etf_cert"):
        by_class[k+"_in_pool"] = by_class[k+"_y"] / pooled
    by_class["pool_in_panel"] = pooled / panel
    by_class["cert_in_panel"] = (pooled - x.PAXG) / panel
    by_class["gold_in_panel"] = x.PAXG / panel
    if not np.allclose(by_class[["gold_in_pool","stock_cert_in_pool","etf_cert_in_pool"]].sum(axis=1),1):
        raise AssertionError("The exposure groups fail to exhaust the defined pool.")
    roster = []
    edges = []
    for a, j in zip(symbols, idx):
        live = x[a].gt(0).to_numpy()
        mature = (C[window, j]>0) & (buy[window, j]>0) & (sell[window, j]>0)
        kind = "gold" if a == "PAXG" else ("ETF certificate" if a in etfs else "stock certificate")
        roster.append(dict(asset=a, exposure=kind, first_in_window=days[live].min().date(),
                           positive_days=int(live.sum()), prior_28_ready_days=int((live & mature).sum()),
                           measured_y=x[a].sum(), pooled_share=x[a].sum()/pooled.sum()))
        r1 = (x[a]/pooled).to_numpy()[live]
        r2 = (pooled/panel).to_numpy()[live]
        edges.append(pd.DataFrame(dict(
            time=days[live], asset=a, exposure=kind,
            own_listing_date=days[live].day == first.get(a, -1),
            prior_28_ready=mature[live], r1=r1, s1=-np.log(r1), r2=r2, s2=-np.log(r2),
            r_panel=(x[a].to_numpy()/panel)[live],
        )))
    paths = pd.concat(edges, ignore_index=True).sort_values(["time","asset"])
    error = (paths.r_panel - paths.r1*paths.r2).abs().max()
    if error > 1e-14 or not np.allclose(paths.groupby("time").r1.sum(),1):
        raise AssertionError("Invalid conditional share reconstruction.")
    if paths.loc[paths.asset.ne("PAXG"),"prior_28_ready"].any():
        raise AssertionError("Unexpected complete history for a newly listed certificate.")
    # Show raw, strictly prior PAXG inputs. The other siblings cannot yet be scored.
    j = names.index("PAXG")
    b, s = buy[window,j], sell[window,j]
    by_class["gold_prior_trades"] = C[window,j]
    by_class["gold_prior_balance"] = 2*np.minimum(b,s)/(b+s)
    if not np.isfinite(by_class.to_numpy(dtype=float)).all():
        raise ValueError("Incomplete PAXG inputs.")
    rows = []
    old = launches[11].split()
    for label, start, stop, group in [
        ("all_as_listed",11,30,list(first)),("no_ETFs",11,30,stocks),
        ("no_SPCXB",11,30,[a for a in first if a!="SPCXB"]),
        ("fixed_six",13,30,[*old,"SPCXB"]),("fixed_five",13,30,old),
        ("fixed_six_reward_full_days",13,17,[*old,"SPCXB"]),
        ("fixed_six_after_rewards",19,30,[*old,"SPCXB"]),
    ]:
        sub = x.loc[(days.day >= start)&(days.day <= stop)]
        cert, gold = sub[group].sum(axis=1), sub.PAXG
        rows.append(dict(scenario=label, start=sub.index.min().date(), end=sub.index.max().date(),
                         dates=len(sub), certificates_y=cert.sum(), gold_y=gold.sum(),
                         certificates_in_pool=cert.sum()/(cert.sum()+gold.sum()),
                         median_daily_certificates_in_pool=(cert/(cert+gold)).median(),
                         days_certificates_above_gold=int((cert>gold).sum()),
                         pool_in_panel=(cert+gold).sum()/by_class.loc[sub.index,"panel_y"].sum()))
    output = dict(daily=by_class.rename_axis("time").reset_index(), instruments=pd.DataFrame(roster),
                  paths=paths, comparisons=pd.DataFrame(rows))
    for name, table in output.items():
        if table.isna().any().any():
            raise ValueError(f"Missing data in {name}")
        table.to_csv(out/(name+".csv"),index=False)
    print(f"{len(paths)} positive asset-days. Maximum path error {error:.3g}.")
    print(output["comparisons"][["scenario","certificates_in_pool",
          "median_daily_certificates_in_pool","days_certificates_above_gold"]].round(5).to_string(index=False))
    return output
