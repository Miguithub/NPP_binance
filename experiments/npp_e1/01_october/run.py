"""Reconstruct one simulated month, audit direct candles and backtest whole pseudo-gaps.

Input snapshots are local. Nothing is fetched and no source file is modified.
"""
import argparse
import os
from pathlib import Path
import numpy as np
import pandas as pd
import pyarrow.parquet as pq

CORE = "BTC ETH SOL BNB XRP DOGE ADA LTC".split()
OCT = pd.date_range("2024-10-01", "2024-10-31", name="time")
DATES = pd.date_range("2023-06-01", "2026-06-30", name="time")
D = pd.Timedelta(days=1)
LOOKBACK = 60


def load_data(input_file, series_dir):
    p = pq.ParquetFile(input_file)
    names = sorted(c[:-2] for c in p.schema.names if c.endswith("_y"))
    suffixes = ["_y", "_turnover_usdt_proxy", "_observed", "_active_trading"]
    fields = ["bar_start", "bar_end", "YS"] + [n + s for s in suffixes for n in names]
    panel = p.read(columns=fields).to_pandas().sort_values("bar_start").set_index("bar_start")
    assert (panel.bar_end - panel.index == D).all()
    panel.index = pd.to_datetime(panel.index, utc=True).tz_localize(None).as_unit("ns")
    assert panel.index.equals(DATES)
    y0, t0, seen, active = [panel[[n + s for n in names]].set_axis(names, axis=1) for s in suffixes]
    eligible = (seen == 1) & (active == 1) & (y0 > 0) & (t0 > 0) & np.isfinite(y0) & np.isfinite(t0)
    assert np.allclose(y0.sum(axis=1), panel.YS)
    holes = (y0.gt(0) & ~eligible).sum(axis=1)
    assert holes.drop(OCT).sum() == 0
    # USDT itself can enter the archive as a self-reference. Other stablecoins remain eligible.
    y, t = [v.where(eligible, 0.0).drop(columns="USDT") for v in (y0, t0)]
    assert (y.drop(OCT)[CORE] > 0).all().all()
    audit = pd.DataFrame({
        "active_labels": y.gt(0).sum(axis=1), "ineligible_positive": holes,
        "missing_anchor": y[CORE].le(0).sum(axis=1),
        "self_share": y0.USDT / panel.YS,
        "original_fixed_eight_share": y0[CORE].sum(axis=1) / panel.YS,
    })
    summaries = []
    for label, window in [("all_other_dates", audit.drop(OCT)), ("original_october", audit.loc[OCT])]:
        summaries.append(dict(sample=label, days=len(window),
                              mean_active_ex_usdt=window.active_labels.mean(),
                              ineligible_positive_asset_days=window.ineligible_positive.sum(),
                              missing_fixed_eight_asset_days=window.missing_anchor.sum(),
                              median_usdt_self_share=window.self_share.median(),
                              median_original_eight_share=window.original_fixed_eight_share.median()))
    yahoo = {}
    for a in CORE:
        q = pd.read_parquet(series_dir / f"{a}.parquet", columns=["time", "usd"]).set_index("time").usd
        q.index = pd.to_datetime(q.index)
        assert q.index.is_unique
        yahoo[a] = q.reindex(DATES)
    yahoo = pd.DataFrame(yahoo)
    assert (yahoo > 0).all().all() and np.isfinite(yahoo).all().all()
    # No step below uses the pre-existing simulated values as data.
    y.loc[OCT] = np.nan
    t.loc[OCT] = np.nan
    return y, t, yahoo, pd.DataFrame(summaries)


def training(dates, days=LOOKBACK):
    return pd.date_range(dates[0] - days * D, periods=days, name="time")


def weights(yahoo, train, dates, neighbors=5):
    # Day t is fully observed at Yahoo. Match on relative activity in the eight series.
    level = np.log(yahoo)
    change = level.diff()
    x = np.column_stack([level.loc[train], change.loc[train]])
    z = np.column_stack([level.loc[dates], change.loc[dates]])
    scale = np.maximum(x.std(axis=0), 1e-6)
    d2 = np.mean(((z[:, None, :] - x[None, :, :]) / scale) ** 2, axis=2)
    neighbors = min(neighbors, len(train))
    match = np.argsort(d2, axis=1, kind="stable")[:, :neighbors]
    w = np.zeros_like(d2)
    np.put_along_axis(w, match, 1.0 / neighbors, axis=1)
    return w


