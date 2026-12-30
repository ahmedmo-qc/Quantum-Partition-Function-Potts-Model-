import pandas as pd, pathlib, re, numpy as np

root      = pathlib.Path(r"C:\Users\User\Desktop\partition-analysis")
error_p   = root / "errors"
save_as   = root / "crossover_thresholds.csv"

# ── settings ─────────────────────────────────────────────
DROP_SMALL_N   = True    # False if you want to keep every row
SMALL_N_LIMIT  = 50      # rows with n ≤ this value get removed
thresholds     = [1.0, 0.1, 0.01]     # %, ordered high→low
# ─────────────────────────────────────────────────────────

records = []

for f in error_p.glob("*vs_Exact*.csv"):
    tag = re.match(r"([A-Za-z]+)_vs", f.stem).group(1)   # HR / FFT / Pentagonal
    df  = pd.read_csv(f)
    pctcol = [c for c in df.columns if re.search("percent", c, re.I)][0]

    if DROP_SMALL_N:
        df = df[df["n"] > SMALL_N_LIMIT]

    line = {"Method": tag}
    for thr in thresholds:
        try:
            idx = df[df[pctcol] < thr].index[0]
            n_val = int(df.loc[idx, "n"])
        except IndexError:
            n_val = np.nan   # never drops below threshold
        line[f"n@{thr}%"] = n_val
    records.append(line)

pd.DataFrame(records).to_csv(save_as, index=False)
print("✓ wrote", save_as)
