# -*- coding: utf-8 -*-
"""
Generate all manuscript figures (vector PDF) from the scored pools and rank_stats.json.
Usage: python make_figures.py   (run build_rankings.py first)
Palette: categorical slots validated for colour-vision deficiency (all-pairs, light mode).
"""
import json
import os
import re
import sys
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle  # noqa: E402
import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build_rankings import ranked, stats, strip_tex  # noqa: E402

FIG = os.path.join(HERE, "..", "figures")
os.makedirs(FIG, exist_ok=True)

# --- design tokens ----------------------------------------------------------
CTRL = "#257de0"     # categorical slot 1 (blue)   -> control systems
ROBO = "#f47230"     # categorical slot 2 (orange) -> robotics
BRDG = "#00b894"     # categorical slot 3 (aqua)   -> bridge / cross-listed
INK = "#191919"
INK2 = "#666666"
GRID = "#e7e7e7"
AXIS = "#c2c2c2"
SURF = "#ffffff"
SEQ = ["#cce3fd", "#b6d5f8", "#9dc8f7", "#84b9f3", "#6aabf1", "#519ced", "#338ced",
       "#257de0", "#2370cd", "#1b64be", "#1757ac", "#0f4a96", "#0e3d7e"]

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 7.5, "axes.edgecolor": AXIS,
    "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "axes.titlesize": 8.5, "axes.titleweight": "bold", "axes.titlecolor": INK,
    "legend.frameon": False, "pdf.fonttype": 42, "savefig.dpi": 300,
})


def clean(ax, grid_axis="y"):
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    if grid_axis:
        ax.grid(axis=grid_axis, color=GRID, linewidth=0.6)
        ax.set_axisbelow(True)


def short(name):
    n = strip_tex(name)
    n = n.replace(" (joint)", "")
    return n


def save(fig, stem):
    fig.savefig(os.path.join(FIG, stem + ".pdf"), bbox_inches="tight", pad_inches=0.03)
    # 300 dpi for figures; the graphical abstract is exported larger to meet Elsevier's
    # minimum of 1328 x 531 pixels (w x h)
    fig.savefig(os.path.join(FIG, stem + ".png"), bbox_inches="tight", pad_inches=0.03,
                dpi=450 if stem == "graphical_abstract" else 300)
    plt.close(fig)


# ===========================================================================
# Fig. 1 - study design
# ===========================================================================
def fig_framework():
    fig, ax = plt.subplots(figsize=(7.2, 3.5))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 50)
    ax.axis("off")
    st = stats
    boxes = [
        ("1  Identify", ["Award rosters", "(IEEE, AACC, IFAC,", "RAS), academies,", "histories, roadmaps,",
                          "obituaries, seed lists"]),
        ("2  Screen", ["University post", "Work 1926\u20132026", "Field fit; bridge rule",
                       f"{st['n_screened']['Control'] + st['n_screened']['Robotics']} names screened",
                       f"Scored: {st['control']['n_pool']} C, {st['robotics']['n_pool']} R"]),
        ("3  Score", ["Six criteria, 0\u201310,", "with written anchors"]),
        ("4  Test", ["Tie-breaks I>F>S>T", "4 alternative weights", f"{st['control']['mc_n']:,} random",
                     "impact-first weights", "Award concordance"]),
        ("5  Report", ["Top 100 control", "Top 100 robotics", f"{st['n_cross']} in both lists",
                       f"{st['n_unique']} individuals", "Status: 27 Nov 2026"]),
    ]
    x0, w, gap, y0, h = 0.4, 17.7, 2.3, 14.0, 34.5
    for i, (title, lines) in enumerate(boxes):
        x = x0 + i * (w + gap)
        ax.add_patch(FancyBboxPatch((x, y0), w, h, boxstyle="round,pad=0.25,rounding_size=1.2",
                                    linewidth=0.8, edgecolor=AXIS, facecolor="#f9f9f9"))
        ax.text(x + 1.3, y0 + h - 3.3, title, fontsize=8.3, fontweight="bold", color=INK, va="center")
        for j, ln in enumerate(lines):
            ax.text(x + 1.3, y0 + h - 8.4 - j * 4.0, ln, fontsize=6.0, color=INK2, va="center")
        if i < len(boxes) - 1:
            ax.add_patch(FancyArrowPatch((x + w + 0.3, y0 + h / 2), (x + w + gap - 0.3, y0 + h / 2),
                                         arrowstyle="-|>", mutation_scale=8, color=INK2, lw=0.9))
    # weights as a tall segmented bar inside box 3
    xb = x0 + 2 * (w + gap) + 1.3
    yb = y0 + 10.6
    wts = [("I", 35), ("F", 20), ("S", 15), ("T", 10), ("E", 10), ("R", 10)]
    tot_w = w - 2.6
    cx = xb
    for k, (lab, v) in enumerate(wts):
        ww = tot_w * v / 100.0
        col = CTRL if lab == "I" else SEQ[3 + k]
        ax.add_patch(FancyBboxPatch((cx + 0.15, yb), ww - 0.3, 6.0,
                                    boxstyle="round,pad=0,rounding_size=0.6", linewidth=0, facecolor=col))
        ax.text(cx + ww / 2, yb + 3.0, lab, fontsize=5.8, ha="center", va="center",
                color="#ffffff" if k < 2 else "#0b0b0b")
        cx += ww
    ax.text(xb, yb + 7.9, "Weights (%)", fontsize=6.0, color=INK2, va="center")
    for j, t in enumerate(["I impact on humanity 35", "F field creation 20", "S scholarship 15",
                           "T, E, R 10 each"]):
        ax.text(xb, yb - 2.4 - j * 2.45, t, fontsize=4.9, color=INK2, va="center")
    ax.add_patch(FancyBboxPatch((x0, 1.5), 5 * w + 4 * gap, 8.0, boxstyle="round,pad=0.25,rounding_size=1.2",
                                linewidth=0.8, edgecolor=CTRL, facecolor="#eef5fd"))
    ax.text(x0 + 1.3, 5.5, "Synthesis", fontsize=8.3, fontweight="bold", color=INK, va="center")
    ax.text(x0 + 16.0, 5.5, "Evolution of ideas  \u2022  Crossroads of the two fields  \u2022  "
            "Composition of the lists  \u2022  Future directions", fontsize=6.4, color=INK2, va="center")
    save(fig, "fig1_framework")


