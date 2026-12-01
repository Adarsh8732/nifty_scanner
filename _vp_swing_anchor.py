"""Swing-anchored Volume Profile test.

Compares fixed-lookback VP (last 20 weeks etc.) against SWING-ANCHORED VP
(last confirmed pivot → current). For each alert, finds the most recent
pivot of the appropriate type (swing LOW for demand alerts, swing HIGH for
supply) and computes VP from there to the alert bar. Records POC/HVN/VA
overlap and outcome.

Tests three pivot-detection sensitivities per TF (left=right window).
Reports a per-TF table of WR boost vs baseline for each variant.

Run:  python _vp_swing_anchor.py        # both TFs
      python _vp_swing_anchor.py 1d     # just 1d
      python _vp_swing_anchor.py 1wk    # just 1wk
"""
from __future__ import annotations
import sys, random
import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
random.seed(42)

from scanner import (detect_zones, is_approaching, zone_key,
                     calc_trade_levels, ALERT_MIN_SCORE,
                     entry_pct_for, require_dual_legout_for)

PIVOT_VARIANTS_1D  = [("sensitive", 3),  ("medium", 5),  ("strict", 10)]
PIVOT_VARIANTS_1WK = [("sensitive", 2),  ("medium", 3),  ("strict", 5)]
MIN_VP_BARS        = 10        # if anchor is closer than this, skip
MAX_VP_BARS        = 500       # safety cap

LARGE = ["RELIANCE","TCS","INFY","HDFCBANK","ICICIBANK","SBIN","ITC",
         "BHARTIARTL","LT","WIPRO","AXISBANK","MARUTI","HCLTECH","ASIANPAINT",
         "BAJFINANCE","NTPC","POWERGRID","ULTRACEMCO","SUNPHARMA","TITAN"]
MID   = ["BEL","BHEL","TATAPOWER","DLF","PFC","CANBK","GAIL","PNB","INDIANB",
         "ADANIPORTS","JSWSTEEL","SAIL","RECLTD","VEDL","BANKBARODA","TVSMOTOR",
         "MOTHERSON","HINDALCO","GMRAIRPORT","TATACONSUM"]
SMALL = ["IDEA","YESBANK","SUZLON","RPOWER","MTNL","IRCON","RVNL","HAL",
         "MAZDOCK","BDL"]
SAMPLE = LARGE + MID + SMALL


def fetch_history(symbol: str, tf: str) -> pd.DataFrame | None:
    import yfinance as yf
    period = {"1d": "5y", "1wk": "max"}.get(tf, "5y")
    try:
        df = yf.download(f"{symbol}.NS", period=period, interval=tf,
                         progress=False, auto_adjust=False, actions=False,
                         threads=False)
    except Exception:
        return None
    if df is None or df.empty:
        return None
    if hasattr(df.columns, "nlevels") and df.columns.nlevels > 1:
        df.columns = df.columns.get_level_values(0)
    return df.dropna(subset=["Close"]).reset_index(drop=True)


def find_last_pivot_low(df: pd.DataFrame, t: int, lr: int) -> int | None:
    """Most recent confirmed pivot LOW strictly before bar t.
    Confirmed = lr bars on each side. Returns its index or None."""
    L = df["Low"].values
    for i in range(t - 1 - lr, lr - 1, -1):
        if all(L[i] < L[j] for j in range(i - lr, i)) and \
           all(L[i] < L[j] for j in range(i + 1, i + lr + 1)):
            return i
    return None


def find_last_pivot_high(df: pd.DataFrame, t: int, lr: int) -> int | None:
    H = df["High"].values
    for i in range(t - 1 - lr, lr - 1, -1):
        if all(H[i] > H[j] for j in range(i - lr, i)) and \
           all(H[i] > H[j] for j in range(i + 1, i + lr + 1)):
            return i
    return None


def vp(df_window: pd.DataFrame, bins: int = 50):
    if df_window is None or len(df_window) < MIN_VP_BARS:
        return None
    if df_window["Volume"].sum() <= 0:
        return None
    lo, hi = float(df_window["Low"].min()), float(df_window["High"].max())
    if hi <= lo:
        return None
    edges = np.linspace(lo, hi, bins + 1)
    centers = (edges[:-1] + edges[1:]) / 2.0
    vbin = np.zeros(bins)
    L = df_window["Low"].values; H = df_window["High"].values
    V = df_window["Volume"].values
    for i in range(len(df_window)):
        if H[i] <= L[i] or V[i] <= 0: continue
        mask = (centers >= L[i]) & (centers <= H[i])
        n = mask.sum()
        if n: vbin[mask] += V[i] / n
    if vbin.sum() <= 0: return None
    poc_idx = int(vbin.argmax())
    poc = float(centers[poc_idx])
    total = vbin.sum()
    cum = vbin[poc_idx]
    lo_i = hi_i = poc_idx
    while cum < 0.70 * total:
        up = vbin[hi_i+1] if hi_i+1 < bins else 0
        dn = vbin[lo_i-1] if lo_i-1 >= 0    else 0
        if up >= dn and hi_i+1 < bins:
            hi_i += 1; cum += up
        elif lo_i-1 >= 0:
            lo_i -= 1; cum += dn
        else: break
    nz = vbin[vbin > 0]
    hvn_thresh = np.percentile(nz, 80) if len(nz) else 0
    hvn_levels = [float(c) for c, v in zip(centers, vbin) if v >= hvn_thresh]
    return poc, hvn_levels, float(centers[hi_i]), float(centers[lo_i])


