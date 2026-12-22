"""BTC, two enclosing markets, two resistance factors. Offline validation only."""
from pathlib import Path
from inspect import signature
import warnings
import numpy as np
import pandas as pd
from scipy.special import logsumexp
from statsmodels.regression.linear_model import OLS
from statsmodels.tsa.stattools import adfuller, kpss
from statsmodels.tsa.vector_ar.vecm import VECM, coint_johansen
from statsmodels.tsa.vector_ar.var_model import VAR
from statsmodels.tools.sm_exceptions import InterpolationWarning


def _beta_pvalue(test, data, **kwargs):
    if "result_object" in signature(test).parameters:
        return test(data, result_object=True, **kwargs).pvalue
    return test(data, **kwargs)[1]


def _beta_trace(x):
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message="Casting complex values to real discards.*")
        res = coint_johansen(x, det_order=0, k_ar_diff=7)
    if np.max(np.abs(res.eig.imag)) > 1e-9:
        raise ValueError("Johansen roots have material imaginary parts.")
    rank = next((j for j, (a,b) in enumerate(zip(res.lr1, res.cvt[:,1])) if a <= b), x.shape[1])
    return rank, res.lr1[0], res.cvt[0,1]


def _beta_ridge(x, y, val):
    """Unit penalty after standardization of the base fields. Leave the intercept free."""
    m = x.mean(0)
    a = x - m
    b = np.linalg.solve(a.T @ a + np.eye(a.shape[1]), a.T @ (y - y.mean()))
    return y.mean() + (val - m) @ b


def _beta_net(x, y, val):
    """Full-batch Adam. One 4-unit tanh hidden layer, linear readout, fixed seed."""
    a, scale = y.mean(), y.std()
    yy = (y - a) / scale
    gen = np.random.default_rng(20261222)
    w = [gen.normal(0, x.shape[1] ** -.5, (x.shape[1], 4)), np.zeros(4),
         gen.normal(0, .5, 4), np.zeros(1)]
    m, v = [[np.zeros_like(p) for p in w] for _ in range(2)]
    for t in range(1, 301):
        h = np.tanh(x @ w[0] + w[1])
        e = (h @ w[2] + w[3] - yy) / len(yy)
        dh = e[:, None] * w[2] * (1 - h ** 2)
        grads = [x.T @ dh + .01 * w[0], dh.sum(0), h.T @ e + .01 * w[2], e.sum(keepdims=True)]
        for j, g in enumerate(grads):
            m[j] = .9 * m[j] + .1 * g
            v[j] = .999 * v[j] + .001 * g ** 2
            w[j] -= .01 * (m[j] / (1 - .9 ** t)) / (np.sqrt(v[j] / (1 - .999 ** t)) + 1e-8)
    return a + scale * (np.tanh(val @ w[0] + w[1]) @ w[2] + w[3])