# ===========================================================================
# Fig. 2 - dual timeline of milestones
# ===========================================================================
CTRL_EVENTS = [
    (1937, "Structural stability", "Andronov, Pontryagin"),
    (1940, "MIT Servomechanisms Lab", "G. S. Brown"),
    (1945, "Feedback-amplifier design", "Bode"),
    (1948, "Cybernetics", "Wiener"),
    (1952, "Sampled data, z-transform", "Ragazzini, Zadeh"),
    (1956, "Maximum principle", "Pontryagin"),
    (1957, "Dynamic programming", "Bellman"),
    (1960, "Kalman filter, state space", "Kálmán"),
    (1962, "Absolute stability, KYP", "Popov, Yakubovich"),
    (1964, "Observers", "Luenberger"),
    (1965, "Fuzzy sets", "Zadeh"),
    (1966, "Small-gain theorem", "Zames"),
    (1967, "Variable-structure systems", "Emelyanov"),
    (1969, "Applied optimal control", "Bryson, Ho"),
    (1972, "Dissipativity", "Willems"),
    (1973, "Self-tuning regulator", "Åström"),
    (1977, "Sliding modes", "Utkin"),
    (1981, "H∞ formulation", "Zames"),
    (1983, "Brockett's condition", "Brockett"),
    (1987, "Supervisory control of DES", "Ramadge, Wonham"),
    (1989, "State-space H∞; ISS", "Doyle et al.; Sontag"),
    (1994, "LMIs in control", "Boyd et al."),
    (1995, "Backstepping; flatness", "Krstić, Kokotović; Fliess"),
    (2000, "Stability of MPC", "Mayne, Rawlings"),
    (2003, "Consensus", "Jadbabaie, Morse"),
    (2005, "Reachability; fundamental lemma", "Tomlin; Willems"),
    (2008, "PDE backstepping", "Krstić"),
    (2014, "Control barrier functions", "Ames, Tabuada"),
    (2019, "DeePC; cybergenetics", "Dörfler; Khammash"),
]
ROBO_EVENTS = [
    (1955, "D–H notation", "Denavit, Hartenberg"),
    (1968, "Myoelectric Boston Arm", "Mann"),
    (1969, "Resolved-rate control", "Whitney"),
    (1972, "ZMP; arm servoing", "Vukobratović; Paul"),
    (1973, "WABOT-1 humanoid", "Kato"),
    (1978, "SCARA arm", "Makino"),
    (1981, "PD stability; image registration", "Arimoto; Kanade"),
    (1983, "Configuration space", "Lozano-Pérez"),
    (1985, "Impedance control", "Hogan"),
    (1986, "Subsumption; legged balance", "Brooks; Raibert"),
    (1987, "Operational space; vision cars", "Khatib; Dickmanns"),
    (1988, "Delta robot; active perception", "Clavel; Bajcsy"),
    (1991, "Beacon-based localisation", "Leonard, Durrant-Whyte"),
    (1992, "ROBODOC in surgery", "Taylor"),
    (1994, "PHANToM haptics", "Salisbury"),
    (1996, "Probabilistic roadmaps", "Kavraki, Latombe"),
    (1998, "RRT", "LaValle"),
    (1999, "Monte Carlo localisation", "Fox, Burgard, Thrun"),
    (2002, "Floor-cleaning robot", "Brooks (iRobot)"),
    (2005, "Stanley (DARPA)", "Thrun"),
    (2007, "MonoSLAM; HAL", "Davison; Sankai"),
    (2008, "Kiva warehouse fleets", "D'Andrea"),
    (2009, "Powered ankle prosthesis", "Herr"),
    (2011, "RRT*", "Karaman, Frazzoli"),
    (2013, "Insect-scale flight", "Wood"),
    (2016, "End-to-end visuomotor", "Levine, Abbeel"),
    (2019, "Learned legged agility", "Hutter"),
    (2023, "Vision-language-action", "Finn, Levine et al."),
]


def _spread(years, dmin, lo, hi):
    """Positions >= years, at least dmin apart, kept inside [lo, hi] (forward + backward pass)."""
    y = []
    for v in years:
        y.append(max(v, (y[-1] + dmin) if y else lo))
    over = y[-1] - hi
    if over > 0:
        y[-1] = hi
        for i in range(len(y) - 2, -1, -1):
            y[i] = min(y[i], y[i + 1] - dmin)
    return y