def reconstruct(x, yahoo, dates, days=LOOKBACK, neighbors=5, direct=None):
    train = training(dates, days)
    h = x.loc[train]
    assert not h.isna().any().any()
    live = h.columns[h.iloc[-1].gt(0)]
    if direct is None:
        core = yahoo.loc[dates] * (h[CORE] / yahoo.loc[train]).median()
    else:
        core = direct.reindex(dates)
    assert (core >= 0).all().all() and (core.sum(axis=1)>0).all() and core.columns.isin(live).all()
    residual = live.difference(core.columns)
    # Estimate each other asset in units of the simultaneous core, never use a future endpoint.
    ratios = h[residual].div(h[core.columns].sum(axis=1), axis=0)
    w = weights(yahoo, train, dates, neighbors)
    tail = pd.DataFrame(w @ ratios.to_numpy(), index=dates, columns=residual)
    tail = tail.mul(core.sum(axis=1), axis=0)
    return pd.concat([core, tail], axis=1).reindex(columns=x.columns, fill_value=0.0)


def pack(y, t, anchors, origin):
    i, j = np.where(y.to_numpy() > 0)
    total = y.sum(axis=1).to_numpy()
    data = pd.DataFrame(dict(time=y.index.take(i), asset=y.columns.take(j),
                             y=y.to_numpy()[i, j], turnover=t.to_numpy()[i, j]))
    data["yp"] = data.y / total[i]
    data["source"] = np.where(~data.time.isin(OCT), "observed",
                              np.where(data.asset.isin(anchors), origin, "synthetic_residual"))
    assert not data.duplicated(["time", "asset"]).any()
    assert data.time.nunique() == len(DATES) and data.notna().all().all()
    assert (data[["y", "turnover", "yp"]] > 0).all().all()
    assert np.allclose(data.groupby("time").yp.sum(), 1.0, atol=1e-12, rtol=0)
    return data


def calc_stats(pred, truth):
    p = pred.to_numpy(float)
    q = truth.to_numpy(float)
    ps = p.sum(1)
    qs = q.sum(1)
    a, b = p / ps[:, None], q / qs[:, None]
    btc = truth.columns.get_loc("BTC")
    selected = truth.columns.get_indexer(CORE)
    overlap = []
    for pi, qi in zip(p, q):
        pi_top = np.flatnonzero(pi > 0)[np.argsort(-pi[pi > 0],kind="stable")[:20]]
        qi_top = np.argsort(-qi,kind="stable")[:20]
        overlap.append(len(set(pi_top).intersection(qi_top))/20)
    return dict(days=len(q), aggregate_wape=np.abs(ps-qs).sum()/qs.sum(),
                aggregate_bias=(ps-qs).sum()/qs.sum(),
                mean_daily_total_variation=0.5*np.abs(a-b).sum(1).mean(),
                top20_recall=np.mean(overlap),
                btc_share_mae_pp=100*np.abs(a[:, btc]-b[:, btc]).mean(),
                eight_share_mae_pp=100*np.abs(a[:, selected].sum(1)-b[:, selected].sum(1)).mean(),
                supported_truth_mass=(q*(p>0)).sum()/q.sum())


def prior_core(y, train):
    rank = y.loc[train].sum().sort_values(ascending=False, kind="stable")
    n = int(np.searchsorted((rank/rank.sum()).cumsum().to_numpy(), .8)) + 1
    return list(dict.fromkeys(rank.head(n).index.tolist()+CORE))


def read_candles(path):
    data = pd.read_parquet(path)
    assert not data.duplicated(["time", "asset"]).any()
    assert (data.volume > 0).all() and (data.close > 0).all() and (data.quote_volume > 0).all()
    data["y"] = data.volume*data.close
    return [data.pivot(index="time", columns="asset", values=c) for c in ["y", "quote_volume"]]


def placebo(y, yahoo):
    output = []
    for month in pd.period_range("2023-09", "2026-06", freq="M"):
        dates = pd.date_range(month.start_time, month.end_time.normalize(), name="time")
        train = training(dates)
        if OCT.intersection(train.union(dates)).size:
            continue
        true = y.loc[dates]
        main = reconstruct(y, yahoo, dates)
        flat = main.copy()
        flat[flat.columns.difference(CORE)] = 0
        live = y.loc[train[-1]].gt(0)
        carry = pd.DataFrame(np.broadcast_to(y.loc[train].mean().where(live, 0).to_numpy(),
                                             true.shape), index=dates, columns=true.columns)
        cases = {"eight_only": flat, "prior_mean": carry, "yahoo_five_matches": main,
                 "yahoo_one_match": reconstruct(y, yahoo, dates, neighbors=1),
                 "yahoo_all_history": reconstruct(y, yahoo, dates, neighbors=60),
                 "yahoo_short_history": reconstruct(y, yahoo, dates, days=30)}
        # Conditional reconstruction benchmark. Only observed contemporaneous core entries are supplied.
        selected = prior_core(y, train)
        selected = [a for a in selected if live[a]]
        cases["observed_core_conditional"] = reconstruct(y, yahoo, dates, direct=true[selected])
        for key, pred in cases.items():
            output.append(dict(month=str(month), method=key, **calc_stats(pred, true)))
    return pd.DataFrame(output)


