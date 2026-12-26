"""Pilot back-test of loan loss allowances, Philippine banks. Run: python analysis.py"""
import numpy as np, pandas as pd, statsmodels.api as sm
from scipy.stats import spearmanr
from statsmodels.stats.diagnostic import het_breuschpagan
from statsmodels.stats.outliers_influence import variance_inflation_factor

d = pd.read_excel("pilot_data.xlsx", sheet_name="data")
d["ALLOW"] = d.allowance_2024 / d.gross_loans_2024
d["NCL"] = (d.writeoffs_2025 - d.recoveries_2025) / d.gross_loans_2024
d["GCL"] = d.writeoffs_2025 / d.gross_loans_2024
d["NPL"] = d.gross_npl_2024 / d.gross_loans_2024
d["SIZE"] = np.log(d.total_assets_2024)
d["BIG4"] = d.big4_2024
def winsor(x, cols):
    for c in cols:
        x[c] = x[c].clip(x[c].quantile(.01), x[c].quantile(.99))
    return x

# unsigned gaps are formed from raw ratios, then winsorised as their own variables
d["ABSGAP"] = (d.ALLOW - d.NCL).abs()
d["ABSGAP_G"] = (d.ALLOW - d.GCL).abs()
raw = d[d.primary == 1].copy()
p = winsor(raw.copy(), ["ALLOW", "NCL", "NPL", "SIZE", "ABSGAP"])   # registered
d = winsor(d, ["ALLOW", "GCL", "NPL", "SIZE", "ABSGAP_G"])

def ols(x, y, rhs):
    return sm.OLS(x[y], sm.add_constant(x[rhs])).fit(cov_type="HC3", use_t=True)

def show(title, m, term):
    lo, hi = m.conf_int().loc[term]
    print(f"{title:45s} n={int(m.nobs):2d}  b={m.params[term]: .4f}  p={m.pvalues[term]:.3f}  CI=[{lo: .4f}, {hi: .4f}]")

def audit(x, gap="ABSGAP"):
    return ols(x, gap, ["BIG4", "SIZE", "NPL"])

raw["GAP"] = raw.ALLOW - raw.NCL
print("Table 1 (ratios in %)")
print((raw[["ALLOW", "NCL", "GAP", "NPL"]] * 100).describe().T[["mean", "std", "min", "50%", "max"]].round(2))

print("\nRegistered models")
m0 = ols(p, "NCL", ["ALLOW"]); show("Model 0: NCL on ALLOW", m0, "ALLOW")
p1 = audit(p); show("P1: ABSGAP on BIG4", p1, "BIG4")
print(f"P1 NPL coefficient {p1.params.NPL:.3f} (p={p1.pvalues.NPL:.3f}); R2 {p1.rsquared:.3f}")
q = p[p.coa_audited == 0]; show("P1 without COA-audited banks (registered)", audit(q), "BIG4")

print("\nRegistered robustness and diagnostics")
show("Without winsorising: slope", ols(raw, "NCL", ["ALLOW"]), "ALLOW")
p["LOG"] = np.log1p(p.ABSGAP)
show("log(1+ABSGAP): BIG4", ols(p, "LOG", ["BIG4", "SIZE", "NPL"]), "BIG4")
for y, X, k in [("NCL", ["ALLOW"], "ALLOW"), ("ABSGAP", ["BIG4", "SIZE", "NPL"], "BIG4")]:
    m = sm.QuantReg(p[y], sm.add_constant(p[X])).fit(q=.5)
    show(f"Median regression: {k}", m, k)