def fig_timeline():
    fig, ax = plt.subplots(figsize=(7.2, 7.6))
    lo, hi = 1934.0, 2025.5
    ax.set_ylim(hi + 1.2, lo - 6.0)
    ax.set_xlim(-1.0, 1.0)
    ax.axis("off")
    ax.plot([0, 0], [1934, 2025], color=AXIS, lw=1.0, zorder=1)
    for d in range(1940, 2021, 10):
        ax.text(0, d, f"{d}", fontsize=6.0, color=INK2, ha="center", va="center", zorder=4,
                bbox=dict(boxstyle="round,pad=0.18", fc=SURF, ec=AXIS, lw=0.5))
    dmin = 1.62
    for events, side, col in ((CTRL_EVENTS, -1, CTRL), (ROBO_EVENTS, +1, ROBO)):
        ev = sorted(events, key=lambda e: e[0])
        ys = _spread([e[0] for e in ev], dmin, lo, hi)
        for (yr, what, who), yl in zip(ev, ys):
            xa = side * 0.075
            xl = side * 0.17
            ax.plot([xa, side * 0.12, xl], [yr, yl, yl], color=AXIS, lw=0.5, zorder=1)
            ax.plot([xa], [yr], "o", ms=3.4, color=col, mec=SURF, mew=0.8, zorder=3)
            ha = "left" if side > 0 else "right"
            ax.text(xl + side * 0.012, yl, f"{yr}  {what} \u2014 {who}" if side > 0 else
                    f"{who} \u2014 {what}  {yr}", fontsize=5.7, color=INK, ha=ha, va="center")
    ax.text(-0.99, lo - 4.6, "Control systems", fontsize=8.8, fontweight="bold", color=INK, va="center")
    ax.plot([-0.985], [lo - 2.2], "o", ms=4, color=CTRL, mec=SURF, mew=0.8)
    ax.text(-0.96, lo - 2.2, "originators \u2014 milestone  year", fontsize=6.0, color=INK2, va="center")
    ax.text(0.99, lo - 4.6, "Robotics", fontsize=8.8, fontweight="bold", color=INK, va="center", ha="right")
    ax.plot([0.985], [lo - 2.2], "o", ms=4, color=ROBO, mec=SURF, mew=0.8)
    ax.text(0.96, lo - 2.2, "year  milestone \u2014 originators", fontsize=6.0, color=INK2, va="center", ha="right")
    save(fig, "fig2_timeline")


# ===========================================================================
# Fig. 3 - criterion profiles of the top 20 in each field
# ===========================================================================
def fig_profiles():
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 4.15))
    cmap = matplotlib.colors.ListedColormap(SEQ)
    norm = matplotlib.colors.Normalize(vmin=3, vmax=10)
    for ax, field, title in ((axes[0], "control", "Control systems"),
                             (axes[1], "robotics", "Robotics")):
        top = ranked[field][:20]
        M = np.array([[r[c] for c in "IFSTER"] for r in top], dtype=float)
        ax.imshow(M, cmap=cmap, norm=norm, aspect="auto")
        for i in range(M.shape[0]):
            for j in range(M.shape[1]):
                v = M[i, j]
                ax.text(j, i, f"{int(v)}", ha="center", va="center", fontsize=5.6,
                        color="#ffffff" if v >= 7 else "#0b0b0b")
            ax.text(6.05, i, f"{top[i]['score']:.1f}", ha="left", va="center", fontsize=5.8, color=INK)
        ax.set_xticks(range(6))
        ax.set_xticklabels(["I", "F", "S", "T", "E", "R"], fontsize=6.6)
        ax.xaxis.tick_top()
        ax.set_yticks(range(len(top)))
        ax.set_yticklabels([f"{r['rank']}. {short(r['name'])}" + (" †" if r['status'] == 'D' else "")
                            for r in top], fontsize=6.0, color=INK)
        ax.tick_params(length=0)
        for sp in ax.spines.values():
            sp.set_visible(False)
        # white gaps between cells
        for x in np.arange(-0.5, 6, 1):
            ax.axvline(x, color=SURF, lw=1.2)
        for y in np.arange(-0.5, 20, 1):
            ax.axhline(y, color=SURF, lw=1.2)
        ax.text(6.05, -1.05, "Score", fontsize=6.4, color=INK2, ha="left", va="center")
        ax.set_title(title, loc="left", pad=16)
        ax.set_xlim(-0.5, 7.2)
    sm = matplotlib.cm.ScalarMappable(norm=norm, cmap=cmap)
    cax = fig.add_axes([0.33, 0.035, 0.36, 0.018])
    cb = fig.colorbar(sm, cax=cax, orientation="horizontal")
    cb.outline.set_visible(False)
    cb.ax.tick_params(labelsize=6, length=0)
    cb.set_label("criterion score (0–10 scale; shown range 3–10)", fontsize=6.2, color=INK2)
    fig.subplots_adjust(left=0.2, right=0.98, wspace=0.95, bottom=0.12, top=0.9)
    save(fig, "fig3_profiles")


# ===========================================================================
# Fig. 4 - rank robustness under random impact-first re-weighting
# ===========================================================================
def fig_robustness():
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 4.7), sharex=False)
    for ax, field, col, title in ((axes[0], "control", CTRL, "Control systems"),
                                  (axes[1], "robotics", ROBO, "Robotics")):
        top = ranked[field][:30]
        mc = stats[field]["mc"]
        y = np.arange(len(top))[::-1]
        for yy, r in zip(y, top):
            m = mc[r["name"]]
            ax.plot([m["p05"], m["p95"]], [yy, yy], color=col, lw=2.0, solid_capstyle="round", alpha=0.55)
            ax.plot([m["median"]], [yy], "o", ms=4.2, color=col, mec=SURF, mew=1.0, zorder=3)
            ax.plot([r["rank"]], [yy], "|", ms=7, color=INK, mew=1.1, zorder=4)
        ax.set_yticks(y)
        ax.set_yticklabels([short(r["name"]) for r in top], fontsize=5.9, color=INK)
        ax.set_xlim(0, 62)
        ax.set_xlabel("rank across 20,000 impact-first re-weightings", fontsize=6.4)
        ax.set_title(title, loc="left")
        clean(ax, grid_axis="x")
        ax.tick_params(axis="y", length=0)
    # legend (shared)
    from matplotlib.lines import Line2D
    handles = [Line2D([0], [0], color=INK2, lw=2.0, alpha=0.6, label="5th–95th percentile of rank"),
               Line2D([0], [0], marker="o", color=INK2, lw=0, ms=4.2, mec=SURF, label="median rank"),
               Line2D([0], [0], marker="|", color=INK, lw=0, ms=7, mew=1.1, label="baseline rank")]
    fig.legend(handles=handles, loc="lower center", ncol=3, fontsize=6.4, bbox_to_anchor=(0.55, -0.005))
    fig.subplots_adjust(left=0.17, right=0.98, wspace=0.6, bottom=0.12, top=0.95)
    save(fig, "fig4_robustness")


