"""Randomized Block Design (RBD) analysis: 5 strategies x 4 workloads.
Produces ANOVA, Tukey HSD, assumption checks, figures and a Word report."""
import os
os.environ.setdefault("MPLCONFIGDIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), ".mplcache"))
from itertools import combinations
import numpy as np
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

BASE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(BASE, "figures")
os.makedirs(FIG, exist_ok=True)
ALPHA = 0.05

# ---------------- Data ----------------
Y = np.array([[68, 79, 93, 87],
              [72, 80, 89, 95],
              [73, 80, 88, 94],
              [81, 88, 95, 100],
              [82, 92, 97, 102]], float)
t, b = Y.shape
N = t * b
strategies = [f"{i+1}" for i in range(t)]
workloads = [f"W{j+1}" for j in range(b)]

# ---------------- ANOVA ----------------
G = Y.sum(); CF = G**2 / N
Ti, Bj = Y.sum(1), Y.sum(0)
SST = (Y**2).sum() - CF
SSTr = (Ti**2).sum() / b - CF
SSB = (Bj**2).sum() / t - CF
SSE = SST - SSTr - SSB
dft, dfb, dfe, dftot = t-1, b-1, (t-1)*(b-1), N-1
MSTr, MSB, MSE = SSTr/dft, SSB/dfb, SSE/dfe
Ft, Fb = MSTr/MSE, MSB/MSE
pt, pb = stats.f.sf(Ft, dft, dfe), stats.f.sf(Fb, dfb, dfe)
Fct, Fcb = stats.f.ppf(1-ALPHA, dft, dfe), stats.f.ppf(1-ALPHA, dfb, dfe)
S = np.sqrt(MSE); R2 = 1 - SSE/SST
R2adj = 1 - MSE/(SST/dftot)

# ---------------- Tukey HSD ----------------
means = Y.mean(1)
se = np.sqrt(2*MSE/b)
q = stats.studentized_range.ppf(1-ALPHA, t, dfe)
HSD = q*np.sqrt(MSE/b)
pairs = []
for i, j in combinations(range(t), 2):
    d = means[j] - means[i]
    T = d/se
    p = stats.studentized_range.sf(abs(T)*np.sqrt(2), t, dfe)
    pairs.append((f"{j+1} - {i+1}", d, d-HSD, d+HSD, T, p))

# grouping letters (simple algorithm for sorted means)
order = np.argsort(-means)
groups = []
for start in range(t):
    grp = [order[k] for k in range(start, t) if means[order[start]] - means[order[k]] < HSD]
    if not any(set(grp) <= set(g) for g in groups):
        groups.append(grp)
letters = {i: "" for i in range(t)}
for gi, g in enumerate(groups):
    for i in g:
        letters[i] += "ABCDEFG"[gi]

# ---------------- Assumptions ----------------
fitted = Y.mean(1, keepdims=True) + Y.mean(0, keepdims=True) - Y.mean()
resid = Y - fitted
sw = stats.shapiro(resid.ravel())
a = Y.mean(1) - Y.mean(); bb = Y.mean(0) - Y.mean()
SSN = ((a[:, None]*bb[None, :]*Y).sum())**2 / ((a**2).sum()*(bb**2).sum())
Fn = SSN/((SSE-SSN)/(dfe-1)); pn = stats.f.sf(Fn, 1, dfe-1)

# ---------------- Console output ----------------
print("ANOVA")
print(f"Strategy  df={dft} SS={SSTr:.3f} MS={MSTr:.3f} F={Ft:.3f} p={pt:.6f}")
print(f"Workload  df={dfb} SS={SSB:.3f} MS={MSB:.3f} F={Fb:.3f} p={pb:.6f}")
print(f"Error     df={dfe} SS={SSE:.3f} MS={MSE:.3f}")
print(f"Total     df={dftot} SS={SST:.3f}")
print(f"S={S:.4f} R2={R2*100:.2f}% R2adj={R2adj*100:.2f}%")
for p in pairs:
    print("%-6s diff=%.3f CI=(%.3f, %.3f) T=%.2f p=%.3f" % p)

# ---------------- Figures ----------------
plt.rcParams.update({"font.size": 10})
colors = plt.cm.tab10.colors
markers = "osD^v"

# 1. Interaction plot
fig, ax = plt.subplots(figsize=(7, 4.2))
for i in range(t):
    ax.plot(workloads, Y[i], marker=markers[i], color=colors[i], label=f"Strategy {i+1}")
ax.set_title("Interaction Plot for Performance (Data Means)", fontweight="bold")
ax.set_xlabel("Workload (Block)"); ax.set_ylabel("Performance")
ax.legend(fontsize=8, ncol=1, loc="upper left"); ax.grid(alpha=.3)
fig.tight_layout(); fig.savefig(os.path.join(FIG, "interaction_plot.png"), dpi=200); plt.close(fig)

# 2. Main effects plot
fig, axs = plt.subplots(1, 2, figsize=(8, 3.6), sharey=True)
axs[0].plot(strategies, means, "o-", color=colors[0]); axs[0].set_title("Strategy"); axs[0].set_xlabel("Strategy")
axs[1].plot(workloads, Y.mean(0), "o-", color=colors[1]); axs[1].set_title("Workload"); axs[1].set_xlabel("Workload")
for ax in axs:
    ax.axhline(Y.mean(), ls="--", color="gray"); ax.grid(alpha=.3)
axs[0].set_ylabel("Mean Performance")
fig.suptitle("Main Effects Plot for Performance", fontweight="bold")
fig.tight_layout(); fig.savefig(os.path.join(FIG, "main_effects.png"), dpi=200); plt.close(fig)

# 3. Residual plots (four in one)
r = resid.ravel(); f = fitted.ravel()
fig, axs = plt.subplots(2, 2, figsize=(8, 6))
stats.probplot(r, dist="norm", plot=axs[0, 0]); axs[0, 0].set_title("Normal Probability Plot")
axs[0, 1].scatter(f, r); axs[0, 1].axhline(0, color="r", ls="--"); axs[0, 1].set_title("Versus Fits")
axs[0, 1].set_xlabel("Fitted Value"); axs[0, 1].set_ylabel("Residual")
axs[1, 0].hist(r, bins=6, edgecolor="k"); axs[1, 0].set_title("Histogram"); axs[1, 0].set_xlabel("Residual")
axs[1, 1].plot(range(1, N+1), r, "o-"); axs[1, 1].axhline(0, color="r", ls="--"); axs[1, 1].set_title("Versus Order")
axs[1, 1].set_xlabel("Observation Order"); axs[1, 1].set_ylabel("Residual")
fig.suptitle("Residual Plots for Performance", fontweight="bold")
fig.tight_layout(); fig.savefig(os.path.join(FIG, "residual_plots.png"), dpi=200); plt.close(fig)

# 4. Tukey simultaneous CIs
fig, ax = plt.subplots(figsize=(7, 4.5))
labels = [p[0] for p in pairs][::-1]
for k, p in enumerate(pairs[::-1]):
    c = "tab:red" if p[2] > 0 or p[3] < 0 else "tab:blue"
    ax.errorbar(p[1], k, xerr=[[p[1]-p[2]], [p[3]-p[1]]], fmt="o", color=c, capsize=4)
ax.axvline(0, ls="--", color="green")
ax.set_yticks(range(len(labels))); ax.set_yticklabels(labels)
ax.set_ylabel("Strategy pair"); ax.set_xlabel("Difference of Means")
ax.set_title("Tukey Simultaneous 95% CIs\nDifferences of Means for Performance", fontweight="bold")
ax.text(0.0, -0.16, "If an interval does not contain zero, the corresponding means are significantly different (red).",
        transform=ax.transAxes, fontsize=8, style="italic")
ax.grid(alpha=.3, axis="x")
fig.tight_layout(); fig.savefig(os.path.join(FIG, "tukey_ci.png"), dpi=200); plt.close(fig)

# ---------------- Word report ----------------
doc = Document()
st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(11)

def h(text, lvl=1):
    p = doc.add_heading(text, level=lvl)
    for r_ in p.runs:
        r_.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)

