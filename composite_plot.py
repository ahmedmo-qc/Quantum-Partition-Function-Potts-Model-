# composite_plot.py  –  Four-panel complexity dashboard (robust)
import pandas as pd, numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

sns.set_theme(style="ticks", font="serif")
root = Path(__file__).parent

# ── load data ────────────────────────────────────────
run_long   = pd.read_csv(root / "runtime_long.csv")          # Method,n,Seconds
rt_sum     = pd.read_csv(root / "runtime_summary.csv")       # Method,mean_sec,max_sec
slope_sum  = pd.read_csv(root / "slope_summary.csv")         # Method,Slope
err_sum    = pd.read_csv(root / "error_summary.csv")         # Method,mean_pct
hr_err_raw = pd.read_csv(root / "errors" / "HR_vs_Exact_pn_1_to_5000.csv")

eps = 1e-12  # small positive value for log axes

# enforce positivity
run_long["Seconds"].replace(0, eps, inplace=True)
for col in ["mean_sec", "max_sec"]:      # runtime summary
    rt_sum[col].replace(0, eps, inplace=True)
err_sum["mean_pct"].replace(0, eps, inplace=True)
pct_col = [c for c in hr_err_raw.columns if "percent" in c.lower()][0]
hr_err_raw[pct_col].replace(0, eps, inplace=True)

# sanity print
print("Min positive Seconds:", run_long["Seconds"].min())
print("Min positive mean_pct:", err_sum["mean_pct"].min())

# ── canvas ───────────────────────────────────────────
fig, ax = plt.subplots(2, 2, figsize=(11, 9))

# (A) runtime curves
ax_rt = ax[0,0]
sns.lineplot(data=run_long, x="n", y="Seconds", hue="Method", legend=False, ax=ax_rt)
ax_rt.set_xscale("log"); ax_rt.set_yscale("log")
ax_rt.set_xlabel("$n$"); ax_rt.set_ylabel("Seconds")
ax_rt.set_title("Runtime vs $n$")
ax_rt.set_ylim(bottom=eps)

for exp, style in [(0.5,'--'), (1.5,':'), (2,'-.')]:
    n=np.array([50,1e4]); ax_rt.plot(n,1e-6*n**exp,style,c='grey',alpha=.4)
    ax_rt.text(1.2e4,1e-6*1e4**exp,f"$n^{{{exp}}}$",va='center')

# (B) β bars
theory_map={"FFT":2,"Euler":1.5,"Pentagonal":1.5,"HRR":0.5,"Hardy":0.5,"PartitionsP":0.5}
def tag(m):
    if "FFT" in m: return "FFT"
    if "Euler" in m or "Pent" in m: return "Euler"
    if "HRR" in m: return "HRR"
    if "Hardy" in m: return "Hardy"
    return "PartitionsP"

β_df=slope_sum.copy()
β_df["Theory"]=β_df["Method"].apply(lambda m:theory_map.get(tag(m),np.nan))
β_df=β_df.sort_values("Slope")

ax_beta=ax[0,1]
ax_beta.barh(β_df["Method"],β_df["Slope"],color="steelblue",label=r"$\beta_{\rm emp}$")
ax_beta.scatter(β_df["Theory"],β_df["Method"],color="orange",zorder=3,label=r"$\beta_{\rm theo}$")
ax_beta.set_xlabel(r"Slope $\beta$")
ax_beta.set_title("Empirical vs Theoretical Complexity")
ax_beta.legend()

# (C) speed-vs-accuracy
df_sa=rt_sum.merge(err_sum,on="Method")
df_sa.replace(0,eps,inplace=True)

ax_sa=ax[1,0]
ax_sa.scatter(df_sa["mean_sec"],df_sa["mean_pct"],s=df_sa["max_sec"]*60,alpha=.7)
for _,r in df_sa.iterrows():
    ax_sa.text(r["mean_sec"]*1.15,r["mean_pct"]*1.1,r["Method"],fontsize=8)
ax_sa.set_xscale("log"); ax_sa.set_yscale("log")
ax_sa.set_xlim(left=eps); ax_sa.set_ylim(bottom=eps)
ax_sa.set_xlabel("Mean runtime (s)"); ax_sa.set_ylabel("Mean % error")
ax_sa.set_title("Speed vs Accuracy\n(bubble = max time)")

# (D) HR percent-error
ax_hr=ax[1,1]
ax_hr.semilogy(hr_err_raw["n"],hr_err_raw[pct_col],c="firebrick")
ax_hr.set_xlabel("$n$"); ax_hr.set_ylabel("% error")
ax_hr.set_title("Hardy–Ramanujan error collapse")
ax_hr.set_ylim(bottom=eps)

plt.tight_layout()
out=root/"complexity_composite.png"
fig.savefig(out,dpi=300)
print("✓ Saved",out)