# ===========================================================================
# Fig. 5 - composition of the two lists
# ===========================================================================
def fig_composition():
    fig = plt.figure(figsize=(7.2, 4.6))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 0.72], hspace=0.62, wspace=0.32)
    # (a) era
    ax = fig.add_subplot(gs[0, :])
    decades = list(range(1930, 2020, 10))
    ce = [stats["control"]["eras"].get(str(d), stats["control"]["eras"].get(d, 0)) for d in decades]
    re_ = [stats["robotics"]["eras"].get(str(d), stats["robotics"]["eras"].get(d, 0)) for d in decades]
    x = np.arange(len(decades))
    bw = 0.36
    ax.bar(x - bw / 2 - 0.01, ce, bw, color=CTRL, label="Control systems", zorder=2)
    ax.bar(x + bw / 2 + 0.01, re_, bw, color=ROBO, label="Robotics", zorder=2)
    for xi, (a, b) in enumerate(zip(ce, re_)):
        if a:
            ax.text(xi - bw / 2, a + 0.5, str(a), ha="center", va="bottom", fontsize=5.6, color=INK2)
        if b:
            ax.text(xi + bw / 2, b + 0.5, str(b), ha="center", va="bottom", fontsize=5.6, color=INK2)
    ax.set_xticks(x)
    ax.set_xticklabels([f"{d}s" for d in decades])
    ax.set_ylabel("scholars in top 100")
    ax.set_title("(a) Decade of the signature contribution", loc="left")
    ax.legend(loc="upper left", fontsize=6.4)
    clean(ax)
    # (b) region
    ax = fig.add_subplot(gs[1, 0])
    regs = [("NA", "North America"), ("EU", "Europe"), ("AS", "Asia"), ("OC", "Oceania"),
            ("ME", "Middle East"), ("LA", "Latin America")]
    y = np.arange(len(regs))[::-1]
    cv = [stats["control"]["regions"].get(k, 0) for k, _ in regs]
    rv = [stats["robotics"]["regions"].get(k, 0) for k, _ in regs]
    bh = 0.34
    ax.barh(y + bh / 2 + 0.01, cv, bh, color=CTRL, zorder=2, label="Control systems")
    ax.barh(y - bh / 2 - 0.01, rv, bh, color=ROBO, zorder=2, label="Robotics")
    for yi, a, b in zip(y, cv, rv):
        ax.text(a + 0.8, yi + bh / 2, str(a), va="center", fontsize=5.6, color=INK2)
        ax.text(b + 0.8, yi - bh / 2, str(b), va="center", fontsize=5.6, color=INK2)
    ax.set_yticks(y)
    ax.set_yticklabels([n for _, n in regs], fontsize=6.2, color=INK)
    ax.set_xlim(0, 72)
    ax.set_xlabel("scholars in top 100")
    ax.set_title("(b) Region of the signature institution", loc="left")
    clean(ax, grid_axis="x")
    ax.tick_params(axis="y", length=0)
    # (c) living / deceased and women (tall segmented bars)
    ax = fig.add_subplot(gs[1, 1])
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 4.3)
    ax.axis("off")
    rows = [("Control systems", stats["control"]), ("Robotics", stats["robotics"])]
    for k, (lab, st) in enumerate(rows):
        yb = 3.05 - k * 1.85
        ax.text(0, yb + 0.85, lab, fontsize=6.6, color=INK, fontweight="bold", va="bottom")
        segs = [(st["n_living"], CTRL if k == 0 else ROBO, "#ffffff", f"living {st['n_living']}"),
                (st["n_dead"], "#9c9c9c", "#0b0b0b", f"deceased {st['n_dead']}")]
        cx = 0
        for v, col, tc, txt in segs:
            ax.add_patch(FancyBboxPatch((cx + 0.4, yb), v - 0.8, 0.62,
                                        boxstyle="round,pad=0,rounding_size=0.12", lw=0, fc=col))
            if v >= 14:
                ax.text(cx + 1.6, yb + 0.31, txt, fontsize=5.8, color=tc, va="center", ha="left")
            else:
                ax.text(cx + v + 1.0, yb + 0.31, txt, fontsize=5.8, color=INK2, va="center", ha="left")
            cx += v
        ax.text(0, yb - 0.32, f"women: {st['n_women']}  •  status inferred (‡): {st['n_flag']}",
                fontsize=5.8, color=INK2, va="center")
    ax.set_title("(c) Life status (27 Nov 2026)", loc="left")
    save(fig, "fig5_composition")