def simulate(df_future: pd.DataFrame, zone: dict, max_bars: int) -> str:
    tl = calc_trade_levels(zone)
    entry, sl, target = tl["entry"], tl["sl"], tl["target"]
    is_dem = zone["type"] == "demand"
    triggered = False
    for _, row in df_future.head(max_bars).iterrows():
        H, L = row["High"], row["Low"]
        if not triggered:
            if (is_dem and L <= entry) or (not is_dem and H >= entry):
                triggered = True
            else:
                continue
        if is_dem:
            if L <= sl: return "LOSS"
            if H >= target: return "WIN"
        else:
            if H >= sl: return "LOSS"
            if L <= target: return "WIN"
    return "LIVE"


def analyze(sym: str, tf: str, lrs: list[int], max_fwd: int):
    df = fetch_history(sym, tf)
    if df is None or len(df) < 200: return []
    out = []
    seen = set()
    min_start = 60
    for t in range(min_start, len(df) - max_fwd):
        snap = df.iloc[:t+1]
        cn = float(snap["Close"].iloc[-1])
        z = detect_zones(snap, close_now_override=cn,
                         use_close_beyond_legin=True,
                         entry_pct=entry_pct_for(tf),
                         require_dual_legout=require_dual_legout_for(tf))
        for ztype in ("demand", "supply"):
            zz = z.get(ztype)
            if zz is None or zz["score"] < ALERT_MIN_SCORE: continue
            if not is_approaching(cn, zz, tf): continue
            k = zone_key(sym, zz)
            if k in seen: continue
            seen.add(k)
            outcome = simulate(df.iloc[t+1:], zz, max_fwd)
            z_lo = min(zz["proximal"], zz["distal"])
            z_hi = max(zz["proximal"], zz["distal"])
            tags = {}
            for lr in lrs:
                # Demand → last pivot LOW; Supply → last pivot HIGH
                if ztype == "demand":
                    anchor = find_last_pivot_low(df, t, lr)
                else:
                    anchor = find_last_pivot_high(df, t, lr)
                if anchor is None or (t - anchor) < MIN_VP_BARS:
                    tags[lr] = None
                    continue
                window = df.iloc[anchor:t+1].head(MAX_VP_BARS)
                vpr = vp(window)
                if vpr is None:
                    tags[lr] = None
                    continue
                poc, hvns, vah, val = vpr
                tags[lr] = {
                    "poc": z_lo <= poc <= z_hi,
                    "hvn": any(z_lo <= h <= z_hi for h in hvns),
                    "in_va": val <= z_lo and z_hi <= vah,
                    "n_bars_in_window": t - anchor + 1,
                }
            out.append({"outcome": outcome, "tags": tags, "ztype": ztype})
    return out


def report(records, variants, tf):
    resolved = [r for r in records if r["outcome"] in ("WIN", "LOSS")]
    nT = len(resolved); nW = sum(1 for r in resolved if r["outcome"] == "WIN")
    base = nW / nT if nT else 0
    print(f"\n  TF={tf}  baseline: N={nT}  WR={base*100:.1f}%\n")
    print(f"  {'variant':<10}  {'lr':>3}  {'avg_win':>7}  "
          f"{'POC':>22}  {'HVN':>22}  {'in_VA':>22}")
    print("  " + "-" * 95)
    for name, lr in variants:
        bucket_with_anchor = [r for r in resolved if r["tags"].get(lr)]
        win_lengths = [r["tags"][lr]["n_bars_in_window"]
                       for r in bucket_with_anchor]
        avg_win = int(np.mean(win_lengths)) if win_lengths else 0
        row = f"  {name:<10}  {lr:>3}  {avg_win:>7}"
        for flag in ("poc", "hvn", "in_va"):
            bucket = [r for r in resolved if r["tags"].get(lr) and r["tags"][lr][flag]]
            n = len(bucket)
            if n < 5:
                row += f"  {'—':>22}"
            else:
                w = sum(1 for r in bucket if r["outcome"] == "WIN") / n
                d = (w - base) * 100
                mark = " ✓" if d >= 5 else (" ✗" if d <= -5 else "  ")
                row += f"  N={n:>3} WR={w*100:.1f}% {d:+5.1f}pp{mark}"
        print(row)


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else None
    plans = []
    if only in (None, "1d"):  plans.append(("1d",  PIVOT_VARIANTS_1D,  120))
    if only in (None, "1wk"): plans.append(("1wk", PIVOT_VARIANTS_1WK, 52))
    for tf, variants, mf in plans:
        lrs = [lr for _, lr in variants]
        print(f"\n{'═'*100}\nTF = {tf}  (variants: {variants})\n{'═'*100}")
        all_recs = []
        for i, sym in enumerate(SAMPLE, 1):
            try:
                all_recs.extend(analyze(sym, tf, lrs, mf))
            except Exception:
                pass
            if i % 10 == 0:
                print(f"  ... {i}/{len(SAMPLE)} done ({len(all_recs)} alerts)")
        report(all_recs, variants, tf)


if __name__ == "__main__":
    main()