def _beta_system(z, idx, train, vi, r7, out):
    """Gate the VECM. Never join observations across the October gap."""
    rows = np.flatnonzero(train)
    seg = max(np.split(rows, np.flatnonzero(np.diff(rows) != 1) + 1), key=len)
    if len(seg) < 120:
        raise ValueError("Insufficient contiguous training history for the BTC system.")
    u = z[seg]
    # Constant scaling is invertible and has no effect on integration order.
    scale = u.std(axis=0)
    if min(scale) < 1e-12:
        raise ValueError("Degenerate first-stage slope or system input.")
    v = (z - u.mean(0)) / scale
    tr = v[seg]
    diagnostics = []
    for name, series in zip(("log_share", "C_score", "B_score"), tr.T):
        entry = dict(series=name, n=len(seg), start=idx[seg[0]].date(), end=idx[seg[-1]].date())
        for k, data in (("level", series), ("difference", np.diff(series))):
            entry[k + "_adf_p"] = _beta_pvalue(adfuller, data, maxlag=7, regression="c", autolag=None)
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", InterpolationWarning)
                entry[k + "_kpss_p"] = _beta_pvalue(kpss, data, regression="c", nlags=7)
        entry["compatible_I1"] = (entry["level_adf_p"] >= .05 and entry["level_kpss_p"] < .05
                                  and entry["difference_adf_p"] < .05 and entry["difference_kpss_p"] >= .05)
        diagnostics.append(entry)
    eligible = all(d["compatible_I1"] for d in diagnostics)
    rank = _beta_trace(tr)[0] if eligible else None
    use_ecm = eligible and 0 < rank < tr.shape[1]
    if use_ecm:
        fit = VECM(tr, k_ar_diff=7, coint_rank=rank, deterministic="co").fit()
        # The public predict method starts at the training endpoint. Use a rolling
        # observed initial state with frozen coefficients at each later origin.
        coeff, const = fit.var_rep, fit.det_coef.reshape(-1)
        model = "VECM"
    else:
        fit = VAR(np.diff(tr, axis=0)).fit(7, trend="c")
        coeff, const = fit.coefs, fit.intercept
        model = "VAR_diff"
    test = pd.DataFrame(diagnostics)
    test["trace_rank"] = rank if eligible else "not_tested"
    if all(d["compatible_I1"] for d in diagnostics[1:]):
        pair_rank, trace, critical = _beta_trace(tr[:, 1:])
        test["CB_trace_rank"], test["CB_trace0"], test["CB_critical5"] = pair_rank, trace, critical
    else:
        test["CB_trace_rank"] = "not_tested"
    test["model"] = model
    test["max_root_modulus"] = np.max(np.abs(np.linalg.eigvals(
        np.vstack((np.hstack(coeff), np.eye((len(coeff)-1)*3, len(coeff)*3))))))
    test.to_csv(out / "integration.csv", index=False)
    levels = v[vi[:, None] + np.arange(-7, 1)]
    path = levels if use_ecm else np.diff(levels, axis=1)
    f = []
    for _ in range(7):
        step = np.einsum("kij,bkj->bi", coeff, path[:, ::-1]) + const
        path = np.concatenate((path[:, 1:], step[:, None]), axis=1)
        f.append(step[:, 0])
    future = np.array(f).T
    if not use_ecm:
        future = v[vi, :1] + future.cumsum(axis=1)
    plog = future * scale[0] + u[:, 0].mean()
    # Univariate differences benchmark on the identical contiguous training sample.
    diff = np.diff(tr[:, 0])
    sample = np.lib.stride_tricks.sliding_window_view(diff, 8)
    reg = np.column_stack([np.ones(len(sample)), sample[:, :-1]])
    ar = np.linalg.lstsq(reg, sample[:, -1], rcond=None)[0]
    history = np.diff(levels[:, :, 0], axis=1)
    for _ in range(7):
        history = np.column_stack([history, ar[0] + history[:, -7:] @ ar[1:]])
    ar_log = (v[vi, :1] + history[:, -7:].cumsum(axis=1)) * scale[0] + u[:, 0].mean()
    offset = np.log(7) + np.log(r7[vi])
    return model, logsumexp(plog, axis=1) - offset, logsumexp(ar_log, axis=1) - offset