# ===========================================================================
# Fig. 6 - selected academic lineages
# ===========================================================================
def fig_genealogy():
    ranked_c = set(short(r["name"]) for r in ranked["control"][:100])
    ranked_r = set(short(r["name"]) for r in ranked["robotics"][:100])
    assert "Arthur E. Bryson Jr." in ranked_c
    # clusters: (title, [(node, (x,y))], [(advisor, student, verified)])
    clusters = [
        ("Columbia", {"Ragazzini": (0, 3), "Kálmán": (-1.5, 2), "Zadeh": (-0.5, 2),
                      "Jury": (0.5, 2), "Franklin": (1.5, 2), "Sontag": (-2.0, 1), "Khargonekar": (-1.0, 1)},
         [("Ragazzini", "Kálmán", 1), ("Ragazzini", "Zadeh", 1), ("Ragazzini", "Jury", 1),
          ("Ragazzini", "Franklin", 1), ("Kálmán", "Sontag", 1), ("Kálmán", "Khargonekar", 1)]),
        ("MIT / Harvard", {"Brockett": (0, 3), "Willems": (-1.1, 2), "Krishnaprasad*": (1.1, 2),
                           "Glover": (-1.9, 1), "van der Schaft": (-0.6, 0.25), "N. E. Leonard": (1.1, 1)},
         [("Brockett", "Willems", 1), ("Brockett", "Krishnaprasad*", 1), ("Willems", "Glover", 1),
          ("Willems", "van der Schaft", 1), ("Krishnaprasad*", "N. E. Leonard", 1)]),
        ("Berkeley", {"Desoer": (0, 3), "Sastry": (0, 2), "Tomlin": (-1.6, 1), "Murray": (-0.55, 1),
                      "Pappas": (0.5, 1), "Ames": (1.55, 1), "Bullo*": (-0.55, 0), "Dörfler": (-0.55, -1)},
         [("Desoer", "Sastry", 1), ("Sastry", "Tomlin", 1), ("Sastry", "Murray", 0),
          ("Sastry", "Pappas", 0), ("Sastry", "Ames", 0), ("Murray", "Bullo*", 0),
          ("Bullo*", "Dörfler", 0)]),
        ("Harvard / Yale", {"Bryson": (-0.8, 3), "Narendra": (0.8, 3), "Ho": (0, 2), "Annaswamy": (1.4, 2),
                            "Morse": (-0.6, 1), "Hespanha*": (-0.6, 0)},
         [("Bryson", "Ho", 1), ("Narendra", "Ho", 1), ("Narendra", "Annaswamy", 0),
          ("Morse", "Hespanha*", 0)]),
        ("Lund / Illinois / MIT", {"Åström": (-1.3, 3), "Ljung": (-1.8, 2), "Johansson": (-0.8, 2),
                                    "Kokotović": (0.9, 3), "Khalil": (0.2, 2), "Ioannou": (1.0, 2),
                                    "Krstić": (1.8, 2), "Athans": (-1.3, 1), "Tsitsiklis": (-1.8, 0),
                                    "Shamma*": (-0.8, 0)},
         [("Åström", "Ljung", 1), ("Åström", "Johansson", 1), ("Kokotović", "Khalil", 1),
          ("Kokotović", "Ioannou", 1), ("Kokotović", "Krstić", 1), ("Athans", "Tsitsiklis", 1),
          ("Athans", "Shamma*", 1)]),
        ("Caltech / Toronto", {"Morari": (-0.9, 3), "Skogestad": (-1.5, 2), "Borrelli": (-0.4, 2),
                               "Doyle": (0.9, 3), "Parrilo": (0.9, 2), "Wonham": (-0.4, 1), "Francis": (-0.4, 0)},
         [("Morari", "Skogestad", 0), ("Morari", "Borrelli", 0), ("Doyle", "Parrilo", 0),
          ("Wonham", "Francis", 1)]),
        ("MIT AI Lab / Stanford", {"Brooks": (-0.9, 3), "Matarić": (-1.5, 2), "Breazeal": (-0.4, 2),
                                    "Latombe": (1.0, 3), "Kavraki": (1.0, 2), "Cutkosky": (-0.4, 1),
                                    "Okamura": (-0.4, 0), "Mann": (1.0, 1), "Hogan": (1.0, 0), "Krebs": (1.0, -1)},
         [("Brooks", "Matarić", 1), ("Brooks", "Breazeal", 1), ("Latombe", "Kavraki", 1),
          ("Cutkosky", "Okamura", 1), ("Mann", "Hogan", 0), ("Hogan", "Krebs", 0)]),
        ("Bonn / ETH / Berkeley", {"Cremers*": (-1.0, 3), "Thrun": (-1.6, 2), "Burgard": (-0.5, 2),
                                    "Dellaert": (-1.6, 1), "Siegwart": (1.1, 3), "Hutter": (0.6, 2),
                                    "Scaramuzza": (1.6, 2), "Abbeel": (0.2, 1), "Levine": (1.4, 1), "Finn": (0.8, 0)},
         [("Cremers*", "Thrun", 1), ("Cremers*", "Burgard", 1), ("Thrun", "Dellaert", 1),
          ("Siegwart", "Hutter", 0), ("Siegwart", "Scaramuzza", 1), ("Abbeel", "Finn", 1),
          ("Levine", "Finn", 1)]),
        ("Oxford / UIUC / CMU / MIT", {"Durrant-Whyte": (-1.2, 3), "J. J. Leonard": (-1.2, 2),
                                        "Hutchinson": (0.4, 3), "LaValle": (0.4, 2), "Mason": (1.6, 3),
                                        "Goldberg": (1.6, 2), "Frazzoli": (-0.4, 1), "Pavone*": (-0.4, 0)},
         [("Durrant-Whyte", "J. J. Leonard", 0), ("Hutchinson", "LaValle", 0), ("Mason", "Goldberg", 0),
          ("Frazzoli", "Pavone*", 0)]),
    ]
    FULL = {"Ragazzini": "John R. Ragazzini", "K\u00e1lm\u00e1n": "Rudolf E. K\u00e1lm\u00e1n",
            "Zadeh": "Lotfi A. Zadeh", "Jury": "Eliahu I. Jury", "Franklin": "Gene F. Franklin",
            "Sontag": "Eduardo D. Sontag", "Khargonekar": "Pramod P. Khargonekar", "Brockett": "Roger W. Brockett",
            "Willems": "Jan C. Willems", "Glover": "Keith Glover", "van der Schaft": "Arjan van der Schaft",
            "N. E. Leonard": "Naomi Ehrich Leonard", "Desoer": "Charles A. Desoer", "Sastry": "S. Shankar Sastry",
            "Tomlin": "Claire J. Tomlin", "Murray": "Richard M. Murray", "Pappas": "George J. Pappas",
            "Ames": "Aaron D. Ames", "Bullo": "Francesco Bullo", "D\u00f6rfler": "Florian D\u00f6rfler",
            "Bryson": "Arthur E. Bryson Jr.", "Narendra": "Kumpati S. Narendra", "Ho": "Yu-Chi Ho",
            "Annaswamy": "Anuradha M. Annaswamy", "Morse": "A. Stephen Morse", "Hespanha": "Jo\u00e3o P. Hespanha",
            "\u00c5str\u00f6m": "Karl Johan \u00c5str\u00f6m", "Ljung": "Lennart Ljung", "Johansson": "Karl Henrik Johansson",
            "Kokotovi\u0107": "Petar V. Kokotovi\u0107", "Khalil": "Hassan K. Khalil", "Ioannou": "Petros A. Ioannou",
            "Krsti\u0107": "Miroslav Krsti\u0107", "Athans": "Michael Athans", "Tsitsiklis": "John N. Tsitsiklis",
            "Shamma": "Jeff S. Shamma", "Morari": "Manfred Morari", "Skogestad": "Sigurd Skogestad",
            "Borrelli": "Francesco Borrelli", "Doyle": "John C. Doyle", "Parrilo": "Pablo A. Parrilo",
            "Wonham": "W. Murray Wonham", "Francis": "Bruce A. Francis", "Brooks": "Rodney A. Brooks",
            "Matari\u0107": "Maja J. Matari\u0107", "Breazeal": "Cynthia Breazeal", "Latombe": "Jean-Claude Latombe",
            "Kavraki": "Lydia E. Kavraki", "Cutkosky": "Mark R. Cutkosky", "Okamura": "Allison M. Okamura",
            "Mann": "Robert W. Mann", "Hogan": "Neville Hogan", "Krebs": "Hermano Igo Krebs",
            "Cremers": "Armin B. Cremers", "Thrun": "Sebastian Thrun", "Burgard": "Wolfram Burgard",
            "Dellaert": "Frank Dellaert", "Siegwart": "Roland Siegwart", "Hutter": "Marco Hutter",
            "Scaramuzza": "Davide Scaramuzza", "Abbeel": "Pieter Abbeel", "Levine": "Sergey Levine",
            "Finn": "Chelsea Finn", "Durrant-Whyte": "Hugh Durrant-Whyte", "J. J. Leonard": "John J. Leonard",
            "Hutchinson": "Seth Hutchinson", "LaValle": "Steven M. LaValle", "Mason": "Matthew T. Mason",
            "Goldberg": "Ken Goldberg", "Frazzoli": "Emilio Frazzoli", "Pavone": "Marco Pavone",
            "Krishnaprasad": "P. S. Krishnaprasad"}

    def in_lists(node):
        full = FULL[node.rstrip("*")]
        return full in ranked_c, full in ranked_r

    fig, axes = plt.subplots(3, 3, figsize=(7.4, 7.3))
    for ax, (title, nodes, edges) in zip(axes.ravel(), clusters):
        ax.set_xlim(-2.75, 2.75)
        ax.set_ylim(-1.6, 3.55)
        ax.axis("off")
        ax.set_title(title, loc="left", fontsize=7.4)
        for a, b, ver in edges:
            (x1, y1), (x2, y2) = nodes[a], nodes[b]
            ax.add_patch(FancyArrowPatch((x1, y1 - 0.2), (x2, y2 + 0.22), arrowstyle="-|>", mutation_scale=6,
                                         color=INK2, lw=0.7, linestyle="-" if ver else (0, (3, 2)),
                                         shrinkA=2, shrinkB=2))
        for nm, (x, y) in nodes.items():
            inc, inr = in_lists(nm)
            if inc and inr:
                fc, tc = BRDG, "#0b0b0b"
            elif inc:
                fc, tc = CTRL, "#ffffff"
            elif inr:
                fc, tc = ROBO, "#0b0b0b"
            else:
                fc, tc = "#ffffff", INK
            ax.text(x, y, nm.rstrip("*"), ha="center", va="center", fontsize=5.4, color=tc,
                    bbox=dict(boxstyle="round,pad=0.25,rounding_size=0.25", fc=fc,
                              ec=AXIS if fc == "#ffffff" else fc, lw=0.6))
    from matplotlib.patches import Patch
    from matplotlib.lines import Line2D
    handles = [Patch(fc=CTRL, ec=CTRL, label="ranked: control"), Patch(fc=ROBO, ec=ROBO, label="ranked: robotics"),
               Patch(fc=BRDG, ec=BRDG, label="ranked in both"), Patch(fc="#ffffff", ec=AXIS, label="not ranked"),
               Line2D([0], [0], color=INK2, lw=0.8, label="advisor → student (genealogy record)"),
               Line2D([0], [0], color=INK2, lw=0.8, ls=(0, (3, 2)), label="advisor → student (institutional biography)")]
    fig.legend(handles=handles, loc="lower center", ncol=3, fontsize=6.2, bbox_to_anchor=(0.5, -0.01))
    fig.subplots_adjust(left=0.01, right=0.99, top=0.97, bottom=0.07, hspace=0.18, wspace=0.05)
    save(fig, "fig6_genealogy")