ta = raw.copy()
ta["ALLOW"] = ta.allowance_2024 / ta.total_assets_2024
ta["NCL"] = (ta.writeoffs_2025 - ta.recoveries_2025) / ta.total_assets_2024
ta["ABSGAP"] = (ta.ALLOW - ta.NCL).abs()
ta = winsor(ta, ["ALLOW", "NCL", "NPL", "SIZE", "ABSGAP"])
show("Scaled by total assets: slope", ols(ta, "NCL", ["ALLOW"]), "ALLOW")
show("Scaled by total assets: BIG4", audit(ta), "BIG4")
rng = np.random.default_rng(2026)
for y, X, k in [("NCL", ["ALLOW"], "ALLOW"), ("ABSGAP", ["BIG4", "SIZE", "NPL"], "BIG4")]:
    M, Y, j = sm.add_constant(p[X]).values, p[y].values, (["const"] + X).index(k)
    out = []
    for _ in range(2000):
        i = rng.integers(0, len(p), len(p))
        if np.linalg.matrix_rank(M[i]) == M.shape[1]:
            out.append(np.linalg.lstsq(M[i], Y[i], rcond=None)[0][j])
    print(f"Bootstrap 95% CI, {k}: {np.percentile(out, [2.5, 97.5]).round(4)}")
w = m0.t_test("ALLOW = 1")
print(f"Wald test slope = 1: p={float(w.pvalue):.4f}")
for name, y, X, k in [("Model 0", "NCL", ["ALLOW"], "ALLOW"), ("P1", "ABSGAP", ["BIG4", "SIZE", "NPL"], "BIG4")]:
    ex = sm.add_constant(p[X])
    fit = sm.OLS(p[y], ex).fit()
    hi = fit.get_influence().cooks_distance[0] > 4 / len(p)
    print(f"{name}: influential {list(p.bank[hi])}; Breusch-Pagan p={het_breuschpagan(fit.resid, ex)[1]:.2f}")
    if len(X) > 1:
        print("  VIF", [round(float(variance_inflation_factor(ex.values, i)), 2) for i in range(1, ex.shape[1])])
    show(f"{name} without influential", ols(p[~hi], y, X), k)

print("\nRegistered: return on assets, and 2025 provision as outcome")
x = raw.copy()
x["ROA"] = x.net_income_2024 / x.total_assets_2024
x["PCL"] = x.provision_2025 / x.gross_loans_2024
x["ABSGAP_P"] = (x.ALLOW - x.PCL).abs()
x = winsor(x, ["ALLOW", "NPL", "SIZE", "ABSGAP", "ROA", "PCL", "ABSGAP_P"])
show("P1 with return on assets", ols(x, "ABSGAP", ["BIG4", "SIZE", "NPL", "ROA"]), "BIG4")
show("Provision outcome: slope on ALLOW", ols(x, "PCL", ["ALLOW"]), "ALLOW")
show("Provision outcome: BIG4", ols(x, "ABSGAP_P", ["BIG4", "SIZE", "NPL"]), "BIG4")

print("\nExploratory checks")
rho, pv = spearmanr(p.ALLOW, p.NCL); print(f"Spearman rho={rho:.2f} p={pv:.2f}")
print(f"Pearson r(ALLOW,NCL)={np.corrcoef(p.ALLOW, p.NCL)[0,1]:.3f}  r(ALLOW,NPL)={np.corrcoef(p.ALLOW, p.NPL)[0,1]:.3f}")
loo = [ols(p.drop(i), "NCL", ["ALLOW"]).params.ALLOW for i in p.index]
print(f"Leave-one-bank-out slope: {min(loo):.2f} to {max(loo):.2f}")

def alt(title, bank, allow=None, ncl=None):
    x = p.copy(); i = x.bank == bank
    if allow is not None: x.loc[i, "ALLOW"] = allow
    x.loc[i, "NCL"] = ncl; show(title, ols(x, "NCL", ["ALLOW"]), "ALLOW")

r = p.set_index("bank")
alt("Land Bank without reverse repos", "LANDBANK", 70223.170 / 1316192.104, (15948.376 - 79.430) / 1316192.104)
alt("DBP other deduction as write-off", "DBP", ncl=r.NCL["DBP"] + 1487.785 / r.gross_loans_2024["DBP"])
alt("RCBC roll-forward write-offs", "RCBC", ncl=(11382 - r.recoveries_2025["RCBC"]) / r.gross_loans_2024["RCBC"])
show("Gross write-offs, 15 banks", ols(d, "GCL", ["ALLOW"]), "ALLOW")
show("BIG4, gross write-offs, 15 banks", audit(d, "ABSGAP_G"), "BIG4")
