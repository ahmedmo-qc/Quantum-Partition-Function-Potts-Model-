# build_complexity_metrics.py  (fixed for pandas + dtype issues)
import pandas as pd, numpy as np, pathlib, re
from scipy.stats import linregress

# ── 1. folder paths ────────────────────────────────────────────
root      = pathlib.Path(r"C:\Users\User\Desktop\partition-analysis")
runtime_p = root / "runtimes"
error_p   = root / "errors"

# ── 2. helper to load ANY runtime CSV ──────────────────────────
def load_runtime(csv_path: pathlib.Path) -> pd.DataFrame:
    with open(csv_path, "r", newline="") as fh:
        has_header = bool(re.search('[A-Za-z]', fh.readline().strip()))
    if has_header:
        df = pd.read_csv(csv_path)
        time_cols = [c for c in df.columns if re.search("(sec|time)", c, re.I)]
        time_col  = time_cols[0] if time_cols else df.columns[1]
        n_col     = df.columns[0]
        df = df.rename(columns={n_col: "n", time_col: "Seconds"})
    else:
        df = pd.read_csv(csv_path, header=None, names=["n", "Seconds"])

    # >>> Force numeric dtype (fixes the log10 error) <<<
    df["n"]       = pd.to_numeric(df["n"], errors="coerce")
    df["Seconds"] = pd.to_numeric(df["Seconds"], errors="coerce")
    df  = df.dropna(subset=["n", "Seconds"])              # drop bad rows
    df["Method"] = csv_path.stem.strip()
    return df[["Method", "n", "Seconds"]]

# ── 3. combine runtimes ────────────────────────────────────────
frames = [load_runtime(f) for f in runtime_p.glob("*.csv")]
if not frames:
    raise SystemExit("No CSV files found in runtimes/")
runtime_long = pd.concat(frames, ignore_index=True)
runtime_long.to_csv(root / "runtime_long.csv", index=False)


# ── 4. runtime summary (pandas ≥1.5 syntax) ───────────────────
rt_summary = (
    runtime_long.groupby("Method")
      .agg(mean_sec   = ("Seconds",  "mean"),
           median_sec = ("Seconds",  "median"),
           max_sec    = ("Seconds",  "max"),
           max_n      = ("n",        "max"))
      .reset_index()
)
rt_summary.to_csv(root / "runtime_summary.csv", index=False)

# ── 5. empirical slope  t ≈ n^β  (convert to float arrays) ─────
rows = []
for m, grp in runtime_long.groupby("Method"):
    if len(grp) < 3:
        continue
    grp  = grp.sort_values("n")
    tail = grp.iloc[len(grp)//2:] if len(grp) >= 6 else grp
    x = np.log10(tail["n"].to_numpy(dtype=float))
    y = np.log10(tail["Seconds"].to_numpy(dtype=float))
    β, α, r, p, std = linregress(x, y)
    rows.append({"Method": m, "Slope": round(β,3), "r_value": round(r,3)})
pd.DataFrame(rows).to_csv(root / "slope_summary.csv", index=False)

# ── 6. error summary ───────────────────────────────────────────
errs = []
for f in error_p.glob("*vs_Exact*.csv"):
    tag = re.match(r"([A-Za-z]+)_vs", f.stem).group(1)
    df  = pd.read_csv(f)
    pct = [c for c in df.columns if re.search("percent", c, re.I)][0]
    errs.append({
        "Method"    : tag,
        "mean_pct"  : df[pct].mean(),
        "median_pct": df[pct].median(),
        "max_pct"   : df[pct].max()
    })
pd.DataFrame(errs).to_csv(root / "error_summary.csv", index=False)

print("✓ Created runtime_summary.csv, slope_summary.csv, error_summary.csv")