# ===========================================================================
# Fig. 7 - concept migration between control and robotics
# ===========================================================================
MIGR = [  # (concept, from_lane, from_year, to_lane, to_year, short label for destination)
    ("Kalman filter → stochastic mapping, SLAM", "C", 1960, "R", 1986),
    ("Particle filtering → Monte Carlo localisation", "C", 1969, "R", 1999),
    ("Computed torque → feedback linearisation", "R", 1972, "C", 1981),
    ("Dissipativity → delay-robust teleoperation", "C", 1972, "R", 1989),
    ("Sliding modes → robust manipulator control", "C", 1977, "R", 1983),
    ("Model-reference adaptation → adaptive manipulators", "C", 1980, "R", 1987),
    ("Brockett's condition → nonholonomic vehicle control", "C", 1983, "R", 1993),
    ("Iterative learning (robot arms) → general ILC", "R", 1984, "C", 1993),
    ("Differential dynamic programming \u2192 robot trajectory optimisation", "C", 1970, "R", 2012),
    ("Differential flatness → quadrotor trajectories", "C", 1995, "R", 2011),
    ("Industrial MPC → convex MPC for legged robots", "C", 1980, "R", 2018),
    ("Dynamic programming → deep robot RL", "C", 1957, "R", 2016),
    ("Hybrid zero dynamics → bipedal robots", "C", 2003, "R", 2009),
    ("Reachability → safe robot learning", "C", 2005, "R", 2019),
    ("Barrier functions → robot safety filters", "C", 2014, "R", 2019),
    ("Sum-of-squares → verified motion planning (LQR-trees)", "C", 2003, "R", 2010),
]