def run_beta(frame, outdir):
    """Generate validation forecasts and reproducible tables. No test data are read."""
    out = Path(outdir)
    out.mkdir(exist_ok=True, parents=True)
    d = frame.copy()
    d.index = pd.DatetimeIndex(pd.to_datetime(d["time"], utc=True)).tz_convert(None)
    d = d.loc[d.index <= "2026-06-30"].sort_index()
    idx = d.index
    if not idx.equals(pd.date_range(idx.min(), "2026-06-30")) or idx.min() > pd.Timestamp("2023-07-05"):
        raise ValueError("Expected a unique uninterrupted daily calendar ending June 30, 2026.")
    fields = ["r", "s1", "s2", "C1", "C2", "B1", "B2", "G1", "G2"]
    a = d[fields].astype(float).where(lambda t: t > 0)
    a.loc["2024-10"] = np.nan
    r = a.r.where(a.r < 1)
    r7 = r.rolling(7).mean()
    target = np.log(r7.shift(-7) / r7).to_numpy()
    log_r = np.log(r)
    base = np.column_stack([log_r, np.log(-log_r), r.rolling(28).mean()])
    s = np.log(a[["s1", "s2"]].to_numpy())
    h = np.log(a[["G1", "G2"]].to_numpy()) - s
    g = np.column_stack([np.log(a[[k+"1", k+"2"]].to_numpy()).mean(1) for k in ("C", "B")])
    m1 = np.column_stack([base, s])
    good = np.isfinite(np.column_stack([m1, h, g])).all(1)
    # Common validation rows require the previous seven system states too.
    ready = pd.Series(good).rolling(8).sum().eq(8).to_numpy()
    valid = good & np.isfinite(target)
    train = valid & (idx >= "2023-08-01") & (idx <= "2024-12-24")
    slope = train & (idx <= "2024-03-24")
    stack = train & (idx >= "2024-04-01")
    vi = np.flatnonzero(ready & valid & (idx >= "2025-01-01") & (idx <= "2026-06-23"))
    if min(slope.sum(), stack.sum(), len(vi)) < 60:
        raise ValueError("Insufficient valid dates for the two-stage BTC study.")

    def standardize(x, sample):
        return (x - x[sample].mean(0)) / x[sample].std(0)

    score, estimates = [], []
    zs = standardize(g, slope)
    for j, k in enumerate(("C", "B")):
        x = np.column_stack([np.ones(len(a)), standardize(m1, slope), zs[:, j]])
        fit = OLS(target[slope], x[slope]).fit(cov_type="HAC", cov_kwds={"maxlags": 14, "use_correction": True})
        coef = fit.params[-1]
        score.append(coef * zs[:, j])
        estimates.append(dict(factor=k, origins=int(slope.sum()), beta_per_sd=coef,
                              beta_per_log_unit=coef/g[slope, j].std(), hac_se=fit.bse[-1],
                              lo95=fit.conf_int()[-1, 0], hi95=fit.conf_int()[-1, 1],
                              log_factor_mean=g[slope, j].mean(), log_factor_sd=g[slope, j].std()))
    pd.DataFrame(estimates).to_csv(out/"slopes.csv", index=False)
    scores = np.column_stack(score)
    pred = {}
    for tag, x, sample in (("M0", base, train), ("M0_stage2", base, stack), ("M1", m1, train),
                           ("M1_stage2", m1, stack), ("M2_CB", np.column_stack([base, h]), train)):
        xx = standardize(x, sample)
        pred[tag] = _beta_ridge(xx[sample], target[sample], xx[vi])
    ctrl = standardize(m1, stack)
    aug = np.column_stack([ctrl, scores / target[slope].std()])
    raw = np.column_stack([ctrl, zs])
    pred["raw_ridge"] = _beta_ridge(raw[stack], target[stack], raw[vi])
    pred["beta_ridge"] = _beta_ridge(aug[stack], target[stack], aug[vi])
    ctrl_net = np.column_stack([ctrl, np.zeros_like(scores)])
    pred["MLP_controls"] = _beta_net(ctrl_net[stack], target[stack], ctrl_net[vi])
    pred["raw_MLP"] = _beta_net(raw[stack], target[stack], raw[vi])
    pred["beta_MLP"] = _beta_net(aug[stack], target[stack], aug[vi])
    model, values, ar = _beta_system(np.column_stack([log_r, scores]), idx, train, vi, r7.to_numpy(), out)
    pred["AR_diff"] = ar
    pred[model] = values
    if not np.isfinite(np.column_stack(list(pred.values()))).all():
        raise ValueError("Non-finite validation prediction.")
    y = target[vi]
    p = pd.DataFrame(dict(time=idx[vi], actual=y, **pred))
    p.to_csv(out/"predictions.csv", index=False)
    masks = dict(slope=slope, second_stage=stack, full_train=train, validation=np.isin(np.arange(len(a)), vi))
    pd.DataFrame([dict(segment=k, first_origin=idx[v].min().date(), last_origin=idx[v].max().date(),
                       last_target=(idx[v].max()+pd.Timedelta(days=7)).date(), n=int(v.sum()))
                  for k,v in masks.items()]).to_csv(out/"splits.csv", index=False)
    ref = (pred["M0"] - y) ** 2
    summary = []
    for tag, v in pred.items():
        loss = (v - y) ** 2
        delta = loss - ref
        # HAC weights refer to calendar days. Exclude missing origins in each lagged product.
        centered = pd.Series(delta - delta.mean(), index=idx[vi]).reindex(idx, fill_value=0).to_numpy()
        lrv = centered @ centered + 2 * sum((1-j/15) * (centered[j:] @ centered[:-j]) for j in range(1,15))
        margin = 1.96 * np.sqrt(max(0, lrv))/len(y)
        relative = loss.mean() / ref.mean()
        summary.append(dict(model=tag, n=len(y), mse=loss.mean(), rmse=np.sqrt(loss.mean()),
                            mae=np.abs(v-y).mean(), mse_gain_pct=100*(1-relative),
                            rmse_gain_pct=100*(1-np.sqrt(relative)), delta_mse=delta.mean(),
                            lo95=delta.mean()-margin, hi95=delta.mean()+margin,
                            direction=(np.sign(v)==np.sign(y)).mean()))
    result = pd.DataFrame(summary)
    result.to_csv(out/"metrics.csv", index=False)
    return result