def para(text, bold_prefix=None):
    p = doc.add_paragraph()
    if bold_prefix:
        p.add_run(bold_prefix).bold = True
    p.add_run(text)
    return p

def table(rows, header=True, widths=None):
    tb = doc.add_table(rows=len(rows), cols=len(rows[0]))
    tb.style = "Table Grid"; tb.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            cell = tb.cell(i, j); cell.text = str(val)
            for pp in cell.paragraphs:
                pp.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for rr in pp.runs:
                    rr.font.size = Pt(10)
                    if header and i == 0:
                        rr.bold = True
    doc.add_paragraph()
    return tb

def fig(name, caption, w=6.0):
    doc.add_picture(os.path.join(FIG, name), width=Inches(w))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    c = doc.add_paragraph(caption); c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    c.runs[0].italic = True; c.runs[0].font.size = Pt(9)

def fp(p):
    return "< 0.001" if p < 0.001 else f"{p:.3f}"

title = doc.add_heading("Randomized Block Design (RBD) Analysis", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
s = doc.add_paragraph("Comparing the Performance of Five Strategies under Different Computational Workloads")
s.alignment = WD_ALIGN_PARAGRAPH.CENTER; s.runs[0].bold = True
doc.add_paragraph("Name: ______________________        ID: ______________        Software used: Python (NumPy, SciPy, Matplotlib)")

h("1. Problem Statement")
para("A computer science research team wants to compare the performance of five different strategies. Each strategy "
     "is tested under four different computational workloads. Since the workload is a nuisance source of variation "
     "that may affect performance, workloads are treated as blocks and strategies as treatments. The aim is to "
     f"determine whether performance differs significantly among the five strategies at α = {ALPHA}.")

h("2. Data")
rows = [["Strategy"] + [f"Workload {j+1}" for j in range(b)] + ["Total (Yi.)", "Mean"]]
for i in range(t):
    rows.append([i+1] + [int(v) for v in Y[i]] + [int(Ti[i]), f"{means[i]:.2f}"])
rows.append(["Total (Y.j)"] + [int(v) for v in Bj] + [f"Y.. = {int(G)}", f"{Y.mean():.2f}"])
table(rows)
para(f"t = {t} treatments (strategies), b = {b} blocks (workloads), N = tb = {N} observations.")

h("3. Model and Hypotheses")
para("Yij = μ + τi + βj + εij ,   i = 1,…,5 ;  j = 1,…,4", "Model:  ")
para("μ = overall mean, τi = effect of strategy i, βj = effect of workload j, εij ~ N(0, σ²) random error. "
     "The model assumes independent, normally distributed errors with constant variance and no strategy × workload interaction (additivity).")
para("H0: μ1 = μ2 = μ3 = μ4 = μ5 (no difference in performance among strategies)\n"
     "H1: At least one strategy mean is different.", "Treatment (Strategy) test:\n")
para("H0: β1 = β2 = β3 = β4 = 0 (no workload effect)\nH1: At least one workload effect is non-zero.", "Block (Workload) test:\n")

h("4. Calculations")
para(f"CF = Y..² / N = {int(G)}² / {N} = {CF:.2f}")
para(f"SS Total = ΣΣYij² − CF = {(Y**2).sum():.0f} − {CF:.2f} = {SST:.2f}")
para(f"SS Strategy = ΣYi.²/b − CF = ({' + '.join(f'{int(v)}²' for v in Ti)})/{b} − CF = {SSTr:.2f}")
para(f"SS Workload = ΣY.j²/t − CF = ({' + '.join(f'{int(v)}²' for v in Bj)})/{t} − CF = {SSB:.2f}")
para(f"SS Error = SS Total − SS Strategy − SS Workload = {SST:.2f} − {SSTr:.2f} − {SSB:.2f} = {SSE:.2f}")

h("5. ANOVA Table")
table([["Source", "DF", "SS", "MS", "F", "P-value", "F critical (α = 0.05)"],
       ["Strategy (Treatment)", dft, f"{SSTr:.2f}", f"{MSTr:.3f}", f"{Ft:.2f}", fp(pt), f"{Fct:.2f}"],
       ["Workload (Block)", dfb, f"{SSB:.2f}", f"{MSB:.3f}", f"{Fb:.2f}", fp(pb), f"{Fcb:.2f}"],
       ["Error", dfe, f"{SSE:.2f}", f"{MSE:.3f}", "", "", ""],
       ["Total", dftot, f"{SST:.2f}", "", "", "", ""]])
para(f"Model summary:  S = {S:.3f},  R² = {R2*100:.2f}%,  R²(adj) = {R2adj*100:.2f}%")
fig("main_effects.png", "Figure 1. Main effects plot for strategies and workloads.", 6.2)

h("6. Assumption Checks")
fig("interaction_plot.png", "Figure 2. Interaction plot (strategy × workload).", 5.8)
para(f"The profile lines are largely parallel; the only noticeable deviation is Strategy 1 at workloads W3–W4, "
     f"which is not large enough to indicate a serious strategy × workload interaction. "
     f"Tukey's one-degree-of-freedom test for non-additivity confirms this (F = {Fn:.2f}, p = {pn:.3f} > 0.05). "
     "The additive RBD model is appropriate.", "Additivity: ")
fig("residual_plots.png", "Figure 3. Residual plots (normal probability, versus fits, histogram, versus order).", 6.2)
para(f"The residuals lie close to the normal probability line (Shapiro–Wilk W = {sw.statistic:.3f}, p = {sw.pvalue:.3f} > 0.05), "
     "and the residuals-versus-fits plot shows no clear pattern or funnel shape. The normality and constant-variance assumptions are satisfied.",
     "Normality and constant variance: ")

h("7. Post-hoc Comparisons (Tukey HSD, 95%)")
para(f"Since the strategy effect is significant, Tukey's HSD test was applied. q(0.05; {t}, {dfe}) = {q:.3f}, "
     f"HSD = q·√(MSE/b) = {q:.3f} × √({MSE:.3f}/{b}) = {HSD:.2f}.")
rows = [["Strategy", "N", "Mean", "Grouping"]]
for i in order:
    rows.append([i+1, b, f"{means[i]:.2f}", letters[i]])
table(rows)
para("Means that do not share a letter are significantly different.")
rows = [["Comparison", "Difference", "95% Simultaneous CI", "T-value", "Adj. P-value", "Decision"]]
for p in pairs:
    rows.append([p[0], f"{p[1]:.2f}", f"({p[2]:.2f}, {p[3]:.2f})", f"{p[4]:.2f}", fp(p[5]),
                 "Significant" if p[5] < ALPHA else "Not significant"])
table(rows)
fig("tukey_ci.png", "Figure 4. Tukey simultaneous 95% confidence intervals for differences of strategy means.", 5.8)

h("8. Conclusions")
best = order[0]
doc.add_paragraph(
    f"Strategies: F = {Ft:.2f} > F(0.05; {dft}, {dfe}) = {Fct:.2f} and p {fp(pt)} < 0.05. We reject H0 and conclude that "
    "the performance differs significantly among the five strategies.", style="List Number")
doc.add_paragraph(
    "Which strategies differ: Tukey's test divides the strategies into two groups. Strategies 4 and 5 "
    f"(means {means[3]:.2f} and {means[4]:.2f}) perform significantly higher than strategies 1, 2 and 3 "
    f"(means {means[0]:.2f}, {means[1]:.2f} and {means[2]:.2f}). There is no significant difference within each group. "
    f"Strategy {best+1} has the highest mean performance, but it is not significantly different from Strategy 4.",
    style="List Number")
doc.add_paragraph(
    f"Workloads (blocking): F = {Fb:.2f} > F(0.05; {dfb}, {dfe}) = {Fcb:.2f} and p {fp(pb)} < 0.05. The workload effect is highly "
    f"significant and explains most of the total variation ({SSB:.2f} of {SST:.2f}). Blocking was therefore effective: without it, "
    "this variation would have been added to the error term and could have hidden the differences among strategies.",
    style="List Number")

h("Appendix: Python Code")
para("The complete analysis was performed with the script rbd_analysis.py (NumPy, SciPy, Matplotlib). "
     "Key calls: scipy.stats.f for F-tests, scipy.stats.studentized_range for Tukey HSD, scipy.stats.shapiro for normality.")
with open(os.path.abspath(__file__), encoding="utf-8") as fh:
    code = fh.read().split("# ---------------- Figures ----------------")[0]
cp = doc.add_paragraph()
run = cp.add_run(code); run.font.name = "Consolas"; run.font.size = Pt(8)

out = os.path.join(BASE, "Strategies_RBD_Report.docx")
doc.save(out)
print("Saved:", out)