def fig_migration():
    rows = sorted(MIGR, key=lambda m_: (m_[2], m_[4]))
    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    n = len(rows)
    for i, (lab, fl, fy, tl, ty) in enumerate(rows):
        y = n - 1 - i
        c_from = CTRL if fl == "C" else ROBO
        c_to = CTRL if tl == "C" else ROBO
        ax.annotate("", xy=(ty - 0.6, y), xytext=(fy + 0.6, y),
                    arrowprops=dict(arrowstyle="-|>", color=INK2, lw=0.9, mutation_scale=7,
                                    shrinkA=0, shrinkB=0))
        ax.plot([fy], [y], "o", ms=5.2, color=c_from, mec=SURF, mew=1.0, zorder=3)
        ax.plot([ty], [y], "o", ms=5.2, color=c_to, mec=SURF, mew=1.0, zorder=3)
        ax.text(fy - 1.2, y, str(fy), fontsize=5.6, color=INK2, ha="right", va="center")
        ax.text(ty + 1.2, y, str(ty), fontsize=5.6, color=INK2, ha="left", va="center")
    ax.set_yticks(range(n))
    ax.set_yticklabels([r_[0] for r_ in rows][::-1], fontsize=6.2, color=INK)
    ax.set_xlim(1948, 2032)
    ax.set_ylim(-0.8, n - 0.2)
    ax.set_xticks(range(1950, 2031, 10))
    ax.set_xlabel("year of origin \u2192 year of adoption by the other community", fontsize=6.6)
    clean(ax, grid_axis="x")
    ax.tick_params(axis="y", length=0)
    from matplotlib.lines import Line2D
    handles = [Line2D([0], [0], marker="o", color="none", mfc=CTRL, mec=SURF, ms=6, label="control systems"),
               Line2D([0], [0], marker="o", color="none", mfc=ROBO, mec=SURF, ms=6, label="robotics")]
    ax.legend(handles=handles, loc="lower left", fontsize=6.4, title="community", title_fontsize=6.4,
              bbox_to_anchor=(0.01, 0.02))
    save(fig, "fig7_migration")


# ===========================================================================
# Fig. 8 - research-direction map
# ===========================================================================
FUTURE = {
    "Most impactful": {
        "≤ 5 years": ["Safety filters around\nlearned robot policies"],
        "5–10 years": ["Certified learning-enabled\nautonomy (VLA robots)", "Control of inverter-\ndominated grids"],
        "10–20+ years": ["Population-scale assistive\nand rehabilitation robots"],
    },
    "Low-hanging fruit": {
        "≤ 5 years": ["Open verified toolchains\n(MPC + CBF + RL)", "Data-driven predictive\ncontrol of buildings",
                           "Sim-to-real benchmarks\nwith shared metrics"],
        "5–10 years": ["Embedded solvers and\nevent-triggered control"],
        "10–20+ years": [],
    },
    "Natural progressions": {
        "≤ 5 years": ["Humanoids in structured\nindustrial tasks", "Planning in cluttered,\ndynamic environments"],
        "5–10 years": ["Fleet-level distributed\nMPC in logistics", "Boundary control for\nfusion, traffic, drilling"],
        "10–20+ years": ["Cybergenetic control\nof cell therapies"],
    },
    "Wild cards": {
        "≤ 5 years": [],
        "5–10 years": ["Foundation models that\nsynthesise proofs", "Self-modelling and\nself-repairing robots"],
        "10–20+ years": ["Quantum feedback for\nfault tolerance", "Closed-loop\nneuroprostheses"],
    },
}


