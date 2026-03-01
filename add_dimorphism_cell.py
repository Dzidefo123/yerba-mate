import json

with open('C:/Users/kalom/Downloads/yerba/yerba_mate_biennial_growth_new.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

cell_code = r'''
"""
================================================================================
SEXUAL DIMORPHISM ANALYSIS DRIVEN BY R:FR LIGHT QUALITY
================================================================================

Research question:
  Does R:FR ratio modulate sexual dimorphism in Ilex paraguariensis (yerba mate)?

Dr. Miroslava's hypothesis:
  Stress — specifically low R:FR caused by canopy shade — amplifies sexual
  dimorphism. Low R:FR activates phytochrome-mediated shade-avoidance responses
  that differ between male and female plants, revealing morphological dimorphism
  otherwise masked under high-light monoculture conditions.

Traits analysed per sex × system (Forest / Monoculture):
  acaule   — shoot / stem elongation (cm)
  aEN      — number of new internodes added
  IL       — internode length (cm) = acaule / aEN
  aAF      — leaf area increment (cm²)
  afolhas  — number of leaves added
  LS       — leaf size (cm² leaf⁻¹) = aAF / afolhas

Notation: MO = Monoculture  |  FUS = Forest (fuseau / shade system)
================================================================================
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns
from scipy import stats
from scipy.stats import mannwhitneyu, ttest_ind, pearsonr, spearmanr
import warnings
warnings.filterwarnings("ignore")

DATA_DIR = "C:/Users/kalom/Downloads/yerba/yerba mate data/"
OUT_DIR  = "C:/Users/kalom/Downloads/yerba/"

plt.style.use("seaborn-v0_8-whitegrid")
COLORS = {"Female-Forest": "#2ecc71", "Male-Forest": "#27ae60",
          "Female-Monoculture": "#e74c3c", "Male-Monoculture": "#c0392b"}
SEX_COLORS = {"Female": "#9b59b6", "Male": "#3498db"}

print("=" * 80)
print("SECTION 1: LOAD MORPHOLOGICAL DATA")
print("=" * 80)

# --------------------------------------------------------------------------
# Observation dates from CADA PLANTA (25 monthly obs, Jun 2003 – Jun 2005)
# --------------------------------------------------------------------------
cada = pd.read_csv(DATA_DIR + "CADA PLANTA - Cada planta.csv")
cada["date"] = pd.to_datetime(cada["data"], dayfirst=True)
cada["month_label"] = cada["date"].dt.strftime("%B %Y")
obs_dates = cada[["obs", "date", "month_label", "gd"]].reset_index(drop=True)
obs_dates["obs_idx"] = obs_dates.index          # 0-24
obs_dates["is_growing"] = (cada["acauleMO"] > 0).astype(int)

# --------------------------------------------------------------------------
# Load the four Medias files (first 5 cols = group mean for that sex/system)
# --------------------------------------------------------------------------
def load_medias(path, group_label, mean_cols):
    df = pd.read_csv(path)
    out = df[mean_cols].copy()
    out.columns = ["acaule", "aEN", "afolhas", "aAF", "qfolhas"]
    out["group"] = group_label
    out["obs_idx"] = out.index
    return out

fus_f = load_medias(DATA_DIR + "Medias_FUS.FEMALE - Sheet1.csv",
                    "Female-Forest",  ["acauleFUSF","aENFUSF","afolhasFUSF","aAFFUSF","qfolhasFUSF"])
fus_m = load_medias(DATA_DIR + "Medias_FUS.MALE - Sheet1.csv",
                    "Male-Forest",    ["acauleFUSM","aENFUSM","afolhasFUSM","aAFFUSM","qfolhasFUSM"])
mof_f = load_medias(DATA_DIR + "Medias_MOF.FEMALE - Sheet1.csv",
                    "Female-Monoculture", ["acauleMOF","aENMOF","afolhasMOF","aAFMOF","qfolhasMOF"])
mof_m = load_medias(DATA_DIR + "Medias_MOF.MALE - Sheet1.csv",
                    "Male-Monoculture",   ["acauleMOM","aENMOM","afolhasMOM","aAFMOM","qfolhasMOM"])

morph = pd.concat([fus_f, fus_m, mof_f, mof_m], ignore_index=True)

# Derived traits
morph["IL"] = np.where(morph["aEN"] > 0, morph["acaule"] / morph["aEN"], np.nan)
morph["LS"] = np.where(morph["afolhas"] > 0, morph["aAF"] / morph["afolhas"], np.nan)

# Add date metadata
morph = morph.merge(obs_dates, on="obs_idx", how="left")
morph["sex"]    = morph["group"].str.split("-").str[0]
morph["system"] = morph["group"].str.split("-").str[1]

print(f"Morphological data: {len(morph)} records  ({morph['group'].nunique()} groups × {morph['obs_idx'].nunique()} obs)")
print(f"Date range: {morph['date'].min().date()} → {morph['date'].max().date()}")
print(f"\nGroup means (all observations):")
summary = morph.groupby("group")[["acaule","aEN","IL","aAF","LS"]].mean().round(2)
print(summary.to_string())

print("\n" + "=" * 80)
print("SECTION 2: COMPUTE R:FR RATIOS FROM RED / FARRED DATA")
print("=" * 80)

red_df = pd.read_csv(OUT_DIR + "all_Red_data_v2.3.csv")
far_df = pd.read_csv(OUT_DIR + "all_FarRed_data_v2.3.csv")

# Monthly mean R and FR by Location (Forest / Monoculture only)
for df, label in [(red_df,"Red"), (far_df,"FarRed")]:
    df["Month_Location"] = df["Month"] + "_" + df["Location"]

r_monthly  = (red_df[red_df["Location"].isin(["Forest","Monoculture"])]
              .groupby(["Month","Location"])["Value"].mean()
              .reset_index().rename(columns={"Value":"R_mean"}))
fr_monthly = (far_df[far_df["Location"].isin(["Forest","Monoculture"])]
              .groupby(["Month","Location"])["Value"].mean()
              .reset_index().rename(columns={"Value":"FR_mean"}))

rfr_monthly = r_monthly.merge(fr_monthly, on=["Month","Location"])
rfr_monthly["RFR"] = rfr_monthly["R_mean"] / rfr_monthly["FR_mean"]

# Month string → date for merging
month_map = {
    "November 2003":"2003-11","September 2003":"2003-09",
    "January 2004":"2004-01","March 2004":"2004-03",
    "May 2004":"2004-05","July 2004":"2004-07",
    "September 2004":"2004-09","November 2004":"2004-11",
    "January 2005":"2005-01","March 2005":"2005-03",
    "May 2005":"2005-05",
}
rfr_monthly["year_month"] = rfr_monthly["Month"].map(month_map)

print("Monthly R:FR ratios:")
rfr_pivot = rfr_monthly.pivot(index="Month", columns="Location", values="RFR").round(3)
print(rfr_pivot.to_string())

print(f"\nForest  R:FR mean: {rfr_monthly[rfr_monthly.Location=='Forest']['RFR'].mean():.3f}")
print(f"Mono    R:FR mean: {rfr_monthly[rfr_monthly.Location=='Monoculture']['RFR'].mean():.3f}")

# Map R:FR to morphological data observations by nearest calendar month
morph["year_month"] = morph["date"].dt.to_period("M").astype(str)

# For Forest groups use Forest R:FR; for Monoculture groups use Monoculture R:FR
def get_rfr(row):
    loc = "Forest" if row["system"] == "Forest" else "Monoculture"
    ym  = row["year_month"]
    match = rfr_monthly[(rfr_monthly["Location"] == loc) & (rfr_monthly["year_month"] == ym)]
    if len(match):
        return match["RFR"].values[0]
    # Nearest month fallback
    all_loc = rfr_monthly[rfr_monthly["Location"] == loc].copy()
    if all_loc.empty:
        return np.nan
    all_loc["diff"] = abs(pd.to_datetime(all_loc["year_month"]) - pd.to_datetime(ym))
    return all_loc.sort_values("diff")["RFR"].values[0]

morph["RFR"] = morph.apply(get_rfr, axis=1)

n_with_rfr = morph["RFR"].notna().sum()
print(f"\nMorphological records with R:FR data: {n_with_rfr}/{len(morph)}")

print("\n" + "=" * 80)
print("SECTION 3: SEXUAL DIMORPHISM — DESCRIPTIVE STATISTICS")
print("=" * 80)

traits = [("acaule","Shoot Elongation (cm)"),
          ("aEN","No. Internodes"),
          ("IL","Internode Length (cm)"),
          ("aAF","Leaf Area (cm²)"),
          ("LS","Leaf Size (cm²/leaf)")]

for system in ["Forest","Monoculture"]:
    print(f"\n--- {system} ---")
    sub = morph[morph["system"] == system]
    for col, label in traits:
        vals = sub.groupby("sex")[col].agg(["mean","std","count"])
        f_mean = vals.loc["Female","mean"] if "Female" in vals.index else np.nan
        m_mean = vals.loc["Male","mean"]   if "Male"   in vals.index else np.nan
        try:
            f_vals = sub[sub.sex=="Female"][col].dropna()
            m_vals = sub[sub.sex=="Male"][col].dropna()
            _, p_mw = mannwhitneyu(f_vals, m_vals, alternative="two-sided")
            sig = "***" if p_mw < 0.001 else "**" if p_mw < 0.01 else "*" if p_mw < 0.05 else "ns"
        except:
            p_mw, sig = np.nan, "ns"
        sdi = ((m_mean - f_mean) / (abs(m_mean) + abs(f_mean) + 1e-9)) * 2 if not np.isnan(f_mean) else np.nan
        print(f"  {label:30s}  F={f_mean:7.2f}  M={m_mean:7.2f}  SDI={sdi:+.3f}  p={p_mw:.3f}{sig}")

print("\n" + "=" * 80)
print("SECTION 4: R:FR CORRELATION WITH MORPHOLOGICAL TRAITS")
print("=" * 80)

print("\nSpearman correlations (R:FR vs trait) by sex × system:")
header = f"  {'Trait':28s} {'Female-Forest':>14} {'Male-Forest':>12} {'Female-Mono':>14} {'Male-Mono':>13}"
print(header)
print("  " + "-" * 85)

for col, label in traits:
    row_str = f"  {label:28s}"
    for grp in ["Female-Forest","Male-Forest","Female-Monoculture","Male-Monoculture"]:
        sub = morph[(morph["group"] == grp) & morph[col].notna() & morph["RFR"].notna()]
        if len(sub) >= 5:
            r, p = spearmanr(sub["RFR"], sub[col])
            sig = "*" if p < 0.05 else " "
            row_str += f"  r={r:+.3f}{sig}({len(sub):2d})"
        else:
            row_str += f"  {'n/a':>10}"
    print(row_str)

print("\n" + "=" * 80)
print("SECTION 5: SEXUAL DIMORPHISM INDEX vs R:FR")
print("=" * 80)

# SDI per observation and system
dimorphism_rows = []
for obs_idx in morph["obs_idx"].unique():
    obs_data = morph[morph["obs_idx"] == obs_idx]
    for system in ["Forest","Monoculture"]:
        f_row = obs_data[(obs_data["sex"]=="Female") & (obs_data["system"]==system)]
        m_row = obs_data[(obs_data["sex"]=="Male")   & (obs_data["system"]==system)]
        if f_row.empty or m_row.empty:
            continue
        rfr_val = f_row["RFR"].values[0]
        date_val = f_row["date"].values[0]
        growing  = f_row["is_growing"].values[0]
        for col, label in traits:
            fv = f_row[col].values[0]
            mv = m_row[col].values[0]
            if pd.isna(fv) or pd.isna(mv):
                continue
            denom = abs(fv) + abs(mv)
            sdi = ((mv - fv) / denom) * 2 if denom > 0 else 0.0
            dimorphism_rows.append({
                "obs_idx": obs_idx, "date": date_val, "system": system,
                "trait": col, "trait_label": label,
                "female": fv, "male": mv, "SDI": sdi,
                "RFR": rfr_val, "is_growing": growing
            })

sdi_df = pd.DataFrame(dimorphism_rows)
sdi_df["RFR_cat"] = pd.cut(sdi_df["RFR"], bins=3, labels=["Low R:FR\n(shade)", "Mid R:FR", "High R:FR\n(open)"])

print(f"\nSDI records: {len(sdi_df)}  ({sdi_df['RFR'].notna().sum()} with R:FR data)")
print("\nMean SDI by R:FR category and system:")
if sdi_df["RFR"].notna().any():
    pivot_sdi = sdi_df[sdi_df["RFR"].notna()].groupby(["system","trait","RFR_cat"])["SDI"].mean().unstack()
    print(pivot_sdi.round(3).to_string())

# Correlation: SDI ~ R:FR
print("\nSpearman correlation between R:FR and |SDI| (stress amplifies dimorphism):")
for system in ["Forest","Monoculture"]:
    for col, label in traits:
        sub = sdi_df[(sdi_df["system"]==system) & (sdi_df["trait"]==col) & sdi_df["RFR"].notna()]
        if len(sub) >= 5:
            r, p = spearmanr(sub["RFR"], sub["SDI"].abs())
            sig = "*" if p < 0.05 else " "
            print(f"  {system:12s}  {label:28s}  r={r:+.3f}{sig}  p={p:.3f}")

print("\n" + "=" * 80)
print("SECTION 6: PUBLICATION FIGURES")
print("=" * 80)

# -----------------------------------------------------------
# Figure A: R:FR ratio over time — Forest vs Monoculture
# -----------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
for ax, loc, color, title in [
    (axes[0], "Forest", "#27ae60", "Forest (shade system)"),
    (axes[1], "Monoculture", "#e74c3c", "Monoculture (open system)")
]:
    sub = rfr_monthly[rfr_monthly["Location"] == loc].sort_values("year_month")
    ax.bar(range(len(sub)), sub["RFR"], color=color, alpha=0.75, edgecolor="k", linewidth=0.5)
    ax.axhline(1.0, color="gray", lw=1.2, ls="--", label="R:FR = 1.0")
    ax.set_xticks(range(len(sub)))
    ax.set_xticklabels(sub["Month"].str.replace(" 20", "\n'"), rotation=45, ha="right", fontsize=8)
    ax.set_ylabel("R:FR Ratio", fontsize=11)
    ax.set_title(f"{title}", fontsize=12, fontweight="bold")
    ax.set_ylim(0, sub["RFR"].max() * 1.25)
    ax.legend(fontsize=9)
fig.suptitle("Monthly R:FR Light Quality — Forest vs Monoculture\n"
             "Low R:FR = shade/phytochrome stress; High R:FR = full sun",
             fontsize=13, fontweight="bold")
plt.tight_layout()
plt.savefig(OUT_DIR + "Fig_RFR_Temporal.png", dpi=150, bbox_inches="tight")
plt.close()
print("✅ Saved: Fig_RFR_Temporal.png")

# -----------------------------------------------------------
# Figure B: Trait comparison Male vs Female by System
# -----------------------------------------------------------
trait_cols  = ["acaule", "aEN", "IL", "aAF", "LS"]
trait_labels = ["Shoot elongation\n(cm)", "No. internodes", "Internode length\n(cm)",
                "Leaf area\n(cm²)", "Leaf size\n(cm²/leaf)"]

fig, axes = plt.subplots(2, 5, figsize=(18, 9), sharey=False)
growing_only = morph[morph["is_growing"] == 1]

for row_idx, system in enumerate(["Forest", "Monoculture"]):
    sub = growing_only[growing_only["system"] == system]
    for col_idx, (col, lbl) in enumerate(zip(trait_cols, trait_labels)):
        ax = axes[row_idx, col_idx]
        f_data = sub[sub["sex"] == "Female"][col].dropna()
        m_data = sub[sub["sex"] == "Male"][col].dropna()
        # Boxplot
        bp = ax.boxplot([f_data, m_data], labels=["Female", "Male"],
                        patch_artist=True, widths=0.5,
                        medianprops=dict(color="black", lw=2))
        bp["boxes"][0].set_facecolor("#9b59b6")
        bp["boxes"][1].set_facecolor("#3498db")
        for patch in bp["boxes"]:
            patch.set_alpha(0.7)
        # Significance test
        try:
            _, p = mannwhitneyu(f_data, m_data, alternative="two-sided")
            sig_str = "***" if p < 0.001 else "**" if p < 0.01 else "*" if p < 0.05 else "ns"
            y_top = max(f_data.max(), m_data.max()) * 1.12 if len(f_data) and len(m_data) else 1
            ax.annotate(sig_str, xy=(1.5, y_top), ha="center", fontsize=12,
                        color="black" if sig_str != "ns" else "gray")
        except:
            pass
        ax.set_title(lbl, fontsize=9)
        if col_idx == 0:
            ax.set_ylabel(f"{system}\nValue", fontsize=9)

fig.suptitle("Sexual Dimorphism in Shoot Morphology: Growing Periods Only\n"
             "Female (purple) vs Male (blue) — Forest and Monoculture systems",
             fontsize=13, fontweight="bold")
plt.tight_layout()
plt.savefig(OUT_DIR + "Fig_SexualDimorphism_Traits.png", dpi=150, bbox_inches="tight")
plt.close()
print("✅ Saved: Fig_SexualDimorphism_Traits.png")

# -----------------------------------------------------------
# Figure C: R:FR vs Trait — scatter with regression per sex
# -----------------------------------------------------------
morph_rfr = morph[morph["RFR"].notna()].copy()
fig, axes = plt.subplots(2, 5, figsize=(18, 9), sharey=False)

for row_idx, system in enumerate(["Forest", "Monoculture"]):
    sub = morph_rfr[morph_rfr["system"] == system]
    for col_idx, (col, lbl) in enumerate(zip(trait_cols, trait_labels)):
        ax = axes[row_idx, col_idx]
        for sex, color, marker in [("Female","#9b59b6","o"), ("Male","#3498db","s")]:
            d = sub[sub["sex"] == sex][[col,"RFR"]].dropna()
            if d.empty:
                continue
            ax.scatter(d["RFR"], d[col], c=color, marker=marker,
                       alpha=0.7, s=40, label=sex, zorder=3)
            # Regression line
            if len(d) >= 5:
                m_reg, b_reg, r_val, p_val, _ = stats.linregress(d["RFR"], d[col])
                x_line = np.linspace(d["RFR"].min(), d["RFR"].max(), 50)
                ax.plot(x_line, m_reg * x_line + b_reg, color=color,
                        lw=1.8, alpha=0.85,
                        ls="-" if p_val < 0.05 else "--",
                        label=f"{sex} r={r_val:.2f}{'*' if p_val<0.05 else ''}")
        ax.set_xlabel("R:FR ratio", fontsize=8)
        ax.set_title(lbl, fontsize=9)
        ax.legend(fontsize=7, loc="best")
        if col_idx == 0:
            ax.set_ylabel(f"{system}", fontsize=9, fontweight="bold")

fig.suptitle("R:FR Light Quality vs Morphological Traits by Sex\n"
             "Solid line = significant regression (p<0.05), dashed = non-significant",
             fontsize=13, fontweight="bold")
plt.tight_layout()
plt.savefig(OUT_DIR + "Fig_RFR_vs_Traits.png", dpi=150, bbox_inches="tight")
plt.close()
print("✅ Saved: Fig_RFR_vs_Traits.png")

# -----------------------------------------------------------
# Figure D: Sexual Dimorphism Index vs R:FR
# -----------------------------------------------------------
if not sdi_df.empty and sdi_df["RFR"].notna().any():
    sdi_sub = sdi_df[sdi_df["RFR"].notna()]
    fig, axes = plt.subplots(1, 5, figsize=(18, 5), sharey=False)
    for i, (col, lbl) in enumerate(zip(trait_cols, trait_labels)):
        ax = axes[i]
        for system, color, marker in [("Forest","#27ae60","o"), ("Monoculture","#e74c3c","s")]:
            d = sdi_sub[(sdi_sub["trait"]==col) & (sdi_sub["system"]==system)]
            if d.empty:
                continue
            ax.scatter(d["RFR"], d["SDI"], c=color, marker=marker,
                       alpha=0.75, s=55, label=system, zorder=3)
            if len(d) >= 5:
                m_reg, b_reg, r_val, p_val, _ = stats.linregress(d["RFR"], d["SDI"])
                x_line = np.linspace(d["RFR"].min(), d["RFR"].max(), 50)
                ax.plot(x_line, m_reg * x_line + b_reg, color=color, lw=1.8,
                        ls="-" if p_val < 0.05 else "--")
        ax.axhline(0, color="gray", lw=1.0, ls=":")
        ax.set_xlabel("R:FR ratio", fontsize=9)
        ax.set_ylabel("SDI (Male−Female)" if i == 0 else "", fontsize=9)
        ax.set_title(lbl, fontsize=9)
        ax.legend(fontsize=8)
    fig.suptitle("Sexual Dimorphism Index vs R:FR Ratio\n"
                 "SDI > 0: males larger | SDI < 0: females larger | Low R:FR = shade stress",
                 fontsize=12, fontweight="bold")
    plt.tight_layout()
    plt.savefig(OUT_DIR + "Fig_SDI_vs_RFR.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("✅ Saved: Fig_SDI_vs_RFR.png")

# -----------------------------------------------------------
# Figure E: Growth-phase split — stress reveals dimorphism
# -----------------------------------------------------------
fig, axes = plt.subplots(2, 5, figsize=(18, 9), sharey=False)
for row_idx, (phase, phase_label) in enumerate([(1,"Growth Period"),(0,"Pause Period")]):
    sub_p = morph[morph["is_growing"] == phase]
    for col_idx, (col, lbl) in enumerate(zip(trait_cols, trait_labels)):
        ax = axes[row_idx, col_idx]
        groups_plot, labels_plot, colors_plot = [], [], []
        for grp, color in COLORS.items():
            d = sub_p[sub_p["group"] == grp][col].dropna()
            if not d.empty:
                groups_plot.append(d)
                labels_plot.append(grp.replace("-","\n"))
                colors_plot.append(color)
        if groups_plot:
            bp = ax.boxplot(groups_plot, labels=labels_plot, patch_artist=True,
                            widths=0.5, medianprops=dict(color="black", lw=2))
            for patch, color in zip(bp["boxes"], colors_plot):
                patch.set_facecolor(color)
                patch.set_alpha(0.7)
        ax.set_title(lbl, fontsize=9)
        ax.tick_params(axis="x", labelsize=7)
        if col_idx == 0:
            ax.set_ylabel(phase_label, fontsize=9, fontweight="bold")

fig.suptitle("Morphological Traits by Sex × System: Growth vs Pause Phases\n"
             "Stress hypothesis: sex differences most visible during pause (low-light stress)",
             fontsize=12, fontweight="bold")
plt.tight_layout()
plt.savefig(OUT_DIR + "Fig_Dimorphism_GrowthPhase.png", dpi=150, bbox_inches="tight")
plt.close()
print("✅ Saved: Fig_Dimorphism_GrowthPhase.png")

print("\n" + "=" * 80)
print("SECTION 7: KEY FINDINGS SUMMARY")
print("=" * 80)

# Compute direction and magnitude of dimorphism per trait per system
print("\n┌─────────────────────────────────────────────────────────────────────────┐")
print("│  SEXUAL DIMORPHISM SUMMARY  (SDI: +ve = males larger, -ve = females)   │")
print("├──────────────────────┬───────────────────────┬───────────────────────────┤")
print("│ Trait                │ Forest (shade/stress) │ Monoculture (full sun)    │")
print("├──────────────────────┼───────────────────────┼───────────────────────────┤")

for col, lbl in traits:
    fus_sub  = morph[morph["system"] == "Forest"]
    mof_sub  = morph[morph["system"] == "Monoculture"]
    fus_sdi  = sdi_df[(sdi_df["trait"]==col) & (sdi_df["system"]=="Forest")]["SDI"].mean()
    mof_sdi  = sdi_df[(sdi_df["trait"]==col) & (sdi_df["system"]=="Monoculture")]["SDI"].mean()
    f_fus = fus_sub[fus_sub["sex"]=="Female"][col].mean()
    m_fus = fus_sub[fus_sub["sex"]=="Male"][col].mean()
    f_mof = mof_sub[mof_sub["sex"]=="Female"][col].mean()
    m_mof = mof_sub[mof_sub["sex"]=="Male"][col].mean()
    print(f"│ {lbl:20s} │ F={f_fus:5.1f} M={m_fus:5.1f} SDI={fus_sdi:+.2f} │ F={f_mof:5.1f} M={m_mof:5.1f} SDI={mof_sdi:+.2f} │")

print("└──────────────────────┴───────────────────────┴───────────────────────────┘")

# R:FR summary
print(f"\nR:FR environment summary:")
print(f"  Forest R:FR range : {rfr_monthly[rfr_monthly.Location=='Forest']['RFR'].min():.3f} – "
      f"{rfr_monthly[rfr_monthly.Location=='Forest']['RFR'].max():.3f}  (mean={rfr_monthly[rfr_monthly.Location=='Forest']['RFR'].mean():.3f})")
print(f"  Mono   R:FR range : {rfr_monthly[rfr_monthly.Location=='Monoculture']['RFR'].min():.3f} – "
      f"{rfr_monthly[rfr_monthly.Location=='Monoculture']['RFR'].max():.3f}  (mean={rfr_monthly[rfr_monthly.Location=='Monoculture']['RFR'].mean():.3f})")

# Stress-amplification check
print("\nStress-amplification test: Is |SDI| larger in Forest than Monoculture?")
for col, lbl in traits:
    fus_abs = sdi_df[(sdi_df["trait"]==col) & (sdi_df["system"]=="Forest")]["SDI"].abs().mean()
    mof_abs = sdi_df[(sdi_df["trait"]==col) & (sdi_df["system"]=="Monoculture")]["SDI"].abs().mean()
    direction = "✅ YES — forest stress amplifies dimorphism" if fus_abs > mof_abs else "❌ no — monoculture shows more dimorphism"
    print(f"  {lbl:28s}  |SDI|_Forest={fus_abs:.3f}  |SDI|_Mono={mof_abs:.3f}  → {direction}")

# Save SDI table
sdi_df.to_csv(OUT_DIR + "sexual_dimorphism_index.csv", index=False)
morph.to_csv(OUT_DIR + "morphological_traits_all.csv", index=False)
rfr_monthly.to_csv(OUT_DIR + "rfr_monthly_means.csv", index=False)
print("\n✅ Saved: sexual_dimorphism_index.csv")
print("✅ Saved: morphological_traits_all.csv")
print("✅ Saved: rfr_monthly_means.csv")
print("\n5 publication figures saved.")
'''

new_cell = {
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": cell_code
}

nb['cells'].append(new_cell)

with open('C:/Users/kalom/Downloads/yerba/yerba_mate_biennial_growth_new.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print(f"New cell added. Total cells: {len(nb['cells'])}")