def main(input_file, series, output, results, candles):
    output.mkdir(parents=True, exist_ok=True)
    results.mkdir(parents=True, exist_ok=True)
    y, t, yahoo, source_audit = load_data(input_file, series)
    train = training(OCT)
    selected = prior_core(y, train)
    names = y.columns
    support = y.loc[train].sum()
    support = support/support.sum()
    scenarios = []
    def write_summary(name, frame, anchors):
        shares = frame.div(frame.sum(axis=1), axis=0)
        weights = frame.sum()/frame.sum().sum()
        scenarios.append(dict(scenario=name, days=len(frame), median_assets=frame.gt(0).sum(axis=1).median(),
                              selected_labels=len(anchors), prior_mass_selected=support[anchors].sum(),
                              prior_mass_supported=support[weights > 0].sum(),
                              median_daily_eight_share=shares[CORE].sum(axis=1).median(),
                              selected_share=weights[anchors].sum(), median_btc_share=shares.BTC.median(),
                              median_HHI=shares.pow(2).sum(axis=1).median()))
    write_summary("observed_60_days_before", y.loc[train], CORE)
    pred = reconstruct(y, yahoo, OCT)
    pred_t = reconstruct(t, yahoo, OCT)
    panel = pack(y.fillna(pred), t.fillna(pred_t), CORE, "yahoo_calibrated")
    panel.to_parquet(output/"october_panel.parquet",index=False,compression="zstd")
    write_summary("yahoo_five_matches", pred, CORE)
    for label, n, days in [("yahoo_all_history", 60, 60), ("yahoo_one_match", 1, 60), ("yahoo_short_history", 5, 30)]:
        write_summary(label, reconstruct(y, yahoo, OCT, neighbors=n, days=days), CORE)
    write_summary("eight_only", pred[CORE].reindex(columns=names,fill_value=0.0), CORE)
    write_summary("observed_30_days_after", y.loc["2024-11"], CORE)
    truth, truth_t = read_candles(candles)
    assert set(truth.index) == set(OCT)
    assert set(truth.columns) == set(selected)
    core = reconstruct(y, yahoo, OCT, direct=truth)
    core_t = reconstruct(t, yahoo, OCT, direct=truth_t)
    independent = pack(y.fillna(core), t.fillna(core_t), selected, "binance_candle")
    independent.to_parquet(output/"october_observed_core.parquet",index=False,compression="zstd")
    write_summary("observed_core_conditional", core, selected)
    check = []
    for group, members in [("anchors", CORE), ("additional", truth.columns.difference(CORE).tolist()),
                           ("combined", selected)] + [(a,[a]) for a in CORE]:
        a = pred[members]
        b = truth[members]
        r, s = a.sum(axis=1), b.sum(axis=1)
        check.append(dict(group=group, series=len(members), days=len(a), prior_mass=support[members].sum(),
                          pooled_asset_day_wape=(a-b).abs().sum().sum()/s.sum(),
                          aggregate_wape=(r-s).abs().sum()/s.sum(), aggregate_bias=(r-s).sum()/s.sum(),
                          daily_spearman=r.rank().corr(s.rank())))
    tests = placebo(y,yahoo)
    summary = tests.groupby("method").median(numeric_only=True).drop(columns="days")
    summary.insert(0,"months",tests.groupby("method").size())
    quantiles = tests.groupby("method")[["aggregate_wape","btc_share_mae_pp","top20_recall"]].quantile([.1,.9])
    quantiles.index.names = ["method","quantile"]
    for name,df in [("source_audit",source_audit),("scenarios",pd.DataFrame(scenarios)),
                    ("october_validation",pd.DataFrame(check)),("pseudo_gaps",tests),
                    ("pseudo_gap_medians",summary.reset_index()), ("pseudo_gap_ranges",quantiles.reset_index())]:
        df.to_csv(results/f"{name}.csv",index=False,float_format="%.12g")
    print(f"Yahoo scenario: {len(panel):,} asset-days. Direct candles: {len(selected)} × 31.")
    print(pd.DataFrame(scenarios).round(4).to_string(index=False))
    print(summary.round(4).to_string())


if __name__=="__main__":
    home = Path(os.environ.get("NPP_HOME", ".")).expanduser()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input",default=home/"062023-062026.parquet",type=Path)
    parser.add_argument("--series",default=home/"series",type=Path)
    parser.add_argument("--candles",default=home/"october_candles.parquet",type=Path)
    parser.add_argument("--output",default=home,type=Path)
    parser.add_argument("--results",default=Path(__file__).resolve().parent/"results",type=Path)
    args = parser.parse_args()
    main(args.input,args.series,args.output,args.results,args.candles)