def fig_future():
    rows = list(FUTURE.keys())
    cols = ["≤ 5 years", "5–10 years", "10–20+ years"]
    fig, ax = plt.subplots(figsize=(7.2, 4.3))
    ax.set_xlim(0, 3.55)
    ax.set_ylim(0, 4.45)
    ax.axis("off")
    tints = ["#eef5fd", "#f9f9f9", "#eef5fd", "#f9f9f9"]
    for i, rname in enumerate(rows):
        y = 3.4 - i * 1.0
        ax.add_patch(Rectangle((0.0, y - 0.47), 3.55, 0.94, fc=tints[i], ec="none"))
        ax.text(0.04, y, rname.replace(" ", "\n", 1), fontsize=7.2, fontweight="bold", color=INK, va="center")
        for j, c in enumerate(cols):
            items = FUTURE[rname][c]
            x0 = 0.58 + j * 1.0
            for k, it in enumerate(items):
                yy = y + (0.24 - 0.3 * k) if len(items) > 1 else y
                if len(items) == 3:
                    yy = y + 0.3 - 0.3 * k
                ax.text(x0 + 0.47, yy, it, fontsize=5.6, color=INK, ha="center", va="center",
                        linespacing=1.0,
                        bbox=dict(boxstyle="round,pad=0.25,rounding_size=0.15", fc=SURF, ec=AXIS, lw=0.6))
    for j, c in enumerate(cols):
        ax.text(0.58 + j * 1.0 + 0.47, 4.15, c, fontsize=7.4, fontweight="bold", color=INK, ha="center")
    ax.annotate("", xy=(3.5, 4.32), xytext=(0.62, 4.32),
                arrowprops=dict(arrowstyle="-|>", color=INK2, lw=0.8, mutation_scale=7))
    ax.text(2.03, 4.38, "time to broad deployment", fontsize=6.0, color=INK2, ha="center", va="bottom")
    save(fig, "fig8_future")


# ===========================================================================
# Graphical abstract (approx. 13.3 x 5 cm)
# ===========================================================================
def graphical_abstract():
    def initials(nm):
        parts = short(nm).replace(" Jr.", "").split()
        return parts[0][0] + ". " + parts[-1] if len(parts) > 1 else parts[0]

    fig, ax = plt.subplots(figsize=(5.24, 1.97))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 38)
    ax.axis("off")
    ax.text(0.5, 35.6, "The people behind feedback and machines, 1926\u20132026", fontsize=7.8,
            fontweight="bold", color=INK, va="center")
    ax.text(0.5, 30.6, "Impact-first rubric (weights, %)", fontsize=5.2, color=INK2, va="center")
    cx = 0.5
    for k, (lab, v) in enumerate([("I", 35), ("F", 20), ("S", 15), ("T", 10), ("E", 10), ("R", 10)]):
        ww = 27.0 * v / 100
        col = CTRL if k == 0 else SEQ[3 + k]
        ax.add_patch(FancyBboxPatch((cx + 0.15, 23.6), ww - 0.3, 4.8, boxstyle="round,pad=0,rounding_size=0.5",
                                    lw=0, fc=col))
        ax.text(cx + ww / 2, 26.0, f"{lab}\n{v}", fontsize=4.3, ha="center", va="center",
                color="#ffffff" if k < 2 else "#0b0b0b", linespacing=0.9)
        cx += ww
    ax.text(0.5, 20.0, "I impact on humanity \u2022 F new field\nS scholarship \u2022 T transfer\n"
            "E education \u2022 R recognition", fontsize=4.4, color=INK2, va="top", linespacing=1.2)
    ax.text(0.5, 8.6, f"{stats['control']['n_pool'] + stats['robotics']['n_pool']} candidates scored; "
            f"{stats['n_unique']} ranked\n{stats['n_cross']} bridge scholars in both lists",
            fontsize=4.6, color=INK, va="top", linespacing=1.2)
    for col_x, field, colr, title in ((31.5, "control", CTRL, "Control (top 5)"),
                                       (57.0, "robotics", ROBO, "Robotics (top 5)")):
        ax.text(col_x, 30.6, title, fontsize=5.4, color=INK, fontweight="bold", va="center")
        for i, r in enumerate(ranked[field][:5]):
            y = 25.6 - i * 4.6
            ax.add_patch(FancyBboxPatch((col_x, y - 1.5), 1.2, 3.0, boxstyle="round,pad=0,rounding_size=0.4",
                                        lw=0, fc=colr))
            ax.text(col_x + 2.2, y, f"{i + 1}. {initials(r['name'])}" + (" \u2020" if r["status"] == "D" else ""),
                    fontsize=5.0, color=INK, va="center")
    ax.text(80.5, 30.6, "Outlook", fontsize=5.4, color=INK, fontweight="bold", va="center")
    for i, t in enumerate(["certified learning-", "enabled autonomy", "grid and health", "feedback",
                           "bridge scholars", "set the agenda"]):
        ax.text(80.5, 25.6 - i * 3.4, t, fontsize=4.8, color=INK2, va="center")
    save(fig, "graphical_abstract")


if __name__ == "__main__":
    fig_framework()
    fig_timeline()
    fig_profiles()
    fig_robustness()
    fig_composition()
    fig_genealogy()
    fig_migration()
    fig_future()
    graphical_abstract()
    print("figures written to", os.path.abspath(FIG))
